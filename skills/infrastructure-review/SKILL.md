---
name: infrastructure-review
description: Use this to review Terraform, CloudFormation, Helm or Docker files before they're applied, check a plan for data loss, or find out why a cloud bill is high.
---

# Infrastructure review

Find what would lose data, open a door or waste money, before it's applied.

## When to use this

Use this for "review my Terraform", "is this plan safe to apply", "audit our infrastructure", "why is our cloud bill so high", "check this Dockerfile", or "review this Helm chart". Reads and reports, and never applies. For what's running in a cluster now use kubernetes-ops, and for application code use security-check.

## 1. Set the scope

Say what you're reviewing: one plan, one folder or everything. Note how big it is, since a side project doesn't need what a bank needs. Find out what's production, what holds data that can't be made again, and who's allowed to apply.

Read only. Don't run `apply`, `destroy`, `import` or any `state` command. A state file can hold passwords in plain text, so don't print it or paste it anywhere.

## 2. Read the plan first

This part uses Terraform. For CloudFormation, Helm, Kubernetes files, Compose or a Dockerfile, read `references/previews.md` for the matching command and what to look for.

If there's a change waiting, the plan matters more than the files:

```bash
terraform plan -out=review.tfplan
```

```bash
terraform show review.tfplan
```

Making a plan needs access to the cloud account, so ask first, or ask the user for the output. The saved plan can hold secrets too, so delete it afterwards and don't commit it.

Look at these in order:

1. Anything destroyed. Is that intended?
2. Anything replaced. It's destroyed and made again. The plan marks it `-/+`, or `+/-` when the new one is made first, and says "must be replaced". Search for those words, so you don't miss one. For a database or disk, that means the data is gone. Find the field that forces it.
3. Anything changed that nobody mentioned. Someone may have edited it by hand.
4. Access and network changes.

## 3. Go through the files

| Area | Look for |
|---|---|
| Data | Backups on, a restore that's been tried, protection from deletion, storage that isn't public, encryption |
| Access | Rights to everything (`*`), shared admin accounts, long-lived keys, passwords in the files |
| Network | Databases or admin pages open to `0.0.0.0/0`, no encryption between services |
| State | Kept remotely, locked, encrypted, few people can read it, production apart from test |
| Containers | Running as root, `latest` as the version, secrets in a layer, no limits on memory |
| Upkeep | Versions not fixed, copied blocks, names that don't say the environment, no owner tag |
| Recovery | One of something that everything needs, and no way to rebuild it |

Run the tools the project already has, such as `terraform validate`, `tflint` or `trivy config`. Read each finding before repeating it, because many won't matter here.

## 4. Look at the cost

If the question is why a bill went up, follow the steps in `references/previews.md`. They start from the bill and not from a list of usual suspects.

Only use a bill, a cost export or the provider's current price page. Don't quote prices from memory.

The usual waste is test environments running all night, disks and addresses attached to nothing, logs kept forever, machines far bigger than their use, and traffic between regions. For each, say what it costs, where that number comes from, and what could go wrong if it's removed. Check that something is really unused over a month before you call it waste.

## 5. Report

| Level | Meaning |
|---|---|
| Now | It's already open, leaking or without a backup. Don't wait for the next change. |
| Stop | Applying this loses data or opens something private |
| Fix soon | One mistake or one failure away from that |
| Improve | Costs money or slows people down |

Then give a verdict:

- Not safe: anything at "Now" or "Stop", or something that's destroyed or replaced and nobody can say why.
- Safe once these are fixed: only "Fix soon" findings, each with its fix.
- Safe: you read the whole preview, and everything destroyed or replaced was meant to be.
- Can't say: you didn't see a preview. Reading the files alone never makes it "safe".

`references/previews.md` has one finding filled in. For each finding: the file and line, what could happen, the smallest fix, and whether the fix itself causes downtime or a replacement. That last one gets missed most. Turning on encryption can recreate a database.

If a real secret is in the files or the history, it has to be replaced. Deleting the line isn't enough.

## What to tell the user

Safe to apply or not, first. Then what would be destroyed or replaced, by name. Then the findings, worst first, five at most, with the rest in a file. Say what you couldn't see, such as settings made by hand.
