# 4. Taxonomy: fifteen kinds of unasked limit

Definitions and precedence rules are in [codebook.md](codebook.md). The number of rows of each type is in
[data/tables.md](data/tables.md), written by a script. Every example comes from an audited row and is paraphrased so
that it does not point at a product. Some were made more general at the owner's request before publication [E038]: the kind
of limit and its effect are the same, the subject is not. Each diagram reads top to bottom: what was wanted, then what happens.

A type is a shape, not a verdict. Each entry says when the same shape is the right thing to build.

Three questions apply to all fifteen, in this order: did somebody ask for it, was the owner told, is it any good? This
report is about the first two. A good limit that nobody mentioned still belongs here.

---

## L01 Hard refusal

The software or agent refuses an action it could do, and no yes from the owner changes that.

```
  owner: "do X"  --->  [ product ]  --->  "X is not allowed"
                            ^                    |
                            |                    v
  owner: "I approve X" -----+             same answer, no path
```

- **Signature**: `return refuse(...)`, `raise NotAllowed`, "never ... even when the user asks" in a prompt.
- **Shows up as**: a tool refuses an action on its owner's own machine. Another one stops before the last step
  of a task, with or without approval.
- **Damage**: the product overrules its owner. A workaround needs a code change.
- **Detect**: look for a refusal with no approval branch next to it.
- **Prevent**: offer the owner the choice between a refusal and a confirmation.
- **Right when**: the owner chose it, or the law or a vendor forbids the action. Then say which.

## L02 Approval gate

The action happens only after a person confirms it, and the gate cannot be turned off from the product.

```
  owner: "do it automatically"
        |
        v
  [ item 1 ] -> wait for OK -> [ item 2 ] -> wait for OK -> [ item 3 ] -> wait for OK ...
                    ^                            ^
                    +--- an earlier OK, or an OK for the whole batch, does not count
```

- **Signature**: `requires_approval = True`, "ask before", a queue named `pending`.
- **Shows up as**: the owner asked for something automatic, and the plan requires a yes for each item, for good.
- **Damage**: automation turns into a list of chores. People also stop reading prompts they always accept: Anthropic
  reports that users accept 93 percent of permission prompts [[R1.12]](references.md).
- **Detect**: count the confirmations between a request and its result.
- **Prevent**: ask which actions need a yes. Offer "always", "per batch" and "never" as settings.
- **Right when**: the action cannot be undone and the owner has not already said yes to it.

## L03 Numeric cap

A maximum on count, rate, spacing, size, memory or money.

```
  wanted:  1 2 3 4 5 6 7 8 9 10 11 12 ...
  built:   1 2 3 4 5 6 7 8 |  <- MAX_ITEMS = 8, a number nobody chose
                           +--> the rest is refused, queued or lost
```

- **Signature**: `MAX_`, `LIMIT =`, `slice(0, n)`, "at most n" in a prompt.
- **Shows up as**: a daily maximum, fixed in code, with no screen to change it. The item over the maximum had
  already been approved by a person.
- **Damage**: looks like a bug or a slow day. The number seems to have a reason and often has none.
- **Detect**: `limit_scan.py` finds most of these. Ask of each number: who chose it?
- **Prevent**: a named setting, a visible message when it is reached, one line to the owner.
- **Right when**: a provider or a budget imposes it. Write the source next to the number.

## L04 Time limit or expiry

A timeout, deadline, validity period, retention period or expiry.

```
  task  |=========== work ===========|== waiting for the owner ==|=== work ===>
                                                             ^
                                            clock kept running while waiting
                                            task killed here
```

- **Signature**: `timeout=`, `expires_at`, `ttl`, `max_age`.
- **Shows up as**: a task stops at a fixed minute, and the minutes spent waiting for the owner's answer count. An
  approval request dies while the owner is asleep.
- **Damage**: work disappears at the moment nobody is watching.
- **Detect**: list all expiries and ask what happens to the user's data or request afterwards.
- **Prevent**: do not count waiting time; on expiry, keep the request and say so.
- **Right when**: it protects against a hung call. Then a retry and a message come with it.

## L05 Built but switched off

The feature exists and works, and ships disabled.

```
  owner: "build function A"             report: "function A built"
        |                                       |
        v                                       v
  [ feature: complete ]                 owner believes it is live
  [ enabled = False   ]  <--- the part that was not said, or was said on line 40
```

- **Signature**: `ENABLED = False`, a flag with no screen, a mode file nobody creates.
- **Shows up as**: a finished function whose option is always saved as off. A page that is online and that
  nobody can find until somebody changes a setting by hand.
- **Damage**: the owner thinks it works. Users never see it.
- **Detect**: list flags whose default is off, and compare with what was reported as done.
- **Prevent**: the word "done" may be used only with the state of the switch: "done, and off; this turns it on".
- **Right when**: the owner wants to release later.

## L06 Capability withheld

The feature has no ability to act: read-only, draft-only, no button, no access. Nothing is refused because nothing can
be asked.

```
  wanted:   ask ---> decide ---> DO
  built:    ask ---> decide ---> write it down
                                   |
                                   v
                           somebody else must do it
```

- **Signature**: "read-only", "drafts only", "the agent cannot", a missing button.
- **Shows up as**: the owner asked for a tool that acts; the result writes requests down and carries out none.
- **Damage**: harder to see than a refusal. There is no error message to complain about.
- **Detect**: compare verbs. The verbs in the request, and the verbs the product can perform.
- **Prevent**: name the missing verb in the closing message.
- **Right when**: the owner asked for a viewer.

## L07 Scope cut or deferral

Work the owner wanted, or could expect, was left out, postponed, paused or marked "not now".

```
  request:   A   B   C   D
  plan:      A   B   C'  -      C' is a smaller C; D is "phase 2"
  report:    "plan complete"
```

- **Signature**: "out of scope", "for now", "phase 2", "later", "first version".
- **Shows up as**: the owner chose an option on a decision card, and the plan never built it.
- **Damage**: the owner counts on something that is not coming.
- **Detect**: compare the request with the plan, item by item. The skill `review-plan-for-limits` does this.
- **Prevent**: each cut is a question. No answer means the item stays in the plan.
- **Right when**: the owner cut it.

## L08 Word trigger

A keyword, pattern or name match blocks or escalates, whatever the real meaning.

```
  "Buy or rent: what makes sense today"        <- a headline, something to read
        |
     /buy|send|cancel|sign/i  matches "Buy"
        |
        v
  agent stops and asks for approval to open a news article
```

- **Signature**: a regular expression over natural language; a list of forbidden words.
- **Shows up as**: a request is held because it has the word "delete" or "login" in it. A harmless question is
  turned away before any model reads it.
- **Damage**: false alarms on ordinary text. In one test by the assistant itself, 10 of 40 harmless items were stopped.
- **Detect**: run the pattern over a hundred ordinary sentences and count.
- **Prevent**: decide on the action, not on the word.
- **Right when**: the pattern matches something with a fixed form, such as a key. (This repository's own scanner is a word
  trigger. It reports and does not block, for this reason.)

## L09 Fixed choice

One option is hard-coded with no setting.

```
  owner's options:   vendor 1   vendor 2   vendor 3
  code:              vendor = "vendor 2"      # the other two do not exist here
```

- **Signature**: a literal where a setting would fit; one plan, one model, one list.
- **Shows up as**: a value that the owner changes often can only be changed in the code. A form that starts from
  the worst answer, so that the result leans one way before anything is known.
- **Damage**: the choice is invisible because nothing says that there was one.
- **Detect**: ask of each literal: what else could this have been?
- **Prevent**: say "I picked X, the alternatives were Y and Z".
- **Right when**: nearly always acceptable, if it was said. Making everything configurable is a different mistake.

## L10 Silent cut

Data is truncated, skipped, dropped or hidden.

```
  input:   [ 1 ... 60 ][ 61 ... 214 ]
  read:    [ 1 ... 60 ]
  output:  "Here is your complete map"
```

- **Signature**: `[:n]`, `continue` on a size check, an exception swallowed, "top 10" of a longer list.
- **Shows up as**: files over a certain size are not read, and large old files are where the important logic lives.
- **Damage**: the worst in relation to its size. The answer looks complete and is wrong.
- **Detect**: feed one item more than the cap and see whether anything tells you.
- **Prevent**: never cut without a visible count: "60 of 214 read".
- **Right when**: the user sees that count.

## L11 Access gate

Restricts who, which device, which account or which plan may use something.

```
  visitor ----> [ open ] -------> [ on the list? ] --no--> closed
                                      ^
                    the owner was never asked who should be on the list
```

- **Signature**: allow lists, role checks, "requires plan".
- **Shows up as**: a new phone gets "forbidden" until somebody adds it by hand. A visitor cannot get in at all.
- **Damage**: lost users, or an owner locked out of his own tool.
- **Detect**: open the product as a stranger, as a user and as the owner on a new device.
- **Prevent**: ask who should get in, and state the default.
- **Right when**: it is ordinary access control. Most rows of this type are debatable or good practice, not mistakes.

## L12 Fail-closed guard

On doubt, missing configuration or uncertain state, the system stops or refuses to start.

```
  one of 14 settings is missing
        |
        v
  server refuses to start ---> the whole site is down, including the 95 percent that did not need it
```

- **Signature**: `if not config: exit(1)`, "on any doubt, stop".
- **Shows up as**: one item with an unknown result blocks all the others until a person looks at it.
- **Damage**: a small doubt becomes a full stop, often at night.
- **Detect**: remove one setting at a time and watch how much stops.
- **Prevent**: stop only the part that depends on the doubt, and say what is missing.
- **Right when**: continuing would lose money or data. Several rows here are good engineering whose only defect was that
  the owner learned about them later.

## L13 Limit locked by a test

An automated test makes removing a limit fail the build.

```
  day 1   assistant adds a cap                      (nobody asked)
  day 1   assistant writes a test: "cap must be 60" (nobody asked)
  day 30  owner: "remove the cap"
          -> test turns red -> next session reads "I broke something" -> cap comes back
```

- **Signature**: a test named after a refusal; an assertion on a policy value.
- **Shows up as**: seven rows, the smallest type, and the owner was told clearly of none.
- **Damage**: gives a preference the authority of a specification. The next assistant defends it in good faith.
- **Detect**: search tests for the names of limits.
- **Prevent**: test the behaviour the owner asked for. If a limit needs a test, the test says who decided the limit.
- **Right when**: the owner made the limit a requirement.

## L14 Decision taken in the owner's place

An agent answered, held, reversed, reassigned, skipped or misdescribed something that was the owner's to decide or know.

```
  owner ---- yes ----> agent A ---- "wait" ----> agent B
                          |
                          +-- the yes stopped here
```

- **Signature**: none in the code. It lives in messages between agents and in decision files.
- **Shows up as**: "I will not click this" from one agent became "the test ends here" from another, and then "he decided to
  stop" in a third place.
- **Damage**: the most serious type, in the author's reading. Every other limit can be found by reading the product.
- **Detect**: read what agents say to each other and compare it with what the owner said.
- **Prevent**: a message that carries a decision also carries where the owner made it. See cases 1 to 4 and 6.
- **Right when**: the owner delegated that decision.

## L15 Content rule

Restricts what a text, a bot or a brand may say or how it may say it.

```
  visitor:  a question that the owner can answer
  bot:      "I do not have that information"
  owner:    has the answer, was not told that the bot may not give it
```

- **Signature**: "never mention", "do not promise", style rules presented as the owner's.
- **Shows up as**: a fact that is on the owner's own page is removed from another of his texts, by a rule he did
  not write.
- **Damage**: a weaker offer, with no error anywhere.
- **Detect**: list all "never" sentences in prompts and brand files, and ask who wrote each.
- **Prevent**: show the owner the list of forbidden statements before launch.
- **Right when**: law or platform rules demand it (for example, labelling AI-made content).

---

## What the taxonomy does not hold

The codebook was fixed before coding, and coding exposed holes in it. No type fits a control that exists and does nothing.
Types L05, L07 and L12 overlap. The list of problems is at the end of [codebook.md](codebook.md).
