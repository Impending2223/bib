"""STYLE: which FRUS readers opened their documents again before handing in, counted from the agents' logs.

    python3 tools/daybook/reopened.py LOGS [LIST-PREFIX ...]
    python3 tools/daybook/reopened.py ~/.claude/projects 1961-04 1961-05

LOGS is a directory of agents' logs (.jsonl), searched downward; only a session's own machine has them. A log counts if
its opening names an assignment "assign/frus-YYYY-MM-N..." for a reader ("You are a reader"). For each document of the
list notes/frus-reading/YYYY-MM-N.tsv two passages, at 35 and 60 parts in a hundred of its text, are looked for in what
the commands printed: a document is OPENED if either is found, TWICE if found in the output of two commands or more.
Documents too short to test (under 900 letters) are left out of the count ("tested"). One row a log, totals only: no
text of a log is printed. A list where nearly every document was opened twice had the check of the reader's brief
before handing in; one where none was did not. Reads only. Test: tests/unit/test_reopened.py.
"""
import csv
import glob
import html
import json
import lzma
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
ASSIGNED = re.compile(r"assign/frus-(\d{4}-\d\d-\d+)[\w-]*\.md")
SHORT = 900
LONG = 45


def plain(x):
    """Letters, digits and nothing else, so that line breaks and markup do not matter."""
    return re.sub(r"\W+", "", html.unescape(re.sub(r"<[^>]+>", "", x)))


def passages(text):
    t = plain(text)
    return [] if len(t) < SHORT else [t[int(len(t) * q):int(len(t) * q) + LONG] for q in (.35, .6)]


def results(lines):
    """The printed output of each command of a log, in order."""
    for line in lines:
        try:
            content = (json.loads(line).get("message") or {}).get("content")
        except (ValueError, AttributeError):
            continue
        for b in content if isinstance(content, list) else []:
            if isinstance(b, dict) and b.get("type") == "tool_result":
                c = b.get("content")
                yield " ".join(x.get("text", "") for x in c if isinstance(x, dict)) if isinstance(c, list) else str(c)


def count(lines, docs):
    """docs: {key: text}. -> (tested, opened, twice)"""
    looked = {k: p for k, p in ((k, passages(t)) for k, t in docs.items()) if p}
    hits = dict.fromkeys(looked, 0)
    for out in results(lines):
        t = plain(out)
        for k, ps in looked.items():
            hits[k] += any(p in t for p in ps)
    return len(looked), sum(n > 0 for n in hits.values()), sum(n > 1 for n in hits.values())


def documents(name, store={}):
    month = name[:7]
    if month not in store:
        with lzma.open(os.path.join(ROOT, "sources", "frus-text", month + ".json.xz")) as f:
            store[month] = json.load(f)["docs"]
    with open(os.path.join(ROOT, "notes", "frus-reading", name + ".tsv"), encoding="utf-8") as f:
        keys = [r[0] for r in csv.reader(f, delimiter="\t") if r]
    d = store[month]
    return {k: d[k] if isinstance(d[k], str) else json.dumps(d[k], ensure_ascii=False) for k in keys if k in d}


def main(argv):
    if not argv:
        sys.exit(__doc__)
    rows = []
    for path in glob.glob(os.path.join(os.path.expanduser(argv[0]), "**", "*.jsonl"), recursive=True):
        with open(path, encoding="utf-8", errors="replace") as f:
            head = f.read(6000)
            m = ASSIGNED.search(head)
            if not m or "You are a reader" not in head or (argv[1:] and not m[1].startswith(tuple(argv[1:]))):
                continue
            f.seek(0)
            rows.append((m[1], m[0].split("/")[-1][:-3], *count(f, documents(m[1]))))
    for name, who, tested, opened, twice in sorted(rows):
        print(f"{who}: tested {tested}, opened {opened}, twice {twice}")
    print(f"{len(rows)} logs")


if __name__ == "__main__":
    main(sys.argv[1:])
