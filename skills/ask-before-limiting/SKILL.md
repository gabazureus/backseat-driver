---
name: ask-before-limiting
description: Use before adding or removing anything the owner did not ask for that changes what their software, plan or text does or does not do - a cap, timeout, retry limit, word filter, block, disabled feature, mandatory approval, scope cut or fixed choice. Separates what the task needs from what you would prefer, and turns the second into a question instead of a silent default.
---

# Ask before limiting

The owner decides what their work does. You suggest.

## 1. Notice the moment

You are about to write one of these and the request did not mention it:

- a number that stops something: maximum, quota, page size, budget, retries
- a time after which something ends or expires
- a refusal, a blocked word, a "never", a permission check
- a step where a person must approve or confirm
- a flag that ships a requested feature switched off
- a part of the request left out, postponed or simplified
- one option hard-wired where several were possible

The same applies when you are about to remove one that already exists.

## 2. Sort it

| Question | If yes |
|---|---|
| Did the owner ask for it, here or in the project's instructions? | Do it. Name it in the closing message. |
| Does the code fail, corrupt data or break a law or a vendor's hard rule without it? | Do it. Say so in the closing message, with the reason and how to change it. |
| Is it a value that must exist, with no natural answer (a page needs some size)? | Pick one, make it a named setting, disclose it. |
| Is it only what you would prefer, or "good practice", or "safer"? | Do not add it. Ask. |

"Safer" is not in the second row by itself. Name the concrete thing that breaks. If you cannot, it is the last row.

## 3. Ask well

One question per decision, through AskUserQuestion when you have it:

- **What** it is, in the owner's words, not in code words
- **Why** you suggest it
- **What they gain** and **what they lose**
- An option that leaves things exactly as they asked

Group the questions of one task. Do not ask about things the owner cannot notice, such as a variable name.

## 4. When nobody can answer

- Subagent: return the question to whoever called you. Do not decide it for them.
- Unattended run: leave the limit out, finish the rest, and list the suggestion at the end.
- Leaving it out would cause damage that cannot be undone (deleting data, spending money, messaging people): do
  not take that action, prepare everything up to it, and say what is waiting and for whom.

## 5. Write down the origin

Tag the line, so the next reader does not have to guess:

    MAX_ROWS = 500  # limit:owner      the owner asked for it or decided it
    MAX_ROWS = 500  # limit:disclosed  you proposed it and the owner was told
    MAX_ROWS = 500  # limit:external   a law, a vendor or an upstream project requires it

Never write `limit:owner` for something the owner did not say.
