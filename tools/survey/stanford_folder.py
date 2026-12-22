"""An inventory of the Stanford folder of press extracts on interstate disputes (web.stanford.edu/group/tomzgroup).

    python3 -I tools/survey/stanford_folder.py index INDEX.html OUT.tsv
    python3 -I tools/survey/stanford_folder.py open OUT.tsv CACHE OPENED.tsv [--sources KS,FBIS] [--years 1960-1970]
                                                    [--delay 4] [--limit N]

The owner, Dec. 21, 2026: "Have we asked anyone to (politely) inventory what else is available on the shared Stanford
folder? Can we do so presently?"

STYLE
 1. The folder lists itself on one page, saved once by hand (curl); `index` reads that page and asks the server nothing.
    A file's name is case-year-month-day-source-letter-initials.ext ('1363-1961-xx-xx-ks-a-JZW.pdf'); 'xx' is a part the
    coder did not give. A name out of that form keeps its row, with the year and source it shows, if any.
 2. The source codes, folded: KS (Keesing's: KS, Keesings, K, KE), FOF (Facts on File: FoF, FF), LT (the Times of London),
    PQ (ProQuest's papers), LN (LexisNexis), FBIS, HA, RMRB, XH (Xinhua), NYT, CQ, WP. Any other word is kept as printed.
 3. `open` fetches the files of the sources and years asked, one at a time, with a pause between two, never one twice
    (CACHE), and stops at the first sign the server objects (403, 429, 5xx). It writes, for each: the pages, whether
    there is a text layer, the numbers that may be printed pages, and the first words. Nothing of a file is kept in the
    repository but those few words.
"""
import argparse
import csv
import html
import os
import re
import subprocess
import sys
import time
import urllib.parse

BASE = "https://web.stanford.edu/group/tomzgroup/pmwiki/uploads/"
CODES = {"ks": "KS", "keesings": "KS", "keesing": "KS", "k": "KS", "ke": "KS", "kca": "KS", "fof": "FOF", "ff": "FOF",
         "lt": "LT", "pq": "PQ", "pqa": "PQ", "ln": "LN", "fbis": "FBIS", "ha": "HA", "rmrb": "RMRB", "xh": "XH",
         "xinhua": "XH", "nyt": "NYT", "cq": "CQ", "wp": "WP"}
ROW = re.compile(r'<a href="([^"?/][^"]*)">[^<]*</a>\s*(?:</td><td[^>]*>)?\s*([\d-]{10} [\d:]{5})?\s*(?:</td><td[^>]*>)?\s*'
                 r'([\d.]+[KMG]?|-)?')
NAME = re.compile(r"^(\d{1,4}[a-z]?)-(\d{4}|x+)-(\d\d?|x+)-(\d\d?|x+)-([A-Za-z]+)")
COLS = ("file", "case", "date", "source", "type", "size", "form")


def parse(name):
    """(case, date, source, form): form 'yes' where the name is in the folder's own form."""
    m = NAME.match(name)
    if m:
        parts = [m[2]] + [p.zfill(2) for p in (m[3], m[4]) if not p.lower().startswith("x") and p.strip("0")]
        return m[1], "-".join(parts), CODES.get(m[5].lower(), m[5]), "yes"
    case = re.match(r"^(\d{1,4})[a-z]?-", name)
    stem = os.path.splitext(name)[0]
    year = re.search(r"(?<!\d)(1[89]\d\d|20[01]\d)(?!\d)", stem[case.end():] if case else stem)
    src = next((CODES[w.lower()] for w in re.findall(r"[A-Za-z]+", stem) if len(w) > 1 and w.lower() in CODES), "")
    if not src:
        w = [w for w in re.findall(r"[A-Za-z]+", stem) if len(w) > 3]
        src = w[0] if w else ""
    return case[1] if case else "", year[1] if year else "", src, "no"


def index(page, out):
    t = open(page, encoding="utf-8", errors="replace").read()
    rows = []
    for m in ROW.finditer(t):
        name = urllib.parse.unquote(html.unescape(m[1]))
        case, date, src, form = parse(name)
        rows.append((name, case, date, src, os.path.splitext(name)[1].lstrip(".").lower(), m[3] or "", form))
    with open(out, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(COLS)
        w.writerows(rows)
    print(len(rows), "files")


def words(path, kind):
    """(pages, text) of a fetched file; the text is empty where there is no text layer or no reader for the kind."""
    if kind == "pdf":
        info = subprocess.run(["pdfinfo", path], capture_output=True, text=True, errors="replace").stdout
        n = re.search(r"Pages:\s+(\d+)", info)
        t = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True, errors="replace").stdout
        return n[1] if n else "", t
    if kind in ("txt", "html", "htm", "rtf"):
        t = open(path, encoding="utf-8", errors="replace").read()
        return "", re.sub(r"<[^>]+>|\\[a-z]+-?\d* ?|[{}]", " ", t)
    if kind == "doc":                       # Word 97: the text runs lie plain in the file, one or two bytes a letter
        b = open(path, "rb").read()
        a = b"\n".join(re.findall(rb"[\x20-\x7e\r\n\t\x91-\x97]{40,}", b)).decode("cp1252", "replace")
        u = "\n".join(x.decode("utf-16-le", "replace") for x in re.findall(rb"(?:[\x20-\x7e\r\n\t]\x00){40,}", b))
        return "", a if len(a) >= len(u) else u
    return "", ""


def opened(tsv, cache, out, sources, years, delay, limit):
    lo, hi = years
    todo = [r for r in csv.DictReader(open(tsv, encoding="utf-8"), delimiter="\t")
            if r["source"] in sources and lo <= r["date"][:4] <= hi]
    os.makedirs(cache, exist_ok=True)
    got, res = 0, []
    for r in todo:
        path = os.path.join(cache, re.sub(r"[^\w.-]", "_", r["file"]))
        if not os.path.exists(path):
            if limit and got >= limit:
                break
            if got:
                time.sleep(delay)
            c = subprocess.run(["curl", "-sSL", "-m", "90", "-A", "bib-names/0.1", "-o", path + ".part", "-w", "%{http_code}",
                                BASE + urllib.parse.quote(r["file"])], capture_output=True, text=True).stdout
            got += 1
            if c != "200":
                if os.path.exists(path + ".part"):
                    os.remove(path + ".part")
                if c in ("403", "429") or c.startswith("5") or c == "000":
                    print("stopped:", c, r["file"], file=sys.stderr)
                    break
                res.append((r["file"], r["case"], r["date"], r["source"], "", "", "", "HTTP " + c))
                continue
            os.rename(path + ".part", path)
        n, t = words(path, r["type"])
        flat = re.sub(r"\s+", " ", t).strip()
        nums = [x for x in dict.fromkeys(re.findall(r"(?<![\d,.$£])\b([12]\d{4})\b(?![,.]\d)", flat)) if 10000 <= int(x) <= 29999]
        res.append((r["file"], r["case"], r["date"], r["source"], n, "yes" if len(flat) > 80 else "no", " ".join(nums[:10]),
                    flat[:120]))
    with open(out, "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, delimiter="\t", lineterminator="\n")
        w.writerow(("file", "case", "date", "source", "pdf_pages", "text", "numbers", "first_words"))
        w.writerows(res)
    print(f"{len(todo)} files asked for, {len(res)} written, {got} fetched")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("index")
    a.add_argument("page"), a.add_argument("out")
    a = sub.add_parser("open")
    a.add_argument("tsv"), a.add_argument("cache"), a.add_argument("out")
    a.add_argument("--sources", default="KS,FBIS")
    a.add_argument("--years", default="1960-1970")
    a.add_argument("--delay", type=float, default=4)
    a.add_argument("--limit", type=int, default=0)
    o = ap.parse_args()
    if o.cmd == "index":
        index(o.page, o.out)
    else:
        opened(o.tsv, o.cache, o.out, set(o.sources.split(",")), o.years.split("-"), o.delay, o.limit)
