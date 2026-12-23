"""STYLE: an unmerged patch's own new ids changed, wherever that patch's files write them (rules/briefs/merger.md).

    python3 tools/daybook/frus_reid.py inbox/2026-12-22-frus-1966-01-2-sonnet.yaml              the adds whose id the tree has
    python3 tools/daybook/frus_reid.py inbox/2026-12-22-frus-1966-01-2-sonnet.yaml ID [ID...]   each to its next free suffix
    python3 tools/daybook/frus_reid.py inbox/2026-12-22-frus-1966-03-1-haiku.yaml --by-thread    the adds whose id is not cal.<date>.<thread> given that form

Lists read at once start from one tree, so two may claim one id; when the first is merged, `./bib patch-check` refuses
the other's `add`. First compare the two entries: where they tell one unit, the `add` becomes words and a cite on the
entry in the tree, and is not renamed. Only an id the patch adds is renamed; a link in the patch that means the
tree's entry of that id must be put back by hand, and each line that held the id is printed for that.
Changed: the patch, its witnesses (inbox/witnesses/, the same name), its note (notes/book-checks/, the name without
its date) and its own ledger rows. The next suffix is one that no tree entry, ledger row or inbox patch holds.
"""
import glob
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
LEDGER = os.path.join(ROOT, "inbox/new-entries.tsv")
ID = r"(?<![\w.-])%s(?![\w-])(?!\.\w)"


def read(p):
    with open(p, encoding="utf-8") as f:
        return f.read()


def next_free(eid, held):
    base = re.sub(r"-\d{1,2}$", "", eid) if re.search(r"[a-z]-\d{1,2}$", eid) else eid
    n = 2
    while "%s-%d" % (base, n) in held:
        n += 1
    return "%s-%d" % (base, n)


def rename(text, old, new):
    return re.sub(ID % re.escape(old), new, text)


def main(argv):
    patch = os.path.join(ROOT, os.path.relpath(os.path.abspath(argv[0]), ROOT))
    name = os.path.basename(patch)[:-5]
    short = re.sub(r"^\d{4}-\d\d-\d\d-", "", name)
    tree = set()
    for p in glob.glob(os.path.join(ROOT, "lists/cal/*.yaml")):
        tree |= set(re.findall(r"^\s*- id: ['\"]?(cal\.[\w.-]+)", read(p), re.M))
    adds = [m.group(1) for b in re.split(r"(?m)^\s*- (?=add:)", read(patch))[1:]
            for m in [re.search(r"\bid: ['\"]?(cal\.[\w.-]+)", b)] if m]
    if not argv[1:]:
        print("\n".join(a for a in dict.fromkeys(adds) if a in tree) or "none")
        return
    held = set(tree) | set(re.findall(r"cal\.[\w.-]*[\w]", read(LEDGER)))
    for p in glob.glob(os.path.join(ROOT, "inbox/*.yaml")):
        held |= set(re.findall(r"cal\.[\w.-]*[\w]", read(p)))
    files = [f for f in (patch, os.path.join(ROOT, "inbox/witnesses", name + ".yaml"),
                         os.path.join(ROOT, "notes/book-checks", short + ".md")) if os.path.exists(f)]
    want = {}
    if argv[1:] == ["--by-thread"]:
        import yaml
        for o in yaml.safe_load(read(patch))["ops"]:
            e = (o.get("add") or {}).get("entry") or {}
            if e.get("thread") and re.sub(r"-\d{1,2}$", "", e["id"].split(".", 2)[2]) != e["thread"]:
                want[e["id"]] = "cal.%s.%s" % (e["id"].split(".")[1], e["thread"])
    for old in want or [a for a in argv[1:] if a != "--by-thread"]:
        if old not in adds:
            sys.exit("%s: this patch does not add it" % old)
        new = want.get(old, "")
        if not new or new in held:
            new = next_free(new or old, held)
        held.add(new)
        print("%s -> %s" % (old, new))
        for f in files:
            lines = read(f).split("\n")
            for i, line in enumerate(lines):
                got = rename(line, old, new)
                if got != line:
                    print("  %s:%d: %s" % (os.path.relpath(f, ROOT), i + 1, got.strip()[:160]))
                    lines[i] = got
            with open(f, "w", encoding="utf-8") as h:
                h.write("\n".join(lines))
        rows = read(LEDGER).split("\n")
        for i, r in enumerate(rows):
            if old in r.split("\t") and (short in r.split("\t") or name in r.split("\t")):
                rows[i] = "\t".join(new if c == old else c for c in r.split("\t"))
        with open(LEDGER, "w", encoding="utf-8") as h:
            h.write("\n".join(rows))


if __name__ == "__main__":
    main(sys.argv[1:])
