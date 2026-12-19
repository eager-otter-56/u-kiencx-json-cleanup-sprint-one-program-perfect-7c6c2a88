#!/usr/bin/env python3
"""Entry generator for the JSON Cleanup Sprint micro (fix).

Writes the judged entry text (a Node.js 22 program, embedded verbatim
below) to the resolved output path:

- ``--output <path>`` if given (a ``.txt`` path is the file itself,
  anything else is treated as a directory holding ``entry.txt``),
- else ``$MAKEFUN_OUTPUT_DIR/entry.txt`` if that variable is set,
- else ``/output/entry.txt`` (the grader's default location).

``--input`` is accepted and ignored: this entry needs no input data.

Fix note: the previous version wrote via ``tempfile.mkstemp`` (mode
0600) plus ``os.replace``, leaving ``entry.txt`` unreadable by the
scorer. This version uses a plain ``open()`` write and chmods the
result to 0644 so any reader can open it.
"""

import argparse
import os
import sys

# The entry text, verbatim: a Node.js 22 program (stdlib only) that
# reads a JSON array from stdin, keeps the first record per id, sorts
# by ascending numeric id, and writes the array to stdout with every
# field preserved. 974 characters, inside the 1-1000 gate.
ENTRY = r"""// JSON cleanup (Node.js 22, stdlib only): first record per id,
// ascending numeric id, every field preserved.
// Read stdin as buffers and decode once: linear-time, and a
// multi-byte character split across chunks is never corrupted.
const chunks = [];
for await (const chunk of process.stdin) chunks.push(chunk);
const input = Buffer.concat(chunks).toString("utf8");
const records = input.trim() === "" ? [] : JSON.parse(input);

// One pass with a Map: the first record per id wins, later
// duplicates are dropped, and records are kept whole, fields intact.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Numeric comparison (never string order): negatives sort right
// and large safe integers stay exact, unlike subtraction.
const cleaned = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0,
);

process.stdout.write(JSON.stringify(cleaned) + "\n");
"""


def resolve_output_path(cli_output):
    """Return the entry.txt path for the given --output value (or None)."""
    if cli_output:
        if cli_output.endswith(".txt"):
            return cli_output
        return os.path.join(cli_output, "entry.txt")
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return os.path.join(env_dir, "entry.txt")
    return "/output/entry.txt"


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", default=None,
                        help="output file (.txt) or directory holding "
                             "entry.txt; default $MAKEFUN_OUTPUT_DIR "
                             "or /output")
    parser.add_argument("--input", default=None,
                        help="accepted and ignored")
    args = parser.parse_args(argv)

    # Fail loudly rather than emit an entry the gate would refuse:
    # UTF-8 text of 1-1000 characters, not only white space.
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError(
            "entry text is %d chars; gate requires 1-1000, non-blank"
            % len(ENTRY)
        )

    path = resolve_output_path(args.output)
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    # Plain write (never mkstemp, whose 0600 mode made the entry
    # unreadable by the scorer), then force a world-readable mode.
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
