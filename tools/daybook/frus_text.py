"""STYLE: the documents of a FRUS reading list as plain text, for its two readers.

    python3 tools/daybook/frus_text.py notes/frus-reading/1964-01-1.tsv OUT.txt

Reads the list (tools/daybook/frus_lists.py) and sources/frus-text/<month>.json.xz. Each document is headed by its
key, volume, number and web address, then its text whole, every note under it. A note's mark in the text is [n.3], the
number the document prints; the note itself begins "n.3". Italics and bold are dropped, table cells parted by " | ".
Under the notes stand the
persons FRUS's own editors name in the document, by the series' name key and the volume's description of each
(sources/frus-names/): a surname alone in the text is one of these where one fits. A document the store does not hold stops the script: nothing is left out in silence. OUT goes in the scratchpad, never
the repository. Reads only. Test: tests/unit/test_frus_text.py.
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
STORE = os.path.join(ROOT, "sources", "frus-text")


def plain(src):
    """One document's HTML -> text."""
    s = re.sub(r"\s+", " ", src)
    marks = {}
    for m in re.finditer(r'<aside id="([^"]+)"[^>]*>\s*<p[^>]*>\s*<a class="nb"[^>]*>(.*?)</a>', s):
        marks[m.group(1)] = re.sub(r"<[^>]+>", "", m.group(2)).strip()
    s = re.sub(r'<sup class="nr"><a [^>]*href="#([^"]+)"[^>]*>(.*?)</a></sup>',
               lambda m: " [n.%s]" % (marks.get(m.group(1)) or re.sub(r"<[^>]+>", "", m.group(2)).strip()), s)
    s = re.sub(r'<a class="nb"[^>]*>(.*?)</a>', r"n.\1", s)
    s = re.sub(r'<div class="fns">', "\n-- notes --\n", s)
    s = re.sub(r"</t[dh]>\s*<t[dh]\b[^>]*>", " | ", s)
    s = re.sub(r"<li\b[^>]*>", "\n- ", s)
    s = re.sub(r"</?(p|div|h\d|ul|ol|aside|table|tr|blockquote|br)\b[^>]*>", "\n", s)
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    s = re.sub(r"[ \t\u00a0]+", " ", s)
    s = re.sub(r"(?m)^- *\n\s*", "- ", s)
    return re.sub(r" *\n[ \n]*", "\n", s).strip()


def persons(keys):
    """{document key: ["name-key (role)", ...]} for KEYS, from sources/frus-names/<letter>.json."""
    want = {tuple(k.split(":", 1)[1].split("/d", 1)): k for k in keys if "/d" in k}      # a volume's other parts have no number
    vols, out = {v for v, _ in want}, {}
    for f in sorted(glob.glob(os.path.join(ROOT, "sources", "frus-names", "[A-Z].json"))):
        with open(f, encoding="utf-8") as h:
            for who, by_vol in json.load(h).items():
                for v in vols & set(by_vol):
                    r = by_vol[v]
                    for n in {x[0] for x in r.get("named", []) + r.get("sent", [])}:
                        if (v, n) in want:
                            role = r.get("role") or ""
                            out.setdefault(want[(v, n)], []).append(who + (" (%s)" % role if role else ""))
    return out


def main(argv):
    with open(argv[0], newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    docs = {}
    for month in sorted({r["date"][:7] for r in rows}):
        with lzma.open(os.path.join(STORE, month + ".json.xz"), "rt", encoding="utf-8") as f:
            docs.update(json.load(f)["docs"])
    lost = [r["key"] for r in rows if r["key"] not in docs]
    if lost:
        sys.exit("not in the store: " + " ".join(lost))
    who = persons([r["key"] for r in rows])
    with open(argv[1], "w", encoding="utf-8") as f:
        for r in rows:
            f.write("=== %s, doc. %s (%s) https://history.state.gov/historicaldocuments/%s\n%s\n%s\n" % (
                r["volume"], r["number"], r["date"], r["key"].split(":", 1)[1], plain(docs[r["key"]]),
                "-- persons, by FRUS's editors --\n%s\n" % "; ".join(who[r["key"]]) if r["key"] in who else ""))
    print("%d documents, %d KB: %s" % (len(rows), os.path.getsize(argv[1]) // 1024, argv[1]))


if __name__ == "__main__":
    main(sys.argv[1:])
