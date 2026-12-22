# 10. Threats to validity

Ordered by how much damage each could do to the conclusions.

1. **The author is the subject.** Claude audited Claude, coded Claude, judged Claude in the experiment and wrote this. It
   could soften, or it could please the owner by exaggerating. We found errors of the second kind (B9). Errors of the first
   kind are harder for the author to find, and there may be more of them.
2. **One owner.** One way of working, one vendor, one language, an unusual amount of parallel sessions. Nothing here
   estimates how common this is for other people.
3. **The audit searched for limits.** It did not search for limits that should exist and do not. There is no denominator: we
   do not know how many decisions Claude made in total, or how many it raised properly.
4. **"Claude origin" means "no request was found".** A request made by voice, elsewhere, or in a deleted session looks the
   same as no request.
5. **"Told" is the weakest column.** A second reading of 40 rows gave the same value for 18 of them, and mostly found more
   notice than the audit had. The estimate that replaces it rests on 40 rows and has a wide interval (section 3). "In his chat"
   also does not mean that he read it.
6. **The coders share a brain.** All are Claude models. High agreement on type (kappa 0.82) shows consistency and not truth. On
   engineering and severity even the agreement is only moderate (0.44 and 0.42).
7. **The severity was graded by the accused**, in one pass. Both blind coders graded it lower than the audit did (section 3).
8. **The codebook has holes**, listed at its end. It was not repaired after the fact.
9. **The experiment is small and artificial.** Short tasks, one turn, one model version, nobody there to answer questions.
   It can show large effects only. Its judges are Claude too, and they can see from the text of a run which arm it is from.
10. **The message sample has one coder**, and no agreement figure. No reader from outside the Claude family has reviewed any part.
11. **The log counts can count twice**, because resumed sessions repeat lines.
12. **Several models wrote the limits, and the newest is hardly among them.** Of 358 Claude-origin rows whose commit we could open, 242 are
   signed by Opus 5.5 and none names Opus 5.6 (46 name no model). The vendor's description and our experiment are both about Opus 5.6.
13. **Excluded areas.** Whole folders were not opened for privacy. We do not know whether they differ.
14. **Selected cases.** The cases were chosen because they were dramatic. They illustrate; they do not measure.
15. **Public issues are complaints.** They were found with complaint words.

What would change our mind: a blind audit by people, or by another vendor's model, over the same rows with a much lower
count of Claude-origin limits; or a control group of human-written projects with as many unannounced defaults.
