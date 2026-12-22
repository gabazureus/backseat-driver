# Audit your own repositories

This is the procedure behind the report, with the corrections we wish we had made before starting. The skill
`audit-unasked-limits` does the first pass. A person decides.

## Before

1. **Write the codebook first.** What counts as a limit, how origin is established, what "told" means. Use
   `report/codebook.md` as a start. Commit it before you look at any row.
2. **Fix the unit.** One row is one limit in one product. Decide now whether a branch, a site and a sub-tool are one
   product or three. We did not, and reported 56 "programs" that were 46.
3. **Say what you will not open**, and report it as excluded.

## Collect

4. Run `limit_scan.py --range` over the history, then read prompts, plans, configuration and tests by hand.
5. Give each finding a place (file, line, commit). No place, no row.

## Establish origin and notice

6. Search the conversations around the commit for a request. Found: quote its place. Not found: `assistant`, only if you
   searched. Conversation not available: `not established`.
7. Search with equal effort for the notice to the owner. Search the chat, not only the documents. **This is the column
   where our audit made mistakes.**
8. Keep "nobody told the owner" and "the owner was told and did not notice" apart. The remedies differ.

## Check

9. Have a second rater code a random sample blind. Report the agreement, whatever it is.
10. Open the evidence of every case you plan to tell as a story. Expect some to fall. Two of ours did, and a third was
    disproved.
11. Try to refute, not to confirm. Look for the owner asking for the limit.

## Decide

12. Give the owner the document first and the questions later. Do not offer decision cards before they have read it.
13. For each limit: keep, make it a setting, ask, remove. Keeping is a normal outcome.
14. Record the answers in the ledger (`02-disclosure-ledger.md`), so nobody has to ask again.
