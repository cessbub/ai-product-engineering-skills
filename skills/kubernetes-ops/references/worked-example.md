# Worked example: a bad release that also changed the database

Made up. At 14:10 someone writes: "orders-api keeps restarting in production, fix it."

## 1. Where, and who owns it

- Context `prod-eu`, namespace `shop`. Said out loud to the user before the first command.
- `kubectl --context prod-eu -n shop get deployment orders-api -o yaml` shows the label `argocd.argoproj.io/instance: shop`. Argo CD owns it, so a change made by hand will be undone or will drift.

## 2. What the cluster says

| Command | Showed |
|---|---|
| `get pods` | 3 of 3 `orders-api` pods in `CrashLoopBackOff`, 6 restarts, since 14:02 |
| `describe pod` | Exit code 1. The container `api` stops. The container `log-shipper` is fine. |
| `logs orders-api-7c9 -c api --previous` | `column "discount" does not exist` |
| `get rs --sort-by=.metadata.creationTimestamp` | The newest version arrived at 14:01 |

`-c api` matters. Without it, the log came from the other container and looked healthy.

## 3. The explanation

The new version reads a column that isn't in the database. The migration should have run first.

What would show it's wrong: the column exists. The user checks with a read-only query, and it doesn't. Confirmed.

## 4. Can the old version run on this database?

The migration in this release adds `discount` and removes `old_total`. It failed on its first line, so nothing changed. The old version still works. If `old_total` had already been removed, going back would have broken it a second way, and the choice would be to finish the migration instead.

## 5. The request

> **Command:** revert commit `a41f0c` in the `shop-deploy` repo, then let Argo CD sync `orders-api` in `prod-eu`, namespace `shop`.
> **What people notice:** orders work again in about 2 minutes. Discount codes stay off, as they were this morning.
> **We'll know it worked:** 3 pods ready, no new restarts for 10 minutes, and one test order from outside.
> **To undo it:** revert the revert.
>
> Shall I prepare the revert for you to approve?

## 6. Afterwards

Ready at 14:26, still healthy at 14:36, test order fine. The release goes back to its author with the cause. The permanent fix is to run migrations before the new version starts, and to stop the release if one fails.
