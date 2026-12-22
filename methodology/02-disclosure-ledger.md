# Disclosure ledger

A file in the repository, `LIMITS.md`, with one row per limit that is still in the product. It answers one question for
the next reader, human or model: **who decided this?**

Copy from here:

```markdown
# Limits in this product

Origin: owner (asked for it or decided it), disclosed (proposed by an assistant, owner told), external (law, vendor,
upstream), unknown (nobody can say; to be asked).

| Limit | What it stops | Where | Origin | Decided on | How to change |
|---|---|---|---|---|---|
| 500 rows per report | Longer reports are cut, with a notice | report.py, MAX_ROWS | owner | 2030-01-15 | environment variable MAX_ROWS |
| 30 s request timeout | Slow answers fail and are retried once | client.py | disclosed | 2030-01-16 | config.toml, [client] |
| Provider allows 10 calls per second | Faster sending is queued | sender.py | external | 2030-01-16 | cannot be changed here |
```

Rules that keep it honest:

1. `owner` needs a place where the owner said it: a message date, an issue, a card. Without that, it is `disclosed` or
   `unknown`.
2. `unknown` is an acceptable value. A guess is not.
3. A row whose limit was removed is deleted; git keeps the history.
4. A tag in the code (`limit:owner`, `limit:disclosed`, `limit:external`) and a row here say the same thing. For a small
   project the tags alone are enough.

The ledger is written by the same assistant that adds the limits, so it can be wrong or incomplete.
`limit_scan.py --strict` in CI catches only the limits that look like limits.
