"""STYLE: calendar lines and notes that lost the apostrophe of a possessive ("Eisenhowers plan").

    python3 tools/lost_apostrophes.py list OUT.tsv        the candidates: entry, field, the words around, numbered
    python3 tools/lost_apostrophes.py mend MARKED.tsv     puts in the apostrophes MARKED gives

A candidate is a capitalized word ending in s, before a lower-case word or a quotation, whose stem the calendar uses
with "'s" at least three times and which is not itself commoner than that. Most candidates are plain plurals ("the
Kennedys", "both Houses"): a reader marks them. MARKED holds number, entry, field, the whole text of the field with
its apostrophes put in. `mend` takes a text only if it is the stored one but for added apostrophes, and refuses any other
change. Numbered parts (cuts) and the claim map's mark follow the text. Test: tests/unit/test_lost_apostrophes.py.
"""
import collections
import glob
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
WORD = re.compile(r"\b([A-Z][\w.\-]*[\w.])s(?= [a-z\"“])")


def only_apostrophes(old, new):
    """True if new is old with one apostrophe or more put in, and nothing else."""
    return new != old and new.replace("'", "") == old.replace("'", "") and _within(old, new)


def _within(old, new):
    it = iter(new)
    return all(ch in it for ch in old)


def moved(old, new, at):
    """The place in new of the place `at` in old."""
    i = j = 0
    while i < at:
        if new[j] == old[i]:
            i += 1
        j += 1
    return j


def candidates(texts):
    poss, plain = collections.Counter(), collections.Counter()
    for t in texts.values():
        poss.update(re.findall(r"\b([A-Z][\w.\-]*[\w.])['’]s\b", t))
        plain.update(re.findall(r"\b[A-Z][\w.\-]*s\b", t))
    out = []
    for key, t in texts.items():
        hits = [m for m in WORD.finditer(re.sub(r"\]\([^)]*\)", lambda x: "_" * len(x[0]), t))
                if poss[m[1]] >= 3 and plain[m[1] + "s"] <= max(3, poss[m[1]] // 2)]
        if hits:
            out.append((key, hits))
    return out


def main(argv):
    if len(argv) != 2 or argv[0] not in ("list", "mend"):
        sys.exit(__doc__)
    from bib import claims, cuts, merge, store
    if argv[0] == "list":
        import yaml
        texts = {}
        for p in sorted(glob.glob(os.path.join(ROOT, "lists", "cal", "1*.yaml"))):
            with open(p, encoding="utf-8") as f:
                for e in yaml.load(f, getattr(yaml, "CSafeLoader", yaml.SafeLoader)).get("entries") or []:
                    texts.update({(e["id"], k): e[k] for k in ("c", "n") if e.get(k)})
        rows = candidates(texts)
        with open(argv[1], "w", encoding="utf-8") as f:
            for i, ((eid, k), hits) in enumerate(rows, 1):
                t = texts[eid, k]
                f.write(f"{i}\t{eid}\t{k}\t{' | '.join(t[max(0, m.start() - 30):m.end() + 25] for m in hits)}\n")
        print(f"{len(rows)} texts, {sum(len(h) for _, h in rows)} words")
        return
    series, secs, done, n = store.Series(), {}, {}, 0
    for line in open(argv[1], encoding="utf-8"):
        num, eid, k, text = line.rstrip("\n").split("\t")
        got = series.get(eid)
        if not got:
            sys.exit(f"{num}: no entry {eid}")
        sec, e = done.get(eid) or got[1:]          # a second field of one entry: the entry as the first left it
        if not only_apostrophes(e[k], text):
            print(f"refused {num} {eid} {k}: more than apostrophes changed")
            continue
        new = dict(e)
        if k == "c" and e.get("cuts"):
            cuts.set_line(new, text, [[moved(e["c"], text, at), num_] for at, num_ in e["cuts"]])
        else:
            new[k] = text
        if k == "c" and isinstance(e.get("src"), dict) and e["src"].get("c"):
            new["src"] = {**e["src"], "c": claims.chash(text)}
        new = store.normalize_entry(new)
        merge._replace(sec, e, new)
        done[eid] = (sec, new)
        secs[id(sec)] = sec
        n += 1
    for sec in secs.values():
        series.save_section(sec)
    print(f"{n} texts mended")


if __name__ == "__main__":
    main(sys.argv[1:])
