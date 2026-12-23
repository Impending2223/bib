"""The runs of a volume of diplomatic papers: its list of documents cut into short runs, and each run's own text.

    python3 tools/survey/run_texts.py cut  LIST.tsv OUTDIR --pages 65 [--order 1] [--prefix 1962-1]
    python3 tools/survey/run_texts.py text RUN.tsv VOLUME.txt OUT.txt [--name "DDF 1962, I"] [--tail]

LIST.tsv is a list made by `document_lists.py`; VOLUME.txt is `pdftotext -layout` of the volume.

STYLE (keep it):
 1. `cut` writes PREFIX-rNN.tsv, the rows of one order in the list's order, each run of about --pages pages; a document is
    never divided. A long run costs more a page than a short one, since a reader's whole context is sent again at each
    step.
 2. `text` writes only the pages of the run's documents, each page once, headed "=== NAME: PDF page 168, printed p. 62 ==="
    (the printed page from the row's own offset), blank lines and runs of spaces closed up. The next document's opening on
    the last page stays: it is the page's text. The text finds and reads; what C2 names is checked against the image.
 3. `--tail` adds the page after each document: a list whose pages are counted from one opening to the next (AAPD) leaves
    out the page on which a document ends and the next begins.
"""
import argparse
import csv
import re


def rows(path):
    with open(path, encoding="utf-8") as f:
        r = csv.DictReader(f, delimiter="\t")
        return r.fieldnames, list(r)


def cut(rs, pages):
    runs, n = [], 0
    for r in rs:
        k = int(r["pages"] or 1)
        if not runs or (n + k > pages and n):
            runs.append([])
            n = 0
        runs[-1].append(r)
        n += k
    return runs


def text(rs, vol, name, tail=False):
    out, seen = [], set()
    for r in rs:
        first = int(r["pdf"])
        for p in range(first, first + int(r["pages"] or 1) + tail):
            if p in seen or p > len(vol):
                continue
            seen.add(p)
            body = re.sub(r"[ \t]{2,}", "  ", vol[p - 1])
            body = re.sub(r"\n\s*\n+", "\n", body).strip()
            out.append("=== %s: PDF page %d, printed p. %d ===\n%s\n" % (name, p, p - first + int(r["printed"]), body))
    return "\n".join(out)


def main():
    a = argparse.ArgumentParser()
    s = a.add_subparsers(dest="cmd", required=True)
    c = s.add_parser("cut")
    c.add_argument("list")
    c.add_argument("outdir")
    c.add_argument("--pages", type=int, default=65)
    c.add_argument("--order", default="1")
    c.add_argument("--prefix", required=True)
    t = s.add_parser("text")
    t.add_argument("run")
    t.add_argument("volume")
    t.add_argument("out")
    t.add_argument("--name", default="")
    t.add_argument("--tail", action="store_true")
    o = a.parse_args()
    if o.cmd == "cut":
        cols, rs = rows(o.list)
        for i, run in enumerate(cut([r for r in rs if r["order"] == o.order], o.pages), 1):
            p = "%s/%s-r%02d.tsv" % (o.outdir, o.prefix, i)
            with open(p, "w", encoding="utf-8") as f:
                f.write("\t".join(cols) + "\n" + "".join("\t".join(r[k] or "" for k in cols) + "\n" for r in run))
            print(p, len(run), "documents,", sum(int(r["pages"] or 1) for r in run), "pages,", run[0]["date"], "to", run[-1]["date"])
    else:
        vol = open(o.volume, encoding="utf-8", errors="replace").read().split("\f")
        open(o.out, "w", encoding="utf-8").write(text(rows(o.run)[1], vol, o.name, o.tail))


if __name__ == "__main__":
    main()
