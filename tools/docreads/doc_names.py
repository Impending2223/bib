"""Every person a row of sources/printed-docs/rows.tsv names, held against the heading or the text of his own document: the
surnames the volume does not print there, one line for each pair, with the number of rows and one of them. A wrong person (a
near spelling taken for another man: "de Beausse" for Leusse) shows itself here; a misprint of the volume's text layer
("Aephand" for Alphand) is what the rest is.

    python3 -I tools/docreads/doc_names.py [ddf|aapd|frus]
"""
import collections
import csv
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import doc_rows as X  # noqa: E402

DIR = os.path.join(X.ROOT, "sources", "printed-docs")


def fold(x):
    x = x.replace("ß", "ss").replace("ø", "o").replace("ł", "l").replace("đ", "d").replace("Đ", "D")
    return re.sub(r"[^a-z]", "", "".join(c for c in unicodedata.normalize("NFD", x.lower()) if not unicodedata.combining(c)))


def rows(name):
    return csv.DictReader(open(os.path.join(DIR, name), encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)


def main(which):
    said = {}
    if "ddf" in which:
        for x in rows("ddf.tsv"):
            y, t = re.match(r"DDF (\d{4}), ?(\w+)", x["volume"]).groups()
            said[f"ddf-{y}/{t}/{x['number']}"] = " ".join((x["heading"], x["from"], x["to"]))
        for k, h in X.ddf_heads().items():
            said[k] = said.get(k, "") + " " + h
    if "aapd" in which:
        for x in rows("aapd.tsv"):
            said[f"aapd-{x['volume'][-4:]}/{x['number']}"] = x["heading"]
    if "frus" in which:
        said.update((k, X.text(h)) for k, h in X.docs().items())
    out = collections.defaultdict(list)
    for r in rows("rows.tsv"):
        if r["key"] not in said:
            continue
        w = fold(said[r["key"]])
        for c in ("by", "to", "parties"):
            for tok in filter(None, r[c].split("; ")):
                full, sur, key = tok.split("|")
                if key not in ("", "@", "+") and fold(sur) not in w and fold(X.bare(sur)) not in w:
                    head = said[r["key"]][:110] if c == "parties" or r["key"][0] == "f" else said[r["key"]][:70]
                    out[(full, c if r["key"][0] == "f" else head)].append(r["key"])
    for (full, h), ks in sorted(out.items(), key=lambda x: (-len(x[1]), x[0])):
        print(f"{full} | {h} | {len(ks)}: {', '.join(ks[:4])}")


if __name__ == "__main__":
    main(sys.argv[1:] or ["ddf", "aapd", "frus"])
