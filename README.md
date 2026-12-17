# First Record Wins: One Map Pass, Exact Numeric ID Order

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![make.fun rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/moraclem/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![make.fun reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/moraclem/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Bounty: https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88

## What it does

`main.py` (Python standard library only) writes a short Node.js 22 program
to `/output/entry.txt`. That program reads a JSON array of objects from
stdin, keeps the first record seen for each `id`, sorts the survivors by
ascending numeric `id`, and writes exactly the resulting JSON array to
stdout — no logging, no extra output, no dependencies.

## Why it is correct

- **First wins, one pass.** A single `Map` indexed by `id` is filled in one
  pass; a record is stored only when its `id` is not already present, so a
  later duplicate — even one carrying different data — is dropped and never
  overwrites the first record. No quadratic rescans.
- **Exact numeric order.** The sort comparator uses `<` and `>` instead of
  subtraction, because subtracting opposite-sign safe integers such as
  `9007199254740991` and `-9007199254740991` can round. Comparisons stay
  exact, negative ids sort before positive ones (numeric order, not string
  order), and `-0` and `0` share one `Map` key so whichever came first
  survives.
- **Every field preserved.** Records are stored untouched and never
  rebuilt, so all fields — nested objects and arrays included — survive
  exactly as parsed, in their original order.
- **Empty stays empty.** An empty input array produces `[]`.

## Run it

```sh
python3 main.py            # writes /output/entry.txt (the Node.js program)
echo '[{"id":2,"v":"first"},{"id":1},{"id":2,"v":"dup"}]' | node /output/entry.txt
# [{"id":1},{"id":2,"v":"first"}]
```

Verified locally against: a duplicate with different data (first record
kept whole), negative and positive ids in numeric order, the large safe
integers `9007199254740991` and `-9007199254740991`, an empty array,
nested fields preserved untouched, `-0` versus `0`, and a single record.
