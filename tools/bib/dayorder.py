"""The day's order, and the time of day (the owner's rulings, Oct. 29, 2026: "Alphabetic sort, first by the name of the
entry's (primary) thread, then by the text of the entry. Anything else is too opaque or too ad hoc"; `follows` and
`time_approx`: "Please do! That sounds wonderful.").

STYLE
1. The order. A day's entries, and a month's undated block alike, are sorted at build by the primary thread's key, the
   thread index's own (check.thread_key: th.yaml's hidden `sort:`, "1960 elections" as "Elections of 1960"; its
   hidden `region:`, a nation under its region, "Africa: Congo", and the United States' threads before all (the owner, Jan. 1, 2027); a subthread under its
   parent, "Parent: Sub"), folded, then `c` as plain text, folded (store.fold: no accents, case
   or punctuation). No file is reordered: where the merge or a writer places an entry within its month no longer
   matters to the page.
2. `follows: [<id>, ...]`, optional, hidden: the entry follows the entries named: of the same day, of the same month
   or year (two loose dates, whatever their `at:`), or of an earlier day (a letter dated one day and delivered
   another; the owner, Dec. 15, 2026: "amend the implementation so 'follows:' translates into backwards and forwards
   'See' links"; C14). Within a day, or a month's undated block, the order is then a topological sort (Kahn's), the
   ready entry taken first by the key of 1, so entries with no link keep the alphabetical order; across days the
   dates order the pair, and the link gives the "See" of 8. The basis goes in the note ("By O'Donnell's account,
   after the meeting"). Not `after:` (the patch format's word). Later, in a tick-tock, an untimed linked entry shows "later", never a made-up hour.
3. `time:`, optional, hidden: a full ISO instant in UTC, '1961-10-17T00:30Z' (seconds where the record gives them),
   the local time turned to UTC by the place's zone in the IANA database (a Washington evening falls on the next UTC
   day). Checked, not shown or sorted on, until days are thick enough for a tick-tock. `time_approx: true` beside it:
   a time the source gives loosely ("that evening", "about 7"), shown "about 7 p.m." when times are shown (EDTF's
   `~`). Never a placeholder to force an order: that is what `follows` is for.
4. check [day-order]: an error on a `time` not in the form, or more than a day from the entry's date; `time_approx`
   without `time`, or not true; a `follows` id that names nothing, itself, an entry dated wholly after the follower
   (its first possible day after the follower's last: a month-dated entry spans its month, a year-dated its year), a
   cycle; a pair whose times contradict the link (the follower's time before the one it follows).
5. `time_range: [<from>, <to>]`, optional, hidden (the owner's ruling, Nov. 5, 2026: "Yes, add the ranges and sort by
   time first"): where the record places an event in a span of the day but gives no hour, the earliest and latest
   instants it allows, in UTC as `time` is; its basis in the note (the chamber sat from noon to 6:07 p.m.: the Daily
   Digest's page; "that evening": the work's page). Never with `time`: an exact hour is a `time`, a loose one a `time`
   with `time_approx`. A clock in doubt (a place whose 1960s daylight time is not settled) is a range of the two
   readings, an hour wide. `time_band:` beside it, optional, names the band the range was drawn from (BANDS: the owner's
   list, Nov. 5, 2026), in the place's zone (`time_zone:`, IANA), so a page can say "evening, Saigon" or "workday
   afternoon ET"; band_range() turns a date, a band and a zone into the range. `range_basis:` beside it says what
   placed it: `record` (the default: a record or work gives the span, its basis in the note: the Digest's hours, the
   source's "that evening") or `kind` (no record gives it; the event's kind places it, the owner's "where their contents
   or placement suggests so", Nov. 5, 2026: an office act, a meeting, a signing, a hearing or a paper written in an
   office, the workday daytime of its place; a breakfast, the pre-work morning; a lunch, midday; a dinner or a toast,
   the evening; a newspaper's story, column or editorial, the early morning of its place of
   publication; an election's returns, election night in the constituency, from the polls' closing by law where found
   (the owner, Nov. 6, 2026); KINDS_PLACE). A `kind` range carries its band and zone, adds nothing to the note, and gives way to any
   record found later.
6. The order, from Nov. 5, 2026 (the owner: "sort by time first"): a day's entries by their place in the day (a `time`,
   or the middle of a `time_range`, in UTC), then by the key of 1; the entries with neither after the placed ones, by
   the key of 1; `follows` honored over both (2). An unplaced entry that a placed one follows takes, for the sort, the
   earliest place among those that follow it, directly or through others, so the pair keeps its place in the day and
   the link puts it first (a meeting with no hour before the 8 p.m. address it decided; Nov. 6, 2026). A month's undated block keeps 1. check adds: a `time_range` not two
   instants in order, more than a day from the date or wider than 36 hours, beside a `time`; a `time_band` not in
   BANDS or without its range and zone; a `follows` whose record ranges contradict it (the follower's range wholly
   before the other's; a `kind` range on either side never does: below).
   The pin (the owner, Nov. 11, 2026: "keep the range ... But leave the pin one minute before midnight. We can hammer
   down 'when the results were known' for at least some of these races"): a `kind` range of the "election night" band
   sorts at 11:59 p.m. of the entry's date in its `time_zone` (PINS; the clock zoneinfo reads), not at the range's
   middle; the range stays as drawn. A record found later (a `time`, or a record range: when the results were known)
   replaces the kind range, and with it the pin.
   `follows` trumps a kind place (the owner, Nov. 11, 2026: "Can we put the Percy nomination speech as a 'follows'?
   That should trump the range time, right?"): a follower whose place is a kind range (or its pin) sorts no earlier
   than the entries it follows (it takes their place, the link putting it after); a leader whose place is a kind
   range sorts no later than a follower placed by a record (a `time` or a record range), and so on up the chain. Two
   records that contradict the link stay as they are, and check fails on them (4, and above).
7. `polls_close:`, optional, shown (the owner, Nov. 11, 2026: "keep the range, report the poll closing. 'Polls close
   XYZ.'"): on an election's entry, the closing hour of the polls by law, from the register (sources/poll-hours.yaml)
   where its rows for the State, year and election give one, in one line: "Polls close 6 p.m. CST: <basis>." The clock
   is the law's where it names one ("Eastern Standard Time": EST), else the State's civil time that day as the
   daylight register reads it (CST, CDT), "local time" for a State of two zones or a clock in doubt; a State whose law
   gives a span or several rules, its earliest and latest ("6–8 p.m."); several States, the earliest and latest of
   them by the clock ("7 p.m. EST to 8 p.m. CST"). The basis is the register's sources for those rows, the page
   linked as the register links it (the compilation: "*Projections—Predictions* Hearings, [14 (Table A), 46](…)
   (1967)"), each State named before its own where there are several. Nothing where the register gives no hour, for
   any State of the entry. Not in `n`: it is the law's hour, not the event's record. It is not a time and places
   nothing (the pin does). check [day-order]: the line's form, a basis linked, an entry of one day.
8. "See" both ways (C7; the owner, Dec. 15, 2026, above, and: "we may want to amend the implementation of the forward
   and backward 'See' links to permit parenthetical notes indicating what it is we're 'See'-ing (e.g., 'See MM DD
   (delivered)')"): wherever `follows:` links two calendar entries, on one day or across days, the build prints in
   each one's note a sentence "See [[the other]]." (with_see), shown as the other's date, after "To check:" and any
   "See" the note has, before "Names:" and "Check:" (C19). One sentence for all an entry's links, in the calendar's
   order, a semicolon between ("See [[a]]; [[b]] (delivered)."). An entry the note already links (a "See [[id]]" a
   reader wrote, "The order: after [[id]], ..." of the `follows` op) is not given again. `see_as:`, optional, hidden,
   a few words on what the entry is, set in parentheses after its date wherever another entry's "See" names it:
   `see_as: delivered` on the entry of the handing-over, so the letter's entry reads "See Mar. 4 (delivered)", and
   `see_as: dated` on the letter's. Nothing is written into the data: the build makes the sentence. check
   [day-order]: `see_as` a few plain words (at most six; no brackets, links, parentheses or full stop).
9. Many followers (Jan. 1, 2027: Bonn's statement of Jan. 2, 1960, has 59): where more than MANY entries follow one, its
   "See" gives the entries it follows, then "59 entries that follow", which opens the run on a tap (folded_runs). Each
   follower's own note still points back to it.
"""
import datetime
import re

from . import markup, store

TIME = re.compile(r"^(\d{4}-\d{2}-\d{2})T(\d{2}):(\d{2})(?::(\d{2}))?Z$")

# The bands of a day, local time (STYLE 5; the owner's list, Nov. 5, 2026, and the looser words a source uses): name ->
# (start hour, end hour), the end 24 for midnight.
BANDS = {
    "predawn": (0, 6), "pre-work morning": (6, 9), "workday morning": (9, 12), "workday midday": (12, 14),
    "workday afternoon": (14, 17), "workday daytime": (9, 17), "after-workday daytime": (17, 19), "evening": (19, 22),
    "night": (22, 24), "morning": (6, 12), "afternoon": (12, 18), "daytime": (6, 19), "day": (0, 24),
    "early morning": (5, 8), "election night": (20, 26),   # the owner, Nov. 6, 2026 (KINDS_PLACE: newspaper, election)
}


# The kinds of event that place an entry with no record of its hour (STYLE 5, range_basis: kind): kind -> band.
KINDS_PLACE = {
    "office act": "workday daytime",      # a meeting, a call, a signing, a swearing-in, a briefing, in an office
    "paper": "workday daytime",           # a memorandum, letter, cable or report written in an office
    "hearing": "workday daytime",         # a committee's hearing or session
    "floor": "workday afternoon",         # a chamber's floor act where the Digest gives no hours (both met at noon)
    "breakfast": "pre-work morning",
    "lunch": "workday midday",
    "dinner": "evening",                  # a dinner, a reception, a toast, a gala
    "newspaper": "early morning",         # a story, column or editorial, in the place of publication (the owner, Nov. 6, 2026)
    "election": "election night",         # the returns, late evening into the night, in the constituency; from the polls'
                                          # closing hour by law where it is found (the owner, Nov. 6, 2026)
}


def band_range(date, band, zone):
    """[from, to] in UTC for a band of a local day: band_range('1964-08-04', 'evening', 'America/New_York')."""
    import zoneinfo
    a, b = BANDS[band]
    z = zoneinfo.ZoneInfo(zone)
    d = datetime.date.fromisoformat(date)
    lo = datetime.datetime.combine(d, datetime.time(a), z)
    hi = datetime.datetime.combine(d, datetime.time(0), z) + datetime.timedelta(hours=b)
    f = lambda t: t.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    return [f(lo), f(hi)]


# The pins (STYLE 6): a `kind` range of these bands sorts at this local hour and minute of the entry's date, in its
# time_zone, not at the range's middle (the owner, Nov. 11, 2026: "leave the pin one minute before midnight").
PINS = {"election night": (23, 59)}


def soft(e):
    """A place the event's kind gave (range_basis: kind, no `time`): it gives way to a record and to `follows` (STYLE 6)."""
    return not e.get("time") and bool(e.get("time_range")) and e.get("range_basis") == "kind"


def pin(e):
    """The pinned place of a kind range whose band has a pin (PINS), a UTC datetime; None where none applies."""
    if not soft(e) or e.get("time_band") not in PINS or not e.get("time_zone"):
        return None
    d = str(e.get("date") or "")
    if len(d) != 10:
        return None
    import zoneinfo
    try:
        z = zoneinfo.ZoneInfo(e["time_zone"])
        h, m = PINS[e["time_band"]]
        loc = datetime.datetime.combine(datetime.date.fromisoformat(d), datetime.time(h, m), z)
    except (ValueError, KeyError, zoneinfo.ZoneInfoNotFoundError):
        return None
    return loc.astimezone(datetime.timezone.utc).replace(tzinfo=None)


def place(e):
    """The entry's place in its day, a UTC datetime: its `time`, or its pin (a kind range of a pinned band: PINS), or the
    middle of its `time_range`; None where none."""
    t = _instant(e.get("time")) if e.get("time") else None
    if t:
        return t
    p = pin(e)
    if p:
        return p
    r = e.get("time_range")
    if isinstance(r, (list, tuple)) and len(r) == 2:
        a, b = _instant(r[0]), _instant(r[1])
        if a and b:
            return a + (b - a) / 2
    return None


def plain_c(e):
    c = e.get("c") or ""
    if isinstance(c, list):
        c = " ".join(map(str, c))
    c = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", str(c))
    c = re.sub(r"\[\[[^\]]*\]\]", " ", c)
    c = markup.strip_links(c)
    return store.fold(c.replace("*", ""))


def key(lst, e, cache=None):
    from .check import thread_key
    slug = e.get("thread") or ""
    if cache is not None and slug in cache:
        tk = cache[slug]
    else:
        try:
            tk = store.fold(thread_key(lst, slug))
        except KeyError:
            tk = store.fold(slug)
        if cache is not None:
            cache[slug] = tk
    return (tk, plain_c(e), e.get("id", ""))


def _links(entries):
    ids = {e["id"] for e in entries}
    return {e["id"]: [f for f in store.as_list(e.get("follows")) if f in ids and f != e["id"]] for e in entries}


def sort_places(entries, by_time=True):
    """id -> the place each of a day's entries sorts at (STYLE 6): its own (place), the kind places given way to the
    links, an unplaced leader taking its followers' earliest; None for the unplaced."""
    before = _links(entries)
    places = {e["id"]: (place(e) if by_time else None) for e in entries}
    if by_time:                             # a kind place gives way to the link (STYLE 6)
        softs = {e["id"] for e in entries if soft(e)}
        for _ in range(len(entries)):       # a follower's kind place: no earlier than its leaders'
            raised = False
            for i, bs in before.items():
                if i in softs and places[i] is not None:
                    for b in bs:
                        if places[b] is not None and places[b] > places[i]:
                            places[i], raised = places[b], True
            if not raised:
                break
        firm = {i for i, p in places.items() if p is not None and i not in softs}
        for _ in range(len(entries)):       # a leader's kind place: no later than a firm follower's (a record's)
            lowered = False
            for i, bs in before.items():
                if i in firm:
                    for b in bs:
                        if b in softs and places[b] is not None and places[i] < places[b]:
                            places[b], lowered = places[i], True
                            firm.add(b)
            if not lowered:
                break
    if by_time:                             # an unplaced entry a placed one follows: the earliest such place (STYLE 6)
        inherited = set()
        changed = True
        while changed:
            changed = False
            for i, bs in before.items():
                if places[i] is None:
                    continue
                for b in bs:
                    if places[b] is None or (b in inherited and places[i] < places[b]):
                        places[b] = places[i]
                        inherited.add(b)
                        changed = True
    return places


def order(lst, entries, by_time=True):
    """The day's entries in their order: by their place in the day, then the key of 1, the unplaced after (STYLE 6),
    `follows` honored (STYLE 2). by_time=False (a month's undated block): the key of 1 alone."""
    cache = {}
    far = datetime.datetime.max
    before = _links(entries)
    places = sort_places(entries, by_time)

    def k(e):
        p = places[e["id"]]
        return (0 if p else 1, p or far) + key(lst, e, cache)
    keys = {e["id"]: k(e) for e in entries}
    if not any(before.values()):
        return sorted(entries, key=lambda e: keys[e["id"]])
    by_id = {e["id"]: e for e in entries}
    waiting = {i: set(b) for i, b in before.items()}
    out, done = [], set()
    while len(out) < len(entries):
        ready = [i for i in by_id if i not in done and not (waiting[i] - done)]
        if not ready:                       # a cycle (check fails on it): the rest in key order
            ready = [i for i in by_id if i not in done]
        nxt = min(ready, key=lambda i: keys[i])
        done.add(nxt)
        out.append(by_id[nxt])
    return out


def page_rows(lst):
    """[(page, entry)]: a calendar's entries in the order its pages show them (a thread's own entry aside): page by
    page (calsplit's halves; a loose date where it is shown, loose.py), and on each in the chronological sort
    (chron.sort: by place, then a day's by this module's order, its subentries after their parent). For the firsts on
    a page: a work's first cite in full (works.first_cites), characters (cjk.firsts)."""
    from . import calsplit, chron, loose
    by = {}
    for sec in lst.walk():
        for e in sec.entries:
            if e["id"].startswith(f"{lst.key}.thread."):
                continue
            h = (calsplit.half_of_date(lst, loose.place_iso(e)) if loose.moves(e) and calsplit.cfg(lst)
                 else (calsplit.half_of_entry(lst, sec, e) or 1))
            by.setdefault(h, []).append(e)
    return [(h, e) for h in sorted(by) for e in chron.sort(lst, by[h])]


POLLS = re.compile(r"^Polls close (?:noon|midnight|\d{1,2}(?::\d{2})?)\S*(?: [ap]\.m\.)?.*?: .*\]\(https://[^)\s]+\).*\.$")


def polls_problems(e):
    """STYLE 7: `polls_close` a line in its form, on a calendar entry of one day."""
    v = e.get("polls_close")
    out = []
    if not isinstance(v, str) or not POLLS.match(v):
        out.append("polls_close: one line, 'Polls close 7 p.m. EST: <its basis, linked>.' (dayorder STYLE 7)")
    if len(str(e.get("date") or "")) != 10:
        out.append("polls_close on an entry without its day")
    return out


def span(d):
    """The first and last day a calendar date allows, (date, date): a day itself, a month its month, a year its year;
    None for anything else."""
    d = str(d or "")
    try:
        if re.fullmatch(r"\d{4}-\d{2}-\d{2}", d):
            x = datetime.date.fromisoformat(d)
            return x, x
        if re.fullmatch(r"\d{4}-\d{2}", d):
            y, m = int(d[:4]), int(d[5:])
            nxt = datetime.date(y + (m == 12), m % 12 + 1, 1)
            return datetime.date(y, m, 1), nxt - datetime.timedelta(days=1)
        if re.fullmatch(r"\d{4}", d):
            return datetime.date(int(d), 1, 1), datetime.date(int(d), 12, 31)
    except ValueError:
        return None
    return None


def _later(lead, follow):
    """Whether the entry led (dated `lead`) must lie wholly after its follower (dated `follow`): the leader's first
    possible day after the follower's last (STYLE 4). Dates the calendar cannot read are left to check's date rules."""
    a, b = span(lead), span(follow)
    return bool(a and b and a[0] > b[1])


SEE_AS = re.compile(r"^[^\[\]()<>.;:]+$")


def see_as_ok(v):
    """STYLE 8: `see_as` a few plain words."""
    return isinstance(v, str) and bool(SEE_AS.match(v.strip())) and v == v.strip() and len(v.split()) <= 6


MANY = 6                                            # STYLE 9
OPEN, MID, CLOSE = "\ue0f0", "\ue0f1", "\ue0f2"      # a folded run, until folded_runs() makes its HTML


_SEE = {}


def _see_map(lst):
    """(id -> the ids `follows:` links it to, either way, in the calendar's order; id -> entry), kept for the list
    while its sections' entries stand."""
    return store.kept(("see map", id(lst)), lambda: _see_made(lst), lst)


def _see_made(lst):
    key = (id(lst), tuple((len(s.entries), id(s.entries)) for s in lst.walk()))
    if _SEE.get(id(lst), (None,))[0] == key:
        return _SEE[id(lst)][1:]
    idx = {e["id"]: e for _, e in lst.entries()}
    aliases = {a: e["id"] for e in idx.values() for a in e.get("aliases") or []}
    pairs = {}
    for eid, e in idx.items():
        for f in store.as_list(e.get("follows")):
            g = idx.get(f) or idx.get(aliases.get(f, ""))
            if g is None or g["id"] == eid:
                continue
            pairs.setdefault(eid, {})[g["id"]] = 0      # it follows g: g comes first
            pairs.setdefault(g["id"], {})[eid] = 1
    out = {eid: sorted(o, key=lambda x, o=o: (str(idx[x].get("date") or ""), o[x], x)) for eid, o in pairs.items()}
    _SEE[id(lst)] = (key, out, idx)
    return out, idx


def see_links(lst):
    """id -> the ids `follows:` links it to, either way (STYLE 8), each once, in the calendar's order (date, then the
    one led before the one following, then id)."""
    return _see_map(lst)[0]


def see_sentence(lst, e, text=""):
    """The sentence "See [[a]]; [[b]] (delivered)." for the entries `follows:` links `e` to (STYLE 8), leaving out any
    the text already links (by id or alias); "" where none is left."""
    links, idx = _see_map(lst)
    others = links.get(e.get("id"), [])
    if not others:
        return ""
    linked = {x.strip() for x in re.findall(r"\[\[([^\]|]+)", text or "")}
    later = {o for o in others if {e["id"], *(e.get("aliases") or [])} & set(store.as_list(idx[o].get("follows")))}
    items = []
    for o in others:
        g = idx[o]
        if o in linked or linked & set(g.get("aliases") or []):
            continue
        words = g.get("see_as")
        items.append((o in later, f"[[{o}]] ({words})" if see_as_ok(words) else f"[[{o}]]"))
    after = [x for late, x in items if late]
    if len(after) <= MANY:
        return f"See {'; '.join(x for _, x in items)}." if items else ""
    run = f"{OPEN}{len(after)} entries that follow{MID}{'; '.join(after)}{CLOSE}"
    return f"See {'; '.join([x for late, x in items if not late] + [run])}."


def folded_runs(html):
    """A note's HTML with each long run of followers (STYLE 9) folded: its count, and the run on a tap."""
    return (html.replace(OPEN, '<details class="seel"><summary>').replace(MID, "</summary> ").replace(CLOSE, "</details>"))


def with_see(lst, e, text):
    """The note with its "See" sentence for the `follows:` links (STYLE 8): after "To check:" and the note's own "See"
    sentences, before "Names:" and "Check:"; the note as it was where there is nothing to add."""
    if lst.kind != "calendar":
        return text
    see = see_sentence(lst, e, text)
    if not see:
        return text
    from .notemerge import sentences
    ss = sentences(text) if text else []
    k = next((i for i, x in enumerate(ss) if x.startswith(("Names: ", "Check: "))), len(ss))
    return " ".join(ss[:k] + [see] + ss[k:])


def _instant(t):
    m = TIME.match(str(t))
    if not m:
        return None
    try:
        return datetime.datetime.fromisoformat(f"{m.group(1)}T{m.group(2)}:{m.group(3)}:{m.group(4) or '00'}")
    except ValueError:
        return None


def problems(series):
    out = []
    lst = series.lists.get("cal")
    if not lst:
        return out
    idx = {e["id"]: e for _, e in lst.entries()}
    aliases = {a: e["id"] for e in idx.values() for a in e.get("aliases") or []}
    for eid, e in idx.items():
        t = e.get("time")
        if t is not None:
            at = _instant(t)
            if at is None:
                out.append((eid, f"time {t!r}: a UTC instant, '1961-10-17T00:30Z'"))
            else:
                d = str(e.get("date", ""))
                if len(d) == 10:
                    gap = abs((at.date() - datetime.date.fromisoformat(d)).days)
                    if gap > 1:
                        out.append((eid, f"time {t} is {gap} days from the entry's date {d}"))
        if "time_approx" in e:
            if e["time_approx"] is not True:
                out.append((eid, "time_approx: true, or leave it out"))
            if t is None:
                out.append((eid, "time_approx without a time"))
        r = e.get("time_range")
        if r is not None:
            rr = [_instant(x) for x in r] if isinstance(r, (list, tuple)) and len(r) == 2 else None
            if not rr or None in rr:
                out.append((eid, f"time_range {r!r}: two UTC instants, ['1961-10-17T14:00Z', '1961-10-17T22:00Z']"))
            elif rr[1] < rr[0]:
                out.append((eid, f"time_range {r!r}: its end before its start"))
            elif (rr[1] - rr[0]).total_seconds() > 36 * 3600:
                out.append((eid, f"time_range {r!r}: wider than 36 hours"))
            else:
                d = str(e.get("date", ""))
                if len(d) == 10 and abs((rr[0].date() - datetime.date.fromisoformat(d)).days) > 1:
                    out.append((eid, f"time_range {r!r} is more than a day from the entry's date {d}"))
            if t is not None:
                out.append((eid, "time and time_range both: an exact hour is a time, a span a time_range"))
        if e.get("range_basis") is not None:
            if e["range_basis"] not in ("record", "kind"):
                out.append((eid, "range_basis: record or kind"))
            if r is None or (e["range_basis"] == "kind" and not (e.get("time_band") and e.get("time_zone"))):
                out.append((eid, "range_basis without its range (a kind range: with its time_band and time_zone)"))
        if e.get("polls_close") is not None:
            out += [(eid, m) for m in polls_problems(e)]
        if e.get("see_as") is not None and not see_as_ok(e["see_as"]):
            out.append((eid, f"see_as {e['see_as']!r}: a few plain words, at most six, no brackets, links or full "
                             "stop ('delivered'; dayorder STYLE 8)"))
        if e.get("time_band") is not None:
            if e["time_band"] not in BANDS:
                out.append((eid, f"time_band {e['time_band']!r}: one of {', '.join(BANDS)}"))
            if r is None or not e.get("time_zone"):
                out.append((eid, "time_band without its time_range and time_zone"))
        for f in store.as_list(e.get("follows")):
            g = idx.get(f) or idx.get(aliases.get(f, ""))
            if f == eid:
                out.append((eid, "follows itself"))
            elif g is None:
                out.append((eid, f"follows {f}: no such entry"))
            elif _later(g.get("date"), e.get("date")):      # across days, months or loose dates: not backwards (2)
                out.append((eid, f"follows {f}, an entry of a later date ({g.get('date')}, this one {e.get('date')})"))
            else:
                a, b = _instant(g.get("time")), _instant(e.get("time"))
                if a and b and b < a:
                    out.append((eid, f"follows {f} but its time {e['time']} is before {g['time']}"))
                ga = _instant((g.get("time_range") or [None])[0]) if g.get("time_range") else a
                eb = _instant((e.get("time_range") or [None, None])[1]) if e.get("time_range") else b
                if ga and eb and eb < ga and not (a and b) and not (soft(g) or soft(e)):   # a kind range gives way (6)
                    out.append((eid, f"follows {f} but its record range ends before the other's begins"))
    # cycles
    graph = {eid: [f for f in store.as_list(e.get("follows")) if f in idx and f != eid] for eid, e in idx.items() if e.get("follows")}
    state = {}

    def visit(n, path):
        state[n] = 1
        for m in graph.get(n, []):
            if state.get(m) == 1:
                out.append((n, "a cycle of follows: " + " -> ".join(path[path.index(m):] + [m]) if m in path else n))
            elif not state.get(m):
                visit(m, path + [m])
        state[n] = 2
    for n in graph:
        if not state.get(n):
            visit(n, [n])
    return out
