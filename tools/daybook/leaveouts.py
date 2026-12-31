"""Leave-outs without a rule (the owner, Dec. 2, 2026: "Why are the agents ignoring R0?").

    python3 tools/daybook/leaveouts.py NOTE.md [NOTE.md ...]

Prints every line of a reader's or auditor's note that leaves an item out, defers it or keeps it only in another
entry's line, and names no ground C1 allows: C3 or "outside the span", C9, C10, C11, N1 or N2 (before Dec. 16, 2026, R1, R18 or R18a), or a copy or a page not yet read
(which waits for a reader, not an exclusion). Run it on a patch's notes before the merge; every line it prints is an
item to enter, or to send to a reader.

STYLE
 1. A leave-out line: one that says "not entered", "left out", "passed over", "not added", "left for", "later pass",
    "for want of", "condition", "only in the line", "told in the line", "no day", "not an event", "lacking".
 2. A ground R0 allows: "R1", "R18", "R18a", "1959", "before Jan. 1, 1960", "ruling 121", "ruling 126" (an undated
    forwarded report told in the Center's line), "waits for a Sonnet reader", "no copy", "not on the Drive",
    "already entered", "already in the tree", "is entered", "cited in".
 3. Each clause is tested on its own (a line split at ". " and "; "), so a ground in one clause does not excuse a
    leave-out in another (Dec. 3, 2026: a note excused "no day: not entered" by "cited in" earlier in its line).
    Ruling 126's old ground (an undated forwarded report told in the Center's line) was struck when it was amended
    (Dec. 2, 2026): such a report is an entry.
"""
import re, sys

LEAVE = re.compile(r"not entered|left out|passed over|not added|left for|later pass|for want of|condition|"
                   r"only in the (report's )?line|told (only )?in the|no day|not an event|lacking|no entry can|without a day|omitted|skipped|"
                   r"\bmere\b|below the line|only (?:an? )?(?:remark|comment|opinion|analysis|forecast|attitude|mood)|"
                   r"(?:is|are|was|were) not dated|none (?:is |are )?dated|undated|no date\b|\bno entr(?:y|ies)\b|without (?:an |its own )?entr(?:y|ies)\b|have no entries", re.I)
GROUND = re.compile(r"\bR1\b|\bR18a?\b|\bC3\b|\bC9\b|\bC10\b|\bC11\b|\bN[12]\b|outside the span|1959|before Jan\. 1, 1960|ruling 121|Sonnet reader|no copy|"
                    r"not on the Drive|already (entered|in the tree)|is entered|cited in", re.I)

ABBR = re.compile(r"(?:\b(?:Jan|Feb|Mar|Apr|Aug|Sept?|Oct|Nov|Dec|docs?|nn?|pp?|vols?|pt|No|nos?|Mr|Mrs|Dr|Gen|Col|Adm|"
                  r"Lt|Sen|Rep|Gov|St|Jr|Sr|cf|ca|Stat|Cong|Rec|Doc|Pub|Papers)|\b[A-Z]|\d)\.$")

def clauses(line):
    """The line split at "; " and at ". " where the period ends a sentence, not an abbreviation or an initial."""
    out = []
    for piece in re.split(r"(?<=[.;])\s+", line):
        if out and ABBR.search(out[-1]):
            out[-1] += " " + piece
        else:
            out.append(piece)
    return out

def main(paths):
    n = 0
    for p in paths:
        for i, line in enumerate(open(p, encoding='utf-8'), 1):
            for clause in clauses(line.strip()):
                if LEAVE.search(clause) and not GROUND.search(clause):
                    n += 1
                    print(f"{p}:{i}: {clause[:300]}")
    print(f"{n} leave-out lines with no ground C1 allows", file=sys.stderr)

if __name__ == '__main__':
    main(sys.argv[1:])
