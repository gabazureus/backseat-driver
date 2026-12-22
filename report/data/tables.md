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
