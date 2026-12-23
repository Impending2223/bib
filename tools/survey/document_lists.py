"""Lists of the documents in the volumes of the French and German diplomatic papers (*DDF*, *AAPD*), made from the
volumes' own tables of contents, for the readers of batches W2 and W3 of the Drive reading plan.

    python3 tools/survey/document_lists.py aapd 1961 TEXT [--out notes/aapd-reading/1961.tsv]
    python3 tools/survey/document_lists.py ddf 1960-1 TEXT [--out notes/ddf-reading/1960-1.tsv]

TEXT is `pdftotext -layout` of the volume, pages parted by form feeds.

STYLE (keep it):
 1. A row is a document: number, date, printed page, PDF page, pages it runs, order (1 or 2), section, heading,
    abstract. `--runs N` cuts the documents of order 1 into lists of about N pages, one a run. It is a list for assignments: nothing in it counts as read (C2), and no date, name or figure is taken
    from it.
 2. AAPD: the table is by date ("102  07.04. Heading  S. 472", the abstract indented under it). The PDF page is found
    from the document's own number, printed alone at the head of the document, else from the printed page's offset.
 3. DDF: the table is by country; its rows end in the document's number. The body gives each document's page (its
    number alone on a line, the numbers rising), so a document whose row OCR spoiled is still listed, with its
    heading from the body and no abstract.
 4. The order is only an order of reading, never a ground to leave a document unread (C1): 1 where the heading or the
    abstract names a matter the calendar follows closely (ORDER1), 2 the rest, read later.
 5. The script ends by saying how many numbers the volume runs to and which of them it could not place.
"""
import argparse
import collections
import re
import sys

ORDER1 = re.compile(
    r"berlin|vietnam|vi[eê]t|laos|laot|cambod|kambod|indochin|\bchin(a|e|o)|volksrepublik|p[ée]kin|formos|taiwan|"
    r"kennedy|pr[äa]sident(en)? johnson|\bjohnson\b|nixon|eisenhower|\brusk|mcnamara|mcgeorge|acheson|harriman|kissinger|"
    r"humphrey|herter|chruscht|khroucht|kossyg|breschn|brejn|gromyko|smirnow|mikoj|kuba|cuba|castro|atomw|atomstreit|"
    r"nuklear|nucl[ée]air|mlf|multilat[ée]ral|nichtverbreit|non-?prolif|teststop|gipfel|conf[ée]rence au sommet|"
    r"de gaulle|g[ée]n[ée]ral et|gewaltverzicht|passierschein|alg[ée]ri|bizerte|congo\b|kongo|katanga|lumumba|"
    r"tschechoslow|tch[ée]coslov|prag\b|devisenausgleich|nahost-?krieg|suez|spiegel|notstand|malays|indon[ée]s|"
    r"rhod[ée]s|saint-domingue|dominik", re.I)
MONTHS = {k: i for i, ks in enumerate(
    ("janv", "f[ée]v", "mars", "avr", "mai", "juin", "juil", "ao[uû]t", "sept", "oct", "nov", "d[ée]c"), 1) for k in [ks]}


def flat(s):
    s = re.sub(r"(\w)[-­]\s*\n\s*(?=[a-zà-ÿß])", r"\1", s)
    return re.sub(r"\s+", " ", s).strip()


def order(*texts):
    return "1" if any(ORDER1.search(t or "") for t in texts) else "2"


def body_numbers(pages, first, last, step=6):
    """{number: (pdf page, index of the line)}: numbers alone on a line, or at the head of a document, rising."""
    cand = collections.defaultdict(list)
    for i in range(first, len(pages) + 1):
        for m in re.finditer(r"^\s{10,}(\d{1,3})[ \t]*$", pages[i - 1], re.M):
            cand[i].append((int(m[1]), m.start()))
    got, want = {}, 1
    for i in sorted(cand):
        for n, at in cand[i]:
            if want <= n <= min(last, want + step):
                got[n] = (i, at)
                want = n + 1
    return got


def dated(x, below=""):
    """An AAPD table row's (number, day, month, rest), or None: "102  07.04. Heading", the point after the month missing
    or a comma, a sitting of days ("28./29.01.", "30.9./1.10."), or its month on the line below ("22./23.", "02.")."""
    m = re.match(r"^\s*(\d{1,3})\s+(\d[\d./]*(?: \d\d(?=\.))?[.,]*)\s+([^\W\d].*)$", x)
    if not m:
        return None
    ns = [int(n) for n in re.findall(r"\d+", m[2])]
    if "/" in m[2] and len(ns) == 2:
        b = re.match(r"^\s*(\d\d)\.\s*$", below)
        ns = [ns[0], int(b[1])] if b else []
    elif len(ns) == 3:
        ns = [ns[0], ns[2]]
    if len(ns) not in (2, 4) or not (1 <= ns[0] <= 31 and 1 <= ns[1] <= 12):
        return None
    return m[1], "%02d" % ns[0], "%02d" % ns[1], m[3]


def aapd(pages, year):
    toc_pages = [i for i, p in enumerate(pages, 1)
                 if i < 200 and re.search(r"^\s*(?:\S+\s+)?\d{1,3}\s+\d\d\.\d\d[.,]?\s", p, re.M)
                 and re.search(r"S\.\s*\d", p)]
    lines = []
    for i in toc_pages:
        lines += [x for x in pages[i - 1].split("\n")
                  if x.strip() and not re.match(r"^\s*(Dokumentenverzeichnis\b.*|[IVXLC]+|\d{1,3}|Januar|Februar|M[aä]rz|"
                                                r"April|Mai|Juni|Juli|August|September|Oktober|November|Dezember)\s*$", x)]
    rows, cur = [], None
    for k, x in enumerate(lines):
        m = dated(x, lines[k + 1] if k + 1 < len(lines) else "")
        if m and int(m[0]) <= (int(rows[-1]["number"]) if rows else 0) + 8:
            cur = {"number": m[0], "date": "%s-%s-%s" % (year, m[2], m[1]), "head": [], "abs": [], "printed": "", "ind": None}
            rows.append(cur)
            x = m[3]
            cur["ind"] = None
        if cur is None:
            continue
        p = re.search(r"\s*S\.\s*(\d+)\s*$", x)
        if p and not cur["printed"]:
            cur["printed"] = p[1]
            x = x[:p.start()]
        cur["head"].append(x)
    out = []
    for r in rows:
        text = flat("\n".join(r["head"]))
        out.append(dict(number=r["number"], date=r["date"], printed=r["printed"], section="", heading="", abstract=text))
    # the printed page's offset, from running heads: "102   7. April 1961: ..." opens each document
    offs = collections.Counter()
    for i in range((toc_pages or [0])[-1] + 1, len(pages) + 1):
        ls = [l.strip() for l in pages[i - 1].split("\n") if l.strip()]
        if ls and re.fullmatch(r"\d{1,4}", ls[-1]):
            offs[i // 100, i - int(ls[-1])] += 1
    for r in out:
        if not r["printed"]:
            r["pdf"] = ""
            continue
        n = int(r["printed"])
        best = max(((c, o) for (b, o), c in offs.items() if (n + o) // 100 == b), default=(0, None))
        r["pdf"] = str(n + best[1]) if best[1] is not None else ""
    return out


def ddf(pages, year):
    toc = [i for i, p in enumerate(pages, 1) if i < 80 and re.search(r"destination|Provenance", p[:900])]
    end = toc[-1]
    rows, section, mon, cur = {}, "", None, None
    names = "|".join(MONTHS)
    for i in toc:
        body = pages[i - 1]
        for x in body.split("\n"):
            s = x.strip()
            if not s:
                continue
            m = re.match(r"^\s*(\d{1,2}|1er|1°r|ler|1cr)?\s*(?:(%s)[a-zé]*\.?)?\s{1,}(\S.*?)(?:\s+(\d{1,3}))?\s*$" % names, x, re.I)
            lead = re.match(r"^\s{0,14}(\d{1,2}|1er|1°r|ler|1cr)\b(?!\s*°)", x)
            cap = re.fullmatch(r"(?:[IVXL]+[\s.—–-]+|[A-Z][.)]\s*|\d+°?\s*)?[A-ZÉÈÀÂÊÎÔÛÇ' ’,().-]{4,}", s)
            if cap and not re.search(r"\d", s) and len(s) > 4:
                section = s.title()
                cur = None
                continue
            tail = re.search(r"\s([A-Z][A-Z.]{0,5}|C\. ?R\.?|T\.|N\.|D\.|L\.)\s+(\d{1,3})\s*$", x)
            if lead:
                d = re.sub(r"\D", "", lead[1]) or "1"
                mm = re.match(r"^\s*\S+\s+(%s)" % names, x, re.I)
                if mm:
                    mon = next(v for k, v in MONTHS.items() if re.match(k, mm[1], re.I))
                cur = dict(day=d, mon=mon, section=section, text=[], number="")
            if cur is None:
                continue
            y = x[lead.end():] if lead else x
            if tail and not cur["number"]:
                cur["number"] = tail[2]
                y = y[:y.rfind(tail[1])]
                rows.setdefault(int(tail[2]), cur)
            cur["text"].append(y)
    top = max(rows, default=0)
    nums = body_numbers(pages, end + 1, max(top, 400))
    out = []
    for n in sorted(set(nums) | set(rows)):
        r = rows.get(n)
        pdf = nums.get(n, (None, 0))
        head = date = printed = ""
        if pdf[0]:
            pg = re.sub(r"\bI(9\d\d)\b", r"1\1", pages[pdf[0] - 1])
            head = flat(pg[pdf[1]:pdf[1] + 900].split("\n", 1)[-1])[:260]
            two = pg[pdf[1]:] + "\n" + re.sub(r"\bI(9\d\d)\b", r"1\1", pages[pdf[0]] if pdf[0] < len(pages) else "")
            ns = "janvier|f[ée]vrier|mars|avril|mai|juin|juillet|ao[uû]t|septembre|octobre|novembre|d[ée]cembre"
            dm = re.search(r"\b(\d{1,2}|1er|1°r|ler|1cr)\s+(%s)\s+(19\d\d)" % ns, two[:2500], re.I)
            if dm:
                mo = next(v for k, v in MONTHS.items() if re.match(k, dm[2], re.I))
                date = "%s-%02d-%02d" % (dm[3], mo, int(re.sub(r"\D", "", dm[1]) or 1))
        if not date and r and r["mon"]:
            date = "%s-%02d-%02d" % (year[:4], r["mon"], int(r["day"]))
        out.append(dict(number=str(n), date=date, printed=printed, pdf=str(pdf[0] or ""), section=r["section"] if r else "",
                        heading=head, abstract=flat("\n".join(r["text"])) if r else ""))
    return out


def main():
    a = argparse.ArgumentParser()
    a.add_argument("series", choices=("aapd", "ddf"))
    a.add_argument("volume")
    a.add_argument("text")
    a.add_argument("--out")
    a.add_argument("--runs", type=int, metavar="PAGES", help="also cut the documents of order 1 into runs of about PAGES")
    o = a.parse_args()
    pages = open(o.text, encoding="utf-8", errors="replace").read().split("\f")
    rows = (aapd if o.series == "aapd" else ddf)(pages, o.volume[:4] if o.series == "ddf" else o.volume)
    pdfs = [int(r["pdf"]) if r["pdf"] else None for r in rows]
    for k, r in enumerate(rows):
        nxt = next((p for p in pdfs[k + 1:] if p), None)
        r["pages"] = str(max(1, nxt - pdfs[k] + (0 if o.series == "aapd" else 1))) if pdfs[k] and nxt else ""
        r["order"] = order(r["heading"], r["abstract"], r["section"])
    cols = ("number", "date", "printed", "pdf", "pages", "order", "section", "heading", "abstract")
    text = "\t".join(cols) + "\n" + "".join("\t".join(r[c].replace("\t", " ") for c in cols) + "\n" for r in rows)
    if o.out:
        open(o.out, "w", encoding="utf-8").write(text)
    else:
        sys.stdout.write(text)
    if o.runs and o.out:
        runs, size = [[]], 0
        for r in (r for r in rows if r["order"] == "1"):
            n = int(r["pages"] or 3)
            if size and size + n > o.runs * 1.1:
                runs, size = runs + [[]], 0
            runs[-1].append(r)
            size += n
        for k, run in enumerate(runs, 1):
            with open(re.sub(r"\.tsv$", "", o.out) + "-run%02d.tsv" % k, "w", encoding="utf-8") as f:
                f.write("\t".join(cols) + "\n" + "".join("\t".join(r[c].replace("\t", " ") for c in cols) + "\n" for r in run))
            print("  run %02d: nos. %s-%s, %s to %s, %d documents, %d pages" % (
                k, run[0]["number"], run[-1]["number"], run[0]["date"], run[-1]["date"], len(run),
                sum(int(r["pages"] or 3) for r in run)), file=sys.stderr)
    have = {int(r["number"]) for r in rows}
    miss = [n for n in range(1, max(have, default=0) + 1) if n not in have]
    print("%s %s: %d documents, to no. %d; not placed: %s; no page: %d; no date: %d; no abstract: %d; order 1: %d, %d pages"
          % (o.series, o.volume, len(rows), max(have, default=0), miss or "none", sum(not r["pdf"] for r in rows),
             sum(not r["date"] for r in rows), sum(not r["abstract"] for r in rows), sum(r["order"] == "1" for r in rows),
             sum(int(r["pages"] or 0) for r in rows if r["order"] == "1")), file=sys.stderr)


if __name__ == "__main__":
    main()
