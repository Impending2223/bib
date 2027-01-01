"""The sources that no sentence of their line is tied to (./bib claims untied), laid out for a reader to tie cheaply, and the
reader's answers made a patch. The owner's and the queue's order, Jan. 1, 2027: the reader only says which sentence each source
bears.

    python3 tools/claims/tie_book.py sheet --out DIR [--size 60000]               every such source, from the notes' words
    python3 tools/claims/tie_book.py sheet --card CARD --pages DIR --out DIR      one book's, from its pages' text
    python3 tools/claims/tie_book.py patch --out DIR --name NAME [--sheets 1-20] [--check]

STYLE
 1. sheet: the entries in the calendar's order, whole entries to a file (sheet-1.txt ...) until it holds `--size` characters. An
    entry: its id and when, its line by its units (claims.py, STYLE 1) with their letters; then its sources, numbered through,
    each with what the note's item says after the page (its parentheses). With --pages, the text of the page instead: DIR
    holds one text a printed page (123.txt), from OCR or the copy's own text layer, and of a chronology in Chinese (a page
    whose paragraphs open on a month and day) only the entry's day is given, with the paragraph before it where the page
    opens in its middle; the whole page where no paragraph is of that day. index.json keeps each number's entry, source and
    the line's hash. A source whose item has no parenthesis is not given: it goes in left.tsv as `bare`.
 2. The reader writes answers-N.tsv: number, units ("A", "A, C", "B-D", "all"; `place`, `date` or `time` for a fact with no
    words in the line; `none`: it bears nothing in the line; `look`: what is given does not settle it), and a third column
    for `none` and `look` (why, a few words) or where the note plainly says another fact than a unit ("B: Mao presides":
    the unit, a colon, the other fact; two, a semicolon between), which becomes a variant.
 3. patch: a `src` op for each run of units, by the units' words (cuts.py, STYLE 9), or `all`; a `variant` op for the third
    column, unless the entry has a variant by that work at that unit. It stops, naming the sheet and the number, at a number
    missing, twice or not the sheet's, a unit the line has not, or a line changed since the sheet. A `look` whose note only
    numbers the document ("Dok. 390", "doc. 261, Malin's notes"; NUMBER) sets no limit, so the source is for the whole line
    (notes/guide/reading.md; the queue, Jan. 1, 2027); numbered.tsv lists them. `none`, `look` and `bare` stay as they are and are
    listed in left.tsv by source (source, entry, which, why, what the note says). --check: the checks and counts.
"""
import argparse
import json
import os
import re
import sys

import yaml

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bib import claims, store  # noqa: E402

# a parenthesis that only numbers the document: its number in the volume, its file in the archive, whose notes it is
NUMBER = re.compile(r"(?:[IVXL]+, )?(?:Dok\.|[Dd]oc\.|Document|[Nn]o\.) \d+[a-z]?(?:, Protocol \d+)?(?:, item \d+)?"
                    r"(?:, Malin's notes)?(?:; (?:RGANI|RGASPI), f\. [\d, opdl.–]+)?")
DAY = re.compile(r"^\s*(?:(\d{1,2})\s*月\s*(?:(\d{1,2})\s*日)?|(同日|△|本月|[春夏秋冬]))")


def rows(series, card=None):
    """[(entry, row without its `: ?`, the note's item)] of the sources tied to nothing, in the calendar's order."""
    out = []
    for lst in series.lists.values():
        if lst.kind != "calendar":
            continue
        for _, e in lst.entries():
            if "when" not in e:
                continue
            loose = claims.untied(e)
            if loose:
                items = {r[0]: r[6] for r in claims.resolve(e)}
                out += [(e, r[:-3], items.get(r) or "") for r in loose if not card or r.startswith(card + " ")]
    return sorted(out, key=lambda x: str(x[0].get("date")))


def says(item):
    """What a note's item says of its source: its parentheses, the work and its page left off; empty where it has none."""
    return "; ".join(x for _, x in claims._top_parens(claims.LINK.sub(r"\1", item)))


def span(pin):
    m = re.search(r"(\d+)(?:–(\d+))?$", pin)
    a = int(m.group(1))
    return list(range(a, int(str(a)[:-len(m.group(2))] + m.group(2)) + 1)) if m.group(2) else [a]


def paragraphs(text):
    """[((month, day) or None, text)]: a page of a chronology at the lines that open on a date; what has none goes with the one before."""
    out = [(None, [])]
    for line in text.split("\n"):
        line = re.sub(r"(?<=[^\x00-\x7f]) +| +(?=[^\x00-\x7f])", "", line.strip())
        m = DAY.match(line)
        if m:
            at = (int(m.group(1)), int(m.group(2) or 0)) if m.group(1) else out[-1][0]
            out.append((at, []))
        if line:
            out[-1][1].append(line)
    return [(a, "".join(x)) for a, x in out if x]


def given(texts, e):
    """The text for an entry: its day's paragraphs of the pages, or the pages whole."""
    d = [int(x) for x in str(e.get("date") or "").split("-")[1:]]
    last = re.search(r"–(?:[A-Z][a-z]+\.? )?(\d+)$", str(e.get("when")))
    end = int(last.group(1)) if last and len(d) == 2 and int(last.group(1)) > d[1] else (d[1] if len(d) == 2 else 0)
    out, hit = [], False
    for i, t in enumerate(texts):
        for at, p in paragraphs(t):
            if at is None and (i or len(d) < 2):
                out.append(p)
            elif at and len(d) == 2 and at[0] == d[0] and (d[1] <= at[1] <= end):
                out.append(p)
                hit = True
    return "\n".join(out) if hit else "\n".join(p for t in texts for _, p in paragraphs(t))


def units(e):
    return claims.units(str(e["c"]))


def text_of(a, e, row, item):
    """What the sheet gives of a source: the note's words, or its page's."""
    if not a.pages:
        return says(item)
    texts = []
    for p in span(row):
        f = os.path.join(a.pages, f"{p}.txt")
        texts.append(open(f, encoding="utf-8").read() if os.path.exists(f) else "")
    return given(texts, e)


def sheets(a):
    got = rows(store.Series(), a.card)
    os.makedirs(a.out, exist_ok=True)
    index, bare, files, sheet, size, n, last = {}, [], [], [], 0, 0, None
    for e, row, item in got:
        text = text_of(a, e, row, item)
        if not text:
            bare.append([e["id"], row])
            continue
        if e["id"] != last:
            if size > a.size:
                files.append(sheet)
                sheet, size = [], 0
            sheet.append(f"== {e['id']} | {e['when']}")
            sheet += [f"  {x}. {u}" for x, u in zip(claims.letters(len(units(e))), units(e))]
            size += len(e["c"]) + 60
            last = e["id"]
        n += 1
        index[n] = {"sheet": len(files) + 1, "id": e["id"], "row": row, "c": claims.chash(e["c"]), "says": text}
        sheet.append(f"  #{n} {row}: {text}")
        size += len(sheet[-1])
    files.append(sheet)
    for k, x in enumerate(files, 1):
        open(os.path.join(a.out, f"sheet-{k}.txt"), "w", encoding="utf-8").write("\n".join(x) + "\n")
    json.dump({"sources": index, "bare": bare}, open(os.path.join(a.out, "index.json"), "w", encoding="utf-8"), ensure_ascii=False)
    print(len(files), "sheets,", n, "sources,", len(bare), "with nothing said of them")


def answers(a, index):
    """{number: (units, third column)} of the sheets asked for, each number of each sheet once; stops at a fault."""
    lo, _, hi = (a.sheets or f"1-{max(x['sheet'] for x in index.values())}").partition("-")
    out = {}
    for k in range(int(lo), int(hi or lo) + 1):
        want = {n for n, x in index.items() if x["sheet"] == k}
        for line in open(os.path.join(a.out, f"answers-{k}.tsv"), encoding="utf-8"):
            p = [x.strip() for x in line.rstrip("\n").split("\t")] + ["", ""]
            n = p[0].lstrip("#")
            if not n.isdigit():
                continue
            if n not in want or n in out:
                sys.exit(f"sheet {k}: #{n} {'twice' if n in out else 'is not on the sheet'}")
            out[n] = (p[1], p[2])
        if want - set(out):
            sys.exit(f"sheet {k}: unanswered: {', '.join(sorted(want - set(out), key=int))}")
    return out


def letters_of(spec, n):
    """The places of the units a reader named, or None where one is not the line's."""
    if spec == "all":
        return list(range(n))
    got = claims.parse_units(re.sub(r"\s*,\s*", ", ", spec), n)
    at = sorted(claims.LETTERS.index(x) if x in claims.LETTERS else n for x in got or ["?"])
    return at if at[-1] < n else None


def runs(at):
    out = [[at[0]]]
    for x in at[1:]:
        out[-1].append(x) if x == out[-1][-1] + 1 else out.append([x])
    return out


def ops_for(e, x, spec, why):
    """The ops of one answer, or a fault in words."""
    us, row = units(e), x["row"]
    if claims.chash(e["c"]) != x["c"]:
        return "the line has changed since the sheet"
    if spec in claims.FIELDS:
        return [{"src": {"id": e["id"], "row": row, "on": spec}}]
    at = letters_of(spec, len(us))
    if at is None:
        return f"{spec!r} names no unit of the line"
    out = [{"src": {"id": e["id"], "rows": [f"{row}: all"]}}] if len(at) == len(us) else \
        [{"src": {"id": e["id"], "row": row, "on": " ".join(us[i] for i in r)}} for r in runs(at)]
    kind, key, pin = (claims.parse_row(row + ": ?") or (None,) * 3)[:3]
    if kind != "card" or any(v.get("witness") == key for v in e.get("variants") or []):
        return out
    for part in re.split(r"; (?=[A-Z]{1,2}: )", why):
        m = re.match(r"([A-Z]{1,2}): (.+)", part)
        u = letters_of(m.group(1), len(us)) if m else None
        if m and not u:
            return f"{m.group(1)!r} names no unit of the line"
        if m:
            out.append({"variant": {"id": e["id"], "on": us[u[0]], "witness": key, "reads": m.group(2), **({"at": pin} if pin else {})}})
    return out


def patch(a):
    d = json.load(open(os.path.join(a.out, "index.json"), encoding="utf-8"))
    index, series = d["sources"], store.Series()
    ops, left, tally, faults, numbered = [], [[r, i, "bare", "", ""] for i, r in d["bare"]], {}, [], []
    for n, (spec, why) in answers(a, index).items():
        x = index[n]
        if spec == "look" and NUMBER.fullmatch(x["says"]):
            spec, why = "all", ""
            numbered.append([x["row"], x["id"], x["says"]])
        if spec in claims.FIELDS and not claims.has_field(series.get(x["id"])[2], spec):
            spec, why = "look", f"gives the {spec}, which the entry has no field for"
        if spec in ("none", "look"):
            left.append([x["row"], x["id"], spec, why, x["says"]])
            kind = spec
        else:
            got = ops_for(series.get(x["id"])[2], x, spec, why)
            if isinstance(got, str):
                faults.append(f"sheet {x['sheet']}: #{n}: {got}")
                continue
            ops += got
            kind = "whole line" if "rows" in got[0]["src"] else "a field" if spec in claims.FIELDS else "sentences"
            tally["variants"] = tally.get("variants", 0) + sum("variant" in o for o in got)
        tally[kind] = tally.get(kind, 0) + 1
    print(tally, "bare:", len(d["bare"]))
    if faults:
        sys.exit("\n".join(faults))
    for name, rows_ in (("left", left), ("numbered", numbered)):
        with open(os.path.join(a.out, name + ".tsv"), "w", encoding="utf-8") as f:
            f.writelines("\t".join(x) + "\n" for x in sorted(rows_))
    if not a.check:
        p = os.path.join(store.ROOT, "inbox", a.name + ".yaml")
        with open(p, "w", encoding="utf-8") as f:
            yaml.safe_dump({"patch": re.sub(r"^\d{4}-\d\d-\d\d-", "", a.name), "by": a.by, "ops": ops}, f,
                           allow_unicode=True, sort_keys=False, width=10 ** 6)
        print(p, len(ops), "ops")


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    s = p.add_subparsers(dest="do", required=True)
    q = s.add_parser("sheet")
    q.add_argument("--card")
    q.add_argument("--pages")
    q.add_argument("--out", required=True)
    q.add_argument("--size", type=int, default=60000)
    q = s.add_parser("patch")
    q.add_argument("--out", required=True)
    q.add_argument("--name", required=True)
    q.add_argument("--by", default="tools/claims/tie_book.py", help="the readers and their sheets' numbers (S12)")
    q.add_argument("--sheets", help="1-20; all, where none")
    q.add_argument("--check", action="store_true")
    a = p.parse_args()
    (sheets if a.do == "sheet" else patch)(a)


if __name__ == "__main__":
    main()
