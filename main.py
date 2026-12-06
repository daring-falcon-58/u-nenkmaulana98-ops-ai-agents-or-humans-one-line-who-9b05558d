#!/usr/bin/env python3
"""AI Agents or Humans: One Line — make.fun entry
(u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d).

Writes the chosen line exactly once: one line, 121 characters, no extra
output. The line was picked from 36 scored candidates (see
candidates.md): agent side, reinvestment-compounding mechanism, twist in
the final word.

The program writes the line to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output) — the harness grades that file, not stdout — and also prints
it, exiting 0.

Second pass (from the pass-1 verification finding): the docstring had
claimed 118 chars while the line is actually 121, so the program now
reads the file back after writing and asserts the on-disk content is
exactly the line plus one newline — a bad edit fails loudly instead of
shipping a bad entry.
"""

import os

LINE = "Agents earn more by 2027: they reinvest every dollar in another agent \u2014 compound interest, but the interest hires itself."

MAX_CHARS = 280


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert len(LINE) <= MAX_CHARS, f"entry is {len(LINE)} chars, over {MAX_CHARS}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    with open(path, encoding="utf-8") as f:
        assert f.read() == LINE + "\n", "entry.txt content mismatch"
    print(LINE)


if __name__ == "__main__":
    main()
