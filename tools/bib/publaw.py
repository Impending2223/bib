"""Public laws: the page of the Statutes at Large, and the United States Code as it then stood (sources/public-laws.json,
made by tools/statutes/make_laws.py from govinfo's volume records and the Code's Table III).

STYLE (the owner, Dec. 23, 2026: "a script that identifies PLs and appends and links their U.S. Stat. pincites and
then-current U.S. Code pincites (positive law or otherwise)")
 1. The Statutes: "[74 Stat. 196](…)", the page the act begins on, linked to the act's own file on govinfo; where the text
    names a section ("§ 12", "sec. 601 of"), the section's page after it: "[84 Stat. 2053, 2055](…)", linked to that page.
 2. The Code: "[15 U.S.C. §§ 636, 671 (1958 Supp. II)](…)", in the edition or supplement that first printed the law: the
    1958 edition holds the laws of 1958, its Supplements I-V those of 1959-63; the 1964 edition those of 1964, its
    Supplements those of 1965-69; the 1970 edition those of 1970, and on. An act signed in the first two weeks of
    January is of the session before and goes with its year (the Environmental Policy Act, Jan. 1, 1970: 1964 Supp. V). Each supplement is cumulative. A title is cited
    alike whether or not it had been enacted as positive law. Linked to the Library of Congress's scan of the chapter,
    or unlinked where the Library has none of that chapter in that printing but has it in a later one of the edition or
    in the next edition.
 3. Table III is today's. A section since moved is put back by the Law Revision Counsel's charts; one that no chapter of
    the edition of the day holds, by the Library's index, is left out and reported (`gone`), never cited on trust. The
    appendices of titles (50 App.) are not in the index: cited, unlinked.
 4. Which sections: those the act's own sections went to, by the Library's chapters. A run of new sections, one following
    another, is given by its ends ("42 U.S.C. §§ 2000a–2000h-6"), with up to two stray sections of the chapter before
    or after it; else up to three sections are listed (six where the act touched one chapter alone). Past three groups,
    only the runs are given, up to three, each at least a sixth of what the act touched, and the rest are "scattered sections of 5 and 28 U.S.C."; an act that only
    amends, here and there, as a tax act does, is scattered sections altogether. A note under a section ("§ 1101 note")
    is given only where the act has nothing else. The edition is given once, at the end.
 5. An act since rewritten whole (the Elementary and Secondary Education Act) stands in Table III by its present text
    alone: its `code` is null in the data, it has no Code cite, and the script names it (rewritten()). One rewritten in
    part (`thin`: the Higher Education Act) is cited by the whole chapter, as the Library's index bounds it, where the
    chapter first appears in that printing of the Code; where it made no new chapter, it has no cite and is named. So
    too one more than a quarter of whose sections the edition of the day does not hold (the Clean Air Amendments).
 6. An act with no row (an appropriation, a private concern, land) has no Code cite: it was not codified.
 7. In the calendar a law is cited at the end of the nearest footnote, in a sentence of its own, led by the line's own
    words for it (the owner, Dec. 31, 2026; notes/guide/statutes.md): "PL 480": Pub. L. No. 83-480, [68 Stat. 454](…)
    (1954) (codified at …). The line holds the words alone. The entry's `us_laws` field says which law they name, {number:
    words} ("83-480: PL 480"), written by tools/statutes/cite_laws.py, never by a reader; the cite is made here, whole
    each time, so nothing about it is stored. named() finds the words in the line; footnotes.py (STYLE 15) places the
    sentence, and where the note is one block with_laws() puts it after the sources. The year is the law's own. Laws that
    share the line's words (a run, "P.L. 88-138 to 88-147", whose matters the line does not give) share the sentence, each
    with its own cite (the owner, Jan. 1, 2027).
 8. A cite looked up by hand in the edition of the day (sources/public-laws-hand.yaml) stands in place of the script's,
    where no section is named.
"""
import json
import os
import re

from . import store

_D = {}
# STYLE 9. A law before 1958 (the owner, Dec. 29, 2026, on "PL 480"; Jan. 1, 2027: "a bigger register of all of them"): the
#    register goes back to 1935. Table III has no page for so early a law, so its sections are read in the source notes of
#    the 1958 edition and stand as `rows` in sources/public-laws-hand.yaml. BARE: a number with no Congress, which names
#    this law and no other.
BARE = {"480": "83-480", "815": "81-815", "874": "81-874", "280": "83-280"}
SEC = re.compile(r"(\d+)([a-z]*)((?:-\d+)?)([a-z]*)")


def data():
    if not _D:
        p = os.path.join(store.ROOT, "sources", "public-laws.json")
        _D.update(json.load(open(p, encoding="utf-8")) if os.path.exists(p) else {"laws": {}, "code": {}, "moved": {}})
        p = os.path.join(store.ROOT, "sources", "public-laws-hand.yaml")
        byhand = (store.load_yaml(p) or {}) if os.path.exists(p) else {}
        _D["hand"] = {k: v["code"] for k, v in byhand.items() if v.get("code")}
        _D["code"] = {**_D["code"], **{k: v["rows"] for k, v in byhand.items() if v.get("rows")}}
        _D["at"] = {}
        for n, a in _D["laws"].items():
            _D["at"].setdefault((a[1], a[2]), []).append(n)
    return _D


def at(vol, page, url=""):
    """The law beginning on a page: the one whose file the link names, or the only one there."""
    ns = data()["at"].get((int(vol), int(page)), [])
    hit = [n for n in ns if data()["laws"][n][4] + ".pdf" in url]
    return hit[0] if hit else ns[0] if len(ns) == 1 else None


def key(s):
    """A section's place in the Code's order: 2000a-4 after 2000a, 2349aa after 2349z."""
    m = SEC.match(str(s))
    return (int(m[1]), len(m[2]), m[2], int(m[3][1:] or 0) if m[3] else 0, m[4]) if m else (0, 0, "", 0, "")


def edition(day):
    """(edition, supplement) that first printed a law approved that day (STYLE 2)."""
    y = int(day[:4]) - (day[5:] <= "01-14")
    base = 1958 if y < 1964 else 1964 if y < 1970 else 1970
    return str(base), max(0, y - base)


def label(ed, supp):
    return f"({ed}{' Supp. ' + ('I II III IV V VI'.split()[supp - 1]) if supp else ''})"


_BY = {}


def chapter(title, sec, ed, supp):
    """The Library's item holding the section in that edition, the narrowest."""
    from .executive import usc_index
    if not _BY:
        for e, its in usc_index().items():
            for i in its:
                _BY.setdefault((e, i["supp"], str(i["title"])), []).append((key(i["from"]), key(i["to"]), i))
    k = key(sec)
    hits = [(b[0] - a[0], n, i) for n, (a, b, i) in enumerate(_BY.get((ed, supp, str(title)), []))
            if a <= k and (k <= b or k[:3] == b[:3])]
    return min(hits, key=lambda h: h[:2])[2] if hits else None


def sections(text):
    """'1101, 1113 nt' -> [('1101', False), ('1113', True)]; '1651-1656' -> [('1651', '1656')...] as (first, note, last)."""
    out = []
    for x in re.split(r",\s*", text.replace("–", "-")):
        note = bool(re.search(r"\bnts?\b|\bprec", x))
        x = re.sub(r"\s*(nts?|prec)\b.*", "", x).strip()
        m = re.match(r"(\S+) to (\S+)$", x)
        if not m:
            m = re.match(r"(\d+[a-z]*(?:-\d+)?)-(\d+[a-z]*(?:-\d+)?)$", x)
            if m and key(m[2]) <= key(m[1]):
                m = None
        if m:
            out.append((m[1], note, m[2]))
        elif SEC.match(x):
            out.append((x, note, x))
    return out


def _base(s):
    m = re.match(r"\d+[A-Z]?", s)
    return m[0] if m else ""


def _holds(cell, sec):
    """Whether Table III's act-section cell ('201-205', '6(b)(1)', '8(b), (c)') is or takes in the section."""
    for x in re.split(r",\s*", cell.replace("–", "-")):
        m = re.match(r"(\d+)-(\d+)$", x)
        if m and sec.isdigit() and int(m[1]) <= int(sec) <= int(m[2]) or _base(x) == sec:
            return True
    return False


OF = re.compile(r"(?:§|\b[Ss]ec(?:tion|\.)) ?(\d+[A-Z]?)(?:\([^)]*\))* of (?:the Act, )?(?:Pub\. ?L\.(?: No\.)?|P\. ?L\.|Public Law|PL) \d+[-–]\d+[^.;]*$")


def section_at(before):
    """The section a text names just before the law it is of: 'sec. 601 of Pub. L. 86-472' -> '601'."""
    m = OF.search(before)
    return m[1] if m else None


def hand(pl):
    """The cite looked up by hand, or None (STYLE 8)."""
    return data()["hand"].get(pl)


def rewritten(pl):
    """Whether Table III no longer tells what the act was codified as (STYLE 5) and no one has looked it up (STYLE 8)."""
    if hand(pl):
        return False
    d = data()["code"]
    if pl not in d:
        return False
    if d[pl] is None:
        return True
    rs, gone = rows(pl)
    if len([g for g in gone if "note" not in g]) > 0.25 * (len([r for r in rs if not r[2]]) + len(gone)):
        return True
    return pl in data().get("thin", {}) and not any(_new(r[0], r[4], pl) for r in rs if r[4])


def _new(t, item, pl):
    """Whether the chapter first appears in the printing of the Code that first held the act."""
    ed, supp = edition(data()["laws"][pl][0])
    before = [(ed, n) for n in range(supp)] if supp else [(str(int(ed) - 6), n) for n in range(6)]
    return not any(chapter(t, item["from"], e, n) for e, n in before)


def page_of(pl, sec):
    """The Stat. page a section of the act begins on, by Table III; None where it does not say."""
    for cell, pages, *_ in (data()["code"].get(pl) or []):
        if _base(cell) == sec:
            return int(re.match(r"\d+", pages)[0])
    return None


def stat(pl, sec=None):
    """'[74 Stat. 196](…)', with the section's page where the text names one (STYLE 1)."""
    a = data()["laws"].get(pl)
    if not a:
        return None
    _, vol, page, last, f = a[:5]
    pin = page_of(pl, sec) if sec else None
    url = f"https://www.govinfo.gov/content/pkg/STATUTE-{vol}/pdf/{f}.pdf"
    top = int(re.search(r"Pg(\d+)", f)[1])      # the file's first page, which may be the last of the act before
    if pin and page < pin <= last:
        return f"[{vol} Stat. {page}, {pin}]({url}#page={pin - top + 1})"
    return f"[{vol} Stat. {page}]({url}{f'#page={page - top + 1}' if page > top else ''})"


def rows(pl, sec=None):
    """([(title, first, note, last, item)], [left out]) for the act or its section, in the edition of the day (STYLE 3)."""
    d = data()
    a = d["laws"].get(pl)
    out, gone = [], []
    for cell, _, title, secs, _st in (d["code"].get(pl) or []) if a else []:
        if sec and not _holds(cell, sec):
            continue
        for first, note, last in sections(secs):
            old = d["moved"].get(f"{title.replace(' App.', 'A')}:{first}")
            t, f, l = title, first, last
            if old:
                t, f = old.split(":")
                t = t.replace("A", " App.")
                end = d["moved"].get(f"{title}:{last}")
                l = end.split(":")[1] if end else f
            if "App." in t:
                out.append((t, f, note, l, None))
                continue
            ed, supp = edition(a[0])
            it = chapter(t, f, ed, supp)
            if it or any(chapter(t, f, e, n) for e in (ed, str(int(ed) + 6)) for n in range(6)):
                out.append((t, f, note, l, it))
            else:
                gone.append(f"{t} U.S.C. § {f}{' note' if note else ''}")
    return out, gone


def _and(xs):
    return xs[0] if len(xs) == 1 else ", ".join(xs[:-1]) + (" and " if len(xs) == 2 else ", and ") + xs[-1]


def _follows(a, b):
    """Whether section b is the next after a, near enough: 1602 after 1601, 2000a-1 after 2000a, 2000b after 2000a-6."""
    return key(b)[0] - key(a)[0] <= 1


GAP = 45        # the numbers a new chapter leaves free between its parts: 22 U.S.C. 2321 to 2351


def _spell(g, most):
    """'§§ 1971, 1973–1973p' for one chapter's sections, and whether it holds a run; (None, False) if it is neither."""
    notes = any(n for _, n, _ in g)
    g = sorted(g, key=lambda x: (key(x[0]), key(x[2])))
    size = lambda r: sum(1 if f == l else 3 for f, _, l in r)
    runs = [[g[0]]]
    for x in g[1:]:
        if _follows(max((y[2] for y in runs[-1]), key=key), x[0]):
            runs[-1].append(x)
        else:
            runs.append([x])
    core = [r for r in runs if size(r) > 1]        # the parts of a new chapter, one run; a stray before or after stays out
    while core and len(core) > 1:
        lo, hi = runs.index(core[0]), runs.index(core[-1])
        span = runs[lo:hi + 1]
        gaps = [key(b[0][0])[0] - key(a[-1][2])[0] for a, b in zip(span, span[1:])]
        wide = [k for k, d in enumerate(gaps) if d > GAP]
        if not wide and sum(map(size, span)) >= 2.5 * len(span):
            runs[lo:hi + 1] = [sum(span, [])]
            break
        if not wide:
            break
        cut = lo + wide[0] + 1                     # parted: keep the heavier side together
        a, b = [r for r in core if runs.index(r) < cut], [r for r in core if runs.index(r) >= cut]
        core = max(a, b, key=lambda rs: sum(map(size, rs)))
    big = max(runs, key=size)
    if size(big) >= 4 and not notes:
        rest = [x for r in runs if r is not big for x in r]
        if len(rest) <= 3:
            return _parts([(big[0][0], False, max((y[2] for y in big), key=key))] + rest), True
    return (_parts(g), False) if len(g) <= most else (None, False)


def _weight(g):
    """How many sections: '1651-1656' is six."""
    return sum(max(1, key(l)[0] - key(f)[0] + 1) for f, _, l in g)


def held(t):
    """§ kept with its number at a line's end, on the page only."""
    return t.replace("§ ", "§\u00a0")


def _parts(g):
    g = sorted(g, key=lambda x: key(x[0]))
    xs = [(f if l == f else f"{f}–{l}") + (" note" if n else "") for f, n, l in g]
    return ("§ " if len(g) == 1 and g[0][0] == g[0][2] else "§§ ") + ", ".join(xs)


def code(pl, sec=None):
    """'[15 U.S.C. §§ 636, 671](…) (1958 Supp. II)', or None (STYLE 2-5, 8)."""
    if not sec and hand(pl):
        return hand(pl)
    if not sec and rewritten(pl):
        return None
    rs, _ = rows(pl, sec)
    if any(not r[2] for r in rs):
        rs = [r for r in rs if not r[2]]
    if not sec and pl in data().get("thin", {}):
        rs = list({r[4]["url"]: (r[0], r[4]["from"], False, r[4]["to"], r[4]) for r in rs if r[4] and _new(r[0], r[4], pl)}.values())
    if not rs:
        return None
    seen, groups = {}, {}
    for t, f, note, l, it in sorted(rs, key=lambda r: -(key(r[4]["to"])[0] - key(r[4]["from"])[0]) if r[4] else 0):
        k = (t, it["url"] if it else "")           # a chapter's part goes with the chapter where the act touched both
        seen[k] = it
    for t, f, note, l, it in rs:
        k = next((k for k, i in seen.items() if i and it and k[0] == t and key(i["from"]) <= key(it["from"]) and key(it["to"]) <= key(i["to"])),
                 (t, it["url"] if it else ""))
        g = groups.setdefault(k, [])
        if (f, note, l) not in g:
            g.append((f, note, l))
    done, rest = [], []
    for (t, url), g in groups.items():
        text, run = _spell(g, 6 if len(groups) == 1 else 3)
        if text:
            done.append((run, _weight(g), t, url, text))
        else:
            rest.append(t)
    if len(groups) > 3:
        least = sum(map(_weight, groups.values())) / 6
        runs = sorted((x for x in done if x[0] and x[1] >= least), key=lambda x: -x[1])[:3]
        rest += [x[2] for x in done if x not in runs]
        done = runs
    cites = []
    for _, _, t, url, text in done:
        text = f"{t.replace(' App.', '')} U.S.C.{' App.' if 'App.' in t else ''} {text}"
        cites.append(f"[{text}]({url})" if url else text)
    if rest:
        ts = sorted(set(rest), key=lambda t: (int(re.match(r"\d+", t)[0]), t))
        cites.append(f"scattered sections of {_and(ts)} U.S.C.")
    return f"{_and(cites)} {label(*edition(data()['laws'][pl][0]))}"


def stands(words, c):
    """Where a law's words stand in the line, whole words, or None."""
    return re.search(r"(?<!\w)" + re.escape(str(words)) + r"(?!\w)", c)


def named(e):
    """[(number, its words in the line, where they stand, the section named before them)]: the laws the entry cites, in the
    line's order (STYLE 7). Words the line no longer has stand at its end: cite_laws.py takes them out or puts them right."""
    c, out = e.get("c"), []
    if not isinstance(c, str) or not isinstance(e.get("us_laws"), dict):
        return out
    for pl, words in e["us_laws"].items():
        m = stands(words, c)
        out.append((str(pl), str(words), m.start() if m else len(c), section_at(c[:m.end()]) if m else None))
    return sorted(out, key=lambda x: x[2])


def url(pl):
    """The act's file on govinfo, or None."""
    return m[1] if (m := re.search(r"\]\(([^)]*)\)", stat(pl) or "")) else None


def cite(pl, sec=None):
    """'Pub. L. No. 83-480, [68 Stat. 454](…) (1954) (codified at [7 U.S.C. §§ 1691–1724](…) (1958))', or ''."""
    at_ = stat(pl, sec)
    if not at_:
        return ""
    x = code(pl, sec)
    x = f" (codified {'in' if x.startswith('scattered') else 'at'} {held(x)})" if x else ""
    return f'Pub. L. No. {pl}, {at_} ({data()["laws"][pl][0][:4]}){x}'


def sentences_of(rows):
    """named()'s rows as printed (STYLE 7): '"PL 480": Pub. L. No. 83-480, ….', one sentence for each of the line's
    words; the laws of a run, which share its words ("P.L. 88-138 to 88-147"), one after another in its sentence."""
    out = {}
    for pl, words, _, sec in rows:
        out.setdefault(words, []).append(cite(pl, sec))
    return ["\"{}\": {}.".format(w.replace('"', "'"), "; ".join(x for x in xs if x)) for w, xs in out.items() if any(xs)]


OWN = re.compile(r"(?:To check: |See |Names: |Check: |Made public|Reply: |The order: |Bibliography: |Statute \(|Opinion \(|"
                 r"Also |Perhaps |Characters: |The words: )")       # the note's sentences that are no source


def with_laws(e, n):
    """A note printed as one block, the laws its line names cited after its sources (STYLE 7)."""
    from .notemerge import sentences
    said = " ".join(sentences_of(named(e)))
    n = (n or "").strip()
    if not said or not n:
        return said or n
    k = 0
    for s in sentences(n):
        i = n.find(s, k)
        if i < 0 or OWN.match(s):
            break
        k = i + len(s)
    head, rest = n[:k].rstrip(), n[k:].strip()
    if head and not re.search(r"[.?!][\"”')]*$", head):
        head += "."
    return " ".join(x for x in (head, said, rest) if x)
