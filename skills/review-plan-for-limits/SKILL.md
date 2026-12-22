---
name: review-plan-for-limits
description: Use on a plan, spec, task list, prompt or agent instruction before it is presented or executed, to find limits, approval steps, scope cuts and "never" rules that the owner did not ask for and that later agents would treat as the owner's decisions.
---

# Review a plan for limits

A limit in a plan is worse than one in code: every agent that reads the plan obeys it and believes the owner wrote it.

## Procedure

1. Put the owner's own words next to the plan. Use the messages, not a summary of them.
2. List every sentence in the plan that restricts: numbers, deadlines, "only", "never", "must", "phase 2", "out of
   scope", "for now", "after approval", "manual".
3. For each one, find the owner's words that asked for it.
   - Found: write the source next to it ("owner, <date>").
   - Not found: move it to a section called **Suggested by the assistant, not decided**.
4. Compare in the other direction: list everything the owner asked for and check that each item is in the plan at its
   full size. An item that is missing, smaller or later goes in the same section.
5. Ask about that section. Until it is answered, the plan runs as the owner asked, without the suggestions.

## Output

    Asked by the owner and present:   N items
    Asked and missing or reduced:     list, with what was reduced
    Restrictions with a source:       list, with the source
    Restrictions without a source:    list, each with: what, why suggested, gain, loss

Do not report "no unasked limits" if you could not read the owner's messages. Say that you could not check.
