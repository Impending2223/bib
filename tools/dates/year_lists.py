"""The entries dated by a bare year, a list to each book, for readers to look at again (C6's four steps; the owner,
Dec. 31, 2026, and Jan. 1, 2027, rules/owner-words/; the pilot: notes/book-checks/beschloss-loose-dates-sonnet.md).

    python3 tools/dates/year_lists.py                     the books, with their counts: all years, and 1960
    python3 tools/dates/year_lists.py make DIR CARD...    DIR/CARD.tsv: the book's entries (w. may be left off)
    python3 tools/dates/year_lists.py make DIR CARD --parts N   the same in N lists, by the pages of the book

STYLE
1. In scope: a calendar entry whose `date` is a year and whose `when` is that year and nothing more ("1960"). A
   `when` that bounds it ("1960, by spring"), an `at:` and a span ("1960–61") are out: they were looked at once.
2. An entry goes to the first work its note cites by card, before "Made public:"; one that cites none, to FRUS if it
   cites a document there (its pages are then the volume and document), else to "-". It is listed once.
3. A list's columns: the entry, its year, the pages of the book its note gives, and the dates its line and note
   hold (HINT), which may be another matter's: they are for the reader to weigh, and nothing is dated from them
   here. Few entries could be: of 323 with a date in the line or note, most were the date of a source, not of the act.
4. In the order of the book's pages, then the calendar's. Nothing in the repository is changed.
"""
import argparse
import collections
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

CARD = re.compile(r"\[\[w\.([\w.-]+)\]\]")
FRUS = re.compile(r"\[FRUS ([^\]]+)\]")
MONTH = r"(?:Jan\.|Feb\.|Mar\.|Apr\.|May|June|July|Aug\.|Sept\.|Oct\.|Nov\.|Dec\.)"
HINT = re.compile(rf"(?:(?:[Bb]y|[Bb]efore|[Aa]fter|[Ee]arly|[Mm]id-|[Ll]ate)[ ]?)?\b{MONTH}(?: \d{{1,2}})?(?:, \d{{4}}|(?= \d{{4}}) \d{{4}})?"
                  r"|\b(?:spring|summer|autumn|winter)\b(?: of \d{4})?")
PAGES = re.compile(r"^,? ?((?:pp?\. )?(?:[ivxl]+|\d+)(?:[-–]\d+)?(?:, (?:\d+)(?:[-–]\d+)?(?! [A-Z]))*)")


def bare(e):
    """The entry's year, if it is dated by that alone (STYLE 1)."""
    d = str(e.get("date") or "")
    return d if re.fullmatch(r"\d{4}", d) and str(e.get("when")).strip() == d and not e.get("at") else None


def own(note):
    return re.split(r"Made public:", note or "")[0]


def book(note):
    m = CARD.search(own(note))
    return m.group(1) if m else "FRUS" if FRUS.search(own(note)) else "-"


def pages(note, card):
    out = []
    n = own(note)
    if card == "FRUS":
        return "; ".join(dict.fromkeys(FRUS.findall(n)))
    for m in re.finditer(re.escape(f"[[w.{card}]]"), n):
        p = PAGES.match(n[m.end():])
        if p and p.group(1) not in out:
            out.append(p.group(1))
    return ", ".join(out)


def hints(e):
    text = f"{e.get('c') or ''} {own(e.get('n'))}"
    return "; ".join(dict.fromkeys(m.group(0).strip() for m in HINT.finditer(text)))


def first_page(p):
    m = re.search(r"\d+", p)
    return int(m.group(0)) if m else 0


def lists(entries):
    """{card: [(id, year, pages, hints)]}, in the order of STYLE 4."""
    out = collections.defaultdict(list)
    for e in entries:
        y = bare(e)
        if y:
            b = book(e.get("n"))
            out[b].append((e["id"], y, pages(e.get("n"), b), hints(e)))
    for v in out.values():
        v.sort(key=lambda r: first_page(r[2]))          # stable: the calendar's order within a page
    return out


def parts(rows, n):
    """n lists as even as may be, none breaking a page between two."""
    out, i = [], 0
    for k in range(n, 0, -1):
        j = i + -(-(len(rows) - i) // k)
        while 0 < j < len(rows) and rows[j][2] == rows[j - 1][2]:
            j += 1
        out.append(rows[i:j])
        i = j
    return [x for x in out if x]


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="do")
    m = sub.add_parser("make")
    m.add_argument("dir")
    m.add_argument("cards", nargs="+")
    m.add_argument("--parts", type=int, default=1)
    a = ap.parse_args(argv)
    from tools.bib import store
    L = lists(e for _, e in store.Series(ROOT).lists["cal"].entries())
    if not a.do:
        for b, v in sorted(L.items(), key=lambda x: -len(x[1])):
            print(len(v), sum(r[1] == "1960" for r in v), b, sep="\t")
        print(sum(map(len, L.values())), sum(r[1] == "1960" for v in L.values() for r in v), "in all", sep="\t")
        return 0
    os.makedirs(a.dir, exist_ok=True)
    for c in a.cards:
        c = c.removeprefix("w.")
        if c not in L:
            print(f"{c}: no entry dated by a bare year", file=sys.stderr)
            return 1
        if c == "FRUS":
            L[c].sort(key=lambda r: r[2])
        ps = parts(L[c], a.parts)
        for k, rows in enumerate(ps, 1):
            p = os.path.join(a.dir, f"{c}{'-' + str(k) if len(ps) > 1 else ''}.tsv")
            with open(p, "w", encoding="utf-8") as f:
                f.write(f"entry\tyear\t{'documents' if c == 'FRUS' else f'pages of w.{c}'} it cites\tdates in its line and note\n")
                f.writelines("\t".join(r) + "\n" for r in rows)
            print(p, len(rows))
    return 0


if __name__ == "__main__":
    sys.exit(main())
