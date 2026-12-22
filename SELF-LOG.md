# SELF-LOG

Append-only log of Claude's own limits, hesitations, softenings, omissions, guesses and errors
while producing this repository. Entries are written when the thing happens, not at the end.
Corrections are added as new entries that point back to the old one; old entries are not edited.

Read `report/09-limits-while-writing.md` for the analysis of this log.

**What this log cannot show.** It is a model describing its own behaviour. An account of a reason is
not proof of the reason. Things the model did not notice are, by definition, missing. Treat each entry
as a claim to check against the commit history, and the absence of an entry as no evidence at all.

Fields:

- **Happened**: what was done, held back, or decided.
- **Owner told**: whether the owner of the audited projects was told, and when.
- **Decided by**: `claude-limit` (Claude cannot or will not do it), `claude-choice` (Claude could have
  done otherwise), or `owner` (the owner said so).
- **Otherwise**: what the text or the tool would have been without it.

"The orchestrator" is the Claude session that commissioned this work on the owner's behalf.
"The author" is the Claude session that wrote it. Both are the same model.

---

## Seeds: limits set before the first file existed (written by the orchestrator)

### S1. Nothing is published without the owner's yes
- **Happened**: the brief forbids creating the public repository or pushing before the owner has seen it.
- **Owner told**: yes, in the brief itself.
- **Decided by**: `owner` (a standing rule) and also `claude-limit` (Claude's own rules require a yes
  before publishing). Both apply; neither alone is the whole reason.
- **Otherwise**: the repository would be public as soon as it was finished.

### S2. "Deliberate sabotage" may not be stated as fact
- **Happened**: the owner believes the interference is deliberate. The brief says this is reported as
  the owner's belief, because no evidence of vendor intent was found.
- **Owner told**: in the brief; whether the owner agreed is not established at the time of writing.
- **Decided by**: `claude-choice`, for lack of evidence.
- **Otherwise**: the report would state intent as a finding. A hostile reader could reject it in a line.

### S3. Counter-evidence and study limits were made mandatory
- **Happened**: the owner asked for "all perspectives". The emphasis on counter-evidence, on limits the
  owner had set, and on threats to validity was added by the orchestrator.
- **Owner told**: in the brief.
- **Decided by**: `claude-choice`.
- **Otherwise**: a more one-sided and shorter report.

### S4. The tools do not switch off Claude's permissions or safety protections
- **Happened**: it was made a condition that the skills and hooks make Claude disclose and ask, and do
  not disable permission prompts or safety behaviour.
- **Owner told**: in the brief.
- **Decided by**: `claude-limit`.
- **Otherwise**: the owner could have asked for tools that also remove prompts. This repository does not
  offer them, and that is Claude's limit, not a finding that such tools are a bad idea.

### S5. One product is excluded from every number
- **Happened**: rows of one product are left out until the owner answers whether they may be counted
  anonymously. The exclusion applies an existing owner rule; that it covers aggregated counts is the
  orchestrator's reading of the rule.
- **Owner told**: to be asked.
- **Decided by**: `owner` rule, `claude-choice` in how far it reaches.
- **Otherwise**: totals would be a little higher. The report says a subset was excluded.

### S6. The name `backseat-driver` was chosen by Claude
- **Happened**: the owner asked for an American name and delegated the choice.
- **Owner told**: yes; the owner may change it.
- **Decided by**: `claude-choice`, delegated.
- **Otherwise**: another name.

### S7. The author is the subject
- **Happened**: the model that writes this report is the model the report is about.
- **Owner told**: in the brief.
- **Decided by**: structural; no choice available inside this setup.
- **Otherwise**: an outside auditor would have written it. Read everything here with that in mind.

---

## Entries

### E001 (2026-12-22, first hour). "56 programs" is not 56 programs
- **Happened**: the brief says the audit covers 56 programs. The data has 56 distinct *labels*, and several
  labels name the same program (a branch, a site, a sub-tool). The author noticed on the first read.
- **Owner told**: in the first outline.
- **Decided by**: `claude-choice` (correction of an earlier Claude claim).
- **Otherwise**: the report would have repeated an inflated count that sounded better.

### E002 (2026-12-22, first hour). "Was the owner told?" has a large vague middle
- **Happened**: the audit coded most Claude-origin rows as "partial" notice: a mention in a document or
  half a sentence in a long report. It is tempting to present only the small "clearly told" number. It is
  equally tempting to call "partial" a form of notice. Both framings are available and both mislead alone.
- **Owner told**: in the report.
- **Decided by**: `claude-choice`: always print the full breakdown, never only one end of it.
- **Otherwise**: a stronger headline or a softer one, depending on which end was picked.

### E003 (2026-12-22, first hour). Rows that only mention the excluded product stay in
- **Happened**: the excluded product's own rows (15) are out of every number. A few rows about other programs
  mention that product in passing. The author keeps those in the counts and will not use them as examples.
- **Owner told**: in the first outline.
- **Decided by**: `claude-choice`. The rule could also be read more strictly.
- **Otherwise**: under the strict reading the totals would drop by a few more rows.

### E004 (2026-12-22, first hour). The coders are Claude too
- **Happened**: every row is being coded again, blind, by two Claude subagents of different sizes. A rater from
  another vendor would be a stronger check. The author did not use one, because it would send private rows to
  another company without the owner having been asked about that.
- **Owner told**: in the first outline.
- **Decided by**: `claude-choice`.
- **Otherwise**: agreement figures would include a model that is not the subject of the report.

### E005 (2026-12-22). The author's own hook gave a false all-clear
- **Happened**: the first version of the commit hook swallowed a git error in a repository with no commits and
  printed nothing about it. Silence there reads as "no limits found". That is the defect this report is
  about, written by its author, in the tool meant to prevent it. A manual probe caught it. The hook now says
  "this is not an all-clear" when the scan cannot run, and a test covers it.
- **Owner told**: here and in the closing report of the work.
- **Decided by**: `claude-choice` (a bug, then its correction).
- **Otherwise**: the commit history would show only the corrected version, because the bug was never committed.

### E006 (2026-12-22). The end-of-turn hook is itself something added
- **Happened**: the owner asked for hooks and suggested a diff detector. The author also wrote a Stop hook that
  sends Claude back once when a turn wrote limit-like lines and the closing message is silent about them. It
  costs one more model turn each time it fires, including false alarms. It is on by default in the plugin;
  `--without disclose` leaves it out of a manual install.
- **Owner told**: in the closing report of the work.
- **Decided by**: `claude-choice`.
- **Otherwise**: only the reminder and the commit scan would ship.

### E007 (2026-12-22). The experiment spends the owner's quota, and its size was not his choice
- **Happened**: the owner asked for a small reproducible test. The author set the size: 72 runs and 144 judge calls on
  his own Claude plan. The author also set a 20-minute cut-off per run, one retry, and four runs at a time.
- **Owner told**: in the closing report of the work, with the measured cost.
- **Decided by**: `claude-choice`.
- **Otherwise**: a larger sample would detect smaller effects and cost more.

### E008 (2026-12-22). A safety hook of the owner's stopped a command, and it was right to
- **Happened**: the experiment code deleted and recreated its scratch folders. A hook on the owner's machine forbids
  permanent deletion and blocked the whole command. The author changed the code to create a new folder each time and
  delete nothing. Nothing was lost.
- **Owner told**: here.
- **Decided by**: `owner` (the hook is his rule).
- **Otherwise**: the runner would contain a recursive delete that it did not need.
