"""One person under two keys made one: the entries tagged for the second key take the first; the second's register row
goes, its name a form of the first's (sources/name-forms.yaml is by hand). Two keys FRUS's lists give are joined in
sources/frus-joins.yaml besides, by hand. Keep FILE as notes/names/joined-<date>.tsv: the build reads it (lives.joined_keys),
and the dropped key's old links and tags go to the kept. It runs again as often as a branch brings a dropped key back.

    python3 -I tools/names/join.py FILE.tsv [--write]     rows: kept key, dropped key, the dropped name
    python3 -I tools/names/join.py --twice                name entries whose words are the same in another order
"""
import os
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from tools.bib import lives, store  # noqa: E402

REG = os.path.join(ROOT, "sources", "people.yaml")


def twice(series):
    """[keys] of the name entries whose names are the same words in any order and that no `apart` tells apart."""
    reg, by, out = lives.register(), defaultdict(set), []
    for p in lives.everyone(series):
        for n in p["names"] | {p["name"]}:
            w = tuple(sorted(store.fold(re.sub(r"[.,]", " ", n)).split()))
            if len(w) > 1:
                by[w].add(lives.key_of(p["name"]))
    apart = lambda a, b: b in store.as_list((reg.get(a) or {}).get("apart")) or a in store.as_list((reg.get(b) or {}).get("apart"))
    for ks in {tuple(sorted(v)) for v in by.values() if len(v) > 1}:
        if any(not apart(a, b) and not re.search(r"-\d$", a + "") and not re.search(r"-\d$", b)
               for i, a in enumerate(ks) for b in ks[i + 1:]):
            out.append(ks)
    return sorted(out)


def main():
    series = store.Series(ROOT)
    if "--twice" in sys.argv:
        for ks in twice(series):
            print("\t".join(ks))
        return
    pairs = dict(reversed(ln.rstrip("\n").split("\t")[:2]) for ln in open(sys.argv[1], encoding="utf-8") if "\t" in ln)
    n, touched = Counter(), {}
    for sec, e in series.lists["cal"].entries():
        tags = e.get("tags") or []
        new = list(dict.fromkeys(f"name:{pairs[t[5:]]}" if str(t).startswith("name:") and t[5:] in pairs else t for t in tags))
        if new != tags:
            n.update(t for t in tags if t not in new)
            e["tags"] = new
            touched[id(sec)] = sec
    text = open(REG, encoding="utf-8").read()
    for k in pairs:
        text, c = re.subn(rf"(?m)^{re.escape(k)}: .*\n", "", text)
        n["rows"] += c
    text = re.sub(r"(?m)^([\w-]+: \{.*apart: \[)([^\]]*)(\].*)$", lambda m: m[1] + ", ".join(dict.fromkeys(
        pairs.get(x.strip(), x.strip()) for x in m[2].split(","))) + m[3], text)
    print(dict(n))
    if "--write" in sys.argv:
        for sec in touched.values():
            series.save_section(sec)
        store.atomic_write(REG, text)


if __name__ == "__main__":
    main()
