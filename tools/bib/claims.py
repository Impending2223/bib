"""Each calendar entry's claims and the sources for each (the owner's request, Oct. 28, 2026: "break the entries down
into (invisible?) sentence-by-sentence, clause-by-clause units, and accord to each the appropriate (invisible?)
pincite"; and that it "be readily and programmatically transformed into a 'verbose' citation format, with its
invisible citations remapped to footnotes or inline citations"). Invisible for now: nothing here reaches a page.

    ./bib claims show ID [--inline]    the entry's units, lettered, and its sources as footnotes (or inline)
    ./bib claims stats                 how much of the calendar is mapped, and how finely
    ./bib claims seed ID [ID...]       the mechanical map as a `src` to start a reader's map from (for a patch)

Every entry has a map: the mechanical one, worked out from its note whenever it is wanted (STYLE 5), never stored;
or a reader's, stored in the entry as `src` (hidden; tools/bib/store.py keeps it after `n`), written by patch:

    src:
      c: 1a2b3c4d                              # the hash of `c` the map was made against (STYLE 4)
      rows:
      - 'https://www.govinfo.gov/...#page=59: all'          # a link the note (or `c`) prints
      - 'w.dallek-flawed-giant 70: A, C-E'                  # a work read, at that page, for those units
      - 'w.caro-passage-of-power 492: A'
      - 'via w.dallek-flawed-giant 70 n.36: B, E'           # a witness the work's note gives (sources/witnesses/)
      - '"Pearson''s column": all'                          # an item of the note without a link, by its first words

STYLE
 1. Units: `c` split at its sentences' ends and at semicolons, never inside a quotation, parentheses or brackets
    (a quotation of several sentences is one unit; a link's text and address too), lettered A, B, C ... Z, AA. A
    reader wanting a finer unit writes a semicolon: nothing is marked in `c`. The letters are the owner's ABCD.
 2. A row is one source at one pincite for the units it grounds: `all`, a list (`A, C`), a run (`C-E`), or `?` (not
    yet mapped: the note narrows it by a parenthetical a reader has still to turn into letters). A work cited at two
    pages for two claims is two rows. So each unit has its own sources and pages, and a footnote can be printed for
    each (verbose()).
 3. Every row names an item the note prints (or a link `c` prints): a card, a link's address, a cited record's
    work, page and note, or an unlinked item's first words. The note stays the visible record; the map says which
    claim each of its sources grounds, and `check` holds the two together (problems()).
 4. Only what a reader decides is stored. The mechanical map follows the note and `c` as they change; a reader's
    map is made against one `c` (its hash), and if `c` changes its letters may no longer fit: `check` reports it
    stale until a reader looks again and writes the new hash.
 9. Parts and fields (cuts.py; rulings 35f, 35g). A row may name, where it named letters, the numbers of the line's
    parts (`w.x 88: 3`, `w.x 88: 3, 5`): the number is stored in the line by a cut and stays with its words when the
    line is edited. Or a field, for a fact with no words in the line: `date`, `time` (whichever time field the entry
    has), `place` (`w.x 285: time`). resolve() turns numbers into their units' letters, so the footnotes, the
    visibility and the stemma work unit by unit as before. A number the line lacks, or a field the entry lacks, is
    an error. Letters stay the labels of the units as computed (the mechanical map, `claims show`).
 5. The mechanical map, from the note as written under the owner's rule "omission implies" (CLAUDE.md, "What each
    source stands for"): a work read (with its pinpoint, a number or a link: is_pin) and no parenthetical, `all`; with one, `?`; a link in the
    note's sources, `all`; a link in `c` (a vote, a case), the unit holding it; a law the line names (`us_laws`: publaw.py,
    STYLE 7), by its address, the unit that names it; an unlinked item, no row (in the notes it is nearly always
    prose, a work's version of the event; a reader's map names an unlinked source by its first words). The note's
    sources are its sentences other than "To check:", "See ...", "Names:", "Check:", "Made public:" and the pointers
    ("Reply:", "The order:", "Bibliography:", "Statute (", "Opinion (").
 6. Verbose (verbose()): the units in order, a run of units with the same sources closed by one footnote (or one
    parenthetical, inline); each source in its form in the note (a work by its short form and the row's page; a link
    by the note's text for it; a cited record "citing" its description, joined to the work's page where both ground
    the unit, Bluebook's "70 & n.36 (citing ...)"); the `?` rows with the
    note's parenthetical, after the last footnote as not yet matched to a sentence (in the one footnote, where one
    serves the line); then the note's other sentences (To check, See, Names, Check) as they stand.
 7. A label (the reader's brief, R32: a sentence of the note that states a fact with its source, "The Senate sat from
    noon to 7:02 p.m.: [Daily Digest, D468](…)", "Votes: ...") stands for the unit it bears on, not the whole line;
    the mechanical map cannot tell which, and gives its items the first unit, where the entry's date and its day's
    facts sit (the owner, Nov. 21, 2026: "'The Senate sat from noon to 7:02 p.m.' should only be in the first
    footnote here"), never all; a reader's map says otherwise where it should. The label stays the item's head
    (note_labels). An item that only points to a themed list's section, "(Viet. II.I.3)", is no source: it goes
    with the note's other sentences (is_xref).
10. "Made public:" by part (C28; ruling 79 (2); the Li 2g audit, Dec. 10, 2026). The note's "Made public:" is no
    source (STYLE 5), and by default its date stands for the whole line. A row of the stored map that opens "Made
    public" ties it to parts, as a source's row does: `Made public (the word to Chen Yun): 3` names the sentence
    whose label (its parenthesis, or the words after "Made public, ") opens with those words; `Made public: Mao's
    words on factions: 15` names the item (an item of the sentence, split at its semicolons) that opens with them;
    `Made public: 2` names every "Made public:" item no other row names. An item's own row wins over its
    sentence's, and that over the bare one; an item no row names stays the whole line's. The row is written with
    the `src` op and `on:` the part's words (addops.py, STYLE 9), so the part is cut where it must be. It is no
    source: resolve() leaves it out (the footnotes, the witnesses and the stemma never see it); public_units() reads
    it for the visibility (vis.py, STYLE 1). problems(): a row naming no sentence or item of the note, or more
    than one, or `?` or a field, is an error; a note giving a sentence a label in parentheses, or naming an act
    before its year ("Mao's words on factions, 1994 (...)"), with no such row is counted (a warning: its date
    stands for the whole line until a reader ties it).
11. The source of a digest's item (C25). A cite to *Cankao xiaoxi* or FBIS (DIGEST_CARD, or either name in words)
    names in parentheses the agency, paper or station the item was taken from: "[[w.cankao-xiaoxi]], Jan. 6, 1960, 2
    (AFP) (the meeting)". The source limits nothing; a parenthetical after it does, so the row is `?`. digest() reads
    the item, source_of() gives the source: a parenthetical that names an agency, a paper in italics or a station,
    with its dateline or none ("UPI, Washington, Jan. 18"; is_source), or "source not given". It may stand after the
    item's title as well as after the page. Of two or more after the page none of which is so known, the first is the
    source if it opens on a capital and holds no colon, semicolon or quotation ("Ta Kung Pao"). A parenthetical that
    joins source and limit at a colon ("AP, Jan. 18: the airlift") is read as before C25: no source, one limit.
    The row carries the source after the page or the link (`https://...: all` becomes `https://... (AFP): all`;
    `w.cankao-xiaoxi Jan. 6, 1960, 2 (AFP): all`), so two sources on one page are two rows. A row without one, as
    older maps have, names the first item at that page or link, as before. parse_row gives the source as `note`.
    A linked cite with a parenthetical and no known source stays `all`, and an unlinked cite that opens on its title
    has no row (STYLE 5): neither is changed by C25.
    Any other work may take two parentheticals or more ("106 (Mahoney's words) (cited by ...)"): the row is `?`.
12. Untied sources (the owner, Dec. 30, 2026). A line in two parts or more, some of its stored rows tied to parts and
    others still `?`, tells the reader where some sources belong and is silent on the rest (untied()). A patch may not
    add one: patch-check refuses an entry it makes so, or a row it leaves so (untied_new), until the patch names the
    words (`src: {id, row, on}`; `cite` with `on:`). The entries that stood so on that day are counted against a ceiling,
    CEILING, that only falls: `./bib check` fails above it. `./bib claims untied` lists them, `--lower` brings the
    ceiling down to the count, `--reset "why"` sets it anew where branches join, the reason kept in the file. A field's
    row and a witness's (`via`) are not counted, nor a `?` beside a row that ties the same source at the same page.
"""
import collections
import hashlib
import os
import re

from . import markup, store

LETTERS = [chr(65 + i) for i in range(26)] + [chr(65 + i) + chr(65 + j) for i in range(26) for j in range(26)]
NOT_SOURCE = ("To check:", "See ", "Names:", "Check:", "Made public", "Reply:", "The order:", "Bibliography:",
              "Statute (", "Opinion (", "Also ")
LINK = markup.LINK_RE
FIELDS = ("date", "time", "place")           # an entry's facts with no words in the line (STYLE 9; 35g, 2)
_TARGET = r"(?:a?\d+|date|time|place)"       # a part's number, a claim's id (cuts.py, STYLE 7), a field
ROW = re.compile(r"^(?P<src>.+?): (?P<units>all|\?|[A-Z]{1,2}(?:-[A-Z]{1,2})?(?:, [A-Z]{1,2}(?:-[A-Z]{1,2})?)*|"
                 + _TARGET + r"(?:, " + _TARGET + r")*)$")
NUMBERED = re.compile(r"^" + _TARGET + r"(?:, " + _TARGET + r")*$")
QUOTES = '"“”'


def chash(c):
    return hashlib.sha1((c or "").encode("utf-8")).hexdigest()[:8]


def current(src, c):
    """Whether a claim map was made for the line `c`. A hash of digits alone, written without quotation marks, is read by
    YAML as a number (12345678; 01234567 as an octal): it is taken as the text it was."""
    h, k = src.get("c"), chash(c)
    return h == k or (isinstance(h, int) and k.isdigit() and h in (int(k), int(k, 8) if k[0] == "0" and not set(k) & set("89") else -1))


UNIT_NEXT = re.compile(r"[A-Z0-9\[*\"“'(]")       # what starts a unit after ". " (and after a closing quotation:
UNIT_NEXT_Q = re.compile(r"[A-Z0-9\[*\"“(]")      # the same less the apostrophe)


def units(c):
    """The units of `c` (STYLE 1), as strings in order: a new list each call, of a split made once for each `c`
    (_units; code review C, PERF 8)."""
    return list(_units(c))


@store.memo
def _units(c):
    from .notemerge import ABBR
    out, cur, depth, inq, i, s = [], "", 0, False, 0, c or ""
    while i < len(s):
        ch = s[i]
        cur += ch
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth = max(0, depth - 1)
        elif ch in QUOTES:
            inq = not inq if ch == '"' else (ch == "“")
        nxt = s[i + 1:i + 3]
        if depth == 0 and not inq:
            end = False
            if ch == ";" and nxt[:1] == " ":
                end = True
            elif ch in ".?!" and (i + 1 == len(s) or (nxt[:1] == " " and UNIT_NEXT.match(nxt[1:2] or ""))):
                end = ch != "." or not ABBR.search(cur[:-1])
            elif ch in QUOTES and cur[-2:-1] in (".", "?", "!") and (i + 1 == len(s) or (nxt[:1] == " " and
                                                                                              UNIT_NEXT_Q.match(nxt[1:2] or ""))):
                end = True
            if end:
                out.append(cur.strip())
                cur = ""
        i += 1
    if cur.strip():
        out.append(cur.strip())
    return tuple(out)


def letters(n):
    return LETTERS[:n]


def parse_units(spec, n):
    """`all`, `?`, or letters and runs -> a set of letters (or the string '?'); None where it does not parse."""
    if spec == "all":
        return set(letters(n))
    if spec == "?":
        return "?"
    out = set()
    for part in spec.split(", "):
        if "-" in part:
            a, b = part.split("-")
            if a not in LETTERS or b not in LETTERS or LETTERS.index(a) > LETTERS.index(b):
                return None
            out |= set(LETTERS[LETTERS.index(a):LETTERS.index(b) + 1])
        else:
            out.add(part)
    return out


def parse_target(spec, e):
    """A row's numbers and fields (STYLE 9) -> the letters of the parts' units, with the fields' names beside them
    ({'B', 'C', 'time'}); None where the line has no such part or the entry no such field. Everything downstream
    works unit by unit, as before; a field's name is no unit's letter, so it gives no unit a source."""
    from . import cuts
    us = cuts.units_of(e)
    out = set()
    for t in spec.split(", "):
        if t in FIELDS:
            if not has_field(e, t):
                return None
            out.add(t)
        elif t in us:
            out |= {LETTERS[i] for i in us[t]}
        else:
            return None
    return out


def named_letters(e, spec):
    """The letters a ruling's `@` or a variant's `unit` names: a letter, or parts' numbers joined by a dot or a comma
    (`3`, `3.4`), turned into their units' letters; None where the line has no such unit or part."""
    spec = str(spec)
    if re.fullmatch(r"a?\d+(?:(?:\.|, )a?\d+)*", spec):
        u = parse_target(spec.replace(".", ", "), e)
        return u
    n = len(units(e.get("c") or ""))
    return {spec} if spec in letters(n) else None


def has_field(e, f):
    if f == "time":
        return any(e.get(k) not in (None, "") for k in ("time", "time_approx", "time_range"))
    return e.get(f) not in (None, "")


def parse_row(row):
    """(kind, key, pin, note, units spec) or None. kind: card, via, url, text."""
    m = ROW.match(row or "")
    if not m:
        return None
    src, spec = m.group("src"), m.group("units")
    x = re.match(r"^via (x\.\S+)$", src)                 # a witness of the registry (tools/bib/witnesses.py)
    if x:
        return ("witness", x.group(1), None, None, spec)
    v = re.match(r"^via (w\.\S+) ((?:[IVXL]+, )?\S+) n\.(\S+)$", src)   # a part or volume before the page: "IV, 118"
    if v:
        return ("via", v.group(1), v.group(2), v.group(3), spec)
    w = re.match(r"^(w\.\S+)(?: (.+))?$", src)
    d = DIGEST_ROW.match(src)                            # a digest's page and the item's source (STYLE 11)
    if d:
        return ("card", d.group(1), d.group(2), d.group(3), spec)
    if w:
        return ("card", w.group(1), w.group(2), None, spec)
    if re.match(r"^https?://\S+$", src):
        return ("url", src, None, None, spec)
    d = re.match(r"^(https?://\S+) \((.+)\)$", src)
    if d:                                                # a link and the item's source (STYLE 11)
        return ("url", d.group(1), None, d.group(2), spec)
    t = re.match(r'^"(.+)"$', src)
    if t:
        return ("text", t.group(1), None, None, spec)
    p = PUBLIC_ROW.match(src)                           # "Made public:" tied to parts (STYLE 10): no source
    if p:
        return ("public", p.group("label"), p.group("item"), None, spec)
    return None


# STYLE 10: a row's source naming a "Made public:" sentence by its label, an item by its first words, or every item
PUBLIC_ROW = re.compile(r"^Made public(?: \((?P<label>.+)\)|: (?P<item>.+))?$")
# a "Made public" sentence's head: its label in parentheses, or after a comma, then the colon (STYLE 10)
PUBLIC_HEAD = re.compile(r"^Made public(?: \((?P<paren>(?:[^()]|\([^()]*\))*)\)|, (?P<comma>[^:;()\[\]]{1,80}?))?:\s+")


def _fold(s):
    return " ".join(str(s or "").replace("’", "'").split())


def public_items(n):
    """The note's "Made public:" items (STYLE 10), in order: [(the sentence's number, its label or None, the item)].
    A sentence is split at its semicolons outside brackets and parentheses (notemerge.items). A label in parentheses
    is the part's ("Made public (the word to Chen Yun):"); one after a comma may be ("Made public, the telegram:") or
    may not ("Made public, in part:"): public_untied counts only the first."""
    from .notemerge import items
    out = []
    k = -1
    for s in note_parts(n)[1]:
        if not s.startswith("Made public"):
            continue
        k += 1
        m = PUBLIC_HEAD.match(s)
        if m:
            label, body = m.group("paren") or m.group("comma"), s[m.end():]
        else:                                            # an odd head ("Made public in China:"): to its first colon
            label, body = None, re.sub(r"^Made public[^:]*:\s*", "", s)
        for it in items(body.rstrip(".")):
            if it.strip():
                out.append((k, label, it.strip()))
    return out


def _public_hits(its, label, words):
    """The indices of the items a public row names (STYLE 10)."""
    if words is not None:
        w = _fold(words)
        return [i for i, (_, _, it) in enumerate(its) if _fold(it).startswith(w)]
    if label is not None:
        lab = _fold(label)
        ks = sorted({k for k, l, _ in its if l is not None and _fold(l).startswith(lab)})
        if len(ks) != 1:
            return [None] * len(ks)                      # none, or more than one sentence: problems() says so
        return [i for i, (k, _, _) in enumerate(its) if k == ks[0]]
    return list(range(len(its)))


def public_rows(e):
    """The stored map's "Made public" rows (STYLE 10): [(row, label, words, units: a set of letters, '?' or None,
    [the indices of the items it names into public_items])]."""
    rows = (e.get("src") or {}).get("rows") if isinstance(e.get("src"), dict) else None
    out = []
    if not rows:
        return out
    its = public_items(e.get("n"))
    n_units = len(units(e.get("c") or ""))
    for r in rows:
        p = parse_row(r)
        if not p or p[0] != "public":
            continue
        _, label, words, _, spec = p
        u = parse_target(spec, e) if NUMBERED.match(spec) else parse_units(spec, n_units)
        out.append((r, label, words, u, _public_hits(its, label, words)))
    return out


def public_units(e):
    """For each item of public_items: the letters of the units its date stands for, or None (the whole line):
    an item's own row, else its sentence's, else a bare row (STYLE 10). Rows that do not resolve are left out."""
    its = public_items(e.get("n"))
    got = [[None, None, None] for _ in its]             # (item's own, the sentence's, the bare row's)
    for r, label, words, u, hits in public_rows(e):
        if not isinstance(u, set) or not u or any(h is None for h in hits) or (words is not None and len(hits) != 1):
            continue
        u = {x for x in u if x not in FIELDS}
        rank = 0 if words is not None else 1 if label is not None else 2
        for i in hits:
            got[i][rank] = (got[i][rank] or set()) | u
    return [next((g for g in x if g), None) for x in got]


def public_untied(e):
    """Whether the note's "Made public:" names a part (a sentence's label in parentheses, or an item that names its
    act before its year, DESCRIBED) and no map row ties any of it (STYLE 10): its date then stands for the whole
    line."""
    its = public_items(e.get("n"))
    if not its or any(u is not None for u in public_units(e)):
        return False
    heads = [s for s in note_parts(e.get("n"))[1] if s.startswith("Made public")]
    if any(m and m.group("paren") for m in map(PUBLIC_HEAD.match, heads)):
        return True
    return any(_described(it) for _, _, it in its)


# An item that names its act before its year and the cite ("Mao's words on factions, 1994 ([[w.x]], 471)"): STYLE 10
DESCRIBED = re.compile(r"^(?!(?:in [^,;]{2,40}|elsewhere|abroad|on the mainland),)(?P<act>[^\[\]*()]{3,120}?), "
                       r"(?:19|20)\d\d \(")


def _described(item):
    m = DESCRIBED.match(item)                           # not a printing's extent ("the text in full, 2023 (...)")
    if m and re.match(r"(?:the (?:full )?text|the rest|the whole|in part|in full)\b", m.group("act")):
        return False
    return bool(m) and not re.search(r"\b(?:Jan|Feb|Mar|Apr|May|June|July|Aug|Sept|Oct|Nov|Dec)\.? \d{1,2}$|\d$",
                                     m.group("act"))


OWN_SENTENCE = re.compile(r" (?=(?:To check: |Names: |See \[\[|Check: ))")


def note_parts(n):
    """The note's sentences split into its sources (STYLE 5) and the rest, in order: ([source items], [other]); new
    lists each call, of a split made once for each note (_note_parts; code review C, PERF 8)."""
    src, other = _note_parts(n)
    return list(src), list(other)


def note_labels(n):
    """{item: its label}: the items of a sentence that opens on a label (STYLE 7), each with it."""
    return dict(_note_parts3(n)[2])


@store.memo
def _note_parts(n):
    src, other, _ = _note_parts3(n)
    return src, other


# A label (R32: "Votes: ...", "The Senate sat from noon to 7:02 p.m.: [Daily Digest, D468](…)"): prose before ": " at a
# source sentence's head, words in it, no brackets, its italics and quotations closed, a cite after it
LABEL = re.compile(r"^(?P<label>(?:[^\[\]():;]|(?<=\d):(?=\d\d)|\([^()\[\]]*\)){2,120}?):\s+(?=\S)")
# A pointer to a themed list's section, "(Viet. II.I.3)", "(K–J Cong. II.J.2)": no source (STYLE 5)
XREF = re.compile(r"\((?:[A-Z][\w–'’]*\.?|\d{4})(?: [A-Z][\w–'’]*\.?)? [IVX]+(?:\.[A-Z0-9]+)*\)")


def label_of(item):
    """The label an item opens on (LABEL), or None."""
    m = LABEL.match(item or "")
    if not m or item.startswith(NOT_SOURCE):
        return None
    lab = m.group("label").strip()
    if not item[m.end():].startswith(("[", "FRUS ")):     # a cite after it, not a title's subtitle ("Special Message
        return None                                       # to the Congress: Program for ...")
    if not re.search(r"[a-z]{3}", lab) or lab.count("*") % 2 or lab.count('"') % 2 or re.search(r"\d{4}[–-]\d", lab):
        return None
    return lab


def is_xref(item):
    """An item that points to a themed list's section and cites nothing ("Report of McNamara and Taylor to the President
    (Viet. II.I.3)")."""
    return bool(XREF.search(item or "")) and "[[" not in item and "](" not in item


@store.memo
def _note_parts3(n):
    from .notemerge import items, sentences
    src, other, labels = [], [], []
    chunks = []
    for s in sentences(n or ""):        # a sentence the splitter ran on past an abbreviation ("86th Cong. To check: ...")
        chunks += [c.strip() for c in OWN_SENTENCE.split(s) if c.strip()]
    for s in chunks:
        if s.startswith(NOT_SOURCE):
            other.append(s)
        else:
            body = s[:-1] if s.endswith(".") else s
            its = items(body)
            lab = label_of(its[0]) if its else None
            for it in its:
                if is_xref(it):
                    other.append(it.rstrip(".") + ".")
                    continue
                src.append(it)
                if lab:
                    labels.append((it, lab))
    return tuple(src), tuple(other), tuple(labels)


_ONE = r"\((?:[^()]|\([^()]*\))*\)"                    # one parenthetical
# two or more, the first no link's address and none holding a link (STYLE 11)
_MORE = rf"(?!\(https?:|.*\]\(){_ONE}(?:\s*{_ONE})+"
CARD_ITEM = re.compile(rf"^\[\[(w\.[^\]|]+)(?:\|[^\]]*)?\]\](?:, ([^(]+?))?\s*({_ONE}|{_MORE})?$")
# A card whose pinpoint is a link and which takes a parenthetical too ("[[w.x]], [77–81](…#page=75) (the talk)"): read
# by the claims as its link (item_key: a url item), taken by the `cite` op all the same (the Chen test, point 9).
CARD_LINKED = re.compile(r"^\[\[(w\.[^\]|]+)(?:\|[^\]]*)?\]\], (\[[^\]]*\]\((https?://[^)\s]+)\))\s*"
                         rf"({_ONE}(?:\s*{_ONE})*)$")


# ---- a digest's item and its source (STYLE 11)
DIGEST_CARD = r"w\.(?:cankao-xiaoxi|fbis-[a-z0-9-]+)"
DIGEST = re.compile(rf"\[\[{DIGEST_CARD}(?:\|[^\]]*)?\]\]|\bCankao xiaoxi\b|\bFBIS\b|\bForeign Broadcast Information Service\b")
DIGEST_ROW = re.compile(rf"^({DIGEST_CARD}) (.+?) \((.+)\)$")
_CAP = r"[A-ZÀ-ÖØ-Þ][^\W\d_]*(?:[.-][^\W\d_]+)*\.?"        # a capitalized word, no possessive
_CAPS = rf"{_CAP}(?: (?:(?:of|de|du|and) )?{_CAP}){{0,4}}"
_DAY = (r"(?:(?:Jan|Feb|Mar|Apr|Aug|Sept|Oct|Nov|Dec)\.|May|June|July) \d{1,2}(?:[–-]\d{1,2})?")
_TAIL = rf"(?: (?:of|for) {_DAY}| {_DAY}| in {_CAP})?"
_AGENCY = (r"(?:AFP|AP|UPI?|INS|Reuters?|Kyodo|Jiji|T[Aa][Ss][Ss]|Novosti|Tanyug|A[Nn][Tt][Aa][Rr][Aa]|PIA|PTI|UNI|APP|VNA|LPA|"
           r"KPL|KCNA|Hapdong|Orient|Yonhap|DPA|dpa|ADN|ANSA|CTK|ČTK|MTI|PAP|BTA|Agerpres|ATA|MENA|EFE|CNA|NCNA|Xinhua|Hsinhua|"
           r"Bernama|Belga|Prensa Latina|Montsame|Agence France-Presse|Associated Press|United Press(?: International)?|"
           r"Press Trust of India)")
_STATION = (rf"(?:{_CAP} ){{0,3}}[Rr]adio(?: (?!Address|Speech|Talk){_CAP}){{0,3}}|Voice of (?:the )?{_CAPS}|"
            rf"(?:{_CAP} ){{0,4}}(?:News|Press|Telegraph) (?:Agency|Service|Association)|"
            rf"(?:{_CAP} ){{0,4}}(?:Home|Domestic|International|Overseas|World) Service|"
            rf"(?:{_CAP} ){{0,4}}(?:Broadcasting|Television|TV)(?: {_CAP}){{0,2}}")
_PAPER = rf"(?:{_CAPS} )?\*[^*]+\*(?: [\u3000-\u9fff]+)?(?: \(\*?[^()]*\))?"
_NAMED = re.compile(rf"(?:the )?(?:(?:{_CAP} ){{0,2}}{_AGENCY}(?: {_STATION})?|{_STATION}|{_PAPER}){_TAIL}")
_DATELINE = re.compile(rf"{_CAPS}|{_DAY}|\d{{4}}(?: GMT)?|in {_CAP}")
NOT_GIVEN = "source not given"


def is_source(text):
    """Whether a parenthetical's words are the source of a digest's item and nothing more (STYLE 11)."""
    text = _fold(text)
    if text.lower() == NOT_GIVEN:
        return True
    if re.search(r'[:;"“”\[\]]', text):
        return False
    papers = []                                          # a paper's name may hold a comma or "and"
    held = re.sub(r"\*[^*]+\*", lambda m: papers.append(m.group(0)) or f"*{len(papers) - 1}*", text)
    segs = [re.sub(r"\*(\d+)\*", lambda m: papers[int(m.group(1))], x)
            for x in re.split(r",? and |, | ?/ ?", held)]
    named = [bool(_NAMED.fullmatch(x)) for x in segs]
    return any(named) and all(n or _DATELINE.fullmatch(x) for n, x in zip(named, segs))


def _top_parens(text):
    """[(where it opens, its words)] of the parentheticals not inside another."""
    out, depth, at = [], 0, 0
    for i, ch in enumerate(text):
        if ch == "(":
            depth += 1
            if depth == 1:
                at = i
        elif ch == ")" and depth:
            depth -= 1
            if depth == 0:
                out.append((at, text[at + 1:i].strip()))
    return out


@store.memo
def digest(item):
    """(the source or None, the parentheticals after the page that limit) of a cite to a digest, *Cankao xiaoxi* or
    FBIS; None where the item is no such cite (a digest named only inside a parenthesis or a quotation is none)."""
    text = LINK.sub(lambda m: re.sub(r"[()]", " ", m.group(1)), item or "")
    parens = _top_parens(text)
    at = next((m.start() for m in DIGEST.finditer(text)
               if not any(a < m.start() <= a + len(w) for a, w in parens) and text.count('"', 0, m.start()) % 2 == 0), None)
    if at is None:
        return None
    after = [w for a, w in parens if a > at]
    source = next((w for w in after if is_source(w)), None)
    if source is None:
        source = next((w for a, w in parens if a < at and is_source(w)), None)
        if source is None and len(after) > 1 and re.match(rf"(?:the )?(?:{_CAP}|\*)", after[0]) and len(after[0]) <= 60 \
                and not re.search(r"[:;\"“”\[\]]|['’]s\b", after[0]):
            source = after[0]
    limits = list(after)
    if source in limits:
        limits.remove(source)
    return (_fold(source) if source else None, tuple(limits))


def source_of(item):
    """The source a digest's item names (STYLE 11), or None."""
    d = digest(item)
    return d[0] if d else None


def with_source(key, item):
    """A row's key (a card and page, a link) with the item's source, where it names one (STYLE 11)."""
    s = source_of(item)
    return f"{key} ({s})" if s else key


def limited(item, parens):
    """Whether a cite's parentheticals narrow what it stands for: any, but for the source of a digest's item."""
    d = digest(item)
    return bool(d[1]) if d and d[0] else bool(parens)


def is_pin(text):
    """Whether what follows a work's card is a pinpoint: it names a number (a page, a volume and page, a document, a
    chapter, a footnote) or links the place read. A pointer in words ("on Rusk", "for the arithmetic", a chapter's
    title) is no pinpoint: it is recalled, and the work stands behind "To check:" (the owner, Oct. 30, 2026)."""
    return bool(text) and (re.search(r"\d", text) is not None or "](http" in text or ROMAN_PIN.match(text) is not None)


# A front-matter page in lower-case roman ("xi–xii"), standing first after the card: a valid numeral under 400, so a
# word ("civil", "ill") is none.
_ROMAN = r"c{0,3}(?:xc|xl|l?x{0,3})(?:ix|iv|v?i{0,3})"
ROMAN_PIN = re.compile(rf"^[\s,]*(?:pp?\. )?(?=[clxvi])({_ROMAN})(?:[–-](?=[clxvi]){_ROMAN})?(?=$|[\s,;.()])")


def item_key(item):
    """A source item's kind and key: ('card', id, pin, paren) | ('url', address) | ('text', first words). A card's pin
    is None where what follows it is no pinpoint (is_pin)."""
    m = CARD_ITEM.match(item.strip())
    if m:
        pin = (m.group(2) or "").strip() or None
        linked = bool(pin) and pin.endswith("]") and (m.group(3) or "").startswith("(http")   # ", at [site](url)"
        return ("card", m.group(1).strip(), pin if pin and (linked or is_pin(pin)) else None, m.group(3))
    lk = LINK.search(item)
    if lk:
        return ("url", lk.group(2))
    return ("text", " ".join(item.split()[:4]))


def laws(e, us=None):
    """[(its address, the unit that names it)]: the public laws the entry cites (publaw.py, STYLE 7)."""
    if not e.get("us_laws"):
        return []
    from . import publaw
    us, out = us if us is not None else units(e.get("c") or ""), []
    ends, at = [], 0
    for u in us:
        at = max(at, (e["c"].find(u, at)) + len(u))
        ends.append(at)
    for pl, _, k, _ in publaw.named(e):
        if us and publaw.url(pl):
            out.append((publaw.url(pl), next((i for i, x in enumerate(ends) if k < x), len(us) - 1)))
    return out


def mechanical(e):
    """The mechanical map (STYLE 5): {c, rows} or None where the note names no source."""
    c, rows = e.get("c") or "", []
    us = units(c) if isinstance(c, str) else []
    srcs, _ = note_parts(e.get("n"))
    labels = note_labels(e.get("n"))
    for it in srcs:
        k = item_key(it)
        whole = "A" if it in labels and len(us) > 1 else "all"   # a label's item: the first unit (STYLE 7)
        if k[0] == "card":
            if k[2]:
                rows.append(f"{with_source(f'{k[1]} {k[2]}', it)}: {'?' if limited(it, k[3]) else whole}")
        elif k[0] == "url":                  # a link's limit is read only after a source (STYLE 11)
            rows.append(f"{with_source(k[1], it)}: {'?' if source_of(it) and limited(it, None) else whole}")
        # an unlinked item is no row of the mechanical map: in the notes it is nearly always prose (a work's version of
        # the event, "Johnson gives 7:40 p.m."), seldom a source; a reader's map names an unlinked source by its words
    for i, u in enumerate(us):
        for lk in LINK.finditer(u):
            rows.append(f"{lk.group(2)}: {LETTERS[i]}")
    for url, i in laws(e, us):               # a law the line names, cited by its page in the Statutes (publaw.py, STYLE 7)
        rows.append(f"{url}: {LETTERS[i]}")
    seen, out = set(), []
    for r in rows:
        if r not in seen:
            seen.add(r)
            out.append(r)
    if not out:
        return None
    return {"c": chash(c), "rows": out}


def effective(e):
    """The entry's map: a reader's, else the mechanical one (STYLE 4)."""
    return e.get("src") or mechanical(e)


CEILING = os.path.join("sources", "claims-ceiling.yaml")       # {untied: the count, why: ...} (STYLE 12)


def untied(e):
    """The rows of the entry's stored map that are tied to no part (`?`) where others are tied to one (STYLE 12); one
    whose source another row ties at the same page is tied."""
    src = e.get("src")
    if not isinstance(src, dict):
        return []
    whole = len(e["cuts"]) < 2 if e.get("cuts") else len(units(e.get("c") or "")) < 2
    loose, tied = [], set()
    for r in src.get("rows") or [] if not whole else []:
        kind, _, _, _, spec = parse_row(r) or (None,) * 5
        if kind in (None, "via", "witness", "public"):
            continue
        if spec == "?":
            loose.append(r)
        elif spec != "all" and any(x not in FIELDS for x in spec.split(", ")):
            tied.add(r.rpartition(": ")[0])
    return [r for r in loose if r[:-3] not in tied] if tied else []


def untied_new(old, new):
    """What a patch does that STYLE 12 refuses, or None: the entry before (None: a new one) and after."""
    was, now = untied(old) if old else [], untied(new)
    more = [r for r in now if r not in was]
    if not more:
        return None
    return ("some of the line's sources are tied to their sentence, and " + "; ".join(repr(r[:-3]) for r in more[:4])
            + (f" and {len(more) - 4} more" if len(more) > 4 else "") + (" is" if len(more) == 1 else " are")
            + " tied to none: name the words each is for, src: {id: " + str(new.get("id")) + ", row: '" + more[0][:-3]
            + "', on: 'its words'}; a new cite takes on: itself [untied]")


def ceiling():
    """{untied, why}, or None where the tree keeps none (the tests' fixture)."""
    p = os.path.join(store.ROOT, CEILING)
    return store.load_yaml(p) if os.path.exists(p) else None


def over(count):
    """The error where more entries hold untied sources than the ceiling allows (STYLE 12), or None."""
    top = (ceiling() or {}).get("untied")
    if top is None or count <= top:
        return None
    return (f"{count} entries tie some of their sources to a sentence and leave others tied to none; the most allowed is "
            f"{top} ({CEILING}). ./bib claims untied lists them: tie the sources of those just changed")


def calendar(series):
    for lst in series.lists.values():
        if lst.kind == "calendar":
            for sec in lst.walk():
                for e in sec.entries:
                    if not e["id"].startswith(f"{lst.key}.thread.") and isinstance(e.get("c"), str):
                        yield sec, e


def resolve(e, cards=None):
    """The entry's rows as (row, kind, key, pin, note, units set or '?', the note's item) for rendering and checking."""
    n_units = len(units(e.get("c") or ""))
    srcs, _ = note_parts(e.get("n"))
    by, all_ = {}, {}
    for it in srcs:
        k = item_key(it)
        by.setdefault((k[0], k[1]), it)
        all_.setdefault((k[0], k[1]), []).append(it)
    out = []
    for r in (effective(e) or {}).get("rows") or []:
        p = parse_row(r)
        if p is None:
            out.append((r, None, None, None, None, None, None))
            continue
        kind, key, pin, note, spec = p
        if kind == "public":                   # "Made public:" tied to parts: no source (STYLE 10; public_rows)
            continue
        u = parse_target(spec, e) if NUMBERED.match(spec) else parse_units(spec, n_units)
        if kind in ("card", "url") and note:   # a digest's item, by its source (STYLE 11)
            out.append((r, kind, key, pin, note, u, _digest_item(srcs, kind, key, pin, note)))
            continue
        if kind in ("card", "via") and len(all_.get(("card", key)) or []) > 1 and pin:
            want = _pages(pin)                 # a card cited twice (two issues of a periodical): the item whose pages
            fit = [it for it in all_[("card", key)]       # hold the row's
                   if want is not None and (_pages(item_key(it)[2]) or set()) >= want]
            if fit:
                out.append((r, kind, key, pin, note, u, fit[0]))
                continue
        if kind == "witness":                 # reached through the note's works (witnesses.problems holds it)
            item = next((v for (k, kk), v in by.items() if k == "card"), None) or next(iter(by.values()), None)
            out.append((r, kind, key, pin, note, u, item))
            continue
        item = by.get(("card", key)) if kind in ("card", "via") else by.get((kind, key)) if kind == "url" else \
            next((v for (k, kk), v in by.items() if k == "text" and kk.startswith(key[:30])), None)
        if kind == "url" and item is None:      # a link not first in its item ("X, as given in Y": one item, two links)
            item = next((it for it in srcs if any(m.group(2) == key for m in LINK.finditer(it))), None)
        if kind == "url" and item is None:
            lk = next((m for m in LINK.finditer(e.get("c") or "") if m.group(2) == key), None)
            item = lk.group(0) if lk else next((f"[{key}]({key})" for x, _ in laws(e) if x == key), None)
        out.append((r, kind, key, pin, note, u, item))
    return out


def _digest_item(srcs, kind, key, pin, source):
    """The note's item a row with a source names (STYLE 11): at that link, or of that card at that page; or None."""
    for it in srcs:
        if source_of(it) != _fold(source):
            continue
        k = item_key(it)
        if kind == "url" and any(m.group(2) == key for m in LINK.finditer(it)):
            return it
        if kind == "card" and k[:2] == ("card", key):
            have, want = _pages(k[2]), _pages(pin)
            if k[2] == pin or (have is not None and want is not None and want <= have):
                return it
    return None


def _pages(s):
    """The page numbers a pinpoint names (arabic; '492–94' → 492..494), or None where it names none we can read."""
    out = set()
    for a, b in re.findall(r"(\d+)(?:[–-](\d+))?", s or ""):
        lo = int(a)
        hi = int(b) if b else lo
        if b and len(b) < len(a):
            hi = int(a[:len(a) - len(b)] + b)
        if hi - lo > 400:
            return None
        out |= set(range(lo, hi + 1))
    return out or None


def problems(series):
    """(errors, warnings): errors are rows that do not parse or name nothing the note prints; warnings are counts
    (a stale map, unmapped rows, a source with no row, a unit no source covers), one line each, the entries listed by
    `./bib claims stats`."""
    return tally([part(series, (e for _, e in calendar(series)))])


def part(series, entries):
    """(errors, counts, [the ids whose "Made public:" is untied]) for some of the calendar's entries, each by itself
    (sheets.py keeps them a file at a time); tally() makes problems() of the parts."""
    errors, counts = [], collections.Counter()
    reg = register(series)
    public = []
    for e in entries:
        if "Made public" in (e.get("n") or "") and public_untied(e):
            public.append(e["id"])
        if e.get("src") is not None:
            src = e["src"]
            if not isinstance(src, dict) or not isinstance(src.get("rows"), list) or set(src) - {"c", "rows"}:
                errors.append((e["id"], "src: {c, rows} (tools/bib/claims.py)"))
                continue
            if not current(src, e.get("c")):
                counts["stale"] += 1
            if untied(e):
                counts["untied"] += 1
        elif mechanical(e) is None:
            continue
        n_units = len(units(e.get("c")))
        cover = set()
        for r, kind, key, pin, note, u, item in resolve(e):
            if kind is None:
                errors.append((e["id"], f"src row does not parse: {r!r}"))
                continue
            if u is None or (u != "?" and not u <= set(letters(n_units)) | set(FIELDS)):
                errors.append((e["id"], f"src row names a unit the entry lacks ({n_units} units): {r!r}"))
                continue
            if item is None:
                errors.append((e["id"], f"src row names nothing the note prints: {r!r} (a row names "
                                        "a card the note cites at that page, a link the note or c prints, or a record "
                                        "the note names: add the item to the note, or mend or drop the row)"))
                continue
            if kind == "via" and (key, str(pin), str(note)) not in reg:
                errors.append((e["id"], f"src row names a record sources/witnesses/ does not hold at that note: {r!r}"))
            if kind == "card" and series.works.get(key) is None:
                errors.append((e["id"], f"src row names no card: {key}"))
            if kind in ("card", "via") and pin:
                k = item_key(item)
                have, want = _pages(k[2] if k[0] == "card" else ""), _pages(pin)
                if kind == "via" and have:          # a sentence cited at p. 47 may carry its note over, on p. 48
                    have = have | {p + 1 for p in have}
                if have is not None and want is not None and not want <= have:
                    errors.append((e["id"], f"src row's pages {pin} not among the note's ({k[2]}): {r!r}"))
            if u is None:
                errors.append((e["id"], f"src row names a part the line does not have, or a field the entry lacks "
                                        f"(./bib claims show {e['id']} prints the parts): {r!r}"))
            elif u == "?":
                counts["unmapped"] += 1
                cover |= set(letters(n_units))
            else:
                cover |= u
        if set(letters(n_units)) - cover:
            counts["uncovered"] += 1
        for msg in public_problems(e, n_units):
            errors.append((e["id"], msg))
        mapped = {(k, key) for _, k, key, *_ in resolve(e) if k}
        for it in note_parts(e.get("n"))[0]:
            m = CARD_ITEM.match(it.strip()) or re.match(r"^[a-z][^\[\]();]{0,40}, (\[\[w\.[^\]|]+\]\])$", it.strip())
            if m and item_key(it)[0] != "card" or (m and item_key(it)[2] is None):
                errors.append((e["id"], f"a work cited among the sources read without a pinpoint, {it.strip()[:70]!r}: "
                                        "a pinpoint names a number or links the place read; else the work goes behind "
                                        "\"To check:\""))
        for it in note_parts(e.get("n"))[0]:
            k = item_key(it)
            if (k[0] == "card" and k[2] and ("card", k[1]) not in mapped) or (k[0] == "url" and ("url", k[1]) not in mapped):
                counts["unrowed"] += 1
                break
    return errors, counts, public


def tally(parts):
    """problems(), from the parts in the calendar's order."""
    errors, counts, untied = [], collections.Counter(), []
    for e, c, u in parts:
        errors += e
        counts.update(c)
        untied += u
    if over(counts["untied"]):
        errors.append(("lists/cal/", over(counts["untied"])))
    warns = []
    words = {"stale": "readers' maps made against an earlier `c` (map again; write the new hash)",
             "unmapped": "rows not yet mapped to units (`?`: the note's parenthetical, to be turned into letters)",
             "unrowed": "entries with a source in the note and no row for it",
             "uncovered": "entries with a unit no source covers"}
    for k in ("stale", "unrowed", "uncovered", "unmapped"):
        if counts[k]:
            warns.append(("lists/cal/", f"{counts[k]} {words[k]}"))
    if untied:
        warns.append(("lists/cal/", f"{len(untied)} entries whose \"Made public:\" names a part (a label, or an act "
                                    "named before its year) with no map row tying it to its part, so its date stands "
                                    f"for the whole line (STYLE 10; e.g. {', '.join(untied[:3])})"))
    return errors, warns


def public_problems(e, n_units=None):
    """The stored map's "Made public" rows that do nothing (STYLE 10), as messages."""
    out = []
    if n_units is None:
        n_units = len(units(e.get("c") or ""))
    for r, label, words, u, hits in public_rows(e):
        if not hits or any(h is None for h in hits):
            what = f"no sentence labelled ({label})" if label is not None else \
                f"no item opening {words!r}" if words is not None else "no item"
            many = "more than one sentence whose label opens so: quote more of it" if hits else \
                f"{what} among the note's \"Made public:\""
            out.append(f"src row names {many}: {r!r}")
        elif words is not None and len(hits) > 1:
            out.append(f"src row names more than one \"Made public:\" item opening so: quote more of it: {r!r}")
        if u == "?" or (isinstance(u, set) and u & set(FIELDS)):
            out.append(f"src row ties \"Made public:\" to `?` or a field: name the line's parts: {r!r}")
        elif u is None or not u <= set(letters(n_units)):
            out.append(f"src row names a part the line does not have (./bib claims show {e['id']} prints the parts): "
                       f"{r!r}")
    return out


def stats(series):
    t = collections.Counter()
    for _, e in calendar(series):
        t["entries"] += 1
        if not effective(e):
            t["no source in the note"] += 1
            continue
        t["mapped by a reader" if e.get("src") else "mechanical"] += 1
        rows = resolve(e)
        n_units = len(units(e.get("c")))
        t["units"] += n_units
        if any(u not in ("?", None) and u != set(letters(n_units)) for *_, u, _ in rows):
            t["finer than the whole entry"] += 1
        t["rows"] += len(rows)
        t["rows ?"] += sum(1 for *_, u, _ in rows if u == "?")
    return t


def _render_row(series, e, kind, key, pin, note, item, register):
    from .works import short_form
    if kind == "card":
        return f"{short_form(key, series.works)}{', ' + pin if pin else ''}{f' ({note})' if note else ''}"
    if kind == "via":
        rec = register.get((key, str(pin), str(note)))
        from . import witnesses
        where = witnesses.cite_where(rec.get("where")) if rec else ""
        what = (f"{rec.get('record')}, {where}" if where else rec.get("record")) if rec else "a record"
        return f"{short_form(key, series.works)}, {pin} n.{note} (citing {what})"
    if kind == "witness":
        from . import witnesses
        w = witnesses.load()[0].get(key)
        where = witnesses.cite_where(w.get("where")) if w else ""
        return f"{w.get('what')}, {where}" if w and where else (w or {}).get("what") or key
    if kind == "url":
        return item or key
    return item or key


def register(series):
    """{(card, page, note): witness} through the works' edges in sources/witnesses/ (tools/bib/witnesses.py)."""
    from . import witnesses
    return witnesses.register(series)


def verbose(series, e, inline=False):
    """The entry with its sources as footnotes (or inline parentheticals): (text, [footnotes], [the note's other
    sentences]) (STYLE 6)."""
    us = units(e.get("c") or "")
    reg = register(series)
    rows = resolve(e)
    per = []
    for i, _ in enumerate(us):
        L = LETTERS[i]
        mine = [(k, key, pin, note, item) for r, k, key, pin, note, u, item in rows if k and u not in (None, "?") and L in u]
        vias = {(key, pin): note for k, key, pin, note, _ in mine if k == "via"}
        out = []
        for k, key, pin, note, item in mine:
            if k == "card" and (key, pin) in vias:          # the page and its note, one citation: "70 & n.36 (citing ...)"
                v = _render_row(series, e, "via", key, pin, vias[(key, pin)], item, reg)
                out.append(v.replace(f", {pin} n.", f", {pin} & n.", 1))
            elif k == "via" and any(k2 == "card" and (key2, pin2) == (key, pin) for k2, key2, pin2, _, _ in mine):
                continue
            else:
                out.append(_render_row(series, e, k, key, pin, note, item, reg))
        per.append(tuple(out))
    q = [(_render_row(series, e, k, key, pin, None if k == "card" else note, item, reg), item)     # the item's own
         for r, k, key, pin, note, u, item in rows if u == "?"]                                # parentheticals follow
    asked = []
    for t, it in q:                              # a link's row is its item whole, its parentheticals in it already
        m = re.search(r"(\(.*\))$", it or "") if t != it else None
        asked.append(f"{t} {m.group(1)}" if m else t)
    apart = asked and len(set(per)) > 1          # some of the line's sources tied to a part of it, these to none
    text, notes = [], []
    for i, u in enumerate(us):
        text.append(u)
        last = i + 1 == len(us)
        if last or per[i + 1] != per[i]:
            srcs = list(per[i]) + (asked if last and not apart else [])
            if not srcs:
                continue
            if inline:
                text[-1] = text[-1] + " (" + "; ".join(srcs) + ")"
            else:
                notes.append("; ".join(srcs) + ".")
                text[-1] = text[-1] + f"[^{len(notes)}]"
    if apart:
        t = "Not yet matched to a sentence: " + "; ".join(asked) + "."
        if inline:
            text.append(f"({t})")
        else:
            notes.append(t)
    return " ".join(text), notes, note_parts(e.get("n"))[1]
