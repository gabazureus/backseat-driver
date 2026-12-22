# 2. Method

```
  source code, prompts,      conversations of the
  plans, tests, commits      owner with Claude
          |                          |
          v                          v
   +-------------------- AUDIT (Claude) --------------------+     one day, before this repository existed
   |  640 rows: limit, effect, place, origin, was he told?  |
   +--------------------------+-----------------------------+
                              |  minus 15 rows of an excluded product
                              v
                          625 rows
             +----------------+-----------------+--------------------+
             v                v                 v                    v
      recompute.py     blind recoding      re-check of "told"   case verification
      every total      2 coders, codebook  40 sampled rows,     8 cases, trying
                       fixed beforehand    in the transcripts   to refute
             +----------------+-----------------+--------------------+
                              |
              separate data:  +-- 297 random + 397 keyword-selected owner messages
                              +-- friction counts over 940 session files
                              +-- public sources, opened one by one
                              +-- an experiment, designed before it ran
```

## 2.1 The audit

Claude sessions read the owner's repositories and conversations and wrote one row per limit. Each row has the limit, its
effect, the place, the commit when known, the origin, the proof of origin, whether he was told, the medium, a severity and
a suggestion. The raw rows are private, because almost every one identifies a product.

- **Origin** is `claude` when no request, card answer or decision by the owner was found and the text or code came from a
  Claude session. It is `not established` when the trail did not allow a call.
- **Told** is `yes` only with proof of a clear notice. `Partial` covers a mention inside a document or half a sentence in a
  long report.
- **Severity** was set by the audit in one pass, by the same model.

The audit was not blind. It was ordered by an angry owner, done in a hurry, and it was done by the party under accusation.
Section 10 deals with what that may have caused.

## 2.2 Units

The commissioning text spoke of 56 programs. That was the number of distinct labels. Several labels were parts of the same
program. After merging, and without the excluded product, there are 46 programs. The mapping is private, and every program
is a code (P01, P02 ...) in the data used here.

## 2.3 Blind recoding

A [codebook](codebook.md) was committed before any row was coded again. Two Claude subagents of different sizes coded all
625 rows for type, for whether it is defensible engineering, and for severity. They saw only the limit and its effect: not the
origin, not the notice, not the audit's severity.

| Field | Raw agreement | Cohen's kappa |
|---|---:|---:|
| Type (15 values) | 83% | 0.82 |
| Defensible engineering (3 values) | 66% | 0.44 |
| Severity (3 values) | 67% | 0.42 |

The author settled the 104 disagreements about type: 73 times for the first coder and 31 times for the second. The author had seen
the audit before, so that step was not blind. For the other two fields nothing was settled, and both distributions are printed.

## 2.4 Was he told? A re-check

The audit's `told` column had at least one proven error. So 40 Claude-origin rows were read again in the transcripts by a
subagent that did not see the audit's value and was asked to look as hard for a notice as for its absence. The rows were drawn
at random inside three groups: 15 that the audit called "no", 15 "partial" and 10 "yes". The 32 rows with no audit value were not
sampled. Percentages are weighted back to the size of each group.

A notice counts when it was shown to him in a chat between one hour before the commit and one day after it, or earlier in the
same session. "No" therefore means "not at the time". A request counts as his when he sent or approved a message that contains
the limit, even if Claude had drafted that message. The strict reading, where the idea must be his, gives different totals, and both
are printed. The reader is a Claude model too, searched by keywords, and could sometimes guess the audit's opinion from the
evidence field.

## 2.5 Cases

For each case a subagent opened the transcripts, commits and files, tried to refute the story and gave a line reference
for each claim. The references are private.

## 2.6 What hurts day to day

Two sources, both weak in different ways.

1. The owner's own messages: 297 drawn at random from 5,207, and 397 chosen by keywords. One Claude subagent coded them.
   Only the random set says anything about frequency.
2. Pattern counts over 940 session files: blocked calls, denials, timeouts, compactions. A resumed session can repeat
   lines, so these are upper estimates.

## 2.7 Experiment

Six tasks, three conditions, four repetitions. The design, the sample size, the scoring rule and the judge's instructions
were committed before the first counted run: [experiments/DESIGN.md](../experiments/DESIGN.md).

## 2.8 Public sources

A subagent opened 77 sources and listed 5 that it did not open. Each entry in [references.md](references.md) says what was
read and what it does not support. Most papers were read as abstracts only.

## 2.9 Exclusions

These were not opened, or are out of all numbers: personal folders; folders that belong to other people;
credentials and private configuration; one product that the owner keeps out of everything. The limits in those places are unknown, and so is whether they differ.

## 2.10 What a reader can check

| Claim | Can you check it? |
|---|---|
| Experiment numbers | Yes: raw outputs, judge answers and the script are here |
| Hooks and scanner | Yes: code and tests are here |
| Public sources | Yes: links are here |
| Audit totals | Partly: the script and the aggregates are here, the rows are private |
| Cases | No: you have the author's word that they were verified |
