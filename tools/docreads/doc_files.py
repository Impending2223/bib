"""The file each printed document came from, and whether the volume prints the whole of it, one row each (the owner,
Dec. 29, 2026, on the citation of documents: "Yes, write it that way, with the three-way split"). Data alone.

    python3 -I tools/docreads/doc_files.py [--show N]      writes sources/printed-docs/files.tsv

The columns: volume, number, file (in the volume's words, an "Ibid." written out), printed (whole, part, extract,
summary, heading), gap (the volume's words that say what is wanting), sure ("" or what the script could not read:
"file", no source note; "end", where the file ends; "ibid", what an "Ibid." stands for).

STYLE
1. FRUS: the document's own source note ("Source: Johnson Library, National Security File, ... . Secret; ..."), in
   sources/frus-text/. The file runs to the classification, or to the first sentence of another kind (ENDS). The later
   words of the note (who drafted it, who saw it, "(Ibid.)") are not the file.
2. A microfiche supplement's note gives the classification and the pages first and the file last ("Secret. 3 pp. Kennedy
   Library, NSF, ..."). Its document is a facsimile, taken to be whole unless the note says "excerpt".
3. An "Ibid." that opens a source note stands for the file of the document before it in the volume: alone, all of it;
   with words after it, the earlier file as far as the part those words replace, which only a reader can say where the
   earlier file has more than two parts: "ibid" in `sure`, the archive alone written out.
4. What is wanting is read in the text, never in the notes: a name withheld in a source note or a footnote is no gap.
   "[... not declassified]" and "[text not declassified]" are words withheld; "[Here follows ...]" and "[Omitted here ...]"
   passages left out; "Extract" or "Excerpts" in the heading an extract. A cryptonym withheld in the text is a gap: the
   words are wanting; so is a name given as "[Identity 1]". Where every page is withheld, the volume prints a heading and
   the source note as the text: "heading".
5. An editorial note is no document: no row.
6. AAPD: the file stands on a line of its own under each document ("VS-Bd. 8417 (Ministerbüro)"; "B 130, Bd. 8473 A
   (Ministerbüro)"). The foreword: an archive is named only where it is not the Politisches Archiv; the documents are
   printed unabridged, an omission marked "[...]" in the text and explained in a note. DDF: the file stands in parentheses on
   a line of its own at the end ("(Amérique 1952-1963. Cuba n° 22, fos 188-191.)"); "(Reçu : ...)", "(Extrait.)" and
   "(Service d'Europe centrale)" are none. A document's file is the last such line before the next document's heading.
7. The volumes' texts are not in the repository: --texts DIR holds aapd-YEAR.txt and ddf-YEAR-TOME.txt, made with
   `pdftotext -layout` from the Drive's copies (notes/guide/reading-a-copy.md). Without --texts, only FRUS is done again,
   and the other rows stand as the file has them. A volume whose text is not there is named, and has no rows.
"""
import argparse
import collections
import csv
import glob
import html
import json
import lzma
import os
import random
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "sources", "printed-docs", "files.tsv")
COLS = ["volume", "number", "file", "printed", "gap", "sure"]
CLASS = (r"(?:Top Secret|Secret|Confidential|Strictly Confidential|Official Use Only|Limited Official Use|Unclassified|"
         r"No classification|Not classified|Restricted|Eyes Only|For Official|Personal|Private|Administratively|"
         r"Sensitive|Personal ?&|No$|Cosmic|Limited Distribution|Plain|Declassified|\[classification)")
ENDS = re.compile(r"\.\]? (?=" + CLASS + r"(?:[;.,\]]|$| [A-Za-z]+[;.,\]]| (?:marking|for|and|classif)))|"
                  r"\. (?=(?:Drafted|Transcribed|Copies|A copy|Copy|The (?:source|memorandum|telegram|letter|meeting|paper|text|date|time|President|"
                  r"document|drafting|original|notation|conversation|report|note|draft|ellips|brackets|classification|attach|tab|following|"
                  r"copy|minutes|summary|transcript|source text)|Printed|Prepared|Approved|Cleared|Sent|Also|This|These|No |An? [a-z]|In |On |"
                  r"According|Attached|Initialed|Repeated|Received|Transmitted|Handwritten|Undated|Dated|Typed|Extracts?|Written|"
                  r"Signed|Marked|There|For |Rusk|McGeorge|Bundy|Kennedy (?:saw|initial|approv)|Johnson (?:saw|initial|approv)|"
                  r"Published|Reprinted|See |Another|Text|Priority|Immediate|Niact|Flash|Exdis|Nodis|Limdis|Presidential Handling)\b)")
SAYS = r"(?:was|were|is|are|reads|indicates?|enclosed|submitted|spoke|asked|suggests?|appears?|initials)"
LEFT = re.compile(r"[.,:]? (?:Literally |Top )?(?:Secret|secret|Eyes Only|Confidential|Limited Official Use)(?=$|[;:/.-]| Drafted| Official-Informal).*$|(?<=[.”]) (?:Cabinet Paper|Co-drafted|Drafted)\b.*$|"
                  r"(?<=[a-z0-9)”])\. (?=[A-Z][^.:]*? " + SAYS + r"\b).*$", re.S)
GAPS = [("withheld", re.compile(r"\[[^\[\]]{0,160}?not declassified[^\[\]]{0,80}?\]|\[(?:text|name|names) deleted\]|\[Identity \d+\]|"
                                r"\[This \w+ has not been declassified[^\[\]]*\]")),
        ("passages", re.compile(r"\[(?:Here follow|Omitted here|Here is omitted|Here (?:the|a) |The remainder|Remainder of)[^\[\]]{0,300}?\]?"))]
WORDS = {"withheld": "words withheld", "passages": "passages omitted"}


def plain(t):
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", t))).strip()
    return re.sub(r"(?<=[a-z]),(?=[A-Z])", ", ", t)            # "Department of State,<i>INR Files"


def parts(t):
    """(heading, body, notes) of a document's HTML: the notes' texts without their numbers."""
    h = re.search(r"<h3[^>]*>(.*?)</h3>", t, re.S)
    head = plain(re.sub(r"<sup.*?</sup>", "", h.group(1), flags=re.S)) if h else ""
    i = t.find('<div class="fns">')
    notes = [plain(re.sub(r'<a class="nb".*?</a>', "", x, flags=re.S))
             for x in re.findall(r"<aside[^>]*>(.*?)</aside>", t[i:] if i >= 0 else "", re.S)]
    body = t[h.end() if h else 0:i if i >= 0 else len(t)]
    return head, plain(re.sub(r"<sup.*?</sup>", "", body, flags=re.S)), notes


HOUSES = re.compile(r"(?:(?<=\. )|(?<=^))(?:DOS|DOD|NARA|WNRC|NDU|CIA|OSD|JCS|USUN|USAMHI|NYFRC|Department of|Central Intelligence|National|Washington National|Naval|Center|Library|Yale|Princeton|Columbia|"
                    r"Eisenhower|Kennedy|Johnson|Truman|Seaborg|U\.S\. Army|Harriman|University|Hoover|Minnesota|Michigan)\b(?=[^.]*(?:Files?|Library|Papers|Records?|RG|Center|CF|INR|Lot|Office|S/S|University|Project))")


def file_of(note):
    """(the file, whether its end was found) from a source note's text."""
    m = re.match(r"\[?Source: ?", note)
    if not m:                                                   # a supplement's: the file after the pages
        m = re.search(r"\b\d+ pp?\.,? (?=[A-Z][A-Za-z.]+)", note)
        if not m:
            return "", False
        f = note[m.end():].strip().rstrip(".]")
        last = [x.start() for x in HOUSES.finditer(note)]         # a summary of the paper may stand between
        if last and not HOUSES.match(f):
            f = note[last[-1]:].strip().rstrip(".]")
        return (f, True) if HOUSES.match(f) else ("", False)
    t = note[m.end():]
    s = re.search(r"\. \d+ pp?\.,? (?=[A-Z])", t)            # a supplement's: what the paper is, then its pages, then the file
    if s and not HOUSES.match(t):
        f = t[s.end():].strip().rstrip(".]")
        return (f, True) if HOUSES.match(f) else ("", False)
    t = re.sub(r"(?<=\d)\.(?=(?:Top Secret|Secret|Confidential|Unclassified|Limited)\b)", ". ", t)
    t = re.sub(r"(?<=Administration) (?=RG \d)", ", ", t)
    t = re.sub(r"(?<=\d),(?=[A-Z])", ", ", re.sub(r"Files:(?=[A-Z])", "Files: ", t))
    t = re.sub(r"(?<=[A-Z\d]) (?=(?:Top Secret|Secret|Confidential|Limited Official Use|Unclassified)[;.])", ". ", t)    # "S VIET Confidential; Priority"
    e = ENDS.search(t)
    f, end = (t[:e.start()], True) if e else (t, not re.search(r"[a-z)]\. [A-Z]", t))
    f = f.strip().rstrip(".")
    g = re.sub(r"(?:[.,;] Official[–-]Informal|\. The \w+ \w+ is)$", "", LEFT.sub("", f).strip().rstrip(".,;"))              # what the rule above leaves of the classification, or of a sentence about the copy
    if len(g) < 8 and (last := [x.start() for x in HOUSES.finditer(t)]):        # "Top Secret. 5 pp. Kennedy Library, ..."
        g = re.split(r"\. \d+ pages? ", t[last[-1]:])[0].strip().rstrip(".]")
    if g != f:
        f, end = g, True
    return f if end or f.count("[") >= f.count("]") and f.count("]") else f.rstrip("]"), end


def heading_only(note, body):
    return len(body) < 200 and bool(re.search(r"\bpages? of (?:source )?text not declassified|not declassified", note))


def frus():
    vols = collections.defaultdict(dict)
    for f in sorted(glob.glob(os.path.join(ROOT, "sources", "frus-text", "*.json.xz"))):
        for k, t in json.load(lzma.open(f))["docs"].items():
            m = re.match(r"frus:(\S+)/(?:d(\d+)|(\w+_d(\d+)))$", k)    # "cr_d28": the supplement numbered by country
            if m:
                vols[m[1]][(m[3] or "").split("_d")[0], int(m[2] or m[4])] = t
    for v in sorted(vols):
        last = (None, "")
        for part, d in sorted(vols[v]):
            head, body, notes = parts(vols[v][part, d])
            name = f"{part}_d{d}" if part else str(d)
            if re.search(r"\bEditorial Note\b", head):
                continue
            sup = "Supp" in v
            src = next((n for n in notes if re.match(r"\[?Source:", n)), notes[0] if sup and notes else "")
            own = re.search(r"\[(Source: (?:[^\[\]]|\[[^\[\]]*\])+?)\]?$", body) if not src else None    # withheld whole: the note is the text
            if own:
                src = own[1]
            f, end = file_of(src) if src else ("", False)
            sure = "" if f and end else "end" if f else "file"
            if re.match(r"Ibid\b", f):
                rest = re.sub(r"^Ibid\.?,? ?", "", f)
                if last[0] == d - 1 and last[1]:
                    chain = last[1].split(", ")
                    if not rest:
                        f = last[1]
                    elif len(chain) <= 2:
                        f = f"{chain[0]}, {rest}"
                    else:
                        f, sure = f"{chain[0]}, {rest}", "ibid"
                else:
                    sure = "ibid"
            last = (d, f if sure != "ibid" else "")
            gaps = [(k, m) for k, rx in GAPS for m in [rx.search(body)] if m] if not sup else []
            if own and "not declassified" in src or heading_only(src, body):
                printed, gap = "heading", "no text printed"
            elif re.search(r"\b(?:Extracts?|Excerpts?)\b", head) or re.search(r"\. (?:Extracts?|Excerpts?)\b" if not sup else r"\b[Ee]xcerpts?\b", src[:900]):
                printed, gap = "extract", "an extract"
            elif gaps:
                printed, gap = "part", "; ".join(WORDS[k] for k, _ in gaps)
            else:
                printed, gap = "whole", ""
            yield [v, name, f, printed, gap, sure]


AAPD_FILE = re.compile(r"^(?:VS-Bd\.|B ?\d+(?: ?\([^)]*\))?,|Stiftung|Willy-Brandt-Archiv|Bundesarchiv|BArch|Nachla[sß]|ACDP|AdsD|Archiv|Politisches Archiv|"
                       r"Ministerbüro,|Büro [A-ZÄÖÜ][a-zäöü]+,|Referat [IVXLBD\\d][^,]*,|Abteilung [IVXLBD\\d][^,]*,|Handakte|Bundeskanzleramt,|Presse- und Informationsamt|MB \\d|PA/?AA|"
                       r"Botschaft [A-Z]\\w+,|AV |ZA \\d|NL )[^„“]{3,110}$")
NOT_FILE = re.compile(r"^\((?:Re[çcg]u|Extrait|Suite|Service|Sous-|Direction|Voir|Traduction|Copie|Urgent|Réservé|Très|Priorité|Secret|"
                      r"[Ff]in|Texte|Projet|Annexe|Exp|Diffusion|Par |Signé|\d+\)|[a-z]\)|\d)")


def close(t):
    """OCR's spaces inside a number or a letterspaced word closed up: "VS-Bd. 3 1 8 A" -> "VS-Bd. 318 A"."""
    t = re.sub(r"(?<=\d) (?=\d)", "", t.replace("Β", "B"))
    t = re.sub(r"\bV ?S ?- ?B ?d ?\.\s?", "VS-Bd. ", t)
    t = re.sub(r"\bB ?d ?\. ?(?=\d)", "Bd. ", t)
    t = re.sub(r"(?<![^\s(])(?:[A-Za-zäöüß] ){3,}[A-Za-zäöüß](?!\S)", lambda m: m[0].replace(" ", ""), t)
    return re.sub(r"\s+", " ", t).strip()


def reading(pat):
    rows = []
    for f in sorted(glob.glob(os.path.join(ROOT, "notes", pat))):
        rows += list(csv.DictReader(open(f, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE))
    return sorted({r["number"]: r for r in rows if r["number"].isdigit() and r["pdf"].isdigit()}.values(),
                  key=lambda r: int(r["number"]))


def placed(rows, pages, find):
    """{number: [(page, file line), ...]}: the file lines between each document's heading and the next one's."""
    out = {}
    heads = []
    for r in rows:
        pg, k = int(r["pdf"]) - 1, r["number"]
        ls = pages[pg].splitlines() if pg < len(pages) else []
        at = next((i for i, x in enumerate(ls) if i > 1 and re.match(rf"^\s*{k}\s*$", x)), None)
        heads.append((pg, at if at is not None else 0))
    for i, r in enumerate(rows):
        a = heads[i]
        b = heads[i + 1] if i + 1 < len(rows) and int(rows[i + 1]["number"]) == int(r["number"]) + 1 else \
            (int(r["pdf"]) + int(r["pages"] or 1) - 1, 0)
        got = []
        for pg in range(a[0], min(b[0], len(pages) - 1) + 1):
            for x, line in find(pages[pg]):
                if (pg, x) > a and (pg < b[0] or b[1] and x < b[1]):
                    got.append(line)
        out[r["number"]] = got
    return out


def notes_at(ls):
    """The line where a page's footnotes begin: a blank line, then "12 Zum Gespräch ..." or "Fortsetzung Fußnote ..."."""
    for i, x in enumerate(ls):
        if i > 1 and not ls[i - 1].strip() and re.match(r"^\s{0,4}(?:\d{1,3} {1,3}[A-ZÄÖÜ„(]|Fortsetzung Fu)", x) and \
                not re.match(r"^\s{0,4}\d{1,2}\. [A-Z]\w+ 19\d\d:", x):
            return i
    return len(ls)


def aapd_lines(page):
    ls = page.splitlines()
    for i, x in enumerate(ls[:notes_at(ls)]):
        y = close(x)
        if len(x) - len(x.lstrip()) < 6 and AAPD_FILE.match(y) and "Aktenkopien" not in y and \
                (i + 1 == len(ls) or not ls[i + 1].strip()) and not re.search(r"\bVgl\.|;|, S\. \d| vom \d", y):
            yield i, y


def ddf_lines(page):
    ls = page.splitlines()
    for i, x in enumerate(ls):
        y = x.strip()
        if len(x) - len(x.lstrip()) < 6 or not y.startswith("("):
            continue
        j = i
        while ")" not in y[-3:] and j + 1 < len(ls) and j < i + 4:
            j += 1
            y = f"{y} {ls[j].strip()}".strip()
        if re.search(r"\)\s?\.?$", y) and not NOT_FILE.match(y) and len(y) < 200:
            yield i, close(y).strip("(). ")


def cut_text(pages, r):
    """Whether the document's own text holds an omission: "[...]" with the number of the note that explains it. A
    quotation cut in a footnote has "[...]" with no number after it."""
    a = int(r["pdf"]) - 1
    return any(re.search(r"\[(?:\. ?\. ?\.|…)\][.,;]? ?\d{1,3}(?![\d.)%])(?! ?\.? ?[A-Z][a-z]+ 19)", p) for p in pages[a:a + int(r["pages"] or 1)])


def others(texts):
    for y in range(1961, 1969):
        f = os.path.join(texts, f"aapd-{y}.txt")
        if not os.path.exists(f):
            print(f"no text: {f}")
            continue
        pages, rows = open(f, encoding="utf-8").read().split("\f"), reading(f"aapd-reading/{y}.tsv")
        got = placed(rows, pages, aapd_lines)
        for r in rows:
            g = got[r["number"]]
            part = cut_text(pages, r)
            yield [f"AAPD {y}", r["number"], g[0].rstrip("*.\uf02a ") if g else "", "part" if part else "whole",
                   "passages omitted" if part else "", "" if g else "file"]
    for y in range(1960, 1966):
        for t in (1, 2):
            f = os.path.join(texts, f"ddf-{y}-{t}.txt")
            if not os.path.exists(f):
                print(f"no text: {f}")
                continue
            pages, rows = open(f, encoding="utf-8").read().split("\f"), reading(f"ddf-reading/{y}-{t}.tsv")
            got = placed(rows, pages, ddf_lines)
            for r in rows:
                g = got[r["number"]]
                part = bool(re.search(r"\(Extraits?\.?\)", r["heading"]))
                yield [f"DDF {y}, {'I' * t}", r["number"], g[-1] if g else "", "extract" if part else "whole",
                       "an extract" if part else "", "" if g else "file"]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--show", type=int, default=0)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--texts", help="the directory of the AAPD's and DDF's texts")
    a = ap.parse_args()
    rows = list(frus())
    if a.texts:
        rows += others(a.texts)
    elif os.path.exists(OUT):
        rows += [[r[c] for c in COLS] for r in csv.DictReader(open(OUT, encoding="utf-8"), delimiter="\t")
                 if not r["volume"].startswith("frus")]
    print(len(rows), collections.Counter(r[3] for r in rows), collections.Counter(r[5] for r in rows))
    random.seed(5)
    for r in random.sample(rows, min(a.show, len(rows))):
        print("  ", " | ".join(r))
    if not a.dry_run:
        with open(OUT, "w", encoding="utf-8", newline="") as fh:
            w = csv.writer(fh, delimiter="\t", lineterminator="\n")
            w.writerow(COLS)
            w.writerows(rows)


if __name__ == "__main__":
    main()
