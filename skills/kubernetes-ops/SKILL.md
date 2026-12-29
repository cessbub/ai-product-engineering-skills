---
name: kubernetes-ops
description: Use this when a pod, deployment or rollout in Kubernetes crashes, restarts, won't start or has to be scaled or rolled back. Covers kubectl, Helm and Argo CD.
---

# Kubernetes operations

Find out why something isn't running, and change as little as possible to fix it.

The most common serious mistake is the right command on the wrong cluster. Most of the care here is about that.

## When to use this

Use this for "why is this pod crashing", "CrashLoopBackOff", "ImagePullBackOff", "OOMKilled", "check the pods", "scale this service", "restart the deployment", "roll back in Kubernetes", "Argo CD is out of sync", or "is the rollout done". For the files that define infrastructure use infrastructure-review, and when users are affected right now start with incident-response.

## 1. Know where you are

List the contexts, then name the cluster and namespace to the user before doing anything:

```bash
kubectl config get-contexts
```

Pass `--context` and `--namespace` on every command. Don't switch the current context, because it changes what every other terminal does. If you can't tell which cluster is production, ask, and treat it as production until you know.

Find out how changes are made here. The labels and annotations on the deployment usually say:

| You see | Owned by |
|---|---|
| `argocd.argoproj.io/` something | Argo CD |
| `kustomize.toolkit.fluxcd.io/` or `helm.toolkit.fluxcd.io/` | Flux |
| `app.kubernetes.io/managed-by: Helm`, and it's in `helm list` | Helm |
| None of these | Probably by hand or by a pipeline. Ask. |
 If Argo CD, Flux or Helm owns the service, a change made by hand will be undone or will drift. Fix it in git.

## 2. Look, from wide to narrow

These only read, so run them without asking:

1. `get pods -o wide`: what isn't ready, how many restarts, on which node.
2. `describe pod NAME`: the reason, the last state, and the events at the bottom.
3. `logs NAME --previous`: what the crashed one said. Without `--previous` you see the new one.
4. `get events --sort-by=.lastTimestamp`: what happened around then.
5. `get rs --sort-by=.metadata.creationTimestamp`: when each version arrived. `rollout history deployment/NAME --revision=N` shows what's in one.

If a pod has several containers, name the one you mean with `-c`, or you may read the wrong log. When it's stuck in `Init`, look at the init containers' logs the same way.

Don't print secrets. `get secret -o yaml` shows them in an encoding anyone can read, so check only that the keys exist. Logs can hold personal data, so quote only the lines you need.

## 3. Match the symptom

| You see | Usually | Check |
|---|---|---|
| `CrashLoopBackOff` | The app exits at the start | Previous logs, missing settings, a failed connection |
| `OOMKilled` | It used more memory than its limit | Usage over time. A steady climb is a leak, and a higher limit only delays it. |
| `ImagePullBackOff` | Wrong name or tag, or no access | The exact image, the pull secret |
| `Pending` | Nowhere to put it | Requests against free space, node rules, storage |
| Running, never ready | The readiness check fails | The path, port and time allowed |
| Restarts while busy | The liveness check is too strict | Whether slow answers get it killed |
| Ready, but nobody can reach it | The service doesn't match the pods | Labels, ports, endpoints, ingress |
| Out of sync in Argo CD | Someone changed it by hand, or a field changes itself | The diff, before syncing |

Say which evidence points to the cause. If two causes fit, name the check that separates them.

## 4. Change it

For every change, show the user four things and wait for a yes: the full command with its context and namespace, what will happen to people using it, how you'll know it worked, and how to undo it.

- Preview first with `kubectl diff` or `--dry-run=server`.
- Prefer going back to a version that worked to editing live. The next part says how.
- Before a restart, save the logs and the description. A restart destroys the evidence.
- Before you scale, run `get hpa`. If an autoscaler owns the number, it undoes yours, so change its lowest and highest instead.
- Scaling needs a look at what's behind it. More copies can use up the database's connections.
- Change several services one at a time, listed by name.

### Go back a version

First ask whether the release changed the database, and whether the old version can run on it as it is now. If a column it needs is gone, going back breaks it in a second way. Then say so, and suggest fixing forward or restoring with whoever owns the data.

How depends on who owns the service:

| Owned by | Go back with | Watch out for |
|---|---|---|
| Nobody, a plain Deployment | `kubectl rollout history`, then `kubectl rollout undo deployment/NAME --to-revision=N` | Settings and secrets don't go back with it |
| Helm | `helm history NAME`, then `helm rollback NAME N` | Migrations that ran as hooks aren't undone |
| Argo CD or Flux | Revert the commit in git, and let it sync | With self-heal on, Argo CD puts a change by hand back within minutes. Without it, the change stays until the next sync and then disappears. Argo CD refuses its own rollback while automatic sync is on. |

### When a change by hand is fine

Only when all of these are true: people are being hurt now, git would take too long, and the person who owns the cluster said yes. Pause automatic sync for that one app if there is any, make the change, write down what and when, and put the same change in git the same day. Then turn sync back on and check that nothing jumps. If you can't say who'll do that last part, don't start.

`references/worked-example.md` follows a bad release from the first message to the way back.

Don't delete namespaces, volumes or claims, and don't drain nodes or force-delete pods, as part of fixing something. Those lose data or move other people's work. If one is truly needed, say what's lost and let the person who owns the cluster run it.

If the cluster refuses you, stop. Don't look for another account or a way around it.

## 5. Check it held

Wait for `rollout status`, then test from outside the cluster. Look again after ten minutes, since a crash loop can look healthy for a while. If you changed something by hand in an emergency, put the same change in git now.

## What to tell the user

What was wrong, in one line, with the evidence. What you changed and where, or the command waiting for their yes. Then how to stop it happening again.
