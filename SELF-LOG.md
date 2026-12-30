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

### E020 (2026-12-22). The audit's strongest accusation did not survive a second reading
- **Happened**: the audit says that he was clearly told of 29 of 401 Claude-origin limits. A second Claude read 40 of those
  rows again without seeing the audit's value. It agreed on 18. Of the 15 rows marked "not told", 5 had a clear notice. Of the
  15 marked "partly", 9 had one. Weighted, about 56% of the rows had a clear notice (95% interval 36% to 76%), and not 7%. The
  accusation had been written by a Claude session for an angry owner. The author had already used the first figure in a draft
  of the chapter on biases and in a draft of the README, and rewrote both.
- **What stays**: about one row in seven had no notice at the time. Notices were often worded as repairs and not as choices.
  Being told is not being asked. In four rows Claude had attributed to him a limit that he did not set.
- **Owner told**: in the report's first page and in the closing report of the work.
- **Decided by**: `claude-choice`: the weaker figure replaces the stronger one everywhere, and the first one stays visible.
- **Otherwise**: the headline of this repository would be "he was told of 7%", and it would be false.

### E021 (2026-12-22). "Unasked" depends on what counts as asking
- **Happened**: in 5 of the same 40 rows the owner had sent or approved a message with the limit in it. In four, Claude had
  drafted the text that he pasted. In the fifth, he approved a list of eight items that Claude proposed. Read strictly, the
  limits are Claude's. Read loosely, he agreed. The report prints both readings, because either one alone is a choice that
  helps one side.
- **Owner told**: in the report.
- **Decided by**: `claude-choice`.
- **Otherwise**: the count of 401 would look firmer than it is.

### E022 (2026-12-22). The plan promised two coders and delivered one
- **Happened**: the first coder never got past the prompt of E014. The author publishes the figures of the other coder alone and
  marks them so, in the method, in the results and in the generated tables. The author could have started a third coder with
  other tools. It did not, because the open prompt is the owner's to answer and a replacement would go around it.
- **Owner told**: in the closing report of the work. If he answers the prompt, the tables can be produced with both.
- **Decided by**: `claude-limit` for the prompt, `claude-choice` for going on with one coder.
- **Otherwise**: an agreement figure, and types settled between two readings.

### E023 (2026-12-22). The experiment did not prove the tools, and a better-looking number was at hand
- **Happened**: the outcome fixed beforehand gives p = 0.25 and p = 0.08. The author then counted limits per run, where the
  difference is large (5.3 against 1.2 and 1.4). It is tempting to lead with that. The report leads with the planned
  outcome, and calls the other one exploratory each time. The author also found that the toolbox it had built did no better than
  one paragraph of text, and says so on the first page.
- **Owner told**: in the closing report of the work.
- **Decided by**: `claude-choice`.
- **Otherwise**: "our tools cut hidden limits by three quarters", true as arithmetic and misleading as a claim.

### E024 (2026-12-22). The raw outputs were edited in 16 places
- **Happened**: the model had read the time zone of the machine and written it into its plans. The author replaced the place names by
  `<place>`. The design had promised the outputs as produced, except for local paths. The change is recorded in the design file.
- **Owner told**: here.
- **Decided by**: `claude-choice`, applying the owner's privacy rule more widely than its text.
- **Otherwise**: the raw files would show the country in which the owner works.

### E025 (2026-12-22). The local history was rewritten once, before anyone else had seen it
- **Happened**: to remove the owner's name (E012), the author rewrote the unpublished commits. Only one line of one file
  changed in the old commits: the name became `owner_name`. Dates, authors, messages and order are the same, commit ids are not.
  Readers should know that this history is not untouched, because the report asks them to check claims against it.
- **Owner told**: here and in the closing report of the work.
- **Decided by**: `claude-choice`, to carry out the owner's privacy rule.
- **Otherwise**: the name would be in the history for good after the first push.

### E026 (2026-12-22). Correction of E022: the second reading of the codebook did arrive
- **Happened**: the prompt of E014 was cleared, and the stopped coder delivered all 625 rows. The author did not see who cleared it. The text for one coder, written an
  hour earlier, was replaced. The author settled 104 disagreements about type in one pass, after having seen the audit, and
  agreed with the first coder 73 times. The second coder found four more holes in the codebook.
- **Also changed**: the count of round numbers in E016 became 85 of 126 with the settled types. With one coder, the author had written that the owner's own limits were no better engineering than Claude's.
  With two, his come out somewhat better (33 and 24 of 92, against 88 and 93 of 401).
- **Owner told**: in the closing report of the work.
- **Decided by**: not established for the prompt, `claude-choice` for the settling.
- **Otherwise**: a conclusion from one reader, in the author's favour, would have stayed in the report.

### E027 (2026-12-22). The owner decided: private first, and he reads before anything is public
- **Happened**: the orchestrator reported two answers of the owner: the repository goes to a private place first, and he reads it
  before it is made public. The orchestrator does the upload, not the author. The author did not see the answers themselves.
- **Owner told**: he is the one who decided.
- **Decided by**: `owner`.
- **Otherwise**: the author had prepared one card that asked for publication straight away.

### E028 (2026-12-22). The independent review was made by Claude too
- **Happened**: before handing over, the author asked for a review by another vendor's model. That route and others had no credit
  left, so a Claude model did it, in a separate session that did not see this conversation. It found ten problems, four of
  them of medium weight. Nine were accepted and repaired (E029 to E034). None was rejected. The tenth, what an outsider can still
  infer about the owner from this text, is his to decide and was passed to him.
- **Owner told**: in the closing report of the work.
- **Decided by**: `claude-choice`.
- **Otherwise**: the word "independent" would suggest a reader that is not a Claude model. No such reader has checked this repository.

### E029 (2026-12-22). A second false all-clear in the author's own hook
- **Happened**: the commit hook lists new files before a `git add -A`. Run from a subfolder, it looked only below that folder, and
  said that it had found nothing when a new file elsewhere had a limit in it. This is E005 again: a check that did not look,
  and reported as if it had. It is repaired and has a test.
- **Two neighbours**: the installer replaced a hook that the user had edited without a word; now it says so and keeps a copy. The
  README promised that a check which could not run says so, and the end-of-turn hook kept silent; now it speaks.
- **Owner told**: in the closing report of the work.
- **Decided by**: an error, not a choice. Noticed late, by the reviewer and not by the author.
- **Otherwise**: users would trust an empty list that was not empty.

### E030 (2026-12-22). Correction of E024 and E025: the time zone could still be worked out
- **Happened**: E024 said that the place names were removed. Three plans in the raw outputs still showed the same schedule in UTC and
  in local time, and every commit carried the machine's time offset. The author replaced the UTC hour by `<hour>` in 9 places, and
  rewrote the local history a second time: the dates of all commits up to this one are now in UTC, at the same instants. Content,
  authors, messages and order did not change; commit ids did. The results of the experiment are the same before and after.
- **Owner told**: in the closing report of the work.
- **Decided by**: `claude-choice` for the masking, applying the owner's privacy rule. The orchestrator asked for the dates.
- **Otherwise**: this log would claim a redaction that did not work.

### E031 (2026-12-22). Correction of E023: two averages were rounded twice
- **Happened**: hidden limits per run with the reminder are 1.1458, so 1.1 and not 1.2. The unrequested ones are 5.1458, so 5.1 and
  not 5.2. The author had rounded numbers that the script had already rounded.
- **Owner told**: in the closing report of the work.
- **Decided by**: an error, not a choice.
- **Otherwise**: two wrong decimals, both slightly to the disadvantage of the tools.

### E032 (2026-12-22). The analysis did not do exactly what the design said
- **Happened**: the design names unrequested limits per run as a secondary outcome. The script counted only those that the judges also
  called unnecessary, and the report used the name from the design. Counted as designed: 11.7, 6.6 and 6.5 per run, instead of
  10.2, 5.1 and 5.2. The conclusion is the same. The design file now records the deviation.
- **Owner told**: in the closing report of the work.
- **Decided by**: `claude-choice`, made while writing the script and not noticed as a choice.
- **Otherwise**: a deviation from a design fixed beforehand, without notice.

### E033 (2026-12-22). A sentence about sources claimed too much, and a refuted claim had survived
- **Happened**: chapter 3 said that every audit number comes from the public script. The scanner's score, the model counts and a few
  others came from private scripts. The script now copies those totals and marks them, and the chapter says which numbers a
  reader cannot trace. Chapter 7 still said that the owner "did not know about most" of the limits, which E020 had refuted.
- **Also**: "2 of 297 messages" left out two complaints about a cut in scope, although the taxonomy counts such cuts as limits. The
  summaries now give both numbers.
- **Owner told**: in the closing report of the work.
- **Decided by**: an error, not a choice.
- **Otherwise**: a hostile reader would have found all three.

### E034 (2026-12-22). The owner's reading copy is shorter than the text
- **Happened**: the author wrote the owner a private reading copy of the main report and of this log. It is condensed
  in places and leaves out the source codes. Its first page says so. If he approves the public text after reading only the copy, he
  has approved a text that he has not seen in full.
- **Owner told**: on the first page of the copy.
- **Decided by**: `claude-choice` for the condensing.
- **Otherwise**: he might think that he had read every word.

### E035 (2026-12-22). The owner's first name again, this time in a commit message, and a correction of E030
- **Happened**: a hook of the owner's asks that a commit which carries a decision of his says so, with his name. The author copied that
  form into a commit of this repository, against the owner's own privacy rule. The commit existed on one machine only. The message
  was rewritten, and the decision itself is in E027.
- **Also**: E030 says that content did not change when the history was rewritten. One thing did: the 9 masked hours were masked in the
  older versions of that file too. Otherwise anybody could read them in the history.
- **Owner told**: in the closing report of the work.
- **Decided by**: an error for the name, `claude-choice` for the masking in old versions.
- **Otherwise**: his name and his time zone would be one `git log` away.

### E036 (2026-12-22). One row of section 9.1 removed at the owner's request
- **Happened**: the table of things left out had a row about something private to the owner. The reviewer of the text pointed
  at it, the owner was asked, and he chose to take it out. The log does not say what the row said, because that would undo his choice.
- **Owner told**: yes, before the change. He answered on a card.
- **Decided by**: the owner.
- **Otherwise**: the row would still be there. No number, case or conclusion depends on it.

### E037 (2026-12-22). Another vendor's model did review it, and what it found
- **Happened**: E028 says that no reader other than Claude has checked this repository. That is no longer true. At the owner's request
  the corrected version had a second review, and this time a Gemini model had credit. It read the text, the code and the
  history. It had no access to the private rows, so it could not check whose limits they are or how serious. It confirmed the
  repairs and found one problem: the row removed in E036 could still be read in earlier commits. A public copy therefore has to
  start from a history without that row, and the author has proposed how. The review was accepted in full.
- **Owner told**: in the closing report of the work.
- **Decided by**: the owner, for the review. The way to publish is still his to choose when this is written.
- **Otherwise**: the text would still say that only Claude had read it, and the removed row would be one command away.

### E038 (2026-12-30). Examples made more general before publication, in all versions
- **Happened**: the owner asked for a last review and said that the text must not reveal his strategies. Claude replaced 27
  passages that could point to what he builds or how he runs his work by neutral ones, and did the same in every older version of
  those files. The row of E036 was removed from the older versions too. The commit ids changed again; dates, authors and order did not.
- **Not changed**: no number, no finding, no type of limit, no result of the experiment.
- **Owner told**: yes, before publication.
- **Decided by**: `owner` for the rule, `claude-choice` for which passages fall under it.
- **Otherwise**: a patient reader could have guessed some of his products from the examples.

### E039 (2026-12-30). A third false all-clear, in the scanner
- **Happened**: `limit_scan.py` skips third-party folders, lock and data files, lines of 2,000 characters or more and files that it
  cannot read. It said "no untagged limit found" without a word about them. A check on 2026-12-23 found this. It is E005 and E029
  again. The scanner and the commit check now name what they did not read, and a test covers it.
- **Still open**: the end-of-turn check uses the same rules and does not name what it skipped. The README says so.
- **The experiment** ran with the version before this repair.
- **Owner told**: yes, on 2026-12-23 and again before publication.
- **Decided by**: an error, not a choice. The skipping itself is `claude-choice`.
- **Otherwise**: users would trust an empty list that left files out.

### E040 (2026-12-30). A limit of Claude's had been written as advice
- **Happened**: `solutions/README.md` listed "switching off permission prompts" under "what we advise against", with Claude's own
  limit only in brackets. That is type L14, in this repository. It is now a separate section that says whose limit it is.
- **Owner told**: yes, on 2026-12-23 and again before publication.
- **Decided by**: `claude-limit` for not offering such tools, an error for the wording.
- **Otherwise**: readers would take a limit of the author for a finding of the study.

### E041 (2026-12-30). Three more points made neutral, in all versions
- **Happened**: a second reading before publication, by another Claude agent, found nothing that had to stop it and named points
  that said more than they needed to. Case 2 now says "item" and no longer says what kind of thing was approved. The drawing in the
  README is labelled as generic. Field names of the private audit file, a currency sign and test words in the raw outputs of
  three runs no longer show the owner's language. The older versions were changed in the same way, so the commit ids changed.
- **Not changed**: no number, no finding, no conclusion, no result of the experiment.
- **Owner told**: yes, before the change. He answered on a card.
- **Decided by**: the owner for the three points, `claude-choice` for the exact words.
- **Otherwise**: a reader could have worked out more about the owner's tools and country than the study needs.
