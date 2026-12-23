"""STYLE: the quotations and figures of calendar entries, looked for in the FRUS documents the entries cite.

    python3 tools/daybook/frus_quotes.py [--since COMMIT]     the entries added or changed since COMMIT (default HEAD)
    python3 tools/daybook/frus_quotes.py ID...                these entries

For the session's check of a merge. It prints each quotation in `c`, and each figure of two digits or more, that no
FRUS document cited in the entry's `n` holds. A figure the entry's own date gives is not looked for. Case,
punctuation and spacing are ignored in a quotation, and it is cut at an ellipsis or a bracket. A line printed is a
place to look, not a fault: the words may come from another work the note cites, or a number be written out in the
document. An entry that cites a work beside FRUS is marked "+". Reads only. Test: tests/unit/test_frus_quotes.py.
"""
import json
import lzma
import os
import re
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, ROOT)

from tools.daybook.frus_text import STORE, plain  # noqa: E402

KEY = re.compile(r"historicaldocuments/(frus[\w-]+/\w+)")


def norm(s):
    s = re.sub(r"\[[^\]]*\]", " ", s)
    return " ".join(re.sub(r"[^\w\s]", "", re.sub(r"[-\u2010-\u2015]", " ", s.lower())).split())


def digits(s):
    s = re.sub(r"(\d),000,000\b", r"\1 million \1,000,000", s)
    return set(re.findall(r"\d+(?:\.\d+)?", re.sub(r"(?<=\d),(?=\d{3})", "", s)))


def misses(line, when, texts):
    """The quotations and figures of LINE that none of TEXTS holds."""
    line = re.sub(r"\{\d+\}", "", line)
    whole = [" %s " % norm(t) for t in texts]
    out = []
    for q in re.findall(r'["\u201c]([^"\u201c\u201d]+)["\u201d]', line):
        for bit in re.split(r"\.\.\.|\u2026|\[[^\]]*\]", q):
            b = norm(bit)
            if b and not any(" %s " % b in w for w in whole):
                out.append('"%s"' % bit.strip())
    have = set().union(*[digits(t) for t in texts]) | digits(when)
    out += sorted(n for n in digits(re.sub(r"\[\[[^\]]*\]\]", "", line)) - have if len(n) > 1)
    return out


def changed(since):
    d = subprocess.run(["git", "diff", "-U100000", since, "--", "lists/cal"], cwd=ROOT, capture_output=True,
                       text=True, check=True).stdout
    ids, cur = [], None
    for ln in d.splitlines():
        m = re.match(r"^[ +]\s*- id: (cal\.\d\S+)", ln)
        if m:
            cur = m.group(1)
        if cur and re.match(r"^\+\s+(c|- id): ", ln) and cur not in ids:
            ids.append(cur)
    return ids


def store_docs(keys):
    """KEYS -> text, from whichever month's file holds each."""
    left, out = {"frus:" + k for k in keys}, {}
    for p in sorted(os.listdir(STORE)):
        if not left or not p.endswith(".json.xz"):
            continue
        with lzma.open(os.path.join(STORE, p), "rt", encoding="utf-8") as f:
            docs = json.load(f)["docs"]
        for k in left & set(docs):
            out[k[5:]] = plain(docs[k])
        left -= set(docs)
    return out


def main(argv):
    from tools.bib import store
    ids = [a for a in argv if a.startswith("cal.")]
    if not ids:
        ids = changed(argv[1] if argv[:1] == ["--since"] else "HEAD")
    want, rows = set(ids), {}
    for p in sorted({"lists/cal/%s.yaml" % i[4:11].replace("-", "").replace(".", "")[:6] for i in ids
                     if re.match(r"cal\.\d{4}-\d\d", i)} | {"lists/cal/%s" % f for f in os.listdir(
                         os.path.join(ROOT, "lists/cal")) if any(re.match(r"cal\.\d{4}\.", i) and f.startswith(
                             i[4:8]) for i in ids)}):
        def walk(x):
            if isinstance(x, dict):
                if x.get("id") in want:
                    rows[x["id"]] = x
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
        if os.path.exists(os.path.join(ROOT, p)):
            walk(store.load_yaml(os.path.join(ROOT, p)))
    cites = {i: set(KEY.findall(e.get("n") or "")) for i, e in rows.items()}
    docs = store_docs(set().union(*cites.values()) if cites else set())
    bad = 0
    for i, e in rows.items():
        texts = [docs[k] for k in cites[i] if k in docs]
        if not texts:
            continue
        m = misses(e.get("c") or "", "%s %s" % (e.get("when"), e.get("date")), texts)
        if m:
            bad += 1
            print("%s%s\t%s" % (i, " +" if "[[w." in (e.get("n") or "") else "", "; ".join(m)))
    print("%d entries looked at, %d with words or figures to look for; %d not in the tree" % (
        len(rows), bad, len(want - set(rows))))


if __name__ == "__main__":
    main(sys.argv[1:])
