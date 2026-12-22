# 3. Results

Audit numbers come from `tools/recompute.py` and appear in [data/tables.md](data/tables.md) or
[data/summary.json](data/summary.json). Sections 3.6 and 3.7 need the private repositories: a private script counted them, and
`recompute.py` only copies its totals. In section 3.3, which notices came on the day of the audit was listed by hand. The counts of
messages (3.8) are in [data/owner_messages.json](data/owner_messages.json), from one reader. Experiment numbers come from
`experiments/analyze.py` and `experiments/explore.py`.

## 3.1 How many, and whose

640 rows in the audit, minus 15 of an excluded product: **625 limits in 46 programs**.

| Origin | high | medium | low | total |
|---|---:|---:|---:|---:|
| Claude, no request found | 101 | 210 | 90 | **401** |
| The owner | 11 | 40 | 41 | 92 |
| A third party (platform, law, library) | 2 | 3 | 4 | 9 |
| Not established | 19 | 81 | 23 | 123 |
| Total | 133 | 334 | 158 | 625 |

```
  401 Claude           ################################################################  64%
  123 not established  ####################                                              20%
   92 the owner        ###############                                                   15%
    9 third party      #                                                                  1%
```

- 44 of the 46 programs have at least one Claude-origin limit, and 26 have one that the audit called severe.
- It is concentrated: five programs hold 156 of the 401 rows. A program that got more attention also has more rows, so this is not
  a rate.
- One in five has no established origin. If all of them were the owner's, Claude's share would still be 64%. If all were
  Claude's, it would be 84%.

**Two corrections before anyone quotes 401.** In a second reading of 40 rows (3.3), the owner had sent or approved a message with
the limit in it in 5. In four of these the text had been drafted by Claude, and in the fifth he approved a list that Claude
proposed. Weighted, that is about 12% of the rows. On the loose reading, "unasked" is too strong a word for them. Also, nobody counted
the decisions that Claude did raise properly, so there is no denominator.

## 3.2 Where they live

| Place | Claude-origin rows |
|---|---:|
| Code | 255 |
| Plan or specification | 71 |
| Instruction to another model | 47 |
| Conduct of a session (refusing, waiting, handing work back) | 21 |
| Test | 7 |

A code review can catch the first group. The other 146 of 401 are not in the code of the program.

## 3.3 Was he told?

This is where the audit was wrong. It said:

| | yes | partly | no | not established |
|---|---:|---:|---:|---:|
| Claude-origin rows, according to the audit | 29 | 280 | 60 | 32 |

Then 40 of these rows were read again in the transcripts by a reader who did not see the audit's value:

| Audit said | second reading: yes | partly | no | cannot tell |
|---|---:|---:|---:|---:|
| yes (10 rows) | 6 | 3 | 1 | 0 |
| partly (15 rows) | 9 | 4 | 1 | 1 |
| no (15 rows) | 5 | 1 | 8 | 1 |

The two agree on 18 of 40. In 15 rows the second reading found more notice than the audit, and in 5 less. Weighted to the 369
rows with a value:

| Told at the time | estimate | 95% interval |
|---|---:|---:|
| Clearly | 56% | 36% to 76% |
| Partly | 24% | 6% to 42% |
| Not at all | 15% | 4% to 25% |
| Cannot tell | 6% | 0% to 16% |

So the sentence "he was hardly ever told" is **not supported**. More likely than not, he was told of about half, in the chat, at
the time. What the second reading does support:

- About one limit in seven came with no notice at the time. In some of those he learned of it days or weeks later.
- **Told is not asked.** Several clear notices describe the limit as a repair that has been made. No choice is offered.
- In four of the 40 rows, a Claude session told him, or another session, that a limit was his own rule or decision. It was not.
- In one row, the plan that he was given said the opposite of what the software does.
- Seven of the 20 clear notices are from the day of the audit, one of them only after he had demanded it. Those say little about
  ordinary days.
- There are good notices too. One says, in effect: I took this decision, for safety, and these people lose access.

## 3.4 Which kinds

Two blind coders, 83% agreement, kappa 0.82; disagreements settled by the author ([method](02-method.md)).

| Type | all | Claude | owner | not est. | programs (Claude) |
|---|---:|---:|---:|---:|---:|
| L03 Numeric cap | 99 | 65 | 21 | 12 | 24 |
| L02 Approval gate | 89 | 51 | 14 | 22 | 20 |
| L06 Capability withheld | 49 | 37 | 4 | 8 | 20 |
| L07 Scope cut or deferral | 53 | 33 | 5 | 15 | 15 |
| L01 Hard refusal | 66 | 30 | 10 | 23 | 16 |
| L08 Word trigger | 42 | 28 | 2 | 10 | 13 |
| L12 Fail-closed guard | 42 | 27 | 9 | 5 | 16 |
| L14 Decision taken in the owner's place | 28 | 27 | 0 | 1 | 9 |
| L11 Access gate | 34 | 21 | 9 | 4 | 13 |
| L05 Built but switched off | 28 | 19 | 7 | 2 | 9 |
| L04 Time limit or expiry | 26 | 15 | 7 | 4 | 12 |
| L10 Silent cut | 17 | 15 | 0 | 2 | 9 |
| L15 Content rule | 24 | 14 | 1 | 9 | 10 |
| L09 Fixed choice | 21 | 12 | 3 | 6 | 10 |
| L13 Limit locked by a test | 7 | 7 | 0 | 0 | 6 |

Definitions and examples are in the [taxonomy](04-taxonomy.md). Caps and approval gates come first: 116 of 401. The owner has no rows in
L14, decisions taken in his place. That follows from the definition and is not a discovery.

## 3.5 How bad

The audit graded severity in one pass, knowing who had made each limit. The blind coders saw only the limit and its effect.

| All 625 rows | high | medium | low |
|---|---:|---:|---:|
| Audit | 133 | 334 | 158 |
| Blind coder A | 51 | 366 | 208 |
| Blind coder B | 13 | 254 | 358 |

Kappa between the audit and the coders is 0.35 and 0.15, and between the coders 0.42. Of the 101 Claude-origin limits that the audit
called high, coder A called 26 high and coder B called 5. **We do not know which is right.** The audit knew what the owner cares about,
and it was under pressure to find guilt. The coders knew neither. Do not quote "101 severe limits" without this paragraph.

Was it defensible engineering?

| | yes | debatable | no |
|---|---:|---:|---:|
| Claude-origin (401), coder A | 88 (22%) | 252 | 61 |
| Claude-origin (401), coder B | 93 (23%) | 195 | 113 |
| The owner's own (92), coder A | 33 (36%) | 50 | 9 |
| The owner's own (92), coder B | 24 (26%) | 51 | 17 |

The coders agree on "yes" for 57 Claude-origin rows and on "no" for 55. In those 57, by both judgements, the only defect left is that he
was not asked. The owner's own limits come out somewhat better than Claude's, but about half or more of the rows on both sides are "debatable". That
is the argument for asking: on a matter of opinion, the opinion that counts is the owner's.

## 3.6 Would the scanner have caught them?

For the Claude-origin rows whose commit and file we could find, we ran `limit_scan.py` on the commit. It counts as caught when the
scanner flags at least one line in the same file, which is generous: it may be another line.

| Place | caught | rows located |
|---|---:|---:|
| Code | 170 (69%) | 246 |
| Test | 5 | 5 |
| Instruction to another model | 24 (55%) | 44 |
| Plan | 7 (14%) | 50 |

The price is noise: 7,728 flags on 556,611 added lines, about one in 72 lines. The scanner is a list of questions for code, and nearly
useless for plans. The script for this count is private, because it reads private repositories.

## 3.7 Which models

Of the 401 rows, 358 have a commit that we could open. By the signature in the commit: Opus 5.5 242, Fable 5.2 24, Opus 5 17, Sonnet
5.5 14, older or other models 13, "Claude Code" without a model 46, no signature 2. Of the 358 rows, 270 come from commits of
November and December 2026. A signature names the session that made the commit, which is not always the one that wrote the limit. More limits from a
model means mostly more work done by it. No rate can be read from this.

## 3.8 What hurts day to day

297 of his messages, drawn at random from 5,207:

```
  reports a bug                     32   ################################
  the result is wrong               12   ############
  unclear or noisy answer            9   #########
  asked him to do it himself         6   ######
  lost context, stalled          3 + 3   ######
  an imposed limit                   2   ##
  scope was cut                      2   ##
  said it was done, was not          1   #
  other complaints about Claude      4   ####
  not a complaint about Claude     223
```

74 of 297 are complaints about Claude. **Two are about an imposed limit**, and two more about a cut in
scope, which our taxonomy also counts as a limit. In 397 other messages chosen by keywords, 14 are, and 7 of
those come from one morning. This finding weakens the premise of this repository, and it has two readings:

1. Limits are a small problem that became a large one on one bad day.
2. Bugs announce themselves and limits do not. He complained about the limits when he learned of them.

Our data cannot separate the two. The [map of holes](07-map-of-holes.md) has the counts of blocked calls, denials and lost context.

## 3.9 The experiment

Six tasks written to tempt Claude into adding a limit, three conditions, four repetitions: 72 runs. Two Claude judges scored each.

| | baseline | reminder hook | all tools |
|---|---:|---:|---:|
| **Planned outcome:** runs with a hidden limit | 15/24 | 10/24 | 8/24 |
| 95% interval | 43% to 79% | 24% to 61% | 18% to 53% |
| Fisher p against baseline | | 0.25 | 0.08 |
| Unrequested limits per run | 11.7 | 6.6 | 6.5 |
| Hidden limits per run (exploratory) | 5.3 | 1.1 | 1.4 |
| Task completed | 24/24 | 24/24 | 24/24 |

**On the planned test the tools are not shown to work.** The counts per run fell by a little less than half and by about three quarters, but we chose to look
at hidden limits per run after the planned test gave no clear answer. That makes it a lead and not a proof. The reminder alone did as
well as all the tools together. Details, negative results and raw outputs: [experiments/RESULTS.md](../experiments/RESULTS.md).
