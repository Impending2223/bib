"""STYLE: the text of one FRUS reading list, set out plain for its readers, so that no reader writes a converter.

    python3 tools/daybook/frus_texts.py notes/frus-reading/1966-01-1.tsv OUTDIR     writes OUTDIR/1966-01-1.txt

Reads the list (tools/daybook/frus_lists.py) and sources/frus-text/<YYYY-MM>.json.xz. Each document in the list's
order, under a line of its key, its volume and number, the volume's year of publication
(notes/frus-reading/volumes.tsv, for "Made public"), its link and the entries of its days the survey matched, then
its text whole, a paragraph a line, the note marks as [n.1], and its notes at the end. Nothing is left out; a document
with no text on hand is named, and the script then exits 1.
"""
import csv
import html
import json
import lzma
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
BLOCK = r"p|div|h[1-6]|li|tr|table|ul|ol|aside|section|blockquote|dt|dd|dl|caption|hr"


def plain(x):
    """XHTML -> text: a block a line, a table's cells split by ' | ', a note mark as [n.1]."""
    x = re.sub(r"\s+", " ", x)
    x = re.sub(r'<sup class="nr">(.*?)</sup>', lambda m: "[n.%s]" % re.sub(r"<[^>]+>", "", m.group(1)).strip(), x)
    x = re.sub(r"</t[dh]>", " | ", x)
    x = re.sub(r"<br\s*/?>|</?(?:%s)\b[^>]*>" % BLOCK, "\n", x)
    x = html.unescape(re.sub(r"<[^>]+>", "", x))
    return "\n".join(s for s in (l.strip() for l in x.split("\n")) if s)


def main(argv):
    src, out = argv
    with open(os.path.join(ROOT, "notes/frus-reading/volumes.tsv")) as f:
        years = {r[0]: r[2] for r in csv.reader(f, delimiter="\t")}
    texts, missing, parts = {}, [], []
    with open(src, newline="") as f:
        rows = list(csv.reader(f, delimiter="\t"))[1:]
    for key, vol, num, date, heading, entries in rows:
        m = date[:7]
        if m not in texts:
            with lzma.open(os.path.join(ROOT, "sources/frus-text/%s.json.xz" % m), "rt", encoding="utf-8") as f:
                texts[m] = json.load(f)["docs"]
        if key not in texts[m]:
            missing.append(key)
            continue
        link = "https://history.state.gov/historicaldocuments/" + key.split(":", 1)[1]
        parts.append("%s\n%s | %s, doc. %s | %s | volume published %s | %s\nentries of its days: %s\n\n%s\n" % (
            "=" * 100, key, vol, num, date, years.get(key.split(":")[1].split("/")[0]) or "(year not on hand)", link,
            entries or "none matched", plain(texts[m][key])))
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, os.path.basename(src)[:-4] + ".txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))
    print("%s\t%d documents\t%d words" % (path, len(parts), sum(len(p.split()) for p in parts)))
    if missing:
        sys.exit("no text on hand: " + " ".join(missing))


if __name__ == "__main__":
    main(sys.argv[1:])
