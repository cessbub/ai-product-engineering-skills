# Release, go back and gate evals in GitHub Actions

Starting points. Replace the scripts with the project's own, and check the current versions of the actions.

## Release one build, step by step

It builds once, puts that build on a test place, checks it from outside, waits for a person, then releases the same build.

```yaml
name: release
on:
  push:
    branches: [main]
permissions:
  contents: read
env:
  VERSION: ${{ github.sha }}
jobs:
  build:
    runs-on: ubuntu-latest
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version-file: .nvmrc
          cache: npm
      - run: npm ci
      - run: npm test
      - run: npm run build
      - run: ./scripts/publish.sh "$VERSION"
  test-place:
    needs: build
    runs-on: ubuntu-latest
    timeout-minutes: 10
    environment: staging
    steps:
      - uses: actions/checkout@v4
      - run: ./scripts/deploy.sh staging "$VERSION"
      - run: ./scripts/smoke.sh https://staging.example.com
  production:
    needs: test-place
    runs-on: ubuntu-latest
    timeout-minutes: 10
    environment: production
    concurrency:
      group: production
      cancel-in-progress: false
    steps:
      - uses: actions/checkout@v4
      - run: ./scripts/deploy.sh production "$VERSION"
      - run: ./scripts/smoke.sh https://www.example.com
```

- The wait for a person isn't in the file. Add "Required reviewers" to the `production` environment in the repo's settings. On some plans it works only for public repos, so check that it really stops and waits.
- `publish.sh` stores the finished build under its version, in a registry or a bucket. `deploy.sh` fetches that one and never builds.
- `smoke.sh` acts like a user: open the page, sign in as a test person, do the main thing, and fail if any of it fails.
- Only the last job has a `concurrency` group, so two releases never run into each other. `cancel-in-progress: false`, because stopping one halfway is worse than waiting.

## Go back

A release nobody can take back isn't finished. Make this before the first one, and try it once.

```yaml
name: go-back
on:
  workflow_dispatch:
    inputs:
      version:
        description: The version to go back to
        required: true
permissions:
  contents: read
jobs:
  go-back:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    environment: production-go-back
    env:
      VERSION: ${{ inputs.version }}
    steps:
      - run: '[[ "$VERSION" =~ ^[0-9a-f]{40}$ ]] || { echo "Not a version"; exit 1; }'
        shell: bash
      - uses: actions/checkout@v4
      - run: ./scripts/deploy.sh production "$VERSION"
      - run: ./scripts/smoke.sh https://www.example.com
```

Two things are different on purpose:

- It has no `concurrency` group, so it never waits behind a release that's waiting for approval. Before you start it, reject any release that's waiting, and cancel one that's running.
- It has its own environment, with the same secrets as `production`. Let anyone on call approve it, or nobody, because at night the usual reviewer is asleep.

The version goes through `env` and is checked, because text typed into a form shouldn't land straight in a command.

It puts the old code back and not the old database. That works only if the last migration still fits the old code: add first, remove in a later release. If a release breaks that rule, write in the pull request that it can't be taken back this way.

## Run evals only when they matter, and still require them

```yaml
name: evals
on:
  pull_request:
permissions:
  contents: read
jobs:
  changes:
    runs-on: ubuntu-latest
    timeout-minutes: 5
    outputs:
      ai: ${{ steps.look.outputs.ai }}
    steps:
      - uses: actions/checkout@v4
        with:
          fetch-depth: 0
      - id: look
        env:
          BASE: ${{ github.event.pull_request.base.sha }}
        run: |
          if git diff --quiet "$BASE"...HEAD -- prompts evals src/ai; then echo "ai=false"; else echo "ai=true"; fi >> "$GITHUB_OUTPUT"
  run:
    needs: changes
    if: needs.changes.outputs.ai == 'true'
    runs-on: ubuntu-latest
    timeout-minutes: 30
    steps:
      - uses: actions/checkout@v4
      - run: ./scripts/run-evals.sh
        env:
          MODEL_KEY: ${{ secrets.MODEL_KEY }}
  evals-passed:
    needs: [changes, run]
    if: always()
    runs-on: ubuntu-latest
    timeout-minutes: 5
    steps:
      - env:
          CHANGES: ${{ needs.changes.result }}
          RUN: ${{ needs.run.result }}
        run: |
          echo "changes: $CHANGES, evals: $RUN"
          [ "$CHANGES" = success ] && { [ "$RUN" = success ] || [ "$RUN" = skipped ]; }
```

Require only `evals-passed` in the branch rules. It always reports, so nothing waits forever. A change to code outside those folders can affect answers too, so add the folders that matter here.

Pull requests from forks don't get the secret, and shouldn't. Someone on the team runs the evals for those after reading the change.
