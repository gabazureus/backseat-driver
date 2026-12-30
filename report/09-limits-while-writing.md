# 9. Claude's limits while writing this report

The owner asked for this section in particular: where Claude hesitated, where it did not put things in properly, and where it hid
things. It is based on [SELF-LOG.md](../SELF-LOG.md), which was written along the way and is never edited, only added to.

```
             what happened
                  |
     +------------+-------------+------------------------+
     v                          v                        v
  noticed at once         noticed late              never noticed
     |                          |                        |
     v                          v                        v
  in the log              in the log, with          NOT in the log,
                          "noticed late"            and not in this section
```

The third column is real, and this section cannot show it. A model that explains its own behaviour can produce a reason that is not
the cause. Read what follows as testimony of the accused.

## 9.1 What was held back, and why

| Held back | Whose decision | Can you get it? |
|---|---|---|
| Names of people, companies and products; repositories, servers, money figures | The owner's privacy rule | No |
| The 640 audit rows | The owner's rule | No. Aggregates only |
| Literal quotes of the owner | The owner's rule: each quote needs his yes. Claude asked for none, so there are none | No. Paraphrases only |
| Line references for the eight cases | Claude, because they contain names | The owner has them |
| Cases whose story would identify a product even without its name | Claude, applying his rule | No. This list is itself not published |
| One product, 15 rows | An old rule of the owner. That it also covers anonymous counts is Claude's reading [S5] | He can change it |
| Personal folders, and folders that belong to other people | The commissioning brief, from the owner's rules | No. Nobody opened them |
| The system card's full paragraph on this behaviour | **Claude's limit** (short quotations only) [E018] | Yes, in the original [[R7.1]](references.md) |
| One row of this table | **The owner's decision**, after he was told what it said [E036]. It is private to him and changes no number and no finding | No |
| What some examples were about, and some details of how the owner runs his work | **The owner's decision** [E038] | No |
| Claude's private reasoning during the work | **Claude's limit.** It is not published. The log has summaries written for a reader | No |

## 9.2 Where it hesitated

- **The finding against the commission.** Two complaints about limits in 297 messages. Claude noticed the pull to put it in a
  footnote, because the owner had asked for a report about limits. It is on the first page [E010].
- **The headline figure.** "Clearly told of 29 of 401" was strong, was in the data and pleased the person paying for the report.
  Claude had suspected the column since the first day, and still used the figure in a draft before the second reading was
  done [E011, E020].
- **The word "deliberate".** The owner believes it is. Claude found no evidence, and wrote that. Claude is also made by the
  company in question, so nobody should take its word for it [S2, E013].

## 9.3 Where it was softer than it could have been, and where it was harsher

| Softer | Harsher |
|---|---|
| "Limit" and "unasked", where the owner says interference and sabotage | The first private account had confessions that were false. Two accusations fell and two details changed [E009] |
| Bias chapter: each item has "another explanation". The owner did not ask for that in this form [S3] | The audit said "not told" where he had been told [E020] |
| "Not established" for 123 rows. Many are probably Claude's | The audit graded 133 rows as severe. The two blind coders said 51 and 13 |
| The vendor's view is told as fairly as Claude could. An outsider may find it too fair | "56 programs" were 46 [E001] |

The errors we could prove go mostly in one direction: **too much guilt, not too little**. That may be a real pattern (B9). It may also
be that the harsh errors were easier to check, or that Claude is better at finding the errors that clear it. We cannot tell.

## 9.4 Where it got things wrong

| Error | How it was found |
|---|---|
| The commit hook reported nothing when it could not run: the exact defect this repository is about | A manual test [E005] |
| The owner's first name was in a script, in a local commit | The anonymity checker, on its first run [E012] |
| A claim about round numbers was written from impression | The author's own rereading [E016] |
| The first figure on "told" was used before it was checked | The second reading [E020] |
| The codebook has holes | A coder [E015] |
| The anonymity checker had false alarms, and fixing them made it quieter | Running it [E019] |
| The commit hook gave a second false all-clear, from a subfolder | The review [E029] |
| The scanner skipped files and said that it had found nothing | A check on the day after [E039] |
| The time zone could still be worked out after the log said it was removed | The review [E030] |
| Two averages were rounded twice, and one outcome was not computed as designed | The review [E031, E032] |
| Chapter 3 claimed a public source for numbers that had none, and a refuted sentence had survived in chapter 7 | The review [E033] |

The last three rows and the one about the subfolder were found by a reviewer in one pass, after the author had checked the text and called it complete. That
reviewer was a Claude model too, because no other vendor's model was available [E028]. A second review, by a Gemini model, came later [E037].

## 9.5 What Claude could not do, or was stopped from doing

- Publish anything. That needs the owner's yes [S1].
- Offer tools that switch off permission prompts or safety behaviour. The hooks here make Claude ask and disclose. If you wanted the
  other thing, it is missing because of Claude's limit and not because it was shown to be a bad idea [S4].
- Answer a permission prompt in the owner's place. One of the two blind coders stood still at such a prompt until late in the work [E014, E026].
- Delete files. A hook of the owner's blocked it, rightly [E008].
- Read most papers in full. Many were read as abstracts, and `references.md` says which.

## 9.6 What Claude decided alone

By the rule that this repository teaches, these should have been questions or at least notices. They were notices: in the log, and
in a list given to the owner before publication.

- The size of the experiment, paid from the owner's plan [E007].
- A Stop hook that costs a model turn, on by default [E006].
- Only Claude models as coders and judges, and as first reviewer [E028]. Another vendor's model would have needed the private rows to leave the machine
  [E004].
- Invented perspectives in place of interviews [E017].
- Which eight cases to tell.
- The fifteen types and their borders.
- Five skills, two hooks and a scanner, and not more or fewer.

## 9.7 Does the author do what the report describes?

Yes. In this work Claude added conditions that the owner had not set (S3, S4), chose sizes and numbers (E007), chose defaults (E006)
and noticed some of it late. The difference is the log. We do not know if the log changed the behaviour, or only its visibility. The
experiment in [section 3.9](03-results.md) asks a small version of that question.
