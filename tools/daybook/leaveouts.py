"""Leave-outs without a rule (the owner, Dec. 2, 2026: "Why are the agents ignoring R0?").

    python3 tools/daybook/leaveouts.py NOTE.md [NOTE.md ...]

Prints every line of a reader's or auditor's note that leaves an item out, defers it or keeps it only in another
entry's line, and names no ground R0 allows: R1 (outside the span), R18 or R18a, or a copy or a page not yet read
(which waits for a reader, not an exclusion). Run it on a patch's notes before the merge; every line it prints is an
item to enter, or to send to a reader.

STYLE
 1. A leave-out line: one that says "not entered", "left out", "passed over", "not added", "left for", "later pass",
    "for want of", "condition", "only in the line", "told in the line", "no day", "not an event", "lacking".
 2. A ground R0 allows: "R1", "R18", "R18a", "1959", "before Jan. 1, 1960", "ruling 121", "ruling 126" (an undated
    forwarded report told in the Center's line), "waits for a Sonnet reader", "no copy", "not on the Drive",
    "already entered", "already in the tree", "is entered", "cited in".
"""
import re, sys

LEAVE = re.compile(r"not entered|left out|passed over|not added|left for|later pass|for want of|condition|"
                   r"only in the (report's )?line|told (only )?in the|no day|not an event|lacking", re.I)
GROUND = re.compile(r"\bR1\b|\bR18a?\b|1959|before Jan\. 1, 1960|ruling 12[16]|Sonnet reader|no copy|"
                    r"not on the Drive|already (entered|in the tree)|is entered|cited in", re.I)

def main(paths):
    n = 0
    for p in paths:
        for i, line in enumerate(open(p, encoding='utf-8'), 1):
            if LEAVE.search(line) and not GROUND.search(line):
                n += 1
                print(f"{p}:{i}: {line.strip()[:300]}")
    print(f"{n} leave-out lines with no ground R0 allows", file=sys.stderr)

if __name__ == '__main__':
    main(sys.argv[1:])
