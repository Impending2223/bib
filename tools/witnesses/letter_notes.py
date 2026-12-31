"""Letters for a book's notes that hold several records under one row, so that each can be tied by itself.

    python3 tools/witnesses/letter_notes.py CARD [--first FILE] [--map FILE] [--write]

A `via CARD 298 n.17: 1` row stands for every record registered at "298 n.17"; a reader cannot take one of them off a
sentence and leave the others. This gives each record of such a note its letter ("298 n.17a", "298 n.17b" ..., in the
file's order, letters in use skipped) in sources/witnesses/by-work/, and writes each entry's row once for each letter.
The build prints one record for each row, so the records of
an unlettered note after the first do not reach the page until this is run; run it before a reader judges the ties. A note of more records than letters keeps the last of them under the bare number.

    --first   `note<TAB>record id` lines: records to be lettered before the rest of their note
    --map     where to write [note, record, lettered note] as json
"""
import argparse
import collections
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from tools.bib import store, witnesses  # noqa: E402


def main():
    a = argparse.ArgumentParser()
    a.add_argument("card"), a.add_argument("--first"), a.add_argument("--map"), a.add_argument("--write", action="store_true")
    a = a.parse_args()
    notes = collections.OrderedDict()
    for x in witnesses.load()[1][a.card]:
        notes.setdefault(str(x["at"]), []).append(x["of"])
    first = [tuple(x.rstrip("\n").split("\t")) for x in open(a.first)] if a.first else []
    new, whole = {}, {}
    for at, of in notes.items():
        of = list(dict.fromkeys(of))
        if not re.search(r"n\.\d+$", at) or len(of) < 2:
            continue
        of.sort(key=lambda o: (at, o) not in first)
        free = [c for c in "abcdefghijklmnopqrstuvwxyz" if at + c not in notes]
        for o, c in zip(of, free):
            new[at, o] = at + c
        whole[at] = [new[at, o] for o in of if (at, o) in new] + ([at] if len(of) > len(free) else [])
    s = store.Series(ROOT)
    rows, secs = 0, {}
    for name in s.lists:
        for sec, e in s.lists[name].entries():
            old = (e.get("src") or {}).get("rows") or []
            out = []
            for r in old:
                m = re.match("via " + re.escape(a.card) + r" (.+ n\.\d+): (.*)$", r)
                out += [f"via {a.card} {at}: {m[2]}" for at in whole[m[1]]] if m and m[1] in whole else [r]
            if out != old:
                e["src"]["rows"] = list(dict.fromkeys(out))
                rows += 1
                secs[id(sec)] = sec
    print(len(whole), "notes,", len(new), "records lettered;", rows, "entries")
    if a.map:
        json.dump([[at, o, n] for (at, o), n in new.items()], open(a.map, "w"))
    if not a.write:
        return
    f = os.path.join(ROOT, "sources/witnesses/by-work", a.card[2:] + ".yaml")
    t = open(f, encoding="utf-8").read()

    def sub(m):
        return m[0].replace(m["at"], new.get((m["at"], m["of"]), m["at"]), 1)
    t = re.sub(r"(?m)^- at: (?P<at>.+ n\.\d+)\n  of: (?P<of>\S+)$", sub, t)
    t = re.sub(r"(?m)^- \{at: '?(?P<at>[^{}']+ n\.\d+)'?, (?:kind: \w+, )?of: (?P<of>[^,{}\s]+)", sub, t)
    open(f, "w", encoding="utf-8").write(t)
    for sec in secs.values():
        s.save_section(sec)


if __name__ == "__main__":
    main()
