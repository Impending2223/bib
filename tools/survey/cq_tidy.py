"""Drop a CQ Weekly Report cite printed twice in one calendar note.

    python3 tools/survey/cq_tidy.py [--dry]

`add-words` puts its source into the note even where the line before it cites the same issue and
page, so a merge of two readers leaves "[[w.cq-weekly-report]], Jan. 1, 1960, 10. [[w.cq-weekly-report]],
Jan. 1, 1960, 10." The second is dropped. The claim map (`src:`) keys its rows by the cite's text, so
it is not touched. Only an exact repeat goes, a sentence of its own (a cite with a gloss stays).
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CITE = r"\[\[w\.cq-weekly-report\]\], [A-Z][a-z]+\.? \d{1,2}, 19\d\d, (?:pt\. [IVX]+, )?[\dA-Za-z–, ]+?(?<!pt)\."
SENTENCE = re.compile(r"(?<=[.)] )" + CITE + r"(?= |'?$)")


def tidy(text):
    n, out = 0, []
    for line in text.split("\n"):
        if line.startswith("    n: "):
            seen, new, at = set(re.findall(r"^    n: '?(" + CITE + ")", line)), "", 0
            for m in SENTENCE.finditer(line):
                if m[0] in seen:
                    new, at, n = new + line[at:m.start()].rstrip(" "), m.end(), n + 1
                seen.add(m[0])
            line = new + line[at:]
        out.append(line)
    return "\n".join(out), n


def main():
    total = 0
    for p in sorted(glob.glob(os.path.join(ROOT, "lists", "cal", "*.yaml"))):
        old = open(p, encoding="utf-8").read()
        new, n = tidy(old)
        if n:
            total += n
            print(os.path.relpath(p, ROOT), n)
            if "--dry" not in sys.argv:
                open(p, "w", encoding="utf-8").write(new)
    print(total, "repeats" + (" (dry run)" if "--dry" in sys.argv else " dropped"))


if __name__ == "__main__":
    main()
