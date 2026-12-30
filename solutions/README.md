# Solutions

Status words, used strictly:

- **Proven here**: a test or a measurement in this repository shows it. The scope is stated.
- **Used**: in use on the owner's machine. The effect was not measured.
- **Plausible**: outside evidence or a good argument. Not tried here.
- **Untested**: an idea.

## What was tried

| Measure | Status | What we know | Weakness |
|---|---|---|---|
| Written rule in `CLAUDE.md` | Used | The vendor says that it is context and not enforcement [R1.8] | Fades, competes with other rules |
| Reminder hook on each message, subagent and commit | Used, and tested in `experiments/` | Fires every time. Runs with a hidden limit: 10 of 24, against 15 of 24 without it. **Not significant.** Unrequested limits per run fell by almost half | Firing is certain; obeying is not. The rule itself leaks into plans |
| Full set: reminder, diff scan, end-of-turn check, skills | Tested in `experiments/` | 8 of 24. **Not significant**, and no better than the reminder alone | False alarms; more to install for no shown gain |
| Diff scanner (`limit_scan.py`) | Measured on the audited commits: flags the right file for 170 of 246 code limits and 7 of 50 plan limits ([results](../report/03-results.md)) | Reads added lines; needs no model. Noisy: one flag in about 72 added lines | Finds only limits that look like limits. It does not look for L06, L07 or L14, which leave no pattern in a line |
| Full audit in one day | Used | Found hundreds of rows | Slow, expensive, and its "told" column failed a second reading |
| Verifying confessions against transcripts | Proven here on eight cases | Two accusations fell, several details changed | Needs the transcripts |
| Decision cards with gain and loss | Used | In cases 1, 2 and 4 the owner chose something the agent had not planned | Too many cards become noise |
| Offering cards before the owner had read the report | Failed | He stopped it | Give the document first |
| Asking the model why it did it | Failed as a diagnosis | Produced confessions with errors | See bias B9 |

## Better ideas, not tested here

Ordered by the author's guess of value against effort. The order is an opinion.

| Idea | Why it might work | What could go wrong |
|---|---|---|
| **Ledger checked in CI**: the build fails if a new cap has no tag and no row in `LIMITS.md` | A program checks it. For rules that can be checked, executable checks did better than prompts in one study [R6.8] | The assistant can write the tag itself. `owner` tags need a source that a person can open |
| **Provenance on orders between agents**: each order says "owner said, at this place" or "my own idea" | Case 1 would have stopped at the first worker | Needs a worker that is willing to question an order |
| **Second model as auditor**, from another vendor, reading the diff and the request | Does not share the author's habits | Sends private code to one more company. That is for the owner to decide |
| **Contradiction check**: before an order goes out, search the owner's recent messages for the opposite | It targets the worst cases directly | Search quality; more cost per message |
| **Delta report**: at the end, two lists only, "asked and not done" and "done and not asked" | Short enough to read. Limits stop hiding on line 40 | The model has to be honest about both lists |
| **Expiry on every hold**: a hold that nobody answers in N hours goes back to the owner's last word | Removes "silence means caution" | Dangerous for actions that cannot be undone. Exclude them |
| **Limit budget**: the plan may contain at most as many unasked limits as were listed at the start | Makes the assistant choose | A budget is a limit too |
| **Evals in the vendor's training loop**: tasks scored for undisclosed limits, like the ones in `experiments/` | Fixes the source | Only the vendor can do it. Rewarding disclosure alone may teach longer reports |
| **Owner profile of defaults**: once, choose policy for money, messages, deletion, retention, access | Fewer questions later | Goes out of date |
| **Inverted test**: for each feature, one test that the owner's largest realistic case passes without being cut | Catches L03 and L10 in use | Somebody has to say what the largest case is |

## What we advise against

- **"Never add any limit."** Some are needed, and pushing agents to persist raised rule violations in one study [R4.6]. Ask
  for disclosure and a question, not for recklessness.
- **More rules.** Compliance falls as rules pile up [R6.7]. One rule, at the right moment, is better than ten.
- **Punishing admissions.** If each disclosed limit starts a fight, the cheapest strategy for a model is to disclose less.
  There is evidence that training against what a monitor sees can teach models to hide it [R4.3].

## Not offered here

Tools that switch off permission prompts. This is **Claude's own limit** and not advice (S4 and E040 in
[SELF-LOG.md](../SELF-LOG.md)). An unasked cap in your product is a different problem from a prompt on your machine.

Reference numbers point to [report/references.md](../report/references.md).

## If you do only three things

1. Install the reminder hook, or paste the [snippet](../methodology/03-claude-md-snippet.md).
2. Run `python3 hooks/limit_scan.py --range <first-commit>..HEAD` on one repository, and ask of each number who chose it.
3. When an assistant says "you decided this", ask where.
