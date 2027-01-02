"""The time-of-day pass, tier 1: the time fields filled from what each calendar entry's own line and note already say
(queue item 6, the old item 19 less the clock-time pass of Nov. 24; owner-rulings 92: "The place, time-of-day,
transliterated names, and the like should be done by script"). No source is read; the second tier, from the sources,
is a reading job and is not done here.

    python3 -I tools/times/from_lines.py              dry run: the counts, a sample, the rows left (nothing written)
    python3 -I tools/times/from_lines.py --list       every row, set or left, tab-separated
    python3 -I tools/times/from_lines.py --write      the patch written (inbox/2026-12-08-times-from-lines.yaml),
                                                      and the rows left (notes/times/from-lines-left-2026-12-30.tsv)

    --month 1960-01 --name 2027-01-01-times-1960-01   one month's entries alone, and the patch's name (inbox/<name>.yaml;
                                                      the rows left beside it in notes/times/)

The entries: dated to a day, with no `time`, and with no `time_range` unless that range was placed by the event's kind
(`range_basis: kind`, which "gives way to any record found later": dayorder STYLE 5). Not the entries the clock-time
pass read (notes/times/clock-pass-2026-11-25.tsv) or its audits name: a reader has looked at those hours already.

STYLE
1. The zone: the place the entry's act was done. Its `place:` field, the gazetteer's zone (sources/places.yaml); all
   its places in one zone, else none (whose clock the line's hour is, is not said). A place in a State whose 1960s
   daylight time zoneinfo does not record (propose_ranges.STATE, CITY), April to October before 1967: the clock is
   in doubt, and the two readings are kept (a band's range covers both; an exact hour is not set). Texas before 1967:
   UTC-6 all year. With no `place:`, the place the line names, as propose_ranges.zone_for finds it; where nothing
   places it (Washington taken as a guess), nothing is set.
2. An exact hour (`time`, with `time_approx` for "about"): from the line's first sentence (propose_ranges.
   first_sentence: the first act, R25 and ruling 52), quotations and italic titles aside, and only where the sentence
   holds one hour (or one span, "10:40 to 11:06 a.m.", its start), at the head of the sentence or after "at",
   "about", "around", "shortly after" or a comma; never after "until", "by", "before", "after", "since" or "from"
   (a span's end, a limit, another act); never in a sentence that names a plan or a deadline (will, would, is to,
   planned, scheduled, deadline, ultimatum), another day (a weekday not the entry's, "next", "tomorrow",
   "yesterday", a date not the entry's), a time zone of its own ("Washington time", "GMT"), or a message's words
   after its head ("Rusk to Bohlen: meet at 4 p.m."). The hour then in the zone of 1. `time_zone` is written beside
   it, so the dateline reads the place's clock.
3. A part of the day (`time_range`, `time_band`, `time_zone`): propose_ranges.word_rows, the rules the ranges rounds
   of Nov. 6 used (a word in the line's first sentence, "that evening", "at dinner", outside quotations; or in a
   short parenthetical of the note after a work read and pinpointed, "[[w.x]], 123 (that evening)"; never a word
   tied to another day or another act). And the chronologies' parentheticals (STYLE 4). The band where the words'
   span is one of dayorder.BANDS, else the range and its zone alone.
4. A chronology's parenthetical in the note, after a work read and pinpointed and before "To check:", in the form the
   readers give it: "[[w.deng-xiaoping-nianpu-1904]], III, 1797 (Feb. 12, 1964; morning, 上午; Deng meets ...)":
   its date, where it gives one, the entry's own; its words for a part of the day, English (STYLE 3's) and Chinese
   (CN_BANDS: 上午 morning, 下午 afternoon, 晚上 evening ...), or its hours ("2 p.m., 下午二时"), all of one span. Two
   different spans in it, or two parentheticals that differ, are two acts: nothing is set.
5. Where the line and the note disagree (an hour outside the band; two bands), nothing is set. Where the hour falls in
   the band, the hour is set. An entry another entry of its day `follows`, or that follows one, is set only where the
   new time keeps the order the times already recorded give (dayorder STYLE 4).
6. The op: `edit: {id, base, set: {...}}`, base the entry's rev; a range placed by kind is replaced (`unset:
   [range_basis]` and the old range's band where the new has none). Nothing in `c` or `n` changes: the hour and the
   words are already there, and the line is their record (the ranges rounds of Nov. 6 added nothing to the note for
   a word in the line).
"""
import collections
import datetime
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)

from tools.bib import dayorder, places, store  # noqa: E402
from tools.times import propose, propose_ranges as pr  # noqa: E402

PATCH = "inbox/2026-12-30-times-from-lines.yaml"
LEFT = "notes/times/from-lines-left-2026-12-30.tsv"           # the rows with a cue the script left
READ = ["notes/times/clock-pass-2026-11-25.tsv", "notes/times/audit-clock-pass-a.md",
        "notes/times/audit-clock-pass-b.md", "notes/times/audit-clock-pass-c.md", "notes/times/clock-pass-a.md",
        "notes/times/clock-pass-b.md", "notes/times/clock-pass-c.md"]

# STYLE 2
LEAD = re.compile(r"(?:^|\b(?:at|about|around|shortly after|some|near|nearly)\s+|,\s+|\(\s*)$", re.I)
NOT_LEAD = re.compile(r"\b(?:until|till|by|before|after|since|from|to|through|between|and|or|than|of)\s+$", re.I)
PLAN = re.compile(r"\b(?:will|would|shall|is to|are to|was to|were to|planned|plans?|scheduled|schedules?|deadline|"
                  r"ultimatum|expires?|expiring|set for|due|appointment for|next|tomorrow|yesterday|"
                  r"the following|the day before|the night before|earlier|later that|that day's|last night)\b", re.I)
OWN_ZONE = re.compile(r"\b(?:Washington|Saigon|Peking|Moscow|London|Paris|Bonn|Tokyo|local|Eastern|Central|Pacific|"
                      r"Mountain|Greenwich) time\b|\b(?:GMT|EST|EDT|CST|CDT|PST|PDT|MST|MDT|UTC|Zulu)\b|\d{3,4}H\b")
# "made to close at midnight", "for a meeting at 6 p.m.": the hour of what is required or prepared for
INFINITIVE = re.compile(r"\bto [a-z]+(?: [a-z]+)? (?:at|by)\s+$|\bfor (?:a |an |the |his |her |their )?[a-z']+"
                        r"(?: [a-z']+)? at\s+$")
SPAN = re.compile(r"\s*(?:to|–|-|until)\s*(?:\d{1,2}(?:[:.]\d{2})?\s*(?:a\.m\.|p\.m\.)|noon|midnight)", re.I)
WEEKDAY = re.compile(r"\b(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)\b")
DATE = re.compile(r"\b(Jan|Feb|Mar|Apr|May|June|July|Aug|Sept|Oct|Nov|Dec)[a-z]*\.? (\d{1,2})\b")
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "June", "July", "Aug", "Sept", "Oct", "Nov", "Dec"]

# STYLE 4: a chronology's words for a part of the day -> (band or None, from, to), local hours (propose_ranges.WORDS)
CN_BANDS = [
    ("凌晨", None, 0, 7), ("清晨", None, 4, 8), ("早晨", "morning", 6, 12), ("上午", "morning", 6, 12),
    ("中午", None, 11, 14), ("下午", "afternoon", 12, 18), ("傍晚", None, 16, 21), ("晚上", None, 17, 24),
    ("晚间", None, 17, 24), ("当晚", None, 17, 24), ("深夜", None, 21, 27),
]
CN_RX = re.compile("|".join(k for k, *_ in CN_BANDS))
PAREN = re.compile(r"\]\],? (?:[IVXL]+, )?(?:\d[\d–-]*|[A-Z][a-z]+\.? \d{1,2}, \d{4})(?: n\.\s?\d+)?(?:, \d[\d–-]*)? "
                   r"\(((?:[^()]|\([^()]*\))*)\)")


def read_ids():
    out = set()
    for p in READ:
        path = os.path.join(ROOT, p)
        if os.path.exists(path):
            out |= set(re.findall(r"\bcal\.[0-9][\w.-]*[\w]", open(path, encoding="utf-8").read()))
    return out


# ------------------------------------------------------------------------------------------------ STYLE 1: the zone

def place_zone(e, day):
    """(zone, readings or None, how) from the entry's `place:`, or None (no place, or places in two zones)."""
    ks = places.keys(e)
    if not ks:
        return None
    got = set()
    for k in ks:
        r = places.get(k)
        if not r or not r.get("zone"):
            return None
        got.add((str(r["zone"]), str(r.get("st") or "").lower(), k))
    zones = {z for z, _, _ in got}
    if len(zones) != 1:
        return ("two", None, "places in two zones: " + ", ".join(sorted(k for _, _, k in got)))
    z = zones.pop()
    sts = {s for _, s, _ in got if s}
    keys = sorted(k for _, _, k in got)
    how = "the entry's place (" + ", ".join(keys) + ")"
    if not sts:
        return (z, None, how)
    if "tx" in sts and day < "1967-01-01" and z == "America/Chicago":
        return ("Etc/GMT+6", None, how + ", Texas: no daylight time before 1967")
    settled = all(pr.STATE.get(s, (None, False))[1] for s in sts) or all(k in pr.CITY for k in keys) \
        or day >= "1967-01-01"
    if settled:
        return (z, None, how)
    return (z, pr.doubt(z, day), how)


def zone_info(e, day, c):
    """(zone, readings, how) or (None, None, why)."""
    pz = place_zone(e, day)
    if pz and pz[0] == "two":
        return None, None, pz[2]
    if pz:
        return pz
    zone, zc, readings, how = pr.zone_for(e, c, pr.gazetteer_cache)
    if zone is None or (how or "").startswith("nothing places it"):
        return None, None, "nothing places the act"
    if re.search(r"\((?:at|in|from) ", how or ""):
        return None, None, f"no place field, and the line's place is not its opening ({how})"
    zone = propose.real_zone(zone, day)[0]
    if zc and not readings:
        if day >= "1967-01-01" or not "04" <= day[5:7] <= "10":
            return zone, None, how
        return None, None, f"the clock in doubt ({how})"
    return zone, readings, how


# ---------------------------------------------------------------------------------------- STYLE 2: an exact hour

def hhmm(m):
    if m.group(6):
        return ("12:00" if m.group(6).lower() == "noon" else "00:00"), 12 if m.group(6).lower() == "noon" else 0
    h, mi = int(m.group(2)), int(m.group(3) or 0)
    if h > 12 or mi > 59 or h == 0:
        return None, None
    h = (h % 12) + (12 if m.group(4).lower() == "p.m." else 0)
    return f"{h:02d}:{mi:02d}", h + mi / 60


START = re.compile(r"(?<![\d:])(\d{1,2})(?:[:.](\d{2}))?\s*(?:to|–|-)\s*$")


def span_start(pre, m):
    """A span's start written without its a.m. or p.m. ("10:40 to 11:06 a.m.", "4 to 5:30 p.m.", "11 to 1 p.m."):
    (hh:mm, local hours, the words) from the text just before the end's hour, or None."""
    st = START.search(pre)
    if not st or m.group(6):
        return None
    h, mi = int(st.group(1)), int(st.group(2) or 0)
    eh = int(m.group(2))
    if not 1 <= h <= 12 or mi > 59:
        return None
    pm = m.group(4).lower() == "p.m."
    if pm and (h % 12) > (eh % 12):           # "11 to 1 p.m.": the start before noon
        pm = False
    hh = (h % 12) + (12 if pm else 0)
    return f"{hh:02d}:{mi:02d}", hh + mi / 60, st.group(0) + m.group(0)


def other_day(s, day):
    d = datetime.date.fromisoformat(day)
    for m in WEEKDAY.finditer(s):
        if m.group(1) != pr.WEEKDAYS[d.weekday()]:
            return m.group(0)
    for m in DATE.finditer(s):
        mo = MONTHS.index(m.group(1)) + 1 if m.group(1) in MONTHS else None
        if mo and (mo, int(m.group(2))) != (d.month, d.day):
            return m.group(0)
    return None


def exact_hour(c, day):
    """(hh:mm, approx, the words, local hours) or (None, why)."""
    s = pr.first_sentence(pr.plain(c))
    if ":" in s and pr.SAYS.search(s.split(":", 1)[0]):
        s = s.split(":", 1)[0]
    hits = list(propose.HOUR.finditer(s))
    if not hits:
        later = propose.HOUR.search(pr.plain(c))
        return None, ("an hour only after the first sentence (another act's, ruling 52)" if later else None)
    first = hits[0]
    if pr.SAYS.search(s[:first.start()]):
        return None, f"the hour after {pr.SAYS.search(s[:first.start()]).group(0)!r}: what a message or a report names"
    rest = [h for h in hits[1:] if not (h.start() - first.end() < 12 and SPAN.match(s[first.end():h.end()]))]
    if rest:
        return None, "two hours in the first sentence"
    pre = s[max(0, first.start() - 25):first.start()]
    ss = span_start(pre, first)
    if ss:                                            # the span's start, written without its a.m. or p.m.
        pre = pre[:len(pre) - len(START.search(pre).group(0))]
    if NOT_LEAD.search(pre) and not (first.group(1) or first.group(5)):
        return None, f"the hour after {NOT_LEAD.search(pre).group(0).strip()!r}: a limit or another act"
    if INFINITIVE.search(pre):
        return None, f"the hour of a thing to be done or a thing for which ({INFINITIVE.search(pre).group(0).strip()!r})"
    if (first.group(1) or "").lower() == "by":
        return None, "the hour after 'by': a limit"
    if not (LEAD.search(pre) or first.group(1) or first.group(5)):
        return None, "the hour not set off as the act's ('at', 'about', a comma)"
    if PLAN.search(s):
        return None, f"the sentence names a plan, a limit or another day ({PLAN.search(s).group(0)!r})"
    p = pr.plain(c)
    at = p.find(first.group(0))
    after = p[at + len(first.group(0)):at + len(first.group(0)) + 30] if at >= 0 else ""
    od = other_day(s, day) or other_day(re.split(r"[;:]", after)[0], day) or \
        (re.match(r"^\s*(?:tomorrow|next|the next|the following)", after) and after.strip()[:20])
    if od:
        return None, f"the sentence names another day ({od!r})"
    if OWN_ZONE.search(s):
        return None, f"the sentence gives a clock of its own ({OWN_ZONE.search(s).group(0)!r})"
    hm, hours = ss[:2] if ss else hhmm(first)
    if hm is None:
        return None, "the hour does not read"
    approx = bool(first.group(1) or first.group(5)) and (first.group(1) or first.group(5)).lower() != "by"
    return (hm, approx, first.group(0), hours), None


# ------------------------------------------------------------------------------------- STYLE 3, 4: a part of the day

LEAD_DATE = re.compile(r"^(?:[A-Z][a-z]+\.? \d{1,2}(?:[–-]\d{1,2})?, \d{4}|\d{4})$")
BAND_HEAD = r"(?:(?:early |late )?(?:morning|afternoon|evening|night)|dawn|midday|noon|lunch|dinner)"


CN_HOUR = re.compile(r"(上午|下午|中午|晚上|晚间|晚|凌晨|清晨|早晨|早上|早)(\d{1,2})时(?:(\d{1,2})分|(半))?")
CN_PM = {"下午", "晚上", "晚间", "晚"}
STOP = {"the", "and", "with", "from", "into", "his", "her", "their", "its", "for", "after", "before", "back", "talks",
        "talk", "meets", "meeting", "goes", "call", "calls"}


def cn_hour(m):
    """A chronology's hour with its part of the day ("下午5时45分", "上午9时", "晚11时半") -> (hh:mm, hours); the
    hour alone ("9时") is not read: morning or evening is not said."""
    h, mi = int(m.group(2)), int(m.group(3) or (30 if m.group(4) else 0))
    if h > 12 or mi > 59:
        return None
    if m.group(1) in CN_PM and h < 12:
        h += 12
    elif m.group(1) == "中午" and h < 6:
        h += 12
    elif m.group(1) not in CN_PM and m.group(1) != "中午" and h == 12:
        h = 0
    return f"{h:02d}:{mi:02d}", h + mi / 60


def shares_word(prefix, c):
    """The prefix of a parenthetical's item ("the second conference, 9:32 a.m.") names something the line's first
    sentence names: a word of four letters or more, folded, not a common word."""
    first = set(re.findall(r"[a-z]{4,}", store.fold(pr.first_sentence(pr.plain(c)))))
    words = set(re.findall(r"[a-z]{4,}", store.fold(prefix))) - STOP
    return bool(words & first)


def lead_item(par, day):
    """The parenthetical's first item after its date (the date, where given, the entry's own), or None."""
    items = [x.strip() for x in par.split(";")]
    if items and LEAD_DATE.match(items[0]):
        if other_day(items[0], day):
            return None                               # the chronology's entry is another day's: another act
        items = items[1:]
    return items[0] if items else None


def note_spans(n, day, c):
    """STYLE 4: (found, kinds) from the chronologies' parentheticals, or None. Only the item that opens the
    parenthetical (after its date) counts, and only where it opens with the hour or the part of the day, or with a
    place and then it ("the East Room, about 5 p.m.: ...", "morning, 上午; Deng meets ..."): the time the reader
    set first is the act's; an hour further in is another act's (a report sent, a return, a plan)."""
    nn = re.split(r"\bTo check:", n)[0]
    found = []
    for m in PAREN.finditer(nn):
        item = lead_item(m.group(1), day)
        if not item:
            continue
        if DATE.search(item) and other_day(item, day):
            continue                                  # an item naming another day: another act's time
        head = re.match(r"^(?:[^,;:()\d]{1,40}, )?(.*)$", item).group(1) if not re.match(
            r"^(?:about |around )?(?:\d|noon|midnight)|^" + BAND_HEAD + r"|^[" + "".join(
                sorted({k[0] for k, *_ in CN_BANDS})) + "]", item) else item
        if head != item and not shares_word(item[:len(item) - len(head)], c):
            continue                                  # a prefix naming another act than the line's first
        here = set()
        ch = CN_HOUR.match(head)
        if ch:
            hm = cn_hour(ch)
            if hm:
                here.add(("hour", hm[0], hm[1], False))
        h = propose.HOUR.match(head) if not ch else None
        if not h and not ch:
            st = re.match(r"^(\d{1,2})(?:[:.]\d{2})?\s*(?:to|–|-)\s*", head)
            h2 = propose.HOUR.match(head, st.end()) if st else None
            ss = span_start(head[:st.end()], h2) if h2 else None
            if ss:
                here.add(("hour", ss[0], ss[1], False))
                h = h2
        elif h:
            hm, hours = hhmm(h)
            if hm:
                here.add(("hour", hm, hours, bool(h.group(1) or h.group(5))))
        cw = CN_RX.match(head) or CN_RX.match(re.sub(r"^" + BAND_HEAD + r",? (?:\()?", "", head))
        if cw and not h:
            b, a, z = next((b, a, z) for k, b, a, z in CN_BANDS if k == cw.group(0))
            here.add(("span", b, a, z))
        if not h and re.match(BAND_HEAD, head):
            for band, a, z, gloss, words, at in pr.bands_in(pr.plain(head)):
                if at == 0:
                    here.add(("span", band, a, z))
        if here:
            found.append((m.group(0)[2:80], here))
    if not found:
        return None
    kinds = set()
    for _, here in found:
        kinds |= here
    return found, kinds


REPORT_OF = re.compile(r"\b(?:account|news|report|word|story|version|rumou?r|recollection|memoir|diary|minutes|record)s? "
                       r"of\b", re.I)


def line_for_words(c):
    """STYLE 3 (Dec. 8, 2026): the line as the words tier reads it: its first sentence's head before a colon (what
    follows a colon is what a message, a call or a list says); none where the sentence names a plan, another day, or
    an account of another act ("the French account of Khrushchev's call on de Gaulle that morning")."""
    s = pr.first_sentence(pr.plain(c))
    if PLAN.search(s) or REPORT_OF.search(s):
        return ""
    return s.split(": ", 1)[0] if ": " in s else c


TIED = re.compile(r"\b(?:having|before|after|until|following|since)\b|\bfor (?:the|a|an|his|her|their) ", re.I)


def tied_elsewhere(row, c):
    """STYLE 3 (Dec. 8, 2026): a word of the line's first sentence that a clause before it ties to another act
    ("having killed his wife ... in the night", "a draft for the Alamo, San Antonio, that afternoon", "a press
    conference before a $100-a-plate dinner")."""
    if not row["basis"].startswith("the entry's words"):
        return False
    m = re.search(r"\('([^']+)'\)$", row["basis"])
    s = pr.first_sentence(pr.plain(c))
    at = s.find(m.group(1)) if m else -1
    return at > 0 and bool(TIED.search(s[:at]))


def later_cue(c):
    """An hour or a part of the day in the line after its first sentence, and none in it (ruling 52: another act's)."""
    p = pr.plain(c)
    s = pr.first_sentence(p)
    rest = p.replace(s, " ", 1)
    if propose.HOUR.search(s) or pr.bands_in(s):
        return False
    return bool(propose.HOUR.search(rest) or pr.bands_in(rest))


def decide(e, day, c, n):
    """(set fields, basis) or (None, why); (None, None) where the line and the note say nothing of the time."""
    hour, why_h = exact_hour(c, day)
    if not (hour or why_h or note_spans(n, day, c) or pr.word_rows(e, day, line_for_words(c), n, (propose.DC, False, None, ""), None)):
        return None, None
    zone, readings, how = zone_info(e, day, c)
    if zone is None:
        return None, how
    words = pr.word_rows(e, day, line_for_words(c), n, (zone, bool(readings), readings, how), None)
    tied = [w for w in words if tied_elsewhere(w, c)]
    words = [w for w in words if w not in tied]
    if len(words) > 1:
        return None, "two spans in the words"
    ns = note_spans(n, day, c)
    if ns and later_cue(c):
        ns = None                                     # the note's time may be the later act's (ruling 52)
    spans, hours = [], []
    if words:
        w = words[0]
        spans.append(("words", w))
    if ns:
        found, kinds = ns
        hs = {k for k in kinds if k[0] == "hour"}
        ss = {k for k in kinds if k[0] == "span"}
        if len({h[1] for h in hs}) > 1 or len({(a, b) for _, _, a, b in ss}) > 1:
            return None, "the note's parentheticals give two hours or two parts of the day: two acts"
        if hs:
            hours.append(next(iter(hs)))
        if ss:
            _, band, a, b = next(iter(ss))
            row = pr.make_row(e, day, "note", band, a, b, None, zone, bool(readings), readings, how,
                              f"the note's parenthetical: {found[0][0]!r}")
            if row:
                spans.append(("note", row))
    if len({tuple(r["time_range"]) for _, r in spans}) > 1:
        return None, "the line and the note give two parts of the day"
    # the exact hour: the line's, else the note's parenthetical
    hm = None
    if hour:
        hm, approx, said, h = hour
        basis = f"the line's hour: {said!r}"
    elif hours:
        _, hm, h, approx = hours[0]
        basis = "the note's parenthetical: its hour"
    if hm:
        if hours and hour and hours[0][1] != hm:
            return None, "the line's hour and the note's differ"
        if readings:
            return None, f"an hour, but the clock in doubt ({how})"
        for _, r in spans:
            lo, hi = (datetime.datetime.fromisoformat(x[:-1]) for x in r["time_range"])
            t = datetime.datetime.fromisoformat(propose.to_utc(day, hm, zone)[:-1])
            if not lo <= t <= hi:
                return None, f"the hour {hm} outside the part of the day the words give"
        out = {"time": propose.to_utc(day, hm, zone), "time_zone": zone}
        if approx:
            out["time_approx"] = True
        return out, f"{basis}; zone: {how}"
    if why_h and not spans:
        return None, why_h
    if tied and not spans:
        return None, "the part of the day a clause ties to another act"
    if not spans:
        return None, None
    src, r = spans[0]
    out = {"time_range": r["time_range"], "time_zone": r["time_zone"]}
    if r.get("time_band"):
        out["time_band"] = r["time_band"]
    return out, f"{r['basis']}; zone: {r.get('zone_from') or how}"


def span(x):
    """(start, end) of an entry's recorded place in the day (a time, or a range not placed by kind), or None."""
    if x.get("time"):
        t = dayorder._instant(x["time"])
        return (t, t) if t else None
    if x.get("time_range") and x.get("range_basis") != "kind":
        a, b = (dayorder._instant(v) for v in x["time_range"])
        return (a, b) if a and b else None
    return None


def order_ok(e, new, idx, followers):
    """STYLE 5: the new place in the day keeps the order `follows` gives against the places recorded (dayorder's
    check: a follower's start before its leader's, or its range ending before the leader's begins)."""
    mine = span(new)
    if not mine:
        return True
    for f in store.as_list(e.get("follows")):
        g = idx.get(f)
        theirs = span(g) if g else None
        if theirs and (mine[0] < theirs[0] if new.get("time") and g.get("time") else mine[1] < theirs[0]):
            return False
    for g in followers.get(e["id"], []):
        theirs = span(g)
        if theirs and (theirs[0] < mine[0] if new.get("time") and g.get("time") else theirs[1] < mine[0]):
            return False
    return True


def main():
    write, listing = "--write" in sys.argv, "--list" in sys.argv
    arg = lambda k, d=None: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d  # noqa: E731
    month, name = arg("--month", ""), arg("--name")
    patch = f"inbox/{name}.yaml" if name else PATCH
    left = f"notes/times/from-lines-left-{name}.tsv" if name else LEFT
    s = store.Series(ROOT)
    pr.gazetteer_cache = pr.gazetteer()
    done = read_ids()
    idx = {e["id"]: e for _, e in s.lists["cal"].entries()}
    followers = collections.defaultdict(list)
    for e in idx.values():
        for f in store.as_list(e.get("follows")):
            followers[f].append(e)
    ops, rows, counts = [], [], collections.Counter()
    for _, e in s.lists["cal"].entries():
        day = str(e.get("date", ""))
        if len(day) != 10 or e.get("time") or not day.startswith(month):
            continue
        kind = e.get("range_basis") == "kind"
        if e.get("time_range") and not kind:
            continue
        counts["open" + (" (a kind range)" if kind else "")] += 1
        if e["id"] in done:
            counts["left: the clock-time pass read it"] += 1
            continue
        c = e.get("c") or ""
        c = " ".join(map(str, c)) if isinstance(c, list) else str(c)
        n = str(e.get("n") or "")
        new, why = decide(e, day, c, n)
        if new is None:
            if why:
                counts["left: " + re.sub(r" \(.*|: .*", "", why)] += 1
                rows.append(("left", e["id"], why, c[:160]))
            continue
        if not order_ok(e, new, idx, followers):
            counts["left: the order the recorded times give"] += 1
            rows.append(("left", e["id"], "against a follows link", c[:160]))
            continue
        what = "time" if "time" in new else ("band" if "time_band" in new else "range")
        counts["set: " + what + (" (replacing a kind range)" if kind else "")] += 1
        body = {"id": e["id"], "base": store.rev(e), "set": new}
        if kind:
            body["unset"] = ["range_basis"] + (["time_band"] if "time_band" not in new and e.get("time_band") else []) \
                + (["time_range"] if "time" in new else [])
        ops.append({"edit": body})
        rows.append(("set", e["id"], f"{new} | {why}", c[:160]))
    for k, v in sorted(counts.items()):
        print(f"{v:6}  {k}")
    print(f"edits {len(ops)}")
    if listing:
        for r in rows:
            print("\t".join(r))
    if write:
        head = ["The time-of-day pass, tier 1: the time fields from what each entry's own line and note say, by script",
                "(queue item 6; owner-rulings 92): tools/times/from_lines.py, its STYLE. Nothing in c or n changes."]
        with open(os.path.join(ROOT, patch), "w", encoding="utf-8") as f:
            f.write("".join("# " + h + "\n" for h in head))
            f.write(store._emit({"patch": os.path.splitext(os.path.basename(patch))[0],
                                 "by": "the script tools/times/from_lines.py (owner-rulings 92)",
                                 "ops": ops}, 0) + "\n")
        with open(os.path.join(ROOT, left), "w", encoding="utf-8") as f:
            f.write("id\twhy\tthe line\n")
            for r in rows:
                if r[0] == "left":
                    f.write("\t".join(x.replace("\t", " ") for x in r[1:]) + "\n")
        print(f"written: {patch}, {left}")
    return ops, rows


if __name__ == "__main__":
    main()
