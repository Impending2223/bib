"""Entries whose `when` is a year alone, or a month alone with a word of time in the line, placed from their own words, from what must come before or after them, from
what stands on the same page of their source, and from the date of a report (C6; the owner, Jan. 1, 2027, in
rules/owner-words/2026-12.md, "loosely dated entries, by their own words, by necessity, by their sources").

    python3 tools/dates/place_sheets.py                          counts
    python3 tools/dates/place_sheets.py make DIR [--year 1960] [--size 110] [--months]    DIR/place-NN.txt
    python3 tools/dates/place_sheets.py apply ANSWERS... [--write] [--left FILE]

For the reader of a sheet
1. The aim is the PLACE in the calendar, not the exact day: a part of the year, or "after", "before", "by" or "during"
   something dated. Each entry of the sheet gives its line (LINE), its note (NOTE), the words of the line that may
   date it (WORDS), dated entries of the same year on the same page or record (NEAR; "next" is the page beside it), and
   the latest source of the same year the note names (SOURCE).
2. Ask, in this order: (a) does the line or the note say when, in words ("By spring, ...", "In the fall", "Early in
   1962")? A word may date something else ("after the summer of 1956"): then it is no answer. (b) What must already have
   happened for the line to be true, and what can't have yet? "With the civil-rights law passed": after May 6, 1960. A
   nominee, a President, a candidate, a minister named by the office; a law, a crisis, a visit or a death the line takes
   as done. Use a date the sheet gives or `./bib find` shows. One you merely remember may place an entry
   in a month or a part of the year, never on a day, and "check the month" then goes among the links. (c) Does a NEAR entry bound it: is it
   plainly part of the same matter, just before, just after? Merely standing on the same page is no bound. (d) Does one
   source of SOURCE's date, written at the time, tell the whole line as done? Then "by" that date. Not where the source
   looks forward, tells it for the whole year or as a standing condition, or bears only one sentence.
3. One answer to an entry, in the sheet's order, a line of five fields with tabs between:
       id   when   at   links   why
   when: the new wording, opening with the year: "1960, early"; "1960, spring"; "1960, late"; "1960, by spring";
         "1960, after May 6"; "1960, before Nov. 8"; "1960, by Sept. 8"; "1960, May–July"; "1960, the campaign"; or a
         month or day where the sheet plainly gives it ("May 17"; "July"; "July, late"). "=" if it stays as it is.
         "book" if the line or note shows that the page would settle it, and nothing here does.
   at:   only where the wording does not give the place by itself: "before 1960-09-08", "after 1960-05-06", "before
         1960-09" (a month's heading). These give it by themselves: early, mid-, late; a season; before or after a
         month or a day. Leave it empty then. "By Sept. 8" needs "before 1960-09-09".
   links: "follows ID" where the entry necessarily comes after that one (never merely on the same subject); "double ID"
         where that one tells the same act; "split" and where, if a sentence belongs to another time than the rest;
         "check the month" where the date is remembered, not shown (the note then says "Check: the month.").
         Several are parted by "; ". Else empty.
   why:  the words or the fact that show it, in under fifteen words.
   An entry dated to a month (its head line gives the month): the same questions, within the month. when: "May, early"; "May,
         mid-month"; "May, late"; "May, after the 6th"; "May, before the 20th"; "May, by the 19th" (at: before 1960-05-20);
         or the day ("May 17") where the line, the note or a dated entry of the same act shows it; or another month, where
         the line plainly tells it. "=" is the common answer: most words of time in these lines date something else.
4. Don't open the book, and don't hunt for a day. Don't guess: a place no word or fact supports is "=".

STYLE
5. In scope: `date` a year, `when` that year alone, no `at:`; with --months, `date` a month, `when` that month alone,
   no `at:`, and a word in the line that could bound it (BOUNDS). An entry a reader has answered already, from its page or
   from a sheet (notes/book-checks/year-lists/ and its places/), is out.
6. NEAR: the same card (and volume) and page, or FRUS document, or record after "To check:", in an entry of the same year dated to a day or a
   month; the next page if none shares the page; at most four. Serials are left out: a page of a newspaper binds nothing.
7. apply sets `when`, `date`, `at` and `follows` only, and moves an entry given a month or a day to that month's
   section (the id stays). A double, a split and a "book" go to --left; an entry told elsewhere in full ("double") is
   not moved first. It refuses a wording that check would.
"""
import argparse
import collections
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from tools.bib import loose  # noqa: E402
from tools.dates.year_lists import MONTH, bare, own  # noqa: E402

MN = {m: i for i, m in enumerate("Jan. Feb. Mar. Apr. May June July Aug. Sept. Oct. Nov. Dec.".split(), 1)}
SERIAL = ("cq-weekly-report", "renmin-ribao", "cankao-xiaoxi", "keesings-contemporary-archives", "new-york-times")
WORDS = re.compile(r"\b(?:after|before|during|by|between|early|late|later|mid-\w*|since|until|once|when|following|soon|"
                   rf"end of|spring|summer|autumn|fall|winter|now|having|{MONTH[3:-1]})(?![\w])[^.;]{{0,45}}", re.I)
BOUNDS = re.compile(r"\b(?:after|before|during|between|early|late|later in|mid-\w*|(?:at|by|toward) the end of|end of|"
                    rf"following|soon|once|until|by (?:the |mid|early|late|{MONTH[3:-1]}))(?![\w])", re.I)
PAGE = re.compile(r"^,? ?(?:(?P<vol>[IVX]+), )?(?:pp?\. )?(?P<pages>\d+(?:[-–]\d+)?(?: n\.)?(?:, \d+(?:[-–]\d+)?(?! [A-Z]))*)")
DATED = re.compile(rf"({MONTH}) (\d{{1,2}}), (19[67]\d)")
CARD = re.compile(r"\[\[w\.([\w.-]+)\]\]")
FRUS = re.compile(r"\[FRUS ([^\]]+?doc\. \d+)\]")
RECORD = re.compile(r"To check: (.+?)(?: Names:| Check:|$)")


def span(p):
    a, _, b = p.replace("-", "–").partition("–")
    a = int(a)
    b = int(str(a)[: len(str(a)) - len(b)] + b) if b else a
    return range(a, min(b, a + 12) + 1)


def keys(note):
    """{(source, page)} an entry's note rests on, and its records."""
    out, n = set(), own(note)
    for m in CARD.finditer(n):
        if m.group(1) in SERIAL:
            continue
        p = PAGE.match(n[m.end():])
        if p:
            for x in re.findall(r"\d+(?:[-–]\d+)?", p.group("pages")):
                out |= {(f"{m.group(1)} {p.group('vol') or ''}".strip(), q) for q in span(x)}
    out |= {("FRUS " + f, 0) for f in FRUS.findall(n)}
    for r in RECORD.findall(n):
        for x in re.sub(r"\(cited by[^)]*\)", "", r).split("; "):
            x = re.sub(r"\W+", " ", x).strip().lower()
            if len(x) > 30 and re.search(r"\d", x):
                out.add(("record " + x, 0))
    return out


def source(e):
    """The latest dated source of the entry's own year its note names, with the words before the date."""
    n, y, best = own(e.get("n")), str(e["date"])[:4], None
    for m in DATED.finditer(n):
        if m.group(3) == y:
            k = (MN[m.group(1)], int(m.group(2)))
            if not best or k >= best[0]:
                best = (k, n[max(0, m.start() - 60):m.end()].lstrip())
    return best[1] if best else ""


def brief(e, n=110):
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", e.get("c") or "")
    return t if len(t) <= n else t[:n].rsplit(" ", 1)[0] + " ..."


def near(entries):
    """A function: an entry's dated neighbours, as lines (STYLE 6)."""
    at = collections.defaultdict(list)
    for e in entries:
        d = str(e.get("date") or "")
        if len(d) > 4:
            for k in keys(e.get("n")):
                at[(d[:4],) + k].append(e)

    def of(e):
        y, seen, out = str(e["date"])[:4], {e["id"]}, []
        mon = int(str(e["date"])[5:7] or 0)                   # a month's neighbours: of it, or of the one beside it
        ks = sorted(keys(e.get("n")))
        for tag, step in (("", (0,)), ("next ", (-1, 1))):
            for s, p in ks:
                for d in step:
                    for x in at.get((y, s, p + d), []):
                        if x["id"] not in seen and (p or not d) and (not mon or abs(int(str(x["date"])[5:7]) - mon) <= 1):
                            seen.add(x["id"])
                            out.append(f"{tag}{x['id']} ({x.get('when')}): {brief(x)}")
            if out:
                break
        return out[:4]
    return of


def sheet(e, of):
    note = own(e.get("n")).strip()
    note = re.sub(r"\]\(http[^)]*\)", "]", note)
    head = f"## {e['id']}" + (f"  ({e['when']} {e['date'][:4]})" if len(str(e["date"])) > 4 else "")
    L = [head, "LINE " + re.sub(r"\]\(http[^)]*\)", "]", e.get("c") or ""), "NOTE " + (note if len(note) < 700 else note[:700] + " ...")]
    w = [m.group(0).strip() for m in WORDS.finditer(e.get("c") or "")]
    L += ["WORDS " + " | ".join(w)] if w else []
    L += ["NEAR " + x for x in of(e)]
    L += ["SOURCE " + source(e)] if source(e) else []
    return "\n".join(re.sub(r"\s+", " ", x) for x in L) + "\n"


def done():
    """The ids a reader has answered already, from the page or from a sheet (STYLE 5)."""
    out = set()
    for f in glob.glob(os.path.join(ROOT, "notes", "book-checks", "year-lists", "**", "*.tsv"), recursive=True):
        out |= {x.split("\t")[0] for x in open(f, encoding="utf-8")}
    return out


def within(y, years):
    if not years:
        return True
    lo, _, hi = years.partition("-")
    return lo <= y <= (hi or lo)


def month(e):
    """The entry's year, if it is dated by a month alone and its line has a word that could bound it (STYLE 5)."""
    d = str(e.get("date") or "")
    ok = re.fullmatch(r"\d{4}-\d\d", d) and re.fullmatch(MONTH, str(e.get("when")).strip()) and not e.get("at")
    return d[:4] if ok and BOUNDS.search(e.get("c") or "") else None


def parse(line):
    f = (line.rstrip("\n").split("\t") + [""] * 5)[:5]
    return [x.strip() for x in f]


def place(e, when, at):
    """(when, date, at) of an answer, or a ValueError (STYLE 7)."""
    y = str(e["date"])[:4]
    d = y
    when = re.sub(rf"^{y}, (?=(?:{MONTH})(?: \\d{{1,2}})?$)", "", when)          # "1962, Nov." is "Nov."
    m = re.match(rf"({MONTH})(?: (\d{{1,2}}))?", when)
    if m:
        d = f"{y}-{MN[m.group(1)]:02d}" + (f"-{int(m.group(2)):02d}" if m.group(2) else "")
    elif not re.match(rf"{y}, \S", when):
        raise ValueError(f"{e['id']}: when {when!r}: the year and a part of it, or a month")
    new = {k: v for k, v in e.items() if k != "at"} | {"when": when, "date": d}
    given = loose.at_for(new)
    at = given or at
    if at:
        new["at"] = at
        bad = loose.at_problems(new)
        if bad:
            raise ValueError(f"{e['id']}: {bad[0]}")
    elif len(d) < 10 and not (len(d) == 7 and "," not in when):
        raise ValueError(f"{e['id']}: when {when!r} gives no place: it needs an at")
    return when, d, at


def apply(by, answers):
    """({id: changes}, [(id, what is left)], errors)."""
    sets, left, bad = {}, [], []
    for i, when, at, links, why in answers:
        if i not in by:
            bad.append(f"{i}: no such entry")
            continue
        e, ch = by[i], {}
        try:
            if when == "book":
                left.append((i, "book", why))
            elif when != "=":
                w, d, a = place(e, when, at)
                if len(d) > 4 and "double " in links:
                    left.append((i, f"move {w} {d} {a}".strip(), why))
                else:
                    ch = {"when": w, "at": a} | ({"date": d} if len(d) > 4 else {})
            for x in filter(None, (x.strip() for x in links.split(";"))):
                f = re.match(r"follows (cal\.\S+)$", x)
                if f and e.get("part_of") and by.get(f.group(1), {}).get("part_of") != e["part_of"]:
                    left.append((i, x + " (a part follows only its siblings)", why))
                elif f and f.group(1) in by and f.group(1) != i:
                    ch["follows"] = f.group(1)
                elif re.match(r"check the (month|part of the year)$", x):
                    ch["check"] = x[6:]
                elif x.startswith(("double ", "split")):
                    left.append((i, x, why))
                else:
                    bad.append(f"{i}: link {x!r}")
        except ValueError as x:
            bad.append(str(x))
            continue
        if ch:
            sets[i] = ch
    return sets, left, bad


def with_parts(by, sets):
    """A part is of its whole's date (./bib check): a whole given a day or a month takes its parts with it."""
    for i, e in by.items():
        w = e.get("part_of")
        if w in sets and "date" in sets[w] and str(e.get("date")) == str(by[w].get("date")):
            sets[i] = {k: v for k, v in sets.get(i, {}).items() if k not in ("when", "date", "at")} | {
                k: sets[w][k] for k in ("when", "date", "at") if k in sets[w]}
    for i in [i for i, ch in sets.items() if "date" in ch and by[i].get("part_of") in by]:
        w = by[i]["part_of"]
        if str(sets.get(w, {}).get("date") or by[w].get("date")) != sets[i]["date"]:
            sets[i] = {k: v for k, v in sets[i].items() if k not in ("when", "date", "at")}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="do")
    m = sub.add_parser("make")
    m.add_argument("dir")
    m.add_argument("--year", help="1961, or 1961-1964")
    m.add_argument("--size", type=int, default=110)
    m.add_argument("--months", action="store_true", help="the entries dated by a month alone")
    p = sub.add_parser("apply")
    p.add_argument("answers", nargs="+")
    p.add_argument("--write", action="store_true")
    p.add_argument("--left")
    a = ap.parse_args(argv)
    from tools.bib import merge, store
    s = store.Series(ROOT)
    cal = list(s.lists["cal"].entries())
    if a.do == "apply":
        where = {e["id"]: sec for sec, e in cal}
        by = {e["id"]: e for _, e in cal}
        rows = [parse(x) for f in a.answers for x in open(f, encoding="utf-8") if x.strip()]
        sets, left, bad = apply(by, rows)
        print(f"{len(rows)} answers: {len(sets)} changed, {len(left)} left over, {len(bad)} refused")
        print("\n".join(bad))
        if a.left:
            with open(a.left, "w", encoding="utf-8") as f:
                f.writelines("\t".join(x) + "\n" for x in left)
        if a.write:
            with_parts(by, sets)
            for i, ch in sets.items():
                e = by[i]
                want = ch.pop("check", None)
                if want and not re.search(rf"Check: [^.]*\b{want}\b", e.get("n") or ""):
                    e["n"] = f"{e.get('n') or ''} Check: {want}.".strip()
                for k, v in ch.items():
                    if k == "follows":
                        v = list(dict.fromkeys(store.as_list(e.get("follows")) + [v]))
                    if v:
                        e[k] = v
            secs = {id(where[i]): where[i] for i in sets}
            for i in (i for i, ch in sets.items() if "date" in ch):
                dest = merge.section_for_date(s.lists["cal"], by[i]["date"])
                if dest is None:                  # past the calendar's last month: it stays under its year (1970)
                    d = by[i]["date"]
                    by[i].update(date=d[:4], when=f"{d[:4]}, {by[i]['when']}", at=f"before {d[:7]}")
                    continue
                where[i].entries.remove(by[i])
                dest.entries.insert(merge.auto_position(dest, by[i]), by[i])
                secs[id(dest)] = dest
            for sec in secs.values():
                s.save_section(sec)
        return 1 if bad else 0
    skip = done()
    scope = month if getattr(a, "months", None) else bare
    todo = [e for _, e in cal if scope(e) and e["id"] not in skip and within(scope(e), getattr(a, "year", None))]
    of = near([e for _, e in cal])
    if not a.do:
        c = collections.Counter()
        for e in todo:
            c["in all"] += 1
            c["a word in the line"] += bool(WORDS.search(e.get("c") or ""))
            c["a dated neighbour"] += bool(of(e))
            c["a source of the year"] += bool(source(e))
        print("\n".join(f"{n}\t{k}" for k, n in c.items()))
        return 0
    os.makedirs(a.dir, exist_ok=True)
    todo.sort(key=lambda e: (str(e["date"]), e.get("thread") or ""))
    n = -(-len(todo) // a.size)
    for k in range(n):
        part = todo[len(todo) * k // n:len(todo) * (k + 1) // n]
        p = os.path.join(a.dir, f"place-{k + 1:02d}.txt")
        with open(p, "w", encoding="utf-8") as f:
            f.write("\n".join(sheet(e, of) for e in part))
        print(p, len(part), os.path.getsize(p))
    return 0


if __name__ == "__main__":
    sys.exit(main())
