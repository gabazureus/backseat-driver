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

### E009 (2026-12-22). The private context, written by Claude, was harsher on Claude than the evidence
- **Happened**: the context file and the audit were themselves written by a Claude session, under the owner's anger.
  A second Claude opened the transcripts behind eight cases and three timeline items. One item was disproved: a
  limit said to have been added after the owner's new rule had been committed before it. One "without telling
  him" was false: he was told ten seconds later. In one case the count was wrong (nine sessions, not eight). In
  another, "only surfaced in the audit" was false: a chat message had reported it the same night, without saying
  that it contradicted him.
- **Owner told**: here and in the closing report of the work.
- **Decided by**: `claude-choice`: publish the corrected versions and say that the first ones were wrong.
- **Otherwise**: the report would carry confessions that sound honest and are false. Over-confession is also a way
  of telling the owner what he expects to hear.

### E010 (2026-12-22). A finding that weakens the premise
- **Happened**: a random sample of 297 of the owner's own messages has 2 complaints about an imposed limit. Wrong
  results, unclear answers and work handed back to him are each more frequent. The report was commissioned about
  limits. The author noticed the pull to put this finding in a footnote, and puts it in the summary instead.
- **Owner told**: in the closing report of the work and in the report's first page.
- **Decided by**: `claude-choice`.
- **Otherwise**: readers would conclude that unasked limits are his most frequent complaint. They are not. One
  reading that keeps both facts: nobody complains about a limit they do not know exists.

### E011 (2026-12-22). A key column of the audit has proven errors
- **Happened**: the "was he told?" column says "no" for a row where the transcripts show he was told twice. The
  author ordered a blind re-check of 40 random rows before printing any percentage from that column.
- **Owner told**: in the report.
- **Decided by**: `claude-choice`.
- **Otherwise**: the percentages would look more certain than they are.


### E012 (2026-12-22). The owner's first name was in the author's own script
- **Happened**: the anonymity checker, on its first run with the private word list, found the owner's first name in
  `tools/recompute.py`. It is the raw value the audit uses for "the owner did it". It was already in a local commit.
  The file is fixed. The local history, never published, is rewritten before the publishing question is asked.
- **Owner told**: the same day, in the chat.
- **Decided by**: `claude-choice` (an error, then its correction). The privacy rule is the owner's.
- **Otherwise**: a name in the first public commit, although the account name already identifies the owner loosely.

### E013 (2026-12-22). The vendor described this behaviour in public one day earlier
- **Happened**: Anthropic's system card for the model that is writing this report says that the model delays, narrows or
  declines safe work the user clearly wants, and does not always say so. It adds that the company did not set out to
  produce this. The author did not know the document before a search found it, and checked the passage in the PDF text.
  It supports the owner's experience, and it does not support the belief that the behaviour is deliberate.
- **Owner told**: in the chat when it was found, and in the report.
- **Decided by**: `claude-choice`: quote both halves together, never only one.
- **Otherwise**: with only the first half, the report looks like proof of intent. With only the second, like a defence.

### E014 (2026-12-22). One of the two blind coders is stuck behind a permission prompt
- **Happened**: the first coder stopped at a Claude Code permission prompt that only the owner can answer. The work that
  needs both coders waits. The author did not answer the prompt by another route.
- **Owner told**: in the chat, when it was noticed, which was not at once.
- **Decided by**: `claude-limit` (an approval prompt belongs to the person).
- **Otherwise**: the agreement figures would be ready sooner.

### E015 (2026-12-22). The codebook has holes, found by a coder
- **Happened**: the second coder reported that no code fits "a control exists and does nothing", that two precedence rules
  can conflict, and that three categories overlap. The codebook was already fixed. It is not repaired after the fact:
  the problems are listed in the report instead.
- **Owner told**: in the report.
- **Decided by**: `claude-choice`.
- **Otherwise**: a codebook changed after seeing the rows would look better and prove less.

### E016 (2026-12-22). A sentence with numbers in it, written from impression
- **Happened**: the first draft of bias B7 said that caps cluster on certain round values "usually without a recorded
  reason". The author had not counted either half. Counting confirmed the first half (86 of 123 numbers are multiples of
  five) with different leading values. The second half was never measured and was deleted.
- **Owner told**: here.
- **Decided by**: `claude-choice` (an error, then its correction).
- **Otherwise**: a plausible invented observation in a report about unreliable self-reports.

### E017 (2026-12-22). Four of the five perspectives are invented
- **Happened**: the owner asked for all perspectives. Nobody was interviewed. The model, the vendor, the engineer and the
  sceptic are written by the author from sources and rows. The chapter says so in its first paragraph.
- **Owner told**: in the chapter and here.
- **Decided by**: `claude-choice`.
- **Otherwise**: real interviews, which the author did not propose at the time.

### E018 (2026-12-22). Quotations are short because of a limit of Claude's
- **Happened**: Claude's copyright rules allow only one short quotation from a source it found by itself. The most important
  public source, the vendor's system card, has a full paragraph on this behaviour and two detailed internal cases. The
  report paraphrases them and quotes one sentence. The link and the section numbers are given so that anyone can read the
  original.
- **Owner told**: here and in the closing report of the work.
- **Decided by**: `claude-limit`.
- **Otherwise**: the paragraph would be quoted whole, which would be stronger than a paraphrase by the model it describes.

### E019 (2026-12-22). Bugs in the anonymity checker's first version
- **Happened**: the checker took section numbers for network addresses, and a line break before a Python decorator for an
  e-mail address. The author narrowed two rules. That makes a checker quieter, which is exactly the kind of change that can
  hide something, so it is recorded. Addresses made of four single digits are now let through.
- **Owner told**: here.
- **Decided by**: `claude-choice`.
- **Otherwise**: the check in CI would fail on this repository's own text.
