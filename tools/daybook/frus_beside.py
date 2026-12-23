"""STYLE: each document of a FRUS reading list printed whole, with the lines a patch tells from it under it.

    python3 tools/daybook/frus_beside.py TEXT PATCH [PATCH...] [--from N] [--to M]
    python3 tools/daybook/frus_beside.py TEXT --calendar [--from N] [--to M]

For the reader's check before handing in (rules/briefs/reader.md): the page is before the eye again beside its lines,
not remembered. TEXT is the copy tools/daybook/frus_text.py made for the list; PATCH the reader's patch. --from and
--to take a stretch of the list's documents by their place in it (1 is the first), so that the whole can be read in
parts. Under each document, every op whose text links the document's address: the id, day and hour, the line (`c`) and
the note (`n`), or for another op its fields. A document no op cites is marked "NO LINE CITES THIS DOCUMENT". The
persons listed at a document's foot are left out. With --calendar the lines are those of the calendar as it stands,
for a list already merged that never had the check. Reads only, and writes no file. Test: tests/unit/test_frus_beside.py.
"""
import glob
import os
import re
import sys

import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))

HEAD = re.compile(r"^(?:=== |frus:).*historicaldocuments/(\S+)\s*$", re.M)


def documents(text):
    """[(address, the document's text)] in the order of the copy."""
    at = list(HEAD.finditer(text))
    return [(m.group(1), text[m.start():(at[i + 1].start() if i + 1 < len(at) else len(text))].split("\n-- persons,")[0].rstrip())
            for i, m in enumerate(at)]


def lines_of(op):
    """An op as printed: what it tells, without its tags and threads."""
    kind = next(iter(op))
    body = op[kind]
    e = body.get("entry", body) if isinstance(body, dict) else {"": body}
    head = " ".join(str(e[k]) for k in ("id", "when", "time") if e.get(k))
    rest = [k for k in e if k not in ("id", "when", "time", "date", "tags", "thread", "also", "place", "base", "src")]
    return "\n".join(["[%s] %s" % (kind, head)] + ["  %s: %s" % (k, e[k]) for k in rest])


def cites(op, address):
    return re.search(re.escape(address) + r"(?!\w)", yaml.safe_dump(op, allow_unicode=True, width=10 ** 9)) is not None


def calendar(addresses, root=ROOT):
    """The calendar's entries whose note links one of the addresses, as `add` ops."""
    out = []
    for p in sorted(glob.glob(os.path.join(root, "lists", "cal", "1*.yaml"))):
        with open(p, encoding="utf-8") as f:
            text = f.read()
        if any(a in text for a in addresses):
            es = yaml.load(text, getattr(yaml, "CSafeLoader", yaml.SafeLoader)).get("entries") or []
            out += [{"add": {"entry": e}} for e in es if any(a in (e.get("n") or "") for a in addresses)]
    return out


def main(argv):
    lo, hi, files = 1, None, []
    it = iter(argv)
    for a in it:
        if a == "--from":
            lo = int(next(it))
        elif a == "--to":
            hi = int(next(it))
        else:
            files.append(a)
    if "--calendar" in files:
        files = [files[0], None]
    if len(files) < 2:
        sys.exit(__doc__)
    with open(files[0], encoding="utf-8") as f:
        docs = documents(f.read())
    ops = []
    if files[1] is None:
        ops = calendar([a for a, _ in docs])
    for p in filter(None, files[1:]):
        with open(p, encoding="utf-8") as f:
            ops += yaml.safe_load(f).get("ops") or []
    for i, (address, text) in enumerate(docs[lo - 1:hi], lo):
        mine = [lines_of(o) for o in ops if cites(o, address)]
        print("%s\n\n--- %d of %d: THE LINES TOLD FROM IT ---\n%s\n" % (
            text, i, len(docs), "\n".join(mine) or "NO LINE CITES THIS DOCUMENT"))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
