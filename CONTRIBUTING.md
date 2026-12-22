# Contributing

## A case from your own work

Open an issue with the template "An unasked limit". Anonymize it first: no names of people, companies, clients or
products, no keys, no private code. Cases where the limit turned out to be right are as useful as the others.

## A correction to the report

Say which sentence, and what evidence contradicts it. Numbers come from `tools/recompute.py` (private input, public
aggregates) and `experiments/analyze.py` (public input). A number that does not match its script is a bug.

## Code

- Python standard library only. Python 3.9 or later.
- Hooks must fail open and must not hide a failure. If a check could not run, the hook says so. The one exception is input it cannot
  read at all: then it stays silent.
- A hook in this repository does not approve permissions, does not disable safety behaviour, and does not send data
  anywhere.
- A new pattern in `limit_scan.py` comes with one line that must match and one ordinary line that must not.
- Plain ASCII in every file.

Before you open a pull request:

    python3 -m unittest discover -s tests
    python3 tools/anonymity.py

## Limits you add

If your change adds a limit nobody asked for, say so in the pull request. This is that kind of repository.
