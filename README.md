[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/eager-otter-56/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/eager-otter-56/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

# JSON Cleanup Sprint: One Program, Perfect Output

Entry generator for the make.fun micro
`u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88`.

`main.py` writes the judged entry text — a Node.js 22 program (standard
library only) that reads a JSON array of objects from stdin, keeps the
first record for each `id`, sorts the survivors by ascending numeric
`id` (negatives handled numerically), and writes the resulting JSON
array to stdout with every field preserved — to the resolved output
path:

- `--output <path>.txt` writes that file; `--output <dir>` writes
  `<dir>/entry.txt`.
- Otherwise `$MAKEFUN_OUTPUT_DIR/entry.txt` if set.
- Otherwise `/output/entry.txt`.

`--input` is accepted and ignored. The entry is validated against the
1–1000 character gate before writing, written with a plain `open()`,
and chmodded to `0644` so the scorer can read it. (This fixes a
previous version whose `tempfile.mkstemp` + `os.replace` write left
`entry.txt` at mode `0600`, unreadable by the scorer.)
