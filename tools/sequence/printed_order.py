"""The printed-order sweep by script (queue item 22b; the owner, Nov. 29, 2026: "Do everything by script that can be
done by script. Then do the rest by hand."; owner-rulings 93). For every day of the calendar it writes the `follows`
links that the order of a chronology's pages settles alone, and lists the pairs it cannot settle for readers.

    python3 -I tools/sequence/printed_order.py [--from YYYY-MM] [--until YYYY-MM] [--patch P] [--hand T] [--stats]

Reads the tree and the held patch (inbox/held/2026-11-25-rerule-printed-c-sweep.yaml); writes the patch
(inbox/2026-11-29-sequence-printed-script.yaml) and the hand list (notes/sequence/printed-hand-2026-11-29.tsv). Merges
nothing: the patch goes through `./bib patch-check` and the merge like any other.

STYLE
1. The works (WORKS). A work has the presumption of "the printed order alone" (the reader's brief, R25c; owner-rulings
   56) where it is a chronology (a nianpu, a dashiji), a diary, or a collection its editors sort by time, and its cites
   in the calendar give a page. Decided by the card's title, read in the catalogue (`./bib works show`), for every
   card that two or more entries of one day cite with a page: a nianpu or a dashiji (`printed`); a diary or journal
   (`diary`); a volume of documents, texts or recordings printed by their dates (`documents`: Mao's *Wengao*, the
   *Jianguo yilai zhongyao wenxian xuanbian*, *Văn kiện Đảng toàn tập*, AAPD 1962, the Khrushchev 1964 volume,
   Brezhnev's working notes, *Taking Charge*). A diary's link says "the diary's order alone", the words of
   owner-rulings 55, the third default; every other, "the printed order alone". Not given it: a narrative book (56,
   reading 5: its pages count only where it tells the day through, which a script cannot see), a history or a memoir
   (*Lich su khang chien*, Wu Lengxi, Bu Weihua), the command histories, a weekly (*CQ Weekly Report*), the Gallup
   volumes (a day's releases go out together), a record of a sitting (the conference minutes, a convention's
   Proceedings: their own default, the record of the sitting), an agenda or a program (56, reading 2), Malin's notes
   (55, the fifth default), and the cards cited by date and not by page (the Mao nianpu, the *Ilchi*). The Public Papers
   and FRUS are cited as links, not cards, and are not swept.
2. A cite. Every item of the note's sentences that opens with the card, outside "To check:", "Check:" and the note's
   own sentences ("The order:", "See", "Made public"): its volume (a Roman numeral), its pages (each page and range
   given: "919–20" is 919 to 920; a note on a page, its page), and the date that opens its parenthetical, if any. A
   cite with no page (a date, a document number alone, front matter in Roman) gives no order.
3. Who takes part. An entry of one day (`date` a day, `when` not a span: "June 1–2", "June 1 and 3", "By June 1");
   its cite's parenthetical, where it opens with a date, of the entry's own day (an item under a heading of two dates
   or printed inside another day's item is not among the day's items: the audit of group c, `audit-printed-c.md`).
   In a collection of `documents` and in a `diary` a text's place is its own date, not the event's (a memorandum of
   the 12th on a talk of the 10th; a diary's account "the next day"): a cite takes part only where its parenthetical
   dates the text to the entry's day; without one, its pairs go to the hand list (`the text's date not given`). A
   cite of an editor's note in such a collection ("Aug. 26, 1962; note 1 to Mao's note of Aug. 22") stands with the
   text it annotates, whatever its date: its pairs go to the hand list (`a note to another text`).
4. The pages' order. A is printed before B where A's first page is before B's and A's last is not after B's last
   (A on 482–83, B on 483: B begins where A ends); an entry citing the work at two places, each of them so. Two cites
   of one first page (`same page`), or one inside the other's pages (`pages overlap`), or in two volumes, give no
   order: the pair goes to the hand list. A link names the entry directly before in that order (the order's covering
   pairs), never one further back: B on 484 after A on 483, not after Z on 482.
5. What stops a link, each sending the pair to the hand list with its reason:
   - `out of order that day`: the volume is shown out of the order of time on that day, by an audit's note
     (OUT_OF_ORDER, with the note it comes from; *Freedom of Communications*, Part 1, on the days of 56, reading 3), or
     by two entries of the day whose times (`time`, a record `time_range`) or parts of the day (in `when`, `c` or the
     cite's parenthetical: "morning", "下午", "4 p.m."; a line naming another day, "the next morning", gives none)
     stand against the pages (56, reading 3: no presumption on that day). The entries' own pair says `a time bears on
     it`.
   - `volumes disagree`: a second work of WORKS cited by both prints them the other way; every link on the pages
     between them in either work goes too.
   - `an existing link bears on it`: the tree's `follows` already put B before A (directly or through others), or the
     link would close a cycle with them.
   - `a subentry`: one of the two is a part of an entry (`part_of`) and the other not its sibling: a subentry follows
     only its siblings, and the day's order places its parent (subentries.py, STYLE 4).
   - `the cite says out of order` ("printed out of order" in its parenthetical), `an appendix, out of order`
     (APPENDIX: *Freedom of Communications* from p. 962), `a paper, printed among the day's releases` (PAPERS: in
     *Freedom of Communications* a statement, letter, telegram or message stands with the day's releases, not at its
     hour; audit-printed-a.md, Sept. 6, 1960), `pages far apart` (a chronology's or a diary's two cites more
     than GAP pages apart, GAPS for a volume whose day runs longer: one day's items do not run so far, and the later is
     likely a note or a retelling).
   - `an audit read the page and wrote no link`: in the ten months the audit of group c swept page by page (SWEPT),
     a pair that is neither in the tree nor among its held links is one it read and left (an item abroad, an entry of
     two acts to be split first, a list "separately"): its reading stands until a reader takes it up. The same for
     a day that a note of the other groups of the re-ruling names in a line leaving a pair unlinked (noted_days:
     "No link", "no presumption"), whichever pair the line means: `a note of the re-ruling leaves a pair of the day
     unlinked`.
   - `a note bears on it`: a "Check:" of either entry speaks of the order ("order", "came first", "before or after",
     "printed before"), or either note names the other in a sentence of its own that is not "See [[id]]".
   Not listed, counted: a pair the tree's `follows` already settle; a pair whose two record times already place them
   the same way (a clock already places an entry: R25c); an entry of a span or a cite under another date's heading.
6. The held links (inbox/held/2026-11-25-rerule-printed-c-sweep.yaml; the owner, Nov. 25, 2026: "Hold the 171 links
   until they have a second reader."). Each is held to 3–5 on its own basis's card: one whose two pages are in order
   and that nothing stops goes into the patch, the same op as the sweep's where the sweep found it; the rest go to the
   hand list, marked `held`; one the times or the tree already place is counted.
7. The op. `follows: {id: B, add: [A], basis: 'the printed order alone ([[w.card]], II, 482, 483)'}`, both pages as
   the two entries cite them, A's first; two works, both, by a semicolon ("([[w.a]], 269, 270; [[w.b]], 800, 801)");
   a diary, "the diary's order alone (...)"; a pair of one page that the page's text orders (the second script,
   tools/sequence/page_order.py, through day()'s hooks), "([[w.card]], II, 482, its order on the page)". Two entries
   directly before B on the same basis: one op, both added. A
   link is added only where it closes no cycle with the tree's links and the patch's, and puts no entry after one
   that the records' clocks place later.
8. The hand list: a row a pair, tab-separated: the entry, the entry it might follow (for a pair of one page, the
   order is not known: the second named is the other), the day, the work and both pages, the reason (5), and where
   the pair came from (`sweep`, `held`). A pair whose work gives no order (same page, pages overlap or far apart, a
   text undated, a note, a paper) and that the tree's links and the patch's order in the end is not listed; a pair
   with a reason against the order (a time, a volume, a link, a note, a reading) is, so that a reader sees it.
"""
import argparse
import collections
import datetime
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# STYLE 1: card -> "printed" (a chronology), "documents" (a collection of texts sorted by their dates) or "diary".
WORKS = {
    # chronologies: nianpu
    "w.zhou-enlai-nianpu-1949": "printed",
    "w.zhou-enlai-nianpu-1949-2020": "printed",
    "w.chen-yi-nianpu": "printed",
    "w.peng-zhen-nianpu-1902": "printed",
    "w.zhu-de-nianpu-xinbian": "printed",
    "w.deng-xiaoping-nianpu-1904": "printed",
    "w.chen-yun-nianpu-xiuding": "printed",
    "w.shaoqi-liu-shaoqi-nianpu-chronology": "printed",
    "w.peng-dehuai-nianpu": "printed",
    "w.liu-jixian-ye-jianying-nianpu": "printed",
    # chronologies: dashiji
    "w.zhou-enlai-waijiao-huodong": "printed",
    "w.zhonghua-renmin-gongheguo-waijiao-2001": "printed",
    "w.zhonghua-renmin-gongheguo-waijiao": "printed",
    # collections sorted by time
    "w.jianguo-yilai-mao-zedong": "documents",                   # Mao's *Wengao*
    "w.jianguo-yilai-zhongyao-wenxian": "documents",             # *Jianguo yilai zhongyao wenxian xuanbian*
    "w.van-kien-dang-toan": "documents",                         # *Văn kiện Đảng toàn tập*
    "w.communications-freedom-of-communications-part": "printed",   # Kennedy's speeches, "day by day"
    "w.taking-charge": "documents",                              # the Johnson tapes, by time
    "w.akten-zur-auswartigen-politik": "documents",              # AAPD 1962, documents by date
    "w.khrushchev-1964-stenogrammy": "documents",                # documents by date
    "w.brezhnev-rabochie-i-dnevnikovye": "documents",            # working notes, by date
    # diaries
    "w.yang-shangkun-riji": "diary",
    "w.johnson-white-house-diary": "diary",
    "w.schlesinger-journals": "diary",
    "w.macmillan-diaries": "diary",
}

FOC = "w.communications-freedom-of-communications-part"
ZHOU, ZHOU3, CHEN, ZHU = "w.zhou-enlai-nianpu-1949", "w.zhou-enlai-nianpu-1949-2020", "w.chen-yi-nianpu", "w.zhu-de-nianpu-xinbian"
PENG, WENGAO, LIU, DASHIJI = "w.peng-zhen-nianpu-1902", "w.jianguo-yilai-mao-zedong", "w.shaoqi-liu-shaoqi-nianpu-chronology", "w.zhou-enlai-waijiao-huodong"
YANG, PENGDH = "w.yang-shangkun-riji", "w.peng-dehuai-nianpu"
RR = "notes/sequence/rerule/"

# STYLE 5: (card, day) -> the note that shows the volume out of the order of time that day.
OUT_OF_ORDER = {}
for _d in ("1960-08-26", "1960-08-30", "1960-09-06", "1960-09-09", "1960-09-13", "1960-09-22", "1960-10-03",
           "1960-10-12", "1960-10-14", "1960-10-22", "1960-11-05"):
    OUT_OF_ORDER[(FOC, _d)] = RR + "printed-a.md, audit-printed-a.md (owner-rulings 56, reading 3)"
for _c, _d, _n in [
        (ZHOU, "1962-06-15", "audit-printed-c.md"), (ZHOU, "1962-07-11", "audit-printed-c.md"),
        (ZHOU, "1962-10-27", "audit-printed-c.md"), (ZHOU, "1963-01-31", "audit-printed-c.md"),
        (ZHOU, "1963-04-21", "audit-printed-c.md"), (ZHOU, "1963-09-05", "audit-printed-c.md"),
        (ZHOU, "1963-09-30", "audit-printed-c.md"), (ZHOU, "1963-12-15", "audit-printed-d.md"),
        (ZHOU, "1963-12-19", "audit-printed-d.md"), (ZHOU, "1965-06-28", "audit-printed-f.md"),
        (ZHOU3, "1966-04-01", "printed-f.md, audit-printed-f.md"),
        (ZHU, "1962-03-03", "audit-printed-b.md"), (ZHU, "1962-06-09", "audit-printed-c.md"),
        (ZHU, "1963-04-01", "audit-printed-c.md"),
        (WENGAO, "1962-06-27", "audit-printed-c.md"),
        (PENG, "1964-06-17", "audit-printed-d.md"), (PENG, "1966-03-03", "audit-printed-f.md"),
        (CHEN, "1964-01-20", "audit-printed-d.md"), (CHEN, "1964-02-29", "audit-printed-d.md"),
        (CHEN, "1965-06-05", "audit-printed-f.md"), (CHEN, "1968-08-05", "audit-printed-h.md"),
        (LIU, "1963-04-13", "audit-printed-c.md"),
        (DASHIJI, "1965-02-17", "audit-printed-e.md"), (DASHIJI, "1965-06-23", "audit-printed-f.md"),
        (PENGDH, "1968-02-05", "audit-printed-h.md"),
        (YANG, "1965-02-22", "archive/rulings/owner-rulings.md, ruling 55 (audit-1965-02.md)")]:
    OUT_OF_ORDER[(_c, _d)] = _n if _n.startswith("notes/") else RR + _n

# STYLE 5: the ten months the audit of group c swept page by page (audit-printed-c.md): a pair it read and left unlinked
# is its reading of the page, not a gap; the script does not write over it.
SWEPT = {"1962-06", "1962-07", "1962-10", "1962-11", "1963-01", "1963-04", "1963-05", "1963-06", "1963-07", "1963-09"}
SWEPT_WHY = "an audit read the page and wrote no link (notes/sequence/rerule/audit-printed-c.md)"

HELD = os.path.join("inbox", "held", "2026-11-25-rerule-printed-c-sweep.yaml")
PATCH = os.path.join("inbox", "2026-11-29-sequence-printed-script.yaml")
HAND = os.path.join("notes", "sequence", "printed-hand-2026-11-29.tsv")

MONTHS = r"(?:Jan\.|Feb\.|Mar\.|Apr\.|May|June|July|Aug\.|Sept\.|Oct\.|Nov\.|Dec\.)"
MONTH_NO = {m: i + 1 for i, m in enumerate(["Jan.", "Feb.", "Mar.", "Apr.", "May", "June", "July", "Aug.", "Sept.",
                                             "Oct.", "Nov.", "Dec."])}
ROMAN = re.compile(r"^[IVXLC]+$")
PAGE = re.compile(r"^(\d+)(?:\s*[–-]\s*(\d+))?(?:\s*(?:&\s*)?nn?\b.*|\s*n\.\S*)?$")
PAREN_DATE = re.compile(r"^(" + MONTHS + r") (\d{1,2})(\s*(?:[–-]|and |to )\s*(?:" + MONTHS + r" )?\d{1,2})?,? (\d{4})")
SPAN_WHEN = re.compile(r"[–-]|\band\b|\bor\b|\?|^By |, \d{1,2}(?:,|$| and)")
SEE_ONLY = re.compile(r"^See (?:\[\[[^\]]+\]\](?:,? (?:and )?)?)+\.?$")
ORDER_WORDS = re.compile(r"\border\b|\b(?:came|comes|was|is) (?:first|before|after)\b|\bbefore or after\b|\bprinted "
                         r"(?:before|after|first|second)\b|\bwhich (?:was|came) first\b", re.I)
OWN = ("To check: ", "Check: ", "The order: ", "See ", "Made public", "Names: ", "Reply: ", "Bibliography: ")

Cite = collections.namedtuple("Cite", "card vol first last text paren spans")


def _end(a, b):
    """The last page of a range written short: 919–20 -> 920, 508–9 -> 509."""
    if b is None:
        return a
    if len(b) < len(a):
        b = a[:len(a) - len(b)] + b
    return b


def pages(rest):
    """(vol, first, last, text, spans) from what follows the card in an item (', II, 482–83'), or None where no page is
    given (STYLE 2). text is the pinpoint as written, without the volume; spans, each page or range as (from, to)."""
    rest = rest.strip()
    if not rest.startswith(","):
        return None
    toks = [t.strip() for t in rest[1:].split(",")]
    vol = None
    if toks and ROMAN.match(toks[0]):
        vol = toks.pop(0)
    spans, kept = [], []
    for t in toks:
        if not t:
            continue
        m = PAGE.match(t)
        if not m:
            if spans and re.match(r"^nn?\.", t):     # "309 n.8a, n.8b": the notes of the page before
                kept.append(t)
                continue
            break
        a, b = m.group(1), _end(m.group(1), m.group(2))
        if int(b) < int(a):
            return None
        spans.append((int(a), int(b)))
        kept.append(t)
    if not spans:
        return None
    return vol, min(a for a, _ in spans), max(b for _, b in spans), ", ".join(kept), tuple(spans)


def _split_paren(x):
    """(the item without its closing parenthetical, the parenthetical's text or '')."""
    x = x.strip()
    if x.endswith(")"):
        depth = 0
        for i in range(len(x) - 1, -1, -1):
            depth += (x[i] == ")") - (x[i] == "(")
            if depth == 0:
                return x[:i].rstrip(), x[i + 1:-1]
    return x, ""


def cites(n):
    """{card: Cite} for the cards of WORKS that the note cites with a page (STYLE 2); one card cited twice, its pages
    joined (first of the firsts, last of the lasts), the text of each kept."""
    from_nm = _nm()
    out = {}
    for s in from_nm.sentences(n or ""):
        if s.startswith(OWN):
            continue
        body = s[:-1] if s.endswith(".") else s
        for x in from_nm.items(body):
            c = from_nm.card(x)
            if not c or c not in WORKS:
                continue
            head, paren = _split_paren(x)
            p = pages(head[head.index("]]") + 2:])
            if not p:
                continue
            vol, a, b, text, spans = p
            if c in out:
                o = out[c]
                if o.vol != vol:
                    out[c] = o._replace(vol="?")
                    continue
                more = [t for t in text.split(", ") if t not in o.text.split(", ")]
                out[c] = Cite(c, vol, min(o.first, a), max(o.last, b), ", ".join([o.text] + more),
                              o.paren + "; " + paren, tuple(sorted(set(o.spans) | set(spans))))
            else:
                out[c] = Cite(c, vol, a, b, text, paren, spans)
    return out


_NM = []


def _nm():
    if not _NM:
        try:
            from bib import notemerge
        except ImportError:
            sys.path.insert(0, ROOT)
            from tools.bib import notemerge
        _NM.append(notemerge)
    return _NM[0]


def one_day(e):
    """The entry is of one day (STYLE 3): a day's date, and `when` no span."""
    d = str(e.get("date") or "")
    return len(d) == 10 and "when" in e and not SPAN_WHEN.search(str(e.get("when") or ""))


def paren_day(paren, year):
    """'1962-06-10' for a parenthetical opening "June 10, 1962", 'span' for "June 10–12, 1962", None for none."""
    m = PAREN_DATE.match(paren.strip())
    if not m:
        return None
    if m.group(3):
        return "span"
    return f"{m.group(4)}-{MONTH_NO[m.group(1)]:02d}-{int(m.group(2)):02d}"


# STYLE 5: the parts of a day, as hours of the local day (from, to); an hour after midnight could open the day or
# close the night's work, and so is the whole night.
BANDS = [
    (re.compile(r"\b(?:predawn|before dawn|dawn)\b|凌晨|清晨"), (0, 6)),
    (re.compile(r"\b(?:morning|forenoon)\b|上午|早晨|早上"), (6, 12)),
    (re.compile(r"\b(?:noon|midday)\b|中午"), (11, 14)),
    (re.compile(r"\bafternoon\b|下午"), (12, 19)),
    (re.compile(r"\b(?:evening|tonight)\b|晚上|傍晚|晚"), (17, 24)),
    (re.compile(r"\b(?:night|midnight)\b|深夜|夜"), (19, 30)),
]
CLOCK = re.compile(r"\b(\d{1,2})(?::(\d\d))?\s*([ap])\.m\.")
CN_CLOCK = re.compile(r"(上午|中午|下午|晚上|晚)?(\d{1,2})[时點点]")
OTHER_DAY = re.compile(r"\b(?:next|following|previous|day before|day after|of the \d|\d{1,2}(?:st|nd|rd|th)\b)", re.I)


def day_parts(text):
    """(from, to) hours the words of a line allow, or None: every part of the day and clock time it names (STYLE 5). A
    line that names another day ("the next morning") gives none."""
    if not text or OTHER_DAY.search(text):
        return None
    hits = []
    for rx, span in BANDS:
        if rx.search(text):
            hits.append(span)
    for m in CLOCK.finditer(text):
        h = int(m.group(1)) % 12 + (12 if m.group(3) == "p" else 0)
        hits.append((0, 30) if h < 5 else (h, h))
    for m in CN_CLOCK.finditer(text):
        h = int(m.group(2))
        if m.group(1) in ("下午", "晚上", "晚") and h < 12:
            h += 12
        hits.append((0, 30) if h < 5 else (h, h))
    if not hits:
        return None
    return min(a for a, _ in hits), max(b for _, b in hits)


def clock(e):
    """(from, to) of the entry's record place in the day, UTC datetimes: a `time`, or a `time_range` drawn from a record
    (not a kind range: dayorder STYLE 5); None where none."""
    t = _instant(e.get("time"))
    if t:
        return t, t
    r = e.get("time_range")
    if isinstance(r, (list, tuple)) and len(r) == 2 and e.get("range_basis") != "kind":
        a, b = _instant(r[0]), _instant(r[1])
        if a and b:
            return a, b
    return None


def _instant(t):
    m = re.match(r"^(\d{4}-\d{2}-\d{2})T(\d{2}):(\d{2})(?::(\d{2}))?Z$", str(t or ""))
    if not m:
        return None
    try:
        return datetime.datetime.fromisoformat(f"{m.group(1)}T{m.group(2)}:{m.group(3)}:{m.group(4) or '00'}")
    except ValueError:
        return None


def before(a, b):
    """True where Cite a is printed before Cite b (STYLE 4), False where after, None where the pages give no order."""
    if a.vol != b.vol or a.vol == "?":
        return None
    sa, sb = a.spans or ((a.first, a.last),), b.spans or ((b.first, b.last),)
    if all(x[0] < y[0] and x[1] <= y[1] for x in sa for y in sb):
        return True
    if all(y[0] < x[0] and y[1] <= x[1] for x in sa for y in sb):
        return False
    return None


def why_no_order(a, b):
    if a.vol != b.vol or a.vol == "?":
        return "two volumes"
    if a.first == b.first:
        return "same page"
    return "pages overlap"


def against(ea, eb, ca, cb):
    """A reason where the record of the two entries puts b (printed after a) before a: their times, or their parts
    of the day (STYLE 5); None where nothing does."""
    ta, tb = clock(ea), clock(eb)
    if ta and tb:
        return "a time bears on it" if tb[1] < ta[0] else None
    pa = day_parts(" ".join([str(ea.get("when") or ""), str(ea.get("c") or ""), ca.paren]))
    pb = day_parts(" ".join([str(eb.get("when") or ""), str(eb.get("c") or ""), cb.paren]))
    if pa and pb and pb[1] < pa[0]:
        return "a time bears on it"
    return None


NOTE_CITE = re.compile(r"notes? \d")   # "Aug. 26, 1962; note 1 to Mao's note of Aug. 22": the cite is an editor's note
DATED = ("documents", "diary")   # STYLE 3: the kinds whose cites take part only where the text is dated to the day
GAP = 4     # STYLE 5: the most pages between two items of one day's heading in a chronology or a diary
GAPS = {FOC: 30}            # a day of Kennedy's speeches runs to thirty pages
APPENDIX = {FOC: 960}       # from p. 962 the texts are printed out of order (notes/sequence/1960-10.md)
# Kennedy's statements, letters, telegrams and messages: the volume prints them among the day's releases, not at their
# hour (audit-printed-a.md: "the Sept. 6 statement sits among releases printed at the day's end").
PAPERS = {FOC: re.compile(r"\b(?:statements?|letters?|telegrams?|messages?|releases?|released|advertisement|by wire)\b", re.I)}


def placed(card, ca, cb, date, ents=()):
    """A reason the pages may not be the day's items, or None (STYLE 5): a cite that says it is printed out of order, or
    in an appendix printed out of order (APPENDIX); two cites of a chronology or a diary further apart than one day's
    items run (GAP, GAPS: the later is likely a note or a retelling). A collection of documents is held to its texts'
    dates instead (day: `undated`)."""
    if any("out of order" in x.paren for x in (ca, cb)):
        return "the cite says out of order"
    if card in APPENDIX and max(ca.last, cb.last) >= APPENDIX[card]:
        return "an appendix, out of order"
    if card in PAPERS and any(PAPERS[card].search(str(e.get("c") or "")) for e in ents):
        return "a paper, printed among the day's releases"
    if WORKS.get(card) not in DATED and cb.first - ca.last > GAPS.get(card, GAP):
        return "pages far apart"
    return None


def times_agree(ea, eb):
    """The two record places already put a before b (STYLE 5: counted, no link): a's ends where b's begins or before,
    two equal instants aside (there the link breaks the tie)."""
    ta, tb = clock(ea), clock(eb)
    if not (ta and tb):
        return False
    return ta[1] < tb[0] or (ta[1] == tb[0] and not (ta[0] == ta[1] and tb[0] == tb[1]))


def note_bears(ea, eb):
    """STYLE 5: a Check of either entry on the order, or either note naming the other outside a "See"."""
    nm = _nm()
    for x, y in ((ea, eb), (eb, ea)):
        for s in nm.sentences(str(x.get("n") or "")):
            if s.startswith("The order: "):
                continue
            if s.startswith("Check: ") and ORDER_WORDS.search(s):
                return True
            if f"[[{y['id']}]]" in s and not SEE_ONLY.match(s):
                return True
    return False


def reach(graph, a, b):
    """b is reached from a over graph (id -> the ids it follows): a follows b, directly or through others."""
    seen, todo = set(), [a]
    while todo:
        x = todo.pop()
        for y in graph.get(x, ()):
            if y == b:
                return True
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return False


Link = collections.namedtuple("Link", "later earlier card pa pb")
Hand = collections.namedtuple("Hand", "later earlier date card pa pb reason source")


def basis(links):
    """The op's basis for one follower's links on the same works (STYLE 7): each work's pinpoints, both pages."""
    parts = {"printed": [], "documents": [], "diary": []}
    seen = set()
    for l in links:
        if l.card in seen:
            continue
        seen.add(l.card)
        vol = l.pa.vol + ", " if l.pa.vol else ""
        if before(l.pa, l.pb):
            parts[WORKS[l.card]].append(f"[[{l.card}]], {vol}{l.pa.text}, {l.pb.text}")
        else:                                     # one page: its text gives the order (page_order.py, STYLE 7)
            pins = l.pa.text if l.pa.text == l.pb.text else f"{l.pa.text}, {l.pb.text}"
            where = "page" if l.pa.last == l.pa.first == l.pb.first == l.pb.last else "pages"
            parts[WORKS[l.card]].append(f"[[{l.card}]], {vol}{pins}, its order on the {where}")
    out = []
    if parts["printed"] or parts["documents"]:
        out.append("the printed order alone (" + "; ".join(parts["printed"] + parts["documents"]) + ")")
    if parts["diary"]:
        out.append("the diary's order alone (" + "; ".join(parts["diary"]) + ")")
    return "; ".join(out)


NOTED_RX = re.compile(r"(?i)\bno link\b|\bwrote no link|\bno presumption\b|\bunlinked\b|\bwrote none\b")
DATE_RX = re.compile(r"\b(" + MONTHS + r") (\d{1,2})(?:, (19\d\d))?")


def noted_days(root=ROOT):
    """{day: note}: the days a note of the re-ruling (notes/sequence/rerule/, groups a to h but c, which SWEPT covers)
    names in a line that leaves a pair unlinked ("No link", "no presumption", "unlinked"); STYLE 5. A date without its
    year takes the year last named in the note."""
    import glob
    out = {}
    for f in sorted(glob.glob(os.path.join(root, "notes", "sequence", "rerule", "*printed-*.md"))):
        if f.endswith("-c.md"):
            continue
        text = open(f, encoding="utf-8").read()
        first = re.search(r"\b19[67]\d\b", text)
        yr = first.group(0) if first else None
        for line in text.splitlines():
            hit = NOTED_RX.search(line)
            for m in DATE_RX.finditer(line):
                yr = m.group(3) or yr
                if hit and yr:
                    out.setdefault(f"{yr}-{MONTH_NO[m.group(1)]:02d}-{int(m.group(2)):02d}", os.path.relpath(f, root))
    return out


# STYLE 8: the reasons that say only that the work gives no order; a pair of these that the links order is not listed
NO_ORDER = ("same page", "pages overlap", "two volumes", "pages far apart", "the text's date not given",
            "a note to another text", "a span", "a paper", "an appendix", "the cite says", "the work gives no page")


def day(entries, existing, held=(), noted=None, text_order=None, dated=None):
    """One day's sweep: (links, hand rows, counts). entries: the day's entries (dicts); existing: id -> the ids it
    follows in the tree (aliases resolved); held: [(later, earlier, card)] of the held patch on this day; noted: the
    days the re-ruling's notes leave a pair unlinked (noted_days). Two hooks, both None here and given by
    tools/sequence/page_order.py (its STYLE): text_order(card, {id: Cite}, {id: entry}, date) -> {(a, b): True} for
    pairs of one page that the page's own text orders; dated(card, entry, Cite, entries) -> True where the page shows
    the text under the entry's dated heading (a cite without the day's date then takes part, STYLE 3)."""
    noted = noted or {}
    counts = collections.Counter()
    es = {e["id"]: e for e in entries}
    date = str(entries[0].get("date"))
    by_card = collections.defaultdict(dict)        # card -> id -> Cite
    undated = collections.defaultdict(dict)        # card -> id -> Cite: a text cited without the day's date
    aside = {}                                     # (card, id) -> the reason, where it is not the date
    for e in entries:
        if not one_day(e):
            if cites(e.get("n")):
                counts["a span"] += 1
            continue
        for c, ct in cites(e.get("n")).items():
            pd = paren_day(ct.paren.split("; ")[0], date[:4])
            if pd == "span" or (pd and pd != date):
                counts["another day's heading"] += 1
                continue
            if WORKS[c] in DATED and pd != date and not (dated and dated(c, e, ct, entries)):
                undated[c][e["id"]] = ct          # STYLE 3: a text's place is its own date
                continue
            if WORKS[c] == "documents" and NOTE_CITE.match((ct.paren.split("; ") + [""])[1]):
                undated[c][e["id"]] = ct          # STYLE 3: a note stands with the text it annotates
                aside[(c, e["id"])] = "a note to another text"
                continue
            by_card[c][e["id"]] = ct
    cand, hand, settled = [], [], set()
    orders = {}                                   # card -> {(a, b): True where a printed before b}
    for c, got in by_card.items():
        ids = sorted(got)
        o = {}
        for i in ids:
            for j in ids:
                if i != j and before(got[i], got[j]):
                    o[(i, j)] = True
        if text_order and len(got) > 1:
            o = _with_text(o, text_order(c, got, es, date), ids)
        orders[c] = o
    for c, got in by_card.items():
        if len(got) < 2:
            continue
        o = orders[c]
        ids = sorted(got)
        cover = [(a, b) for (a, b) in o if not any((a, k) in o and (k, b) in o for k in ids)]
        bad_day = OUT_OF_ORDER.get((c, date))
        bad_pairs = {}
        for (a, b) in o:
            r = against(es[a], es[b], got[a], got[b])
            if r:
                bad_pairs[(a, b)] = r
        if bad_pairs and not bad_day:
            bad_day = "the entries' times or parts of the day"
        disagree = set()
        for c2, o2 in orders.items():
            if c2 == c:
                continue
            for (a, b) in o:
                if (b, a) in o2:
                    disagree.add((a, b))
        for (a, b) in cover:
            row = (b, a, c, got[a], got[b])
            if reach(existing, b, a):
                counts["settled already"] += 1
                settled.add((b, a))
                continue
            if times_agree(es[a], es[b]):
                counts["times already place them"] += 1
                settled.add((b, a))
                continue
            if bad_day:
                reason = bad_pairs.get((a, b)) or f"out of order that day ({bad_day})"
            elif any((x == a or (x, a) in o) and (y == b or (b, y) in o) for (x, y) in disagree):
                reason = "volumes disagree"
            elif reach(existing, a, b):
                reason = "an existing link bears on it"
            elif es[a].get("part_of") != es[b].get("part_of"):
                reason = "a subentry"
            elif placed(c, got[a], got[b], date, (es[a], es[b])):
                reason = placed(c, got[a], got[b], date, (es[a], es[b]))
            elif note_bears(es[a], es[b]):
                reason = "a note bears on it"
            else:
                cand.append(Link(*row))
                continue
            hand.append(Hand(b, a, date, c, got[a], got[b], reason, "sweep"))
        for i, a in enumerate(ids):                # the pairs the pages leave open
            for b in ids[i + 1:]:
                if (a, b) in o or (b, a) in o:
                    continue
                if reach(existing, a, b) or reach(existing, b, a):
                    counts["settled already"] += 1
                    continue
                if times_agree(es[a], es[b]) or times_agree(es[b], es[a]):
                    counts["times already place them"] += 1
                    continue
                hand.append(Hand(b, a, date, c, got[a], got[b], why_no_order(got[a], got[b]), "sweep"))
    for c, und in undated.items():                # a document without its date: no order from its page
        both = dict(by_card.get(c, {}), **und)
        ids = sorted(both)
        for i, a in enumerate(ids):
            for b in ids[i + 1:]:
                if a not in und and b not in und:
                    continue
                if reach(existing, a, b) or reach(existing, b, a):
                    counts["settled already"] += 1
                    continue
                if times_agree(es[a], es[b]) or times_agree(es[b], es[a]):
                    counts["times already place them"] += 1
                    continue
                x, y = (a, b) if before(both[a], both[b]) is not False else (b, a)
                why = aside.get((c, a)) or aside.get((c, b)) or "the text's date not given"
                hand.append(Hand(y, x, date, c, both[x], both[y], why, "sweep"))
    for (later, earlier, c) in held:              # STYLE 6
        got = by_card.get(c, {})
        if c in undated and (later in undated[c] or earlier in undated[c]):
            u = dict(got, **undated[c])
            why = aside.get((c, later)) or aside.get((c, earlier)) or "the text's date not given"
            hand.append(Hand(later, earlier, date, c, u.get(earlier), u.get(later), why, "held"))
            continue
        if later not in got or earlier not in got:
            ca, cb = cites(es.get(earlier, {}).get("n")).get(c), cites(es.get(later, {}).get("n")).get(c)
            why = ("a span, or under another date's heading" if ca and cb else "the work gives no page for one of them")
            hand.append(Hand(later, earlier, date, c, ca, cb, why, "held"))
            continue
        ca, cb = got[earlier], got[later]
        b = before(ca, cb)
        if b is None and (earlier, later) in orders.get(c, {}):     # the page's text (page_order.py)
            b = True
        elif b is None and (later, earlier) in orders.get(c, {}):
            b = False
        if b is None and (times_agree(es[earlier], es[later]) or times_agree(es[later], es[earlier])
                          or reach(existing, later, earlier) or reach(existing, earlier, later)):
            counts["held, one page, placed by the times or the tree"] += 1
            continue
        if b is None:
            hand.append(Hand(later, earlier, date, c, ca, cb, why_no_order(ca, cb), "held"))
            continue
        if b is False:
            hand.append(Hand(later, earlier, date, c, ca, cb, "the pages give the other order", "held"))
            continue
        if any(l.later == later and l.earlier == earlier for l in cand):
            counts["held, found by the sweep"] += 1
            continue
        prior = [h for h in hand if h.later == later and h.earlier == earlier and h.card == c]
        if prior:
            hand.remove(prior[0])
            hand.append(prior[0]._replace(source="held"))
            continue
        if (later, earlier) in settled or reach(existing, later, earlier):
            counts["held, settled already"] += 1
            continue
        o = orders[c]
        bad_day = OUT_OF_ORDER.get((c, date))
        r = against(es[earlier], es[later], ca, cb)
        dis = any((later, earlier) in o2 for c2, o2 in orders.items() if c2 != c)
        if bad_day or r:
            reason = r or f"out of order that day ({bad_day})"
        elif dis:
            reason = "volumes disagree"
        elif reach(existing, earlier, later):
            reason = "an existing link bears on it"
        elif es[earlier].get("part_of") != es[later].get("part_of"):
            reason = "a subentry"
        elif placed(c, ca, cb, date, (es[earlier], es[later])):
            reason = placed(c, ca, cb, date, (es[earlier], es[later]))
        elif note_bears(es[earlier], es[later]):
            reason = "a note bears on it"
        else:
            counts["held, not direct in the sweep's order"] += 1
            cand.append(Link(later, earlier, c, ca, cb))
            continue
        hand.append(Hand(later, earlier, date, c, ca, cb, reason, "held"))
    # one link a pair, its works joined; then each added only where it closes no cycle and breaks no clock
    pairs = collections.OrderedDict()
    for l in cand:
        pairs.setdefault((l.later, l.earlier), []).append(l)
    graph = {k: set(v) for k, v in existing.items()}
    links = []
    held_pairs = {(l, e) for l, e, _ in held}
    for (later, earlier), ls in pairs.items():
        why = (SWEPT_WHY if date[:7] in SWEPT else
               f"a note of the re-ruling leaves a pair of the day unlinked ({noted[date]})" if date in noted else None)
        if why and (later, earlier) not in held_pairs:
            for l in ls:
                hand.append(Hand(later, earlier, date, l.card, l.pa, l.pb, why, "sweep"))
            continue
        if reach(graph, earlier, later):
            for l in ls:
                hand.append(Hand(later, earlier, date, l.card, l.pa, l.pb, "an existing link bears on it", "sweep"))
            continue
        graph.setdefault(later, set()).add(earlier)
        if _clock_broken(graph, es, later, earlier):
            graph[later].discard(earlier)
            for l in ls:
                hand.append(Hand(later, earlier, date, l.card, l.pa, l.pb, "a time bears on it", "sweep"))
            continue
        links.append(ls)
    kept = []
    for h in hand:                                # a pair the links now order needs no reader (STYLE 8)
        if h.reason.startswith(NO_ORDER) and (reach(graph, h.later, h.earlier) or reach(graph, h.earlier, h.later)):
            counts["held, one page, ordered by the other links" if h.source == "held" else "open, ordered by the links"] += 1
        else:
            kept.append(h)
    hand = kept
    uniq = collections.OrderedDict()              # a pair once a work, the held row's reading where there is one
    for h in hand:
        k = (frozenset((h.later, h.earlier)), h.card)
        if k not in uniq or (h.source == "held" and uniq[k].source != "held"):
            uniq[k] = h
    return links, list(uniq.values()), counts


def _with_text(o, extra, ids):
    """The pages' order with the pairs the page's text orders (page_order.py), closed under transitivity; the text's
    pairs are left out where they would make a cycle with the pages' order."""
    if not extra:
        return o
    rel = set(o) | set(extra)
    changed = True
    while changed:
        changed = False
        for (a, b) in list(rel):
            for k in ids:
                if (b, k) in rel and (a, k) not in rel:
                    rel.add((a, k))
                    changed = True
    if any((b, a) in rel for (a, b) in rel):
        return o
    return {p: True for p in sorted(rel)}


def _clock_broken(graph, es, later, earlier):
    """The new link makes some entry that the day's records place earlier follow one they place later."""
    up = {earlier} | _ancestors(graph, earlier)    # what `later` now follows
    down = {later} | {x for x in graph if later in _ancestors(graph, x)}
    for a in up:
        for b in down:
            ta, tb = clock(es[a]) if a in es else None, clock(es[b]) if b in es else None
            if ta and tb and tb[1] < ta[0]:
                return True
    return False


def _ancestors(graph, x):
    seen, todo = set(), [x]
    while todo:
        for y in graph.get(todo.pop(), ()):
            if y not in seen:
                seen.add(y)
                todo.append(y)
    return seen


def ops(links):
    """The patch's ops (STYLE 7): a follower's links on one basis, one op."""
    by = collections.OrderedDict()
    for ls in links:
        later = ls[0].later
        by.setdefault((later, basis(ls)), []).append(ls[0].earlier)
    out = []
    for (later, b), earlier in by.items():
        out.append({"id": later, "add": earlier, "basis": b})
    return out


def _q(s):
    return "'" + str(s).replace("'", "''") + "'"


def render_patch(all_ops, by):
    lines = ["# The printed-order sweep, by script (owner-rulings 93; queue item 22b): tools/sequence/printed_order.py, its "
             "STYLE; the pairs it could not settle, notes/sequence/printed-hand-2026-11-29.tsv; the counts, "
             "notes/sequence/printed-script-2026-11-29.md.",
             "patch: 2026-11-29-sequence-printed-script", f"by: {_q(by)}", "ops:"]
    month = None
    for o in all_ops:
        m = o["id"].split(".")[1][:7]
        if m != month:
            month = m
            lines.append(f"# {m}")
        lines.append(f"- follows: {{id: {o['id']}, add: [{', '.join(o['add'])}], basis: {_q(o['basis'])}}}")
    return "\n".join(lines) + "\n"


def _pin(c):
    if not c:
        return "?"
    return (c.vol + ", " if c.vol else "") + c.text


def render_hand(rows):
    out = ["id\tmight follow\tday\twork and pages\twhy\tfrom"]
    for h in rows:
        out.append("\t".join([h.later, h.earlier, h.date, f"{h.card}: {_pin(h.pa)} | {_pin(h.pb)}", h.reason, h.source]))
    return "\n".join(out) + "\n"


def load_held(path):
    """[(later, earlier, card)] from the held patch."""
    import yaml
    d = yaml.safe_load(open(path, encoding="utf-8"))
    out = []
    for op in d.get("ops") or []:
        f = op.get("follows")
        if not f:
            continue
        m = re.search(r"\[\[(w\.[^\]]+)\]\]", str(f.get("basis") or ""))
        for a in f.get("add") or []:
            out.append((f["id"], a, m.group(1) if m else None))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="lo")
    ap.add_argument("--until", dest="hi")
    ap.add_argument("--patch", default=PATCH)
    ap.add_argument("--hand", default=HAND)
    ap.add_argument("--held", default=HELD)
    ap.add_argument("--stats", action="store_true")
    a = ap.parse_args(argv)
    sys.path.insert(0, ROOT)
    from tools.bib import store
    s = store.Series(ROOT)
    lst = s.lists["cal"]
    alias = {}
    days = collections.defaultdict(list)
    for _, e in lst.entries():
        for x in e.get("aliases") or []:
            alias[x] = e["id"]
        d = str(e.get("date") or "")
        if "when" in e and len(d) == 10:
            if a.lo and d[:7] < a.lo or a.hi and d[:7] > a.hi:
                continue
            days[d].append(e)
    held = collections.defaultdict(list)
    for later, earlier, c in load_held(os.path.join(ROOT, a.held)):
        held[later.split(".")[1]].append((later, alias.get(earlier, earlier), c))
    all_links, all_hand, counts = [], [], collections.Counter()
    noted = noted_days(ROOT)
    for d in sorted(days):
        es = days[d]
        if len(es) < 2:
            continue
        ids = {e["id"] for e in es}
        existing = {e["id"]: {alias.get(f, f) for f in store.as_list(e.get("follows"))} & ids for e in es}
        links, hand, c = day(es, existing, held.get(d, ()), noted)
        all_links += links
        all_hand += hand
        counts.update(c)
    all_ops = ops(all_links)
    with open(os.path.join(ROOT, a.patch), "w", encoding="utf-8") as f:
        f.write(render_patch(all_ops, "the script tools/sequence/printed_order.py (owner-rulings 93), Nov. 29, 2026; "
                                      "no reader yet"))
    with open(os.path.join(ROOT, a.hand), "w", encoding="utf-8") as f:
        f.write(render_hand(all_hand))
    if a.stats:
        _stats(all_links, all_hand, counts, all_ops)
    return all_links, all_hand, counts


def _stats(links, hand, counts, all_ops):
    print(f"links {len(links)}  ops {len(all_ops)}  hand {len(hand)}")
    print("by month:", dict(sorted(collections.Counter(ls[0].later.split('.')[1][:7] for ls in links).items())))
    print("by work:", collections.Counter(l.card for ls in links for l in ls).most_common())
    print("hand by reason:", collections.Counter(re.sub(r" \(.*", "", h.reason) for h in hand).most_common())
    print("hand by source:", collections.Counter(h.source for h in hand).most_common())
    print("hand held by reason:", collections.Counter(re.sub(r" \(.*", "", h.reason) for h in hand if h.source == "held").most_common())
    print("hand by month:", dict(sorted(collections.Counter(h.date[:7] for h in hand).items())))
    print("hand by work:", collections.Counter(h.card for h in hand).most_common())
    print("counts:", dict(counts))


if __name__ == "__main__":
    main()
