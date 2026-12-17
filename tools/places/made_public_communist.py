"""Made public in the communist states, by script (C28 [a230] as the owner ruled it, Dec. 15, 2026: "acts before the
public at large or the press are presumed open in noncommunist states, but not otherwise (events in the USSR, the PRC,
the DRV, etc., are 'made public' only by open publication)"; notes/guide/reading.md, "Made public"; queue item "Made
public in communist states"). Nothing is read from a source: the works and years are the tree's own (the cards, the
provenance registry, sources/provenance.yaml).

    python3 -I tools/places/made_public_communist.py            a dry run: the counts, and each change (--quiet: counts)
    python3 -I tools/places/made_public_communist.py --write    the files rewritten in place, the list for a reader
    --root DIR                                                  another checkout, or a copy

STYLE
1. Which entries. A calendar entry whose act was done in a communist state: its first place (`place:`, the gazetteer's
   `in:`) in one of STATES; with no place, an entry of the China threads tagged `polity:prc`, of the Soviet threads
   tagged `polity:ussr`, or of the Yugoslavia or Mongolia threads, none of its place tags (`place:`, `city:`,
   `state:`, `province:`) outside those states. Cuba is left out until the owner says whether it counts (the Cuban
   party ruled in name from 1965). An entry with no place in the Vietnam threads is left out: the act may be the
   Front's in the South (the RVN's territory).
2. Which of them. Only an entry whose note has no "Made public" sentence. One that cites an open printing of the time
   is public and left alone: a press or official item (tools/bib/vis.py's registry: the *Renmin ribao*, Xinhua, the
   Soviet press, the *Times*, the *Bulletin*, the Public Papers, the UN's records ...; a *Renmin ribao* or *Cankao
   xiaoxi* page by its address; a press card, PRESS_CARDS, by the date after it) dated no later than 30 days
   (TIME_DAYS) after the act's day (a loose date: the end of its window). An internal compilation of the press counts
   as the press (reading.md: "an act the open press reported at the time, even where the only printing cited is an
   internal compilation of those reports"). A line whose act is itself a printing or a broadcast (PRINTED_BY with
   PRINTED_DO: "The *Renmin ribao* prints the editorial ...", "Xinhua issues ...", "*Pravda* prints ...") is public
   and left alone. A line that tells a public act of another kind (PUBLIC_ACT: a statement, a communiqué, an
   announcement, a press conference, journalists) goes to the list for a reader (STYLE 5): its printing of the time
   is likely, and no work cited shows it. An entry that points back to the event's first entry and cites no work of
   its own is left to that entry.
3. The printing. The works cited in the note, read or not (reading.md: "Any work cited for the act counts, read or
   not"): every card, and every FRUS volume by its links (a supplement on microfiche is left for a reader). Each card's
   year is the registry's (its first edition's), else the card's own; a card whose year is a range ("1987–98"), or
   earlier than the act's year, does not count. Not open, and so not the printing: a card that says it was printed for
   internal circulation (内部, neibu, "internal circulation", not "no 内部") and a Red Guard or work unit's printing
   (RED_GUARD). A press or official card (the registry's kind) names an item of a day, not a printing of its own
   year, and is not the printing here (STYLE 2 reads its date). The earliest open work is named; of two of one
   year, a work read before one behind "To check:", then the note's order. The entry goes to a reader instead where
   a work cited may hold an earlier printing the script cannot date: a card whose first edition's year the registry
   does not know (a later edition: the *Yang Shangkun riji* of 2017, Dikötter's famine of 2017), a range of years
   that starts no later, an internal or Red Guard printing no later, or a press item later than STYLE 2's 30 days
   and no later than the year found.
4. The sentence (C19 [97c4]; reading.md, "Made public"): "Made public: [[w.x]], PIN (YEAR)." before the note's first
   "To check:", "See [[", "Names:", "Check:" sentence, else at its end; the pinpoint the note gives the work at its
   first cite (one that names a number, claims.is_pin); "; marking not seen" after the year for a Chinese work (a card
   in characters or with a Chinese title in pinyin: reading.md, "Check a Chinese work's copyright page ... where you
   cannot, say '(marking not seen)'"). A FRUS volume: "Made public: FRUS 1961–63, V (1998)." Where the work named
   stands behind "To check:" (not read, its page not seen), a Check at the note's end asks whether its page prints the
   act, naming the next in line (reading.md: "'Made public:' names the earliest, with a Check naming the next in line
   in case its page does not print the act"): "Check: whether [[w.x]] prints the act; if not, the next in line is
   [[w.y]], PIN (YEAR)."
5. For a reader: every entry of 1 and 2 the script cannot settle goes to notes/made-public/communist-for-reader.tsv, a
   row each (id, its file and line, the state, the date, why, the works cited with their years): no work cited; only
   an archive's file or a record with no printing; the earliest printing internal or a Red Guard printing (a
   "Printed for internal circulation:" or "Circulated in China:" beside "Made public:"); a later press item the
   earliest printing; a work's year a range or not known; a FRUS supplement; a public act (STYLE 2). The file is written afresh at each run:
   a row a reader settles drops out, since the entry then has its "Made public:".
6. The entries the old rule held open ("in the open": before the public at large or the press, rulings 46 and 76(3)
   of the old rulings) fall under 1-5 like the rest: their notes' words ("done in the open", "takes no Made public",
   "ruling 76(3)") are listed in the row's why column (OLD_OPEN), so a reader sees the old ruling beside the new one.
7. The file: only the `n:` line changes, its quoting kept (tools/works/newspaper_cites.py, emit); a second run changes
   nothing.
8. The review of Dec. 17, 2026 (the first run, commit 436798dc). (a) A press name not in italics is a printing too
   (PRESS_NAMES: "Pravda prints ...", "The People's Daily prints an editorial"). (b) A line that names a printing or
   a broadcast without a verb of printing (NAMES_PRINTING: radio, television, an editorial, a poem in a paper) goes to
   the reader (STYLE 5): the act may itself be public. (c) A periodical's issue cited in words, an italic title and a
   full date ("*New York Times*, July 14, 1963"), read or behind "To check:", is a press item of its day (STYLE 2).
   (d) An entry filed by its thread (STYLE 1, no place) whose line puts its act in a place or a nation outside the
   communist states goes to the reader: the act may have been
   done there, where C28 presumes it public ("Brezhnev in Morocco"): a place or a nation of the gazetteer or the
   register, outside the communist states, after "in", "at", "visits", "arrives in" and the like (AT_PLACE). (e) `--recheck COMMIT`: each entry whose note
   that commit gave a "Made public:" (and its Check) is decided again on its note without them; where the decision is
   no longer the same sentence, the sentences are taken out, and the entry is written as the decision now says (a new
   sentence, a row for the reader, or nothing).
"""
import argparse
import collections
import datetime
import os
import re
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "works"))

REPO = os.path.abspath(os.path.join(HERE, "..", ".."))

STATES = {"ussr", "prc", "drv", "dprk", "ddr", "mn", "al", "bg", "cs", "hu", "pl", "ro", "yu"}
THREAD_STATES = {"china": ("prc", "polity:prc"), "soviet-union": ("ussr", "polity:ussr"),
                 "yugoslavia": ("yu", None), "mongolia": ("mn", None)}
TIME_DAYS = 30
PRESS_URL = re.compile(r"cn\.govopendata\.com/(?:renminribao|cankaoxiaoxi)/(\d{4})/(\d{1,2})/(\d{1,2})|"
                       r"timesmachine\.nytimes\.com/timesmachine/(\d{4})/(\d\d)/(\d\d)")
PRESS_CARDS = {"w.cankao-xiaoxi", "w.keesings-contemporary-archives"}   # besides the registry's press and official cards
PRESS_NAMES = (r"Pravda|Izvestiia|Izvestia|Trud|Krasnaia zvezda|Krasnaya Zvezda|Kommunist|Literaturnaia gazeta|"
               r"People's Daily|Renmin ribao|RMRB|Wenhui bao|Wen Hui Bao|Guangming ribao|Jiefangjun bao|"
               r"Liberation Army Daily|Hongqi|Red Flag|Peking Review|Beijing Review|Nh[aâ]n D[aâ]n|Qu[aâ]n đ[ộo]i "
               r"nh[aâ]n d[aâ]n|Neues Deutschland|Rodong Sinmun|Nodong Sinmun|Borba|Trybuna Ludu|Rud[eé] pr[aá]vo|"
               r"Scînteia|Scinteia|N[eé]pszabads[aá]g|Rabotnichesko Delo|Z[eë]ri i Popullit|Unen")
PRINTED_BY = re.compile(r"\*[A-Z][^*]{1,40}\*|Xinhua|NCNA|New China News Agency|\bTASS\b|\bTass\b|Radio [A-Z]\w+|"
                        r"\bbroadcast|\b(?:" + PRESS_NAMES + r")\b|\b(?:Peking|Moscow|Hanoi|Pyongyang) [Rr]adio\b")
NAMES_PRINTING = re.compile(r"\b(?:[Rr]adio|[Tt]elevision|televised|TV|[Ee]ditorial|newspaper|poem|[Cc]ommentator|"
                            r"[Cc]ommentary)\b|\b(?:" + PRESS_NAMES + r")\b")
ISSUE_RX = re.compile(r"\*([A-Z][^*]{1,60})\*,? (?:of )?((?:Jan|Feb|Mar|Apr|May|June?|July?|Aug|Sept?|Oct|Nov|Dec)[a-z]*\.? "
                      r"\d{1,2}, \d{4})")
PRINTED_DO = re.compile(r"\b(?:prints?|printed|publish(?:es|ed)?|editorial|article|carry|carries|carried|reports?|"
                        r"reported|issues|broadcasts?|commentary|commentator|sends? out|releases?|runs)\b")
PUBLIC_ACT = re.compile(r"\bstatement|communiqu[ée]|\bannounce|press conference|news conference|\bjournalists?\b|"
                        r"\bcorrespondents?\b|\breporters?\b|\bpublicly\b|\bin public\b|\bbroadcast|\bpublish")
INTERNAL = re.compile(r"内部|內部|\bneibu\b|internal circulation|internal printing|internal distribution|"
                      r"internally circulated|党内发行|黨內發行|for official use", re.I)
NOT_INTERNAL = re.compile(r"no 内部|no 內部|no internal|without 内部|not for internal", re.I)
RED_GUARD = re.compile(r"Red Guard|红卫兵|紅衛兵|wall poster|大字报|大字報|tabloid|work unit's compilation", re.I)
CJK = re.compile(r"[\u3400-\u9fff]")
OLD_OPEN = re.compile(r"done in the open|an act in the open|act was open|was open and|takes no \"?Made public|"
                      r"no Made public|ruling 76|ruling 46|in the open\)")
LATER = ("To check:", "See [[", "Names:", "Check:", "Printed for internal", "Circulated in", "Reply:")
CARD_RX = re.compile(r"\[\[(w\.[a-z0-9-]+)(?:\|[^\]]*)?\]\]")
FRUS_RX = re.compile(r"history\.state\.gov/historicaldocuments/(frus\d{4}-\d{2}v\d{2}(?:p\d)?(mSupp)?)")


def _bib():
    from bib import claims, notemerge, places, store, vis
    return claims, notemerge, places, store, vis


# --- which entries (STYLE 1) -----------------------------------------------------------------------------------------

def state_of(e, lst):
    """The communist state the act was done in, and the basis ('place' or 'thread'), or (None, None)."""
    claims, notemerge, places, store, vis = _bib()
    pl = store.as_list(e.get("place"))
    if pl:
        row = places.get(str(pl[0]))
        if not row or row.get("st"):
            return None, None
        ins = [vis.canon(x) for x in store.as_list(row.get("in")) if x]
        s = next((p for p in ins if p in STATES), None)
        return (s, "place") if s else (None, None)
    line = lst.thread_line(e.get("thread")) if lst is not None else [e.get("thread")]
    fam = (line or [e.get("thread")])[-1]
    if fam not in THREAD_STATES:
        return None, None
    s, need = THREAD_STATES[fam]
    tags = [str(t) for t in e.get("tags") or []]
    if need and need not in tags:
        return None, None
    for t in tags:
        if t.split(":", 1)[0] in ("place", "city", "state", "province"):
            if any(p not in STATES for p in vis.place_polities(t) if not vis.is_org(p)):
                return None, None
    return s, "thread"


# --- the works cited (STYLE 3) ---------------------------------------------------------------------------------------

def _iso(y, m, d):
    try:
        return datetime.date(int(y), int(m), int(d)).isoformat()
    except ValueError:
        return None


def to_check_spans(n):
    """The (start, end) offsets of the note's "To check:" sentences, less their "(cited by ...)" parentheticals."""
    _, notemerge, _, _, _ = _bib()
    spans, pos = [], 0
    for s in notemerge.sentences(n):
        i = n.find(s, pos)
        if i < 0:
            continue
        pos = i + len(s)
        if s.startswith("To check:"):
            spans.append((i, i + len(s)))
    return spans


def in_spans(i, spans, n):
    for a, b in spans:
        if a <= i < b:
            k = n.rfind("(", a, i)
            if k >= 0 and n[k:k + 10] == "(cited by " and n.find(")", k, i) < 0:
                return False
            return True
    return False


def pin_after(n, end):
    """The pinpoint after a card's cite ending at `end` (", PIN" up to ";", " (", ". " or the end), or ''."""
    claims = _bib()[0]
    if not n.startswith(", ", end):
        return ""
    rest = n[end + 2:]
    m = re.match(r"((?:[^;()\[\]]|\[[^\]]*\]\([^)]*\))+?)(?=;| \(|\.(?: |$)|$)", rest)
    if not m:
        return ""
    p = m.group(1).strip().rstrip(",")
    if not p or len(p) > 40 or "](" in p or not claims.is_pin(p):
        return ""
    return p


def card_info(series, cid):
    """(year: int or None, why not: str or '', chinese: bool, internal/red guard: str or '')."""
    claims, notemerge, places, store, vis = _bib()
    c = series.works.get(cid) if hasattr(series.works, "get") else None
    row = vis.registry()["works"].get(cid) or {}
    f = series.works.fields(cid) or {}
    ys = str(row.get("year") or f.get("year") or (c or {}).get("year") or "")
    years = re.findall(r"(1[89]\d\d|20[0-3]\d)", ys)
    if not years:
        y, why = None, "year not known"
    elif len(set(years)) > 1 or re.search(r"\d{4}\s*[–-]\s*\d", ys):
        y, why = None, f"year a range ({ys})"
    else:
        y, why = int(years[0]), ""
    text = " ".join(str((c or {}).get(k) or "") for k in ("c", "title", "script", "trans", "paren", "n", "short"))
    text += " " + " ".join(str(a) for a in store.as_list((c or {}).get("author")) + store.as_list((c or {}).get("editor")))
    chinese = bool(CJK.search(text))
    closed = ""
    if INTERNAL.search(text) and not NOT_INTERNAL.search(text):
        closed = "internal"
    elif RED_GUARD.search(text):
        closed = "red guard"
    return y, why, chinese, closed


def frus_label(vol):
    """'frus1958-60v10p1' -> 'FRUS 1958–60, X, pt. 1'."""
    m = re.match(r"frus(\d{4})-(\d{2})v(\d{2})(?:p(\d))?$", vol)
    if not m:
        return None
    n = int(m.group(3))
    vals = [(10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    r = ""
    for v, s in vals:
        while n >= v:
            r += s
            n -= v
    lab = f"FRUS {m.group(1)}–{m.group(2)}, {r}"
    return lab + (f", pt. {m.group(4)}" if m.group(4) else "")


def works_cited(series, e):
    """Each work the note cites: [{key, label, year, why, chinese, closed, read, pin, order}] (STYLE 3)."""
    claims, notemerge, places, store, vis = _bib()
    n = e.get("n") or ""
    spans = to_check_spans(n)
    out = {}
    for m in CARD_RX.finditer(n):
        cid = m.group(1)
        read = not in_spans(m.start(), spans, n)
        if cid in out:
            out[cid]["read"] = out[cid]["read"] or read
            if not out[cid]["pin"]:
                out[cid]["pin"] = pin_after(n, m.end())
            continue
        y, why, chinese, closed = card_info(series, cid)
        out[cid] = dict(key=cid, label=f"[[{cid}]]", year=y, why=why, chinese=chinese, closed=closed, read=read,
                        pin=pin_after(n, m.end()), order=m.start(), kind="card")
    for m in FRUS_RX.finditer(n):
        vol, supp = m.group(1), m.group(2)
        key = "frus:" + vol
        read = not in_spans(m.start(), spans, n)
        if key in out:
            out[key]["read"] = out[key]["read"] or read
            continue
        if supp:
            out[key] = dict(key=key, label="FRUS " + vol, year=None, why="a FRUS supplement on microfiche",
                            chinese=False, closed="", read=read, pin="", order=m.start(), kind="frus")
            continue
        y = vis.frus_year(vol)
        out[key] = dict(key=key, label=frus_label(vol), year=int(y) if y else None,
                        why="" if y else "FRUS volume's year not known", chinese=False, closed="", read=read, pin="",
                        order=m.start(), kind="frus")
    return sorted(out.values(), key=lambda w: w["order"])


# --- the time (STYLE 2) ------------------------------------------------------------------------------------------------

def press_dates(series, lst, e):
    """The dates of the press and official items of the note, and the later printings not on a card: [(date, label)]."""
    claims, notemerge, places, store, vis = _bib()
    n = e.get("n") or ""
    out = []
    for m in PRESS_URL.finditer(n):
        g = [x for x in m.groups() if x]
        d = _iso(*g[:3])
        if d:
            out.append((d, m.group(0)[:60]))
    out += issue_dates(n)
    for m in CARD_RX.finditer(n):
        cid = m.group(1)
        kind = (vis.registry()["works"].get(cid) or {}).get("kind")
        if cid in PRESS_CARDS or (kind in ("press", "official") and not card_info(series, cid)[3]):
            seg = re.split(r";|\. (?=[A-Z\[])", n[m.end():m.end() + 160])[0]
            for d in vis.dates_in(seg):
                out.append((d, cid))
                break
    try:
        cls = vis.compute(series, lst, e)
    except Exception:                      # noqa: BLE001  a note the claims cannot read: its URLs above still count
        cls = []
    for cl in cls:
        for w in cl.get("witnesses") or []:
            if w["kind"] in ("press", "official") and w["public"] not in (None, "?") and not w["label"].startswith(
                    "Made public"):
                out.append((w["public"], w["label"][:60]))
    return out


def issue_dates(n):
    """A periodical's issue cited in words: an italic title and a full date (STYLE 8c). [(date, label)]."""
    _, _, _, _, vis = _bib()
    out = []
    for m in ISSUE_RX.finditer(n or ""):
        for d in vis.dates_in(m.group(2)):
            out.append((d, m.group(0)[:60]))
            break
    return out


def line_printing(c):
    """'public' where the line's act is a printing or a broadcast (STYLE 2, 8a); 'reader' where the line names one
    without a verb of printing (STYLE 8b); else None."""
    if PRINTED_BY.search(c) and PRINTED_DO.search(c):
        return "public"
    m = NAMES_PRINTING.search(c)
    return "reader:" + m.group(0) if m else None


AT_PLACE = re.compile(r"\b(?:in|at|visits?|tours?|arrives? (?:in|at)|reaches|leaves for|flies to|travels to)\s+"
                      r"(?:the\s+)?([A-Z][\w'’.-]*(?:\s+(?:of\s+)?[A-Z][\w'’.-]*){0,3})")
_NAMES = {}


def _place_names():
    """{name: [polity codes]}: the gazetteer's places and the nations, by the names a line gives them (about.py)."""
    if not _NAMES:
        claims, notemerge, places, store, vis = _bib()
        from bib import about
        for n, k in about._gazetteer_names().items():
            row = places.get(k)
            if row is not None:
                _NAMES[n] = ["us"] if row.get("st") else [vis.canon(x) for x in store.as_list(row.get("in")) if x]
        for n, k in about._nation_names().items():
            _NAMES.setdefault(n, [vis.canon(k)])
    return _NAMES


def outside_named(e):
    """The places and nations outside the communist states the line puts its act in ("in Morocco", "visits Jakarta";
    STYLE 8d): [name]."""
    names, out = _place_names(), []
    for m in AT_PLACE.finditer(re.sub(r"\*[^*]+\*", " ", str(e.get("c") or ""))):
        words = m.group(1).split()
        for i in range(len(words), 0, -1):          # the longest name the words begin with
            nm = " ".join(words[:i]).rstrip(".,;:'’")
            ps = names.get(nm)
            if ps:
                if all(p not in STATES for p in ps):
                    out.append(nm)
                break
    return out


def ref_day(e):
    claims, notemerge, places, store, vis = _bib()
    d = vis.window_end(e.get("date")) or vis.iso(e.get("date"))
    return d


def public_at_time(series, lst, e):
    """The first press or official item of the time (STYLE 2), or None; and the later ones."""
    ref = ref_day(e)
    if not ref:
        return None, []
    lim = (datetime.date.fromisoformat(ref) + datetime.timedelta(days=TIME_DAYS)).isoformat()
    ds = press_dates(series, lst, e)
    now = sorted(x for x in ds if x[0] <= lim)
    later = sorted(x for x in ds if x[0] > lim)
    return (now[0] if now else None), later


# --- the decision (STYLE 3-5) ------------------------------------------------------------------------------------------

def decide(series, lst, e):
    """None (out of scope or public), or {"kind": "write", "mp": sentence, "check": sentence or None, ...} or
    {"kind": "reader", "why": ..., ...}."""
    claims, notemerge, places, store, vis = _bib()
    n = e.get("n")
    if not isinstance(n, str) or not isinstance(e.get("c"), str) or has_made_public(n):
        return None
    st, basis = state_of(e, lst)
    if not st:
        return None
    now, later = public_at_time(series, lst, e)
    if now:
        return None
    c = e["c"]
    lp = line_printing(c)
    if lp == "public":
        return None                         # the act is a printing or a broadcast: public (STYLE 2, 8a)
    ws = works_cited(series, e)
    old = OLD_OPEN.search(n)
    res = dict(state=st, basis=basis, works=ws, old=old.group(0) if old else "")
    if not ws:
        if "See [[" in n:
            return None
        return dict(res, kind="reader", why="no work cited")
    if lp:
        return dict(res, kind="reader", why=f"the line names a printing or a broadcast ({lp[7:]}): the act may itself be "
                                            "public (STYLE 8b)")
    out = outside_named(e) if basis == "thread" else []
    if out:
        return dict(res, kind="reader", why=f"the line puts its act, with no field of where, outside the communist "
                                            f"states ({', '.join(out[:3])}): it may have been done there (STYLE 8d)")
    pub = PUBLIC_ACT.search(c)
    if pub:
        return dict(res, kind="reader", why=f"the line tells a public act ({pub.group(0).strip()}): Made public, or "
                                            "the printing of the time")
    ev = int(str(e.get("date"))[:4])
    ok = [w for w in ws if w["year"] and w["year"] >= ev and not w["closed"] and not now_cards(series, w)]
    if not ok:
        whys = sorted({w["why"] or (w["closed"] and f"{w['closed']} printing") or "earlier than the act"
                       for w in ws})
        return dict(res, kind="reader", why="no open printing among the works cited: " + "; ".join(whys))
    first = min(ok, key=lambda w: (w["year"], not w["read"], w["order"]))
    y = first["year"]
    closed_before = [w for w in ws if w["closed"] and w["year"] and w["year"] <= y]
    if closed_before:
        return dict(res, kind="reader", why=f"an earlier or same-year {closed_before[0]['closed']} printing is cited "
                                              f"({closed_before[0]['label']}): its sentence beside Made public")
    unknown_before = [w for w in ws if not w["year"] and not w["closed"] and w["key"] not in now_cards(series, w)
                      and (not w["why"].startswith("year a range") or int(re.findall(r"\d{4}", w["why"])[0]) <= y)]
    if unknown_before:
        return dict(res, kind="reader", why=f"a work whose first printing's year is not known may be earlier "
                                            f"({unknown_before[0]['label']}, {unknown_before[0]['why']})")
    if any(d[:4] <= str(y) for d, _ in later):
        return dict(res, kind="reader", why=f"a later press or official item may be the first printing ({later[0][1]}, "
                                            f"{later[0][0]})")
    mp = "Made public: " + item(first) + "."
    check = None
    if not first["read"]:
        nxt = [w for w in ok if w is not first]
        nxt.sort(key=lambda w: (w["year"], not w["read"], w["order"]))
        check = f"Check: whether {first['label']} prints the act"
        check += f"; if not, the next in line is {item(nxt[0])}." if nxt else "."
    return dict(res, kind="write", mp=mp, check=check, first=first)


def has_made_public(n):
    """Whether the note has a "Made public" sentence (not the words inside another: "takes no Made public")."""
    _, notemerge, _, _, _ = _bib()
    return "Made public" in n and any(s.startswith("Made public") for s in notemerge.sentences(n))


def now_cards(series, w):
    """The press cards (STYLE 2): cited for an item of a day, never a printing's year of their own."""
    claims, notemerge, places, store, vis = _bib()
    if w["kind"] != "card":
        return set()
    kind = (vis.registry()["works"].get(w["key"]) or {}).get("kind")
    return {w["key"]} if w["key"] in PRESS_CARDS or kind in ("press", "official") else set()


def item(w):
    s = w["label"]
    if w["pin"]:
        s += ", " + w["pin"]
    s += f" ({w['year']}" + ("; marking not seen" if w["chinese"] else "") + ")"
    return s


def insert(n, mp, check):
    """The note with the sentence before its first LATER sentence (STYLE 4), the Check at its end."""
    _, notemerge, _, _, _ = _bib()
    pos, at = 0, None
    for s in notemerge.sentences(n):
        i = n.find(s, pos)
        if i < 0:
            continue
        pos = i + len(s)
        if s.startswith(LATER):
            at = i
            break
    if at is None:
        body = n.rstrip()
        if not body.endswith((".", ".)", '."', ".'")):
            body += "."
        out = body + " " + mp
    else:
        out = n[:at] + mp + " " + n[at:]
    if check:
        out = out.rstrip()
        if not out.endswith("."):
            out += "."
        out += " " + check
    return out


# --- the files (STYLE 7) -----------------------------------------------------------------------------------------------

def n_lines(text):
    """{id: the raw value of its `n:` line} of a calendar file's text."""
    out, cur = {}, None
    for ln in text.split("\n"):
        m = re.match(r"^  - id: (\S+)", ln)
        if m:
            cur = m.group(1)
        elif cur and ln.startswith("    n: "):
            out[cur] = ln[len("    n: "):]
    return out


def added_by(root, commit):
    """{id: [the text the commit inserted into the note]} for each entry whose note the commit gave a "Made public"
    sentence (STYLE 8e)."""
    import difflib
    import subprocess
    git = ["git", "-C", root]
    files = subprocess.run(git + ["diff", "--name-only", commit + "^", commit, "--", "lists/cal"], check=True,
                           capture_output=True, text=True).stdout.split()
    out = {}
    for f in files:
        def show(rev):
            r = subprocess.run(git + ["show", f"{rev}:{f}"], capture_output=True, text=True)
            return r.stdout if r.returncode == 0 else ""
        old, new = n_lines(show(commit + "^")), n_lines(show(commit))
        for i, raw in new.items():
            if i not in old or old[i] == raw:
                continue
            a, b = yaml.safe_load(old[i]), yaml.safe_load(raw)
            if not isinstance(a, str) or not isinstance(b, str) or "Made public" not in b:
                continue
            sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
            ins = [b[j1:j2] for op, i1, i2, j1, j2 in sm.get_opcodes() if op != "equal"]
            if ins and all(op == "insert" for op, *_ in sm.get_opcodes() if op != "equal"):
                out[i] = ins
    return out


def strip_added(n, chunks):
    """The note without the chunks the commit inserted, or None where one is no longer there as written."""
    for ch in chunks:
        if n.count(ch) < 1:
            return None
        n = n.replace(ch, "", 1)
    return n


def run(root, write=False, quiet=False, recheck=None):
    os.environ["BIB_ROOT"] = root
    claims, notemerge, places, store, vis = _bib()
    from newspaper_cites import emit
    again = added_by(root, recheck) if recheck else None
    series = store.Series()
    lst = series.lists["cal"]
    vis.registry(), vis.polities()
    vis._cache["frozen"] = True               # the registry read once for the whole pass (vis.entry_claims does so)
    counts = collections.Counter()
    rows = []
    for sec in lst.walk():
        if not sec.file or not sec.entries:
            continue
        path = os.path.join(lst.dir, sec.file)
        lines = open(path, encoding="utf-8").read().split("\n")
        where = {}
        cur = None
        for i, ln in enumerate(lines):
            m = re.match(r"^  - id: (\S+)", ln)
            if m:
                cur = m.group(1)
            elif cur and ln.startswith("    n: "):
                where[cur] = i
        changed = False
        for e in sec.entries:
            if e["id"].startswith("cal.thread."):
                continue
            base = e["n"] if isinstance(e.get("n"), str) else None
            if again is not None and e["id"] in again and base is not None:      # STYLE 8e
                stripped = strip_added(base, again[e["id"]])
                if stripped is None:
                    counts["recheck: the added text changed since"] += 1
                    continue
                d = decide(series, lst, dict(e, n=stripped))
                if d is not None and d["kind"] == "write" and insert(stripped, d["mp"], d["check"]) == base:
                    counts["recheck: kept"] += 1
                    continue
                counts["recheck: taken out" + (", written anew" if d and d["kind"] == "write" else
                                               ", for a reader" if d else "")] += 1
                e = dict(e, n=stripped)
                if not quiet:
                    print(f"{e['id']}: - {' | '.join(again[e['id']])}")
                if d is None or d["kind"] == "reader":
                    i = where.get(e["id"])
                    line = emit("    n: ", lines[i][len("    n: "):], stripped) if i is not None else None
                    if line is None or yaml.safe_load(line[len("    n: "):]) != stripped:
                        counts["emit failed"] += 1
                        continue
                    lines[i] = line
                    changed = True
                    if d is None:
                        continue
            else:
                d = decide(series, lst, e)
                if d is not None and again is not None and d["kind"] == "write":
                    counts["recheck: a new entry's sentence held (not this commit's)"] += 1
                    continue
            if d is None:
                continue
            counts[(d["kind"], d["state"])] += 1
            if d["old"]:
                counts[("old-open " + d["kind"], d["state"])] += 1
            rel = os.path.relpath(path, root)
            if d["kind"] == "reader":
                ws = "; ".join(f"{w['label']} ({w['year'] or w['why'] or '?'}{', ' + w['closed'] if w['closed'] else ''}"
                               f"{'' if w['read'] else ', to check'})" for w in d["works"])
                why = d["why"] + (f"; the old rule held it open ({d['old']})" if d["old"] else "")
                rows.append((e["id"], f"{rel}:{where.get(e['id'], 0) + 1}", d["state"], str(e.get("date")), why, ws))
                if not quiet:
                    print(f"# for a reader: {e['id']}: {why} | {ws}")
                continue
            i = where.get(e["id"])
            if i is None:
                counts["no n line"] += 1
                continue
            old_raw = lines[i][len("    n: "):]
            new = insert(e["n"], d["mp"], d["check"])
            if yaml.safe_load(old_raw) != e["n"] and not (again and e["id"] in again):
                counts["n line not the entry's note"] += 1
                continue
            line = emit("    n: ", old_raw, new)
            if yaml.safe_load(line[len("    n: "):]) != new:
                counts["emit failed"] += 1
                continue
            if not quiet:
                print(f"{e['id']}: + {d['mp']}" + (f" + {d['check']}" if d["check"] else ""))
            lines[i] = line
            changed = True
        if changed and write:
            store.atomic_write(path, "\n".join(lines))
    if write:
        out = os.path.join(root, "notes", "made-public", "communist-for-reader.tsv")
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write("# Entries of acts in communist states with no \"Made public:\" that the script could not settle"
                    " (tools/places/made_public_communist.py, STYLE 5). A reader gives each its \"Made public:\" from the"
                    " works cited (reading.md, \"Made public\"), or names the open printing of the time.\n")
            f.write("id\twhere\tstate\tdate\twhy\tworks cited\n")
            for r in sorted(rows, key=lambda r: (r[3], r[0])):
                f.write("\t".join(x.replace("\t", " ") for x in r) + "\n")
    for k, v in sorted(counts.items(), key=str):
        print(f"{v:6d}  {k}")
    return counts, rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--root", default=REPO)
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--recheck", metavar="COMMIT", help="decide again the entries that commit wrote (STYLE 8e)")
    a = ap.parse_args()
    run(os.path.abspath(a.root), a.write, a.quiet, a.recheck)


if __name__ == "__main__":
    main()
