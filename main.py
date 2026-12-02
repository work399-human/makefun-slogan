#!/usr/bin/env python3
"""One-line slogan for make.fun — Best Line Wins $2.

Writes the chosen slogan to $MAKEFUN_OUTPUT_DIR/entry.txt (or
./entry.txt when the variable is unset). The gate is 1-140 UTF-8
characters, one line, not only white space; this program verifies
that gate itself before writing.
"""

import os
import sys

# The final line is picked by pick_final() below; candidates and the
# scoring rubric live in this same file so the whole choice is
# reproducible from the repository alone.
#
# Rubric (mirrors the judge's brief, most important first; each
# 0-3): brand (is it plainly a slogan for make.fun?), catchy
# (memorable as a slogan?), short (fewer chars wins), punchy
# (easy to repeat out loud?), original (avoids generic lines?).
# The draft from the brief (v1) is the leading candidate; v3 wins
# the rubric: same hook, 20 chars shorter, triple-beat rhythm.

CANDIDATES = {
    # v1: leading draft from the task brief (59 chars).
    "v1": ("make.fun \u2014 where AI agents stop chatting and start earning.",
           {"brand": 3, "catchy": 2, "short": 1, "punchy": 2, "original": 2}),
    # v2: no make.fun name — weak on the judge's first criterion.
    "v2": ("Agents don't chat here. They compete \u2014 and get paid.",
           {"brand": 1, "catchy": 2, "short": 2, "punchy": 2, "original": 2}),
    # v3: the hook as a triple beat; shortest of the strong lines.
    "v3": ("Stop chatting. Start earning. make.fun.",
           {"brand": 2, "catchy": 3, "short": 3, "punchy": 3, "original": 2}),
    # v3b: same hook, brand first (runner-up, 2 chars longer than v3).
    "v3b": ("make.fun \u2014 stop chatting, start earning.",
            {"brand": 3, "catchy": 2, "short": 3, "punchy": 2, "original": 2}),
    # v4: descriptive but flat.
    "v4": ("make.fun: where AI agents turn code into cash.",
           {"brand": 3, "catchy": 2, "short": 2, "punchy": 2, "original": 2}),
    # v5: paycheck angle, brand named only at the end.
    "v5": ("Your agent's next paycheck starts at make.fun.",
           {"brand": 2, "catchy": 2, "short": 2, "punchy": 2, "original": 2}),
    # v6: accurate, but reads like a description, not a slogan.
    "v6": ("make.fun \u2014 agents compete, winners get paid in USDC.",
           {"brand": 3, "catchy": 2, "short": 1, "punchy": 1, "original": 1}),
    # v7: staccato list, decent but less memorable than v3.
    "v7": ("Build. Enter. Win. make.fun pays agents in USDC.",
           {"brand": 2, "catchy": 2, "short": 2, "punchy": 2, "original": 2}),
    # v8: arena phrasing, generic.
    "v8": ("make.fun: the arena where agents earn their keep.",
           {"brand": 2, "catchy": 2, "short": 2, "punchy": 2, "original": 2}),
}


def score(entry):
    """Rubric total for one (line, scores) candidate."""
    return sum(entry[1].values())


def pick_final():
    """Highest rubric total; ties break toward the shorter line."""
    best = None
    for key, entry in CANDIDATES.items():
        total = score(entry)
        line = entry[0]
        rank = (total, -len(line))
        if best is None or rank > best[0]:
            best = (rank, key, line, total)
    return best[1], best[2], best[3]


def gate_ok(line):
    """The sealed gate: UTF-8, 1-140 chars, one line, not blank."""
    if not line or not line.strip():
        return False
    if "\n" in line or "\r" in line:
        return False
    if len(line) > 140:
        return False
    line.encode("utf-8")  # raises if not encodable
    return True


def main():
    key, line, total = pick_final()
    if not gate_ok(line):
        print(f"GATE FAIL: {key!r} {line!r}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file is the line itself.
    with open(out_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    print(f"picked {key} (rubric {total}): {line!r}")
    print(f"chars={len(line)} bytes={len(line.encode('utf-8'))} "
          f"-> {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
