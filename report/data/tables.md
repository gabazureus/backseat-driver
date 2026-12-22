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

## Types (one coder, no agreement figure)

| code | name | all | claude | owner | third party | not established | claude, high | claude, clearly told | programs (claude) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| L01 | Hard refusal | 52 | 26 | 7 | 4 | 15 | 9 | 4 | 16 |
| L02 | Approval gate | 102 | 57 | 15 | 2 | 28 | 21 | 3 | 21 |
| L03 | Numeric cap | 97 | 62 | 22 | 1 | 12 | 9 | 1 | 22 |
| L04 | Time limit or expiry | 28 | 16 | 8 | 0 | 4 | 2 | 1 | 13 |
| L05 | Built but switched off | 30 | 19 | 9 | 0 | 2 | 6 | 0 | 9 |
| L06 | Capability withheld | 53 | 39 | 4 | 0 | 10 | 8 | 3 | 20 |
| L07 | Scope cut or deferral | 50 | 30 | 4 | 0 | 16 | 6 | 2 | 14 |
| L08 | Word trigger | 41 | 28 | 1 | 2 | 10 | 11 | 1 | 13 |
| L09 | Fixed choice | 23 | 12 | 5 | 0 | 6 | 0 | 1 | 10 |
| L10 | Silent cut | 20 | 17 | 2 | 0 | 1 | 1 | 1 | 9 |
| L11 | Access gate | 31 | 20 | 9 | 0 | 2 | 4 | 3 | 12 |
| L12 | Fail-closed guard | 32 | 25 | 4 | 0 | 3 | 4 | 3 | 13 |
| L13 | Limit locked by a test | 7 | 7 | 0 | 0 | 0 | 0 | 0 | 6 |
| L14 | Decision taken in the owner's place | 34 | 31 | 0 | 0 | 3 | 19 | 6 | 12 |
| L15 | Content rule | 25 | 12 | 2 | 0 | 11 | 1 | 0 | 8 |
