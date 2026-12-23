#!/usr/bin/env python3
"""The Laos entries of 1959-60 that the clean-up of the Hammarskjöld entries takes first (the owner, Dec. 22, 2026).

    python3 tools/hammarskjold/laos_flagged.py      writes notes/leftovers/hammarskjold-flagged.tsv from the calendar

STYLE
1. The entries are those of notes/leftovers/hammarskjold-cleanup-entries.tsv. One is flagged where its line is over 120
   words (`long`), or where a parenthetical of its note says what the line may not (`note`): six words or more that
   carry sense, at least half of them not in the line, matched by their first five letters. A flag is a guess: the
   reader decides (about half the `note` rows only describe the document).
2. Not looked at: a parenthetical that says "cited by" or names the papers, and what follows "Names:"."""
import csv
import glob
import re

import yaml

SRC, OUT = "notes/leftovers/hammarskjold-cleanup-entries.tsv", "notes/leftovers/hammarskjold-flagged.tsv"
STOP = set("""the a an of to in on at by for and or with from as is was be are has had have that this his her their its it
he they who which not no page file note para jan feb mar apr may june july aug sept oct nov dec made public entry papers
royal library stockholm dated cable incoming outgoing code second copy same text report letter""".split())


def sense(s):
    return ({t[:5] for t in re.findall(r"[^\W\d_]{3,}", s.lower()) if t not in STOP}
            | set(re.findall(r"\b\d[\d,]*\b", s)))


def main():
    part = {r[1]: r[2] for r in list(csv.reader(open(SRC, encoding="utf-8"), delimiter="\t"))[1:]}
    rows = []
    for f in sorted(glob.glob("lists/cal/1959*.yaml") + glob.glob("lists/cal/1960*.yaml")):
        d = yaml.load(open(f, encoding="utf-8"), Loader=yaml.CSafeLoader)
        for x in d if isinstance(d, list) else (d or {}).get("entries", []):
            if not isinstance(x, dict) or x.get("id") not in part:
                continue
            words = len(re.sub(r"\{\d+\}", "", x["c"]).split())
            note = re.sub(r"\]\([^)]*\)", "]", x.get("n") or "").split("Names:")[0]
            line = sense(x["c"])
            new = [p for p in re.findall(r"\(([^()]*)\)", note)
                   if len(sense(p)) >= 6 and len(sense(p) - line) * 2 >= len(sense(p))
                   and not re.search(r"cited by|Hammarskj", p)]
            if words > 120 or new:
                why = " ".join(w for w, on in (("long", words > 120), ("note", new)) if on)
                rows.append((str(x["date"]), x["id"], part[x["id"]], why, words, " | ".join(new)))
    rows.sort()
    with open(OUT, "w", encoding="utf-8", newline="") as h:
        csv.writer(h, delimiter="\t", lineterminator="\n").writerows(
            [("date", "entry", "part", "why", "words", "in the note, perhaps not in the line")] + rows)
    print(len(rows), "entries,", OUT)


if __name__ == "__main__":
    main()
