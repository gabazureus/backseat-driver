---
name: disclose-decisions
description: Use when finishing any task that changed code, configuration, a plan or a text, before the closing message. Compares the result with the request and reports every limit, default, cut or refusal the owner did not ask for, in plain words, with its place and how to change it.
---

# Disclose decisions

A limit the owner learns about months later costs more than the limit itself.

## Before the closing message

1. Read your own diff, not your memory of it. If `limit_scan.py` is installed (`.claude/hooks/backseat-driver/` or the
   plugin's `hooks/`), `limit_scan.py --worktree` lists candidates.
2. Compare with the request in both directions: what did I add, and what is missing or smaller than asked?
3. Include what you did not do, tried and failed, or did not verify.

## The section

Put it in the message the owner reads. A commit message, a code comment or a file does not count as telling them.

    Decisions I made without asking
    - Reports stop at 500 rows (report.py:42). I chose the number. To change: MAX_ROWS.
    - Did not add the export button you asked for. Reason: <reason>. It is still missing.

One line each: the effect in the owner's words, the place, who chose it, how to change it. Biggest effect first.

If there is nothing, write "none". Write it only after doing step 1.

## Words that hide

| Instead of | Write |
|---|---|
| "with sensible limits" | the limit and the number |
| "for safety" | what would have happened without it |
| "simplified" | what was removed |
| "should work" | what you ran, and what you did not run |
| "left for a later phase" | "not done; you asked for it" |
| "you may want to" | "I did not do this" |

More than about eight lines means decisions were made that should have been questions. Say that too, and do not cut the
list to make it look better.
