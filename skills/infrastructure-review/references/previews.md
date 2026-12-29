# Previewing a change, by tool

Read the preview before the files. If you have no access, give the user the command and wait for the output.

| Tool | Preview | Data is at risk when you see |
|---|---|---|
| Terraform, OpenTofu | `terraform plan -out=review.tfplan`, then `terraform show review.tfplan` | `must be replaced`, `-/+`, `+/-`, `will be destroyed` |
| CloudFormation | Create a change set, and don't run it: `aws cloudformation create-change-set`, then `describe-change-set` | `Action: Remove`, `Replacement: True`, and `Conditional`, which means it may be replaced. Find out before you say yes. |
| Helm | `helm template` shows what it would create. With the diff plugin, `helm diff upgrade` compares it with what's running. | A changed name or `volumeClaimTemplates`, a removed claim, a changed selector |
| Kubernetes files | `kubectl diff -f folder/` | The same |
| Docker Compose | `docker compose config` shows the final settings, passwords from `.env` included. Look at it yourself, and don't paste it anywhere. | A volume that was renamed or removed. The new one starts empty. |
| Dockerfile | There's nothing to preview. Build it, then look at it with `docker history` and a scanner. | Secrets in a layer, running as root |

Creating a change set needs permission in the account and leaves the change set behind, so ask first and delete it afterwards. For a stack that doesn't exist yet, it also leaves an empty stack.

A long Terraform plan is easier to read by filtering:

```bash
terraform show -json review.tfplan | python3 -c 'import json, sys; [print("/".join(c["change"]["actions"]), c["address"], c["change"].get("replace_paths") or "") for c in json.load(sys.stdin).get("resource_changes", []) if "delete" in c["change"]["actions"]]'
```

It lists only what's destroyed or replaced, with the field that forces it. An empty list is good news, and access and network changes still have to be read.

# A bill that went up

Guessing at waste rarely finds it. Work from the bill:

1. Choose two equal periods, such as the first 14 days of this month and of the last one. A whole month against half a month proves nothing.
2. List the cost by service for both, and sort by the change in money and not in percent. 400% of 2 euros doesn't matter.
3. Take the top three. Split each by resource, region or tag until one thing explains most of it.
4. Put a date on it. Look at the daily graph for the day it stepped up, then at what was released or changed that day.
5. Ask whether use went up too. If orders doubled, a doubled bill may be fine. Work out the cost for each order.
6. Say what it was, what it costs each month if nothing changes, and the smallest fix.

If you only have a total and no breakdown, ask for the cost export. Don't guess.

# One finding, filled in

> **Stop: applying this deletes the orders database.**
> `db/main.tf`, line 14. `storage_encrypted` changes from false to true, and that forces a replacement (`aws_db_instance.orders`, `must be replaced`). The new database starts empty.
> **Who it hurts:** everyone. 14 months of orders.
> **Smallest fix:** take that line out of this change, and apply the rest. To encrypt it, take a snapshot, copy the snapshot with encryption on, restore that copy as a new database, and switch over at a planned time.
> **Does the fix cause downtime?** Taking the line out: no. The move to an encrypted copy: yes. How long depends on its size, so time it on a copy first.
