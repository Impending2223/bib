"""The forms of a citation block that a script can set, so that no reader spends words on them (the owner, Dec. 29, 2026,
his notes on the first days of the calendar: "a script job"; "all citations sourcing a footnote or an undivided citation
block must be sorted chronologically"; "semicolons, not periods, between serial citations on the same claim").

STYLE
 1. Two halves. `words` puts right what is stored: it runs wherever an entry is written (store.normalize_entry: a merge,
    an additive op, a save), so a patch may write either form and the calendar holds one. `block`, `order` and `opening`
    set what is shown, from the data as it stands: nothing in the data gives an order, and none is to be written.
 2. `words`: a range of numbers takes an en dash, and its end is given by its last two figures where nothing before them
    changes ("2014-2015" is "2014–15"; "312-313", "312–13"; "99-101", "99–101"; "1960-1961" of years, "1960–61"). A span
    of days in a line takes one too ("Apr. 19-29"). A bill or resolution of the Congress takes its periods ("H.R. 5",
    "S. 8", "S.J. Res. 39"). Then the two older scripts' forms, by their own functions: every other range and span of
    dates ("Jan. 3, 1939–Jan. 3, 1969"; tools/works/endash.py) and a title's short words ("Telegram from the Embassy";
    tools/cites/title_case.py). The owner, Dec. 29, 2026: a fix that needs an entry's own words alone is made as the
    entry is written. Never inside a link's address, an entry's or a card's id, a quotation, an italic title, or
    a number that is no range (NOT_RANGE, CODE, NUMBERED: a law, a report, a file, a telephone number, a doc. number).
 3. `block`: the source sentences that stand one after another in an undivided citation block are one citation sentence,
    a semicolon between the cites, a full stop at the end. A sentence of prose, or one under a label ("Votes: ..."),
    is left where it is, and parts the run.
 4. `order`: the cites of a footnote or of such a run by date: the day a paper, a letter or a record bears (a document printed
    in a volume, its own day: documents.py, STYLE 8); the year a book was published. A cite with no date the code can read keeps its place after the one before it. Works of one year
    go by author, then title. A numbered set cited for its editors' words, or with no document (SERIES: the FRUS, the AAPD, the DDF, and any set whose short forms differ in
    a volume's number alone) stands together, at the earliest year of publication among its volumes cited, its volumes in
    the set's own order (the years covered, the volume, the document, the page).
 5. A work cited again straight after itself is "*id*." in a run as it is in a footnote (footnotes.py, STYLE 4); where
    the pinpoint opens on a document's number, "*id*., no. 138", with no "at".
 6. `opening`: an author's particle takes its capital where the citation opens a sentence ("De Gaulle, *Lettres*"), and
    keeps its small letter after a semicolon.
"""
import re

DASH = "–"
# ---------------------------------------------------------------- what is stored (STYLE 2)

# What `words` never reads: a link's address, an id or a card in brackets, a quotation, an italic title.
KEPT = re.compile(r"\]\((?:[^()\s]|\([^()\s]*\))+\)|\[\[[^\]]*\]\]|https?://\S+|\"[^\"]*\"|“[^”]*”|\*[^*]+\*")
# A number after one of these is a law's, a report's, a file's: no range.
NOT_RANGE = re.compile(r"(?:\bNos?\.|\bL\.|\bRep\.|\bDoc\.|\bdocs?\.|\bRes\.|\bfiles?|\bFiles?|\bFolder|\bBox|\bSerial|\bCase|\bOrder|"
                       r"\bHQ|\b[Tt]elegrams|\b[Tt]els?\.|\bRG|\bNIE|\bSNIE|\bNSC|\bNSAM|\bPS|\bFK|\bTIAS|\bPhone|\bphone|\btelephone|#|§§?|\bC\.F\.R\.|\bPub\.?)"
                       r"\s*(?:No\.\s*)?$")
# So is one after an archive's or an office's code ("B 53-401", "FCO 21-483", "JCS 1337-67", "POL 7 US-USSR", "LE/FI 11-4"),
# or after a word for a numbered paper; and a day and month after a Vietnamese word for a day ("Quốc khánh 2-9").
CODE = re.compile(r"(?:^|[\s(\[\"'/,;])([A-Z][A-Z/]*|OP[Ll]an|Oplan)(?:\s(?:No\.\s)?)$")
NOT_CODE = {"FRUS", "AAPD", "DDF", "D", "R", "I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "US", "UN", "GOP",
            "CF", "FY", "GS", "DM", "CQ", "MAP", "MSTS", "SD", "ND", "S", "A", "PNO", "LRPA", "NRW", "EWG", "RFK", "BT", "BR"}
NUMBERED = re.compile(r"\b(?:(?:Public|Private) Law|P\.L\.|(?:Intelligence|National) Estimate|Memorandum|Determination|Grant|Job|Lot|Tape|[Ff]older|"
                      r"[Cc]lass|Document|[Ss]er|[Dd]ecree|FBI file [\w .]+|Kansas City|patch|OPSUM|E\.R\.|"
                      r"Bronepoyezd|hull number|Eight new|B-57s only if|Laos to DIA,|the folder \d+-\d+ to|"
                      r"Select Committee's report,|động|khánh|dịp|ngày|ngày \d+ và|gọi)\s$")
RANGE = re.compile(r"(?<![\w./:$€£#-])(\d{1,5}|\d{1,2},\d{3})[-–](\d{1,5}|\d{1,2},\d{3})(?![\w-]|[.,/:]\d)")
MONTH = r"(?:Jan|Feb|Mar|Apr|Aug|Sept|Oct|Nov|Dec)\.|(?:May|June|July|January|February|March|April|August|September|October|November|December)"
DAYS = re.compile(rf"(\b(?:{MONTH}) \d{{1,2}})-(\d{{1,2}})(?![\d-])")
BILLS = [(re.compile(p), r) for p, r in (
    (r"(?<![\w.&/-])H\.?R\.?(?= ?\d{1,5}\b(?!-))\s?", "H.R. "),
    (r"(?<![\w.&/-])H\.? ?J\.? ?Res\.?(?= ?\d)\s?", "H.J. Res. "),
    (r"(?<![\w.&/-])S\.? ?J\.? ?Res\.?(?= ?\d)\s?", "S.J. Res. "),
    (r"(?<![\w.&/-])H\.? ?Con\.? ?Res\.?(?= ?\d)\s?", "H. Con. Res. "),
    (r"(?<![\w.&/-])S\.? ?Con\.? ?Res\.?(?= ?\d)\s?", "S. Con. Res. "),
    (r"(?<![\w.&/'’-])S(?= \d{1,4}\b(?![-–/:%]))", "S."),
)]


def shorten(a, b):
    """The end of the range a–b as it is written after a: its last two figures where nothing before them changes."""
    if "," in a or "," in b or len(a) != len(b) or len(a) < 3 or int(b) <= int(a) or a[:-2] != b[:-2]:
        return b
    return b[-2:]


def coded(before, a):
    """Whether the number that opens with a, after these words, is one paper's or file's and no range (endash.py asks it too)."""
    if re.match(r"1[6-9]\d\d$", a) and not re.search(r"JCS\s$", before):      # "USSD 1960–63": years
        return False
    if NUMBERED.search(before) or re.search(r"Rept\.\s$", before) and 80 <= int(a) <= 95:
        return True
    m = CODE.search(before)
    return bool(m) and m.group(1) not in NOT_CODE


def numbered(before, a, b):
    return bool(NOT_RANGE.search(before[-14:])) or coded(before, a)


def _range(m, whole):
    a, b = m.group(1), m.group(2)
    if numbered(whole[max(0, m.start() - 40):m.start()], a, b):
        return m.group(0)
    ia, ib = int(a.replace(",", "")), int(b.replace(",", ""))
    if ib > ia and len(b) <= len(a) + 1:      # "44-38861" is a file's number
        return a + DASH + shorten(a, b)
    if len(b) < len(a) and "," not in a and int(a[:-len(b)] + b) > ia:      # already short: "312-13"
        return a + DASH + b
    return m.group(0)


def _apart(text, fn):
    """fn over the text outside KEPT."""
    out, pos = [], 0
    for m in KEPT.finditer(text):
        out += [fn(text[pos:m.start()]), m.group(0)]
        pos = m.end()
    return "".join(out + [fn(text[pos:])])


def _bills(t):
    for rx, to in BILLS:
        t = rx.sub(to, t)
    return t


# What a text must hold for `words` to have anything to do (a save asks it of every entry of a section).
TOUCHED = re.compile(r"\d[-–]\d|\d-[A-Z]|\bFrom\b|\bH\.?R\.? ?\d|(?<![\w.])S \d|\bRes\b")


_OLDER = []


def _older(text):
    """The en dashes and the title case of the two older scripts (STYLE 2)."""
    if not _OLDER:
        import importlib.util
        import os
        from .markup import title_case_module
        p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "works", "endash.py")
        sp = importlib.util.spec_from_file_location("endash", p)
        m = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(m)
        _OLDER.extend((m.fix_text, title_case_module().title_case))
    return _OLDER[1](_OLDER[0](text)[0])


def words(text, note=False):
    """A line, or a note, in the stored forms of STYLE 2. A second run changes nothing."""
    if not isinstance(text, str) or not text or not TOUCHED.search(text):
        return text
    if note:
        def fn(t):
            return RANGE.sub(lambda m: _range(m, t), _bills(t))
    else:
        def fn(t):
            return DAYS.sub(lambda m: f"{m.group(1)}{DASH}{m.group(2)}", _bills(t))
    out = _apart(text, fn)
    if note:                                 # a link's own words are a pinpoint as often as a title: "[312-313](…)"
        out = re.sub(r"\[([\d][\d,;. –-]*)\](?=\()", lambda m: "[" + RANGE.sub(lambda x: _range(x, m.group(1)), m.group(1)) + "]", out)
    return _older(out)


# ---------------------------------------------------------------- the date a cite sorts by (STYLE 4)

ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}
CARD = re.compile(r"^\[\[(w\.[^\]|]+)(?:\|[^\]]*)?\]\]")
YEAR = re.compile(r"\((?:[^()]*?\b)?((?:18|19|20)\d\d)(?:[–-]\d{2,4})?\)")
SET = re.compile(r"^(?P<stem>.+?)\*?,? (?:(?:vol|bk|pt|tome)\.? ?)?(?P<vol>[IVXLC]+|\d{1,2})(?P<sub>[A-Z])?\*?(?:, \*[^*]+\*)?$")
COVERS = re.compile(r"^\*?(?P<stem>AAPD|DDF)\*? ?,? ?(?P<year>\d{4})\*?$")
FRUS = re.compile(r"\bFRUS (?P<year>\d{4})(?:[–-]\d{2,4})?, (?P<vol>[IVXLC]+)\b")


def roman(r):
    if r.isdigit():
        return int(r)
    n = 0
    for a, b in zip(r, r[1:] + " "):
        n += -ROMAN[a] if ROMAN.get(b, 0) > ROMAN[a] else ROMAN[a]
    return n


def _bare(text):
    """The item without its parentheticals (a link's address kept): the cite, not what it is cited for."""
    out, depth, i = [], 0, 0
    while i < len(text):
        ch = text[i]
        if ch == "(" and not (i and text[i - 1] == "]"):
            depth += 1
        elif ch == ")" and depth:
            depth -= 1
        elif not depth:
            out.append(ch)
        i += 1
    return "".join(out)


def _numbers(pin):
    """A pinpoint as numbers, to sort one work's cites: the volume, then each figure in order."""
    m = re.match(r"\s*([IVXLC]+)\b", pin or "")
    return (roman(m.group(1)) if m else 0,) + tuple(int(x) for x in re.findall(r"\d+", pin or "")[:3])


def _short(series, cid):
    memo = series.__dict__.setdefault("_short_forms", {})
    if cid not in memo:
        from . import works
        memo[cid] = works.short_form(cid, series.works)
    return memo[cid]


def key(series, item):
    """(set or None, its place in the set, the date it sorts by or None, the author's filing, the pinpoint's numbers)."""
    from . import documents, vis, works
    cat = series.works
    doc = documents.dated(series, item)
    if doc:                                  # a printed document, by its own day (STYLE 4)
        return None, "~" + doc[1], doc[0], ("",), doc[2]
    m = CARD.match(item)
    if m:
        cid = m.group(1).strip()
        cid = cat.alias.get(cid, cid)
        rest = _bare(item[m.end():])
        f = cat.fields(cid) or {}
        sh = _short(series, cid)
        year = str(f.get("year") or "")[:4]
        days = vis.dates_in(rest)
        date = year if re.match(r"\d{4}$", year) and not (days and f.get("kind") == "periodical") else days[0] if days else None
        pin = _numbers(rest)
        c = COVERS.match(sh)
        if c:
            tome = pin[0]
            y = _tome_year(f, tome) or date
            return c.group("stem"), (int(c.group("year")),) + pin, y, "", pin
        s = SET.match(sh)
        if s and not days:
            return s.group("stem"), (roman(s.group("vol")), s.group("sub") or "") + pin, date, "", pin
        return None, cid, date, tuple(works.filing(series, cid)[1][:1]) if date and not days else "", pin
    f = FRUS.search(item)
    if f and not item[:f.start()].strip("[ "):
        y = vis.frus_year(vis.frus_volume(item))
        return "FRUS", (int(f.group("year")), roman(f.group("vol")), *_numbers(_bare(item[f.end():]))), y, "", ()
    days = vis.dates_in(item)
    if days:
        return None, None, days[0], "", ()
    y = YEAR.findall(item)
    return None, None, y[-1] if y else None, "", ()


def _tome_year(f, tome):
    """A year's volume published in parts: the part's year of publication (`years:` on its card, {I: '1998'})."""
    ys = f.get("years")
    if not isinstance(ys, dict) or not tome:
        return None
    return next((str(v) for k, v in ys.items() if roman(str(k)) == tome), None)


def order(series, items, text=lambda x: x):
    """The items in the order of STYLE 4 (text: what an item prints, for a caller whose items are not strings)."""
    if len(items) < 2:
        return list(items)
    ks = [key(series, text(x)) for x in items]
    firsts = {}
    for k in ks:
        if k[0] and k[2]:
            firsts[k[0]] = min(firsts.get(k[0], "9999"), k[2][:4])
    dates, last = [], None
    for k in ks:
        d = firsts.get(k[0], k[2]) if k[0] else k[2]
        if d is not None:
            last = d
        dates.append(last)
    first = next((d for d in dates if d is not None), "")
    rows = []
    for i, (k, d, x) in enumerate(zip(ks, dates, items)):
        d = first if d is None else d
        d = d if len(d) > 4 else d + "-99"           # a year alone after the days of the year
        lead = 0 if k[2] is not None or k[0] else 1
        if k[0]:
            r = (d, 0, "~" + k[0], (), k[1], i)
        elif k[1]:                                    # a card: by author, its own cites by pinpoint
            r = (d, 0, "", (k[3] or ("",)), (k[1],) + tuple(k[4]), i)
        else:
            r = (d, lead, "", ("",), (), i)
        rows.append((r, i, x))
    # an item with no date of its own stays after the one before it
    out = []
    dated = [r for r, k in zip(rows, ks) if k[2] is not None or k[0]]
    if not dated:
        return list(items)
    dated.sort(key=lambda r: _comparable(r[0]))
    after = {}
    host = None
    for r, k in zip(rows, ks):
        if k[2] is not None or k[0]:
            host = r[1]
        else:
            after.setdefault(host, []).append(r[2])
    out += after.get(None, [])
    for r in dated:
        out.append(r[2])
        out += after.get(r[1], [])
    return out


def _comparable(r):
    return tuple(str(x) if not isinstance(x, tuple) else tuple((0, y, "") if isinstance(y, int) else (1, 0, str(y)) for y in x)
                 if not isinstance(x, int) else x for x in r)


# ---------------------------------------------------------------- the undivided block (STYLE 3, 5)

# Words that make an item a sentence about a source, not a cite of one.
PROSE = re.compile(r"\b(?:is|are|was|were|has|have|had|gives?|gave|says?|said|puts?|prints?|dates?|dated|names?|tells?|told|"
                   r"reads?|calls?|makes?|counts?|only|that|which|where|because|but|so|no)\b")
CITE_AT = re.compile(r"\[\[w\.|\]\(https?:|^\[?FRUS \d")


def is_cite(item):
    """A cite, not a sentence that names one (STYLE 3)."""
    m = CITE_AT.search(item)
    if not m:
        return False
    head = re.sub(r"\"[^\"]*\"|\*[^*]+\*|\([^()]*\)|\[[^\]]*$", " ", item[:m.start()])
    return not PROSE.search(head) and len(head.split()) <= 14


def _pin(item):
    from . import claims
    k = claims.item_key(item)
    return k if k[0] == "card" else None


def _ids(series, items):
    """The run's cites, one that repeats the work before it as "*id*." (STYLE 5)."""
    from . import documents
    out, prev = [], None
    for x in items:
        k = _pin(x)
        if k and prev and k[1] == prev[1] and not documents.apart(k[1], k[2], prev[2]) and k[2] and "(http" not in (k[2] or ""):
            par = f" {k[3]}" if k[3] else ""
            if k[2] == prev[2]:
                out.append(f"*id*.{par}")
            elif re.match(r"(?:nos?|docs?|[IVXLC]+)\b", k[2]):
                out.append(f"*id*., {k[2]}{par}")
            else:
                out.append(f"*id*. at {k[2]}{par}")
        else:
            out.append(x)
        prev = k
    return out


def block(series, note):
    """An undivided citation block's text, its runs of cites joined and in order (STYLE 3 to 5)."""
    if not note or not isinstance(note, str):
        return note
    from . import claims, works
    from .notemerge import items, sentences
    out, run = [], []

    def close():
        if run:
            its = _ids(series, order(series, run))
            body = "; ".join(its)
            out.append(body if body.endswith(".") else body + ".")
            run.clear()
    for s in sentences(note):
        its = [] if s.startswith(claims.NOT_SOURCE) else items(s[:-1] if s.endswith(".") else s)
        if its and not claims.label_of(its[0]) and all(is_cite(x) for x in its):
            run.extend(its)
        else:
            close()
            out.append(works.ordered(series, s))
    close()
    return " ".join(out)


# ---------------------------------------------------------------- the shown page (STYLE 6)

PARTICLE = re.compile(r"(?P<open>(?:^|(?<!\bGen)(?<!\bPres)(?<!\bAmb)(?<!\bMr)(?<!\bMrs)(?<!\bMme)(?<![A-Z])[.:] )(?:<a [^>]*>)?)"
                      r"(?P<w>de|van|von|di|du)(?= (?:der |den |la )?[A-Z])")


def opening(html):
    """A rendered citation block with the particle that opens a citation sentence in a capital (STYLE 6)."""
    return PARTICLE.sub(lambda m: m.group("open") + m.group("w").capitalize(), html)


# ---------------------------------------------------------------- the stored data at once

def problems(e):
    """The stored forms an entry breaks (STYLE 2): (field, as it should be)."""
    out = []
    for f in ("c", "n"):
        v = e.get(f)
        if isinstance(v, str) and words(v, note=f == "n") != v:
            out.append((f, words(v, note=f == "n")))
    return out


def entry(e):
    """The entry's line and note in the stored forms, in place; the claim map's checksum follows the line."""
    if not str(e.get("id") or "").startswith("cal."):
        return e
    from . import claims
    for f in ("c", "n"):
        v = e.get(f)
        if not isinstance(v, str):
            continue
        new = words(v, note=f == "n")
        if new != v:
            src = e.get("src")
            if f == "c" and isinstance(src, dict) and src.get("c") and src["c"] == claims.chash(_plain(v)):
                src["c"] = claims.chash(_plain(new))
            e[f] = new
            if f == "n" and isinstance(src, dict) and src.get("rows"):
                src["rows"] = [_row(r) for r in src["rows"]]
    return e


def in_form(e):
    """An entry in memory form with its texts in the stored forms: a base or a patch's side, for a three-way merge, so
    that a version written before STYLE 2 is not taken for a change of words. As it was where its cuts do not fit."""
    import copy
    from . import store
    if not TOUCHED.search(f"{e.get('c')} {e.get('n')}"):
        return e
    try:
        return store.normalize_entry(entry(store.stored_form(copy.deepcopy(e))))
    except ValueError:
        return e


def _row(r):
    m = re.match(r"^(.*?)(: [^:]*)$", str(r), re.S)
    return words(m.group(1), note=True) + m.group(2) if m else r


def _plain(c):
    from . import cuts
    return cuts.strip(c)[0] if "{" in c else c

