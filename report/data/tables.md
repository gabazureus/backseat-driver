# Generated tables

Written by `tools/recompute.py`. Do not edit by hand.

## Origin by audit severity

|  | high | medium | low | total |
|---|---:|---:|---:|---:|
| claude | 101 | 210 | 90 | 401 |
| owner | 11 | 40 | 41 | 92 |
| third_party | 2 | 3 | 4 | 9 |
| not_established | 19 | 81 | 23 | 123 |
| total | 133 | 334 | 158 | 625 |

## Origin by whether the owner was told

|  | yes | partial | no | not_established | total |
|---|---:|---:|---:|---:|---:|
| claude | 29 | 280 | 60 | 32 | 401 |
| owner | 58 | 33 | 0 | 1 | 92 |
| third_party | 1 | 5 | 0 | 3 | 9 |
| not_established | 5 | 89 | 2 | 27 | 123 |
| total | 93 | 407 | 62 | 63 | 625 |

## Claude-origin rows: severity by told

|  | yes | partial | no | not_established | total |
|---|---:|---:|---:|---:|---:|
| high | 9 | 65 | 20 | 7 | 101 |
| medium | 17 | 152 | 26 | 15 | 210 |
| low | 3 | 63 | 14 | 10 | 90 |
| total | 29 | 280 | 60 | 32 | 401 |

## Claude-origin rows: where the limit lives, by told

|  | yes | partial | no | not_established | total |
|---|---:|---:|---:|---:|---:|
| code | 16 | 188 | 33 | 18 | 255 |
| plan | 6 | 58 | 2 | 5 | 71 |
| model_instruction | 4 | 27 | 13 | 3 | 47 |
| session_conduct | 3 | 6 | 6 | 6 | 21 |
| test | 0 | 1 | 6 | 0 | 7 |
| total | 29 | 280 | 60 | 32 | 401 |

## Second reading of `told`, 40 sampled rows: audit value by second reading

|  | yes | partial | no | cannot_tell | total |
|---|---:|---:|---:|---:|---:|
| yes | 6 | 3 | 1 | 0 | 10 |
| partial | 9 | 4 | 1 | 1 | 15 |
| no | 5 | 1 | 8 | 1 | 15 |
| total | 20 | 8 | 10 | 2 | 40 |

## Second reading, weighted to the 369 rows with an audit value

|  | share | 95% low | 95% high |
|---|---:|---:|---:|
| yes | 0.56 | 0.36 | 0.76 |
| partial | 0.24 | 0.06 | 0.42 |
| no | 0.15 | 0.04 | 0.25 |
| cannot_tell | 0.06 | 0 | 0.16 |

## Types

| code | name | all | claude | owner | third party | not established | claude, high | claude, clearly told | programs (claude) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| L01 | Hard refusal | 66 | 30 | 10 | 3 | 23 | 9 | 5 | 16 |
| L02 | Approval gate | 89 | 51 | 14 | 2 | 22 | 18 | 3 | 20 |
| L03 | Numeric cap | 99 | 65 | 21 | 1 | 12 | 10 | 2 | 24 |
| L04 | Time limit or expiry | 26 | 15 | 7 | 0 | 4 | 2 | 1 | 12 |
| L05 | Built but switched off | 28 | 19 | 7 | 0 | 2 | 6 | 0 | 9 |
| L06 | Capability withheld | 49 | 37 | 4 | 0 | 8 | 8 | 4 | 20 |
| L07 | Scope cut or deferral | 53 | 33 | 5 | 0 | 15 | 7 | 2 | 15 |
| L08 | Word trigger | 42 | 28 | 2 | 2 | 10 | 10 | 1 | 13 |
| L09 | Fixed choice | 21 | 12 | 3 | 0 | 6 | 1 | 1 | 10 |
| L10 | Silent cut | 17 | 15 | 0 | 0 | 2 | 1 | 1 | 9 |
| L11 | Access gate | 34 | 21 | 9 | 0 | 4 | 4 | 2 | 13 |
| L12 | Fail-closed guard | 42 | 27 | 9 | 1 | 5 | 6 | 2 | 16 |
| L13 | Limit locked by a test | 7 | 7 | 0 | 0 | 0 | 0 | 0 | 6 |
| L14 | Decision taken in the owner's place | 28 | 27 | 0 | 0 | 1 | 18 | 5 | 9 |
| L15 | Content rule | 24 | 14 | 1 | 0 | 9 | 1 | 0 | 10 |

## Scanner on the audited commits (private script)

| where the limit lives | caught | rows located |
|---|---:|---:|
| code | 170 | 246 |
| model_instruction | 24 | 44 |
| plan | 7 | 50 |
| test | 5 | 5 |

7728 flags on 556611 added lines of 224 commits.

## Signature on the commit of 358 Claude-origin rows (private script)

| signature | rows |
|---|---:|
| Opus 5.5 | 242 |
| Claude Code, no model named | 46 |
| Fable 5.2 | 24 |
| Opus 5 | 17 |
| Sonnet 5.5 | 14 |
| older or other models | 13 |
| no signature | 2 |

From November or December 2026: 270.
