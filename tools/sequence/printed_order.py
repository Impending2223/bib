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
   in the calendar give a page. Decided by the card's title and kind, read from the catalogue (`./bib works show`) for
   every card that two or more entries of one day cite with a page: a card titled as a nianpu, a dashiji or a diary,
   or a volume of documents or texts printed by date. A diary's link says "the diary's order alone", the words of
   owner-rulings 55, the third default; every other, "the printed order alone". Not given it: a narrative book (56,
   reading 5: its pages count only where it tells the day through, which a script cannot see), a history or a memoir
   (*Lich su khang chien*, Wu Lengxi, Bu Weihua), the command histories, a weekly (*CQ Weekly Report*), the Gallup
   volumes (a day's releases go out together), a record of a sitting (the conference minutes, a convention's
   Proceedings: their own default, the record of the sitting), an agenda or a program (56, reading 2), Malin's notes
   (55, the fifth default), and the cards cited by date and not by page (the Mao nianpu, the *Ilchi*). The Public Papers
   and FRUS are cited as links, not cards, and are not swept.
2. A cite. Every item of the note's sentences that opens with the card, outside "To check:", "Check:" and the note's
   own sentences ("The order:", "See", "Made public"): its volume (a Roman numeral), its pages (the first and the last
   of every page and range given: "919–20" is 919 to 920), and the date that opens its parenthetical, if any. A cite
   with no page (a date, a document number alone, front matter in Roman) gives no order.
3. Who takes part. An entry of one day (`date` a day, `when` not a span: "June 1–2", "June 1 and 3", "By June 1");
   its cite's parenthetical, where it opens with a date, of the entry's own day (an item under a heading of two dates
   or printed inside another day's item is not among the day's items: the audit of group c, `audit-printed-c.md`).
4. The pages' order. A is printed before B where A's first page is before B's and A's last is not after B's last
   (A on 482–83, B on 483: B begins where A ends). Two cites of one first page, or one inside the other's pages, or in
   two volumes, give no order: the pair goes to the hand list. A link names the entry directly before in that order
   (the order's covering pairs), never one further back: B on 484 after A on 483, not after Z on 482.
5. What stops a link, each sending the pair to the hand list with its reason:
   - `out of order that day`: the volume is shown out of the order of time on that day, by an audit's note (OUT_OF_ORDER,
     with the note it comes from; *Freedom of Communications*, Part 1, on the days of 56, reading 3), or by two
     entries of the day whose times (`time`, a record `time_range`) or parts of the day (in `when`, `c` or the
     cite's parenthetical: "morning", "下午", "4 p.m.") stand against the pages (56, reading 3: no presumption on
     that day). The entries' own pair says `a time bears on it`.
   - `volumes disagree`: a second work of WORKS cited by both prints them the other way; every link on the pages
     between them in either work goes too.
   - `an existing link bears on it`: the tree's `follows` already put B before A (directly or through others), or the
     link would close a cycle with them.
   - `a note bears on it`: a "Check:" of either entry speaks of the order ("before", "after", "first", "order",
     "printed"), or either note names the other in a sentence of its own that is not "See [[id]]".
   Not listed, counted: a pair the tree's `follows` already settle; a pair whose two record times already place them
   the same way (a clock already places an entry: R25c).
6. The held links (inbox/held/2026-11-25-rerule-printed-c-sweep.yaml; the owner, Nov. 25, 2026: "Hold the 171 links
   until they have a second reader."). Each is held to 3–5 on its own basis's card: one whose two pages are in order
   and that nothing stops goes into the patch, the same op as the sweep's where the sweep found it; the rest go to the
   hand list, marked `held`.
7. The op. `follows: {id: B, add: [A], basis: 'the printed order alone ([[w.card]], II, 482, 483)'}`, both pages as
   the two entries cite them, A's first; two works, both, by a semicolon ("([[w.a]], 269, 270; [[w.b]], 800, 801)");
   a diary, "the diary's order alone (...)". Two entries directly before B on the same basis: one op, both added.
8. The hand list: a row a pair, tab-separated: the entry, the entry it might follow (for a pair of one page, the
   order is not known: the second named is the other), the day, the work and both pages, the reason (5), and where
   the pair came from (`sweep`, `held`). A pair ordered in the end by the tree's links and the patch's is not listed.
"""
import argparse
import collections
import datetime
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# STYLE 1: card -> "printed" (a chronology or a collection sorted by time) or "diary".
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
    "w.jianguo-yilai-mao-zedong": "printed",                   # Mao's *Wengao*
    "w.jianguo-yilai-zhongyao-wenxian": "printed",             # *Jianguo yilai zhongyao wenxian xuanbian*
    "w.van-kien-dang-toan": "printed",                         # *Văn kiện Đảng toàn tập*
    "w.communications-freedom-of-communications-part": "printed",   # Kennedy's speeches, "day by day"
    "w.taking-charge": "printed",                              # the Johnson tapes, by time
    "w.akten-zur-auswartigen-politik": "printed",              # AAPD 1962, documents by date
    "w.khrushchev-1964-stenogrammy": "printed",                # documents by date
    "w.brezhnev-rabochie-i-dnevnikovye": "printed",            # working notes, by date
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
        (YANG, "1965-02-22", "notes/owner-rulings.md, ruling 55 (audit-1965-02.md)")]:
    OUT_OF_ORDER[(_c, _d)] = _n if _n.startswith("notes/") else RR + _n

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
ORDER_WORDS = re.compile(r"\b(?:before|after|first|order|printed|earlier|later)\b", re.I)
OWN = ("To check: ", "Check: ", "The order: ", "See ", "Made public", "Names: ", "Reply: ", "Bibliography: ")

Cite = collections.namedtuple("Cite", "card vol first last text paren")


def _end(a, b):
    """The last page of a range written short: 919–20 -> 920, 508–9 -> 509."""
    if b is None:
        return a
    if len(b) < len(a):
        b = a[:len(a) - len(b)] + b
    return b


def pages(rest):
    """(vol, first, last, text) from what follows the card in an item (', II, 482–83'), or None where no page is given
    (STYLE 2). text is the pinpoint as written, without the volume."""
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
    return vol, min(a for a, _ in spans), max(b for _, b in spans), ", ".join(kept)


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
            vol, a, b, text = p
            if c in out:
                o = out[c]
                if o.vol != vol:
                    out[c] = o._replace(vol="?")
                    continue
                out[c] = Cite(c, vol, min(o.first, a), max(o.last, b), o.text + ", " + text, o.paren + "; " + paren)
            else:
                out[c] = Cite(c, vol, a, b, text, paren)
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
OTHER_DAY = re.compile(r"\b(?:next|following|previous|day before|day after|that night|of the \d|\d{1,2}(?:st|nd|rd|th)\b)", re.I)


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
    if a.first < b.first and a.last <= b.last:
        return True
    if b.first < a.first and b.last <= a.last:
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


def times_agree(ea, eb):
    """The two record places already put a before b (STYLE 5: counted, no link)."""
    ta, tb = clock(ea), clock(eb)
    return bool(ta and tb and ta[1] < tb[0])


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
    parts = {"printed": [], "diary": []}
    seen = set()
    for l in links:
        if l.card in seen:
            continue
        seen.add(l.card)
        vol = l.pa.vol + ", " if l.pa.vol else ""
        parts[WORKS[l.card]].append(f"[[{l.card}]], {vol}{l.pa.text}, {l.pb.text}")
    out = []
    if parts["printed"]:
        out.append("the printed order alone (" + "; ".join(parts["printed"]) + ")")
    if parts["diary"]:
        out.append("the diary's order alone (" + "; ".join(parts["diary"]) + ")")
    return "; ".join(out)


def day(entries, existing, held=()):
    """One day's sweep: (links, hand rows, counts). entries: the day's entries (dicts); existing: id -> the ids it
    follows in the tree (aliases resolved); held: [(later, earlier, card)] of the held patch on this day."""
    counts = collections.Counter()
    es = {e["id"]: e for e in entries}
    date = str(entries[0].get("date"))
    by_card = collections.defaultdict(dict)        # card -> id -> Cite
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
            by_card[c][e["id"]] = ct
    cand, hand, stopped = [], [], set()
    orders = {}                                   # card -> {(a, b): True where a printed before b}
    for c, got in by_card.items():
        ids = sorted(got)
        o = {}
        for i in ids:
            for j in ids:
                if i != j and before(got[i], got[j]):
                    o[(i, j)] = True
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
            if bad_day:
                reason = bad_pairs.get((a, b)) or f"out of order that day ({bad_day})"
            elif any((x == a or (x, a) in o) and (y == b or (b, y) in o) for (x, y) in disagree):
                reason = "volumes disagree"
            elif reach(existing, b, a):
                counts["settled already"] += 1
                stopped.add((b, a))
                continue
            elif reach(existing, a, b):
                reason = "an existing link bears on it"
            elif note_bears(es[a], es[b]):
                reason = "a note bears on it"
            elif times_agree(es[a], es[b]):
                counts["times already place them"] += 1
                stopped.add((b, a))
                continue
            else:
                cand.append(Link(*row))
                continue
            hand.append(Hand(b, a, date, c, got[a], got[b], reason, "sweep"))
            stopped.add((b, a))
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
    for (later, earlier, c) in held:              # STYLE 6
        got = by_card.get(c, {})
        if later not in got or earlier not in got:
            ca, cb = cites(es.get(earlier, {}).get("n")).get(c), cites(es.get(later, {}).get("n")).get(c)
            why = ("not of one day, or printed under another date" if ca and cb else "the work gives no page for one of them")
            hand.append(Hand(later, earlier, date, c, ca, cb, why, "held"))
            continue
        ca, cb = got[earlier], got[later]
        b = before(ca, cb)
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
        if (later, earlier) in stopped or reach(existing, later, earlier):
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
    for (later, earlier), ls in pairs.items():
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
    final = graph
    hand = [h for h in hand if not (h.reason in ("same page", "pages overlap", "two volumes")
                                    and (reach(final, h.later, h.earlier) or reach(final, h.earlier, h.later)))]
    seen, uniq = set(), []
    for h in hand:
        k = (h.later, h.earlier, h.card)
        if k not in seen:
            seen.add(k)
            uniq.append(h)
    return links, uniq, counts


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
    for d in sorted(days):
        es = days[d]
        if len(es) < 2:
            continue
        ids = {e["id"] for e in es}
        existing = {e["id"]: {alias.get(f, f) for f in store.as_list(e.get("follows"))} & ids for e in es}
        links, hand, c = day(es, existing, held.get(d, ()))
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
    print("held in patch:", sum(1 for ls in links if any(True for _ in ls)) and None)
    print("hand by reason:", collections.Counter(re.sub(r" \(.*", "", h.reason) for h in hand).most_common())
    print("hand by source:", collections.Counter(h.source for h in hand).most_common())
    print("hand held by reason:", collections.Counter(re.sub(r" \(.*", "", h.reason) for h in hand if h.source == "held").most_common())
    print("hand by month:", dict(sorted(collections.Counter(h.date[:7] for h in hand).items())))
    print("hand by work:", collections.Counter(h.card for h in hand).most_common())
    print("counts:", dict(counts))


if __name__ == "__main__":
    main()
