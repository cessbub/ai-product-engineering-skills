# Starting points

Replace the commands with the project's own, and check the current versions of actions and images before using them.

## GitHub Actions

```yaml
name: checks
on:
  pull_request:
  push:
    branches: [main]
permissions:
  contents: read
concurrency:
  group: checks-${{ github.ref }}
  cancel-in-progress: true
jobs:
  test:
    runs-on: ubuntu-latest
    timeout-minutes: 10
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version-file: .nvmrc
          cache: npm
      - run: npm ci
      - run: npm run lint
      - run: npm test
```

Evals cost money, so run them only when something they depend on changes, such as `prompts/**` or `evals/**`. If they have to pass before merging, don't do that with `paths` on the whole workflow. GitHub then waits forever for a check that never starts, and blocks every other pull request. Start the workflow each time, let its first job see what changed, skip the eval job when nothing did, and require a last job that always reports. `github-release.md` has it written out.

## GitLab CI

```yaml
workflow:
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH

stages: [test, deploy]

default:
  image: node:24
  interruptible: true
  cache:
    key:
      files: [package-lock.json]
    paths: [.npm/]

test:
  stage: test
  timeout: 10 minutes
  script:
    - npm ci --cache .npm --prefer-offline
    - npm run lint
    - npm test

deploy:
  stage: deploy
  timeout: 10 minutes
  rules:
    - if: $CI_COMMIT_BRANCH == $CI_DEFAULT_BRANCH
      when: manual
  environment: production
  interruptible: false
  resource_group: production
  script:
    - ./scripts/deploy.sh
```

Keep the two stages. A job with no `stage` goes into `test`, so without them the deploy button works while the tests are still running, or after they failed. `resource_group` lets one deploy run at a time. Prefer `rules` to `only` and `except`. The deploy job turns `interruptible` off, so a new push can't cancel a release halfway. Use `extends` or `include` when two jobs share more than a few lines.

## Firmware

The same order works for code that runs on a device:

1. Build in a fixed container, so everyone uses the same compiler.
2. Run static analysis and treat new warnings as errors.
3. Run logic tests on the build machine, with the hardware layer replaced by a stand-in.
4. Report the size of the firmware and fail if it's over the limit.
5. Save the firmware file with its version, so what you flash is what was tested.
6. If a device is connected to a runner, flash it and run a short check. Allow one job at a time, because there's one device.
