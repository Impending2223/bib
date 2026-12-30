"""Names an entry's line gives only by the office ("the King", "the Attorney General"), and names a reader or an agent
found unlinked, put into the entry: the tag `name:<key>` and the name in its "Names:" line (the owner, Dec. 29, 2026).

    python3 -I tools/names/offices.py                    what it would add by office, counted, with a sample
    python3 -I tools/names/offices.py --write            add them
    python3 -I tools/names/offices.py --tsv FILE [--write]   add the rows of FILE: id, +name:KEY, form, remark

STYLE
1. By office: sources/offices.yaml gives the words of each office, the threads where a short form settles it, and who
   held it from day to day. The entry's date picks the holder; a date without a day, only where one man held the office
   the whole of its span; the day of a succession, none.
2. Not where the line names another's officer: the words follow a possessive or a nation's or State's name ("Alabama's
   Attorney General"), or are followed by "of", "for" or "designate"; nor "former", "Deputy", "Assistant" before them;
   nor inside a quotation (whose speaker may mean another).
3. The name is written as the calendar's own "Names:" lines most often write that person. Nothing is taken out.
4. A row of FILE whose remark opens "unsure" is left, and listed.
"""
import collections
import datetime
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from tools.bib import addops, store  # noqa: E402

FILE = os.path.join(ROOT, "sources", "offices.yaml")
QUOTED = re.compile(r'"[^"]*"|“[^”]*”|\*[^*]*\*')
AFTER = re.compile(r"^(?:'s)? ?(?:-designate|-elect|,? (?:of|for|designate|elect)\b)")
NAMES = re.compile(r"(?:^|(?<=[.;)] ))Names: ([^.]*(?:\.(?! [A-Z][a-z]+:|$| See )[^.]*)*)\.")


def span(d):
    """The first and last day a date may mean, or None."""
    try:
        if len(d) == 10:
            x = datetime.date.fromisoformat(d)
            return x, x
        if len(d) == 7:
            y, m = map(int, d.split("-"))
            return datetime.date(y, m, 1), datetime.date(y + m // 12, m % 12 + 1, 1) - datetime.timedelta(1)
    except ValueError:
        pass
    return None


def holder(o, d):
    s = span(d)
    if not s:
        return None
    day = lambda v, dflt: datetime.date.fromisoformat(str(v)) if v else dflt
    hits = [h["key"] for h in o["holders"] if day(h.get("from"), datetime.date.min) <= s[1] and day(h.get("to"), datetime.date.max) >= s[0]]
    return hits[0] if len(hits) == 1 else None


def by_office(e, offices):
    """[(office, key)] the entry's line gives by the office alone."""
    line = QUOTED.sub(lambda m: " " * len(m[0]), str(e.get("c") or ""))
    ths = {e.get("thread"), *(e.get("also") or [])}
    out = []
    for name, o in offices.items():
        # a short form: the entry's own thread, or one of its others where no other holder of the words is in them
        words = list(o["words"]) + (o["short"] if e.get("thread") in (o.get("threads") or []) else [])
        for w in words:
            rx = re.compile(r"(?<![\w'])" + re.escape(w).replace("the\\ ", "[Tt]he\\ ", 1) + r"(?![\w-])")
            if any(not AFTER.match(line[m.end():]) for m in rx.finditer(line)):
                k = holder(o, str(e.get("date") or ""))
                if k:
                    out.append((name, k))
                break
    return out


def forms(entries):
    """key -> the form the "Names:" lines most often give."""
    seen = collections.defaultdict(collections.Counter)
    for e in entries:
        ks = [t[5:] for t in e.get("tags") or [] if str(t).startswith("name:")]
        m = NAMES.search(str(e.get("n") or ""))
        if not ks or not m:
            continue
        toks = [t.strip() for t in m[1].split(",")]
        for k in ks:
            parts = set(k.split("-"))
            for t in toks:
                if re.sub(r"[^a-z]", "", store.fold(t.split(" ")[-1])) in parts or store.fold(t).replace(" ", "-") == k:
                    seen[k][t] += 1
    return {k: c.most_common(1)[0][0] for k, c in seen.items()}


def main():
    args, write = sys.argv[1:], "--write" in sys.argv
    series = store.Series(ROOT)
    cal = series.lists["cal"]
    n, sample, left, touched = collections.Counter(), [], [], {}
    if "--tsv" in args:
        todo = collections.defaultdict(list)
        for ln in open(args[args.index("--tsv") + 1], encoding="utf-8"):
            r = (ln.rstrip("\n").split("\t") + ["", "", ""])[:4]
            if not r[0].startswith("cal."):
                continue
            if r[3].startswith("unsure"):
                left.append("\t".join(r))
                continue
            todo[r[0]].append((r[1].removeprefix("+name:"), r[2]))
        rows = lambda e: todo.pop(e["id"], [])
    else:
        offices = store.load_yaml(FILE)["offices"]
        fm = forms(e for _, e in cal.entries())
        rows = lambda e: [(k, fm.get(k)) for _, k in by_office(e, offices)]
    for sec, e in cal.entries():
        for key, form in rows(e):
            tag = f"name:{key}"
            had = tag in (e.get("tags") or [])
            if had and "--tsv" not in args:
                continue
            new, _ = addops.names(e, {"add": [form] if form and not _listed(e, form) else [], "tags": [tag]})
            if new.get("n") == e.get("n") and had:
                n["already"] += 1
                continue
            n["tagged" if not had else "named"] += 1
            n[key] += 1
            sample.append(f"{e['id']}\t{key}\t{form}")
            if write:
                e.update({k: new[k] for k in ("n", "tags") if new.get(k)})
                touched[id(sec)] = sec
    for sec in touched.values():
        series.save_section(sec)
    if "--tsv" in args:
        left += [f"no such entry\t{i}" for i in todo]
    print("\n".join(sample if "--all" in args else sample[:: max(1, len(sample) // 25)]))
    print(dict(n.most_common(45)))
    print("left:", len(left), *left[:40], sep="\n")


def _listed(e, form):
    m = NAMES.search(str(e.get("n") or ""))
    return bool(m) and any(store.fold(form) == store.fold(t.strip()) or store.fold(t.strip()).endswith(" " + store.fold(form))
                           for t in m[1].split(","))


if __name__ == "__main__":
    main()
