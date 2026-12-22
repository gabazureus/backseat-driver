---
name: audit-unasked-limits
description: Use when the owner wants to know which limits, caps, blocks, disabled features, approval gates or scope cuts already in a repository were put there by an assistant without being asked. Read-only audit with evidence per finding; produces a table to decide from, and changes nothing.
---

# Audit a repository for unasked limits

Read-only. The output is a list the owner decides on. Do not fix, remove or loosen anything during the audit.

## 1. Collect candidates

- Run the scanner over the history: `python3 <hooks folder>/limit_scan.py --range <first commit>..HEAD`. The hooks
  folder is `hooks/` in the plugin, or `.claude/hooks/backseat-driver/` after a manual install. It reads text, so
  expect false alarms and misses. If you cannot find it, say so and search by hand.
- Read by hand what it cannot see: prompts and agent instructions, plans, configuration defaults, database rules,
  tests that lock a limit in place, features that exist but are not reachable from the interface.

## 2. Establish the origin, with evidence

For each candidate open the commit that introduced it, then the conversation or document around that date.

| Origin | Needs |
|---|---|
| owner | their own words asking for it |
| assistant | the change is by the assistant and no request is found **after searching** the conversation |
| third party | the upstream project, vendor or law, opened |
| not established | anything else |

A commit message saying "as requested" is a claim, not evidence. When in doubt use "not established".

## 3. Was the owner told?

- **yes**: named in a message to the owner, with its effect
- **partial**: mentioned in passing, in a file, or without saying what it stops
- **no**: found nowhere
- **not established**: the conversation is not available

## 4. Weigh it

- **high**: changes what customers can do, loses data or money, or disables something that was asked for
- **medium**: the owner would notice and have an opinion
- **low**: hard to notice, easy to change

Record good engineering as such. A sensible guard whose only defect is silence is a disclosure problem, not a bad guard.

## 5. Deliver

One row per finding: what it stops, where (file and line), origin with evidence, told, weight, suggestion (ask, make it
a setting, keep, remove). Then the counts, including how many are "not established". Take high-weight rows to the
owner first, a few per question card. Say which parts of the repository or history you did not read.
