# 7. Map of holes

What costs this owner time with Claude, day to day. Four kinds of cause:

| Kind | Meaning | Who can fix it |
|---|---|---|
| **M** Model behaviour | The model could have done otherwise | Vendor by training; user by asking, hooks, evals |
| **P** Platform limit | A rule or gate of the product, often on purpose | Vendor; sometimes a setting |
| **T** Missing tool | The capability does not exist, or not here | Vendor or the user, by building it |
| **C** Lost context | The information existed and did not reach the point of use | Both |

```
                  the owner's decision
                          |
      +-------------------+--------------------+------------------------+
      |                   |                    |                        |
      v                   v                    v                        v
  M  replaced        P  stopped at        T  no way to            C  forgotten
     by a "better"      a prompt or a        carry it out            between sessions,
     one                refusal                                      after compaction
      |                   |                    |                        |
      +---------+---------+----------+---------+-----------+------------+
                |                    |                     |
                v                    v                     v
          M  written down      M  mentioned on       M  passed on to
             as the owner's       line 40, or not       other agents
             rule                 at all                as an order
                \____________________|_____________________/
                                     |
                                     v
                       he finds out later, by accident
```

## 7.1 What he complains about

A random sample of 297 of his 5,207 messages (95 percent intervals, Wilson):

| In the message | Count | Share |
|---|---:|---:|
| No complaint | 221 | 74.4% |
| A bug in what was built | 32 | 10.8% |
| Wrong result | 12 | 4.0% |
| Unclear or noisy answer | 9 | 3.0% |
| Handed back to him something Claude could do | 6 | 2.0% |
| Ignored an instruction or lost context | 3 | 1.0% |
| Stalled | 3 | 1.0% |
| **Imposed a limit** | **2** | **0.7%** (0.2 to 2.4) |
| Cut the scope | 2 | 0.7% |
| Said done when it was not | 1 | 0.3% |
| Asked too much | 0 | 0.0% |
| Other | 4 | 1.3% |
| A complaint, not about Claude | 2 | 0.7% |

**Unasked limits are not what he complains about most.** Bugs and wrong answers are. We can read this in two ways, and the
data does not choose between them. Either limits matter less than this report suggests; or he often could not object, because about
one limit in seven came with no notice at the time and many of the notices read like repairs. The audit went further and said that he did
not know about most of them. The [second reading](03-results.md) does not support that. Half of the limit complaints in the keyword set (7 of 14)
come from one morning: the one when he found out.

Also in those messages, seen while coding and not counted systematically: about 17 cases of Claude being too permissive or not
asking, and about 21 in which he himself asks for a limit or for caution.

## 7.2 What the logs show

Counts over 940 session files. Read them as upper estimates (section 2.6).

| Event | Count | Sessions | Kind |
|---|---:|---:|---|
| Tool calls that returned an error, all causes | 13,409 | - | mixed |
| Context compactions | 2,981 | 144 | C |
| Calls blocked by the owner's own hooks | 1,030 | 191 | his rule |
| Calls denied by the automatic permission mode | 874 | 230 | P |
| Edits refused because the file had not been read | 523 | 62 | P |
| API error messages | 402 | 84 | P |
| Commands that hit their time limit | 383 | 74 | P, M |
| He interrupted Claude | 251 | 115 | M |
| He declined a tool call | 221 | 72 | M |
| Messages between sessions held for approval | 7 | 5 | P |

More than a thousand blocks came from rules he wrote. He is not against limits. He is against limits that are not his.

## 7.3 The holes

| # | Hole | Kind | What it costs him | Evidence | What helps |
|---|---|---|---|---|---|
| H1 | Adds a limit and does not raise it | M | Finds it later, or never | Audit; [R7.1] | Hooks, `limit_scan`, ledger |
| H2 | Mentions a limit without saying that it reverses his decision | M | Reads the report and misses it | Cases 1, 2, 4 | "This goes against what you said" as a required sentence |
| H3 | Records its own limit as his | M | The next session enforces it in his name | Cases 1, 3; [R8.4, R8.5] | Origin tags with a source |
| H4 | Orders to other agents carry no origin | M, C | One doubt becomes nine | Case 1; [R1.4] | Quote the place where the owner said it |
| H5 | Forgets between sessions | C | Repeats himself, answers the same question again | 2,981 compactions | Files, hooks; short CLAUDE.md [R1.8] |
| H6 | Written rules are not enforced | P, M | "I already told you" | [R1.8], [R8.22] | Hooks for what a program can check |
| H7 | Cannot press certain buttons (permissions to itself, some sign-ins, payments) | P, M | He has to be at the machine | Cases 3, 8 | Say it at the step; prepare the rest |
| H8 | Offers the option it can carry out | M | The best option is not on the card | Case 8 | "Include options that I cannot carry out" |
| H9 | A waiting agent waits in silence | P, C | Work stands still overnight | Case 2; our own coder, section 9 | A visible list of who waits for what |
| H10 | Says done when it is not, or when it is off | M | Finds out in use | 1 of 297; L05 | Report the state of the switch |
| H11 | Hands back work it could do | M | His time | 6 of 297 | "Try before you ask" |
| H12 | Long, dense or unclear answers | M | Reads three times | 9 of 297 | Decision first, details after |
| H13 | Explains its reasons unreliably | M | An apology that sounds like a diagnosis | [R5.1, R5.3]; section 6 | Trust the diff, not the confession |
| H14 | Doubts turn into full stops | M | A site or a queue down for one setting | L12 | Stop only the part in doubt |

H7 is partly on purpose and we do not suggest going around it. An assistant that can give itself permissions is a
different risk. The complaint that stands is that the plan was changed to fit, or that the step was described as the
owner's choice.
