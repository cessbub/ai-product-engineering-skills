# Working on several things at once

## Separate copies with git worktrees

A worktree is a second folder on the same repo with its own branch, so two features don't overwrite each other.

```bash
git worktree add ../project-booking -b feature/booking
```

```bash
git worktree list
```

Before running two at once, separate everything they share:

- Ports: give each its own, from an environment file that isn't committed.
- Database: one each, or a separate schema. Tests that share one break each other at random.
- Files outside the repo, queues and test accounts: one each, or only one worktree uses them at a time.
- Installed packages: each worktree installs its own.

Two features that change the same files shouldn't run in parallel. Do them one after the other.

When it's merged, look for unsaved work, ignored files included:

```bash
git -C ../project-booking status --short --ignored
```

Lines that start with `!!` are files git ignores, such as `.env` or a local database. Removing the worktree deletes them for good, and git doesn't warn you. Go through the list with whoever made them, and copy out what matters. Installed packages and builds can go. Then:

```bash
git worktree remove ../project-booking
```

Don't add `--force`. If git refuses, there's work in there nobody has committed.

## Freeing up space

Measure first, show the list, and ask before deleting anything.

| Safe to rebuild | Slow to rebuild, ask | Never delete |
|---|---|---|
| `.next`, `dist`, `build`, test caches | `node_modules`, Docker images, Xcode DerivedData, Gradle and CocoaPods caches | Source, `.env` files, databases, Docker volumes, signing keys, anything not in git |

```bash
du -sh node_modules .next dist build 2>/dev/null
```

Check that a folder is ignored by git before calling it a cache. Afterwards, run the build once to prove that nothing needed was lost.
