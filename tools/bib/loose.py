"""Loose dates: a calendar entry dated to a year or a month, and the intercalary days (偽日) it may sit on
(notes/proposals/loose-dates.md; the owner, Nov. 15, 2026).

    date: '1962'                a year alone: filed in that year's January section, shown first in the year ("1962")
    date: '1962-05'             a month alone: the month's own block, at the head of the month ("May")
    at: before 1962-05-21       hidden, optional, on a year- or month-dated entry only: the intercalary day it sits on,
    at: after 1962-05-12        before or after a day ("Late May"; "After May 12")
    at: before 1962-05          on a year-dated entry only: before a month's heading ("Mid-1962", before "May");
                                its old day form, "before 1962-05-01", an error on a year-dated entry (at_problems)

STYLE:
 1. An intercalary day is a heading in the day's ordinary style, its text the loose date, from the entry's `when`,
    in its own words (heading): "Early May", "Mid-May", "Late May" for the bare words early, mid (mid-, mid-month,
    middle, mid-year) and late ("1962, mid-year" -> "Mid-1962"); a part named by a noun, "X of" the month or year
    ("May, the last week" -> "Last week of May"; "Nov., end" -> "End of November"; "Jan., the last days" -> "Last days
    of January"; "1961, first half" -> "First half of 1961"; "1967, end" -> "End of 1967"; "May, second week" ->
    "Second week of May"); a third with more after it, the rest kept ("Nov., late, the Thanksgiving holidays" -> "Late
    November, the Thanksgiving holidays"); a season as written ("Spring", "Autumn", "Early fall"); "May, after the
    12th" -> "After May 12"; a plain year or month with `at`, "Before May 20", "After May 30", "Before May" (a year's,
    before May's heading); any other wording as written (the lead's audit, Nov. 19, 2026). It holds every entry of its
    section with that `at` and that heading, sorted as the month's undated block is (dayorder). Several on one day: the
    wider first (a season, a half, a third or a week, a day's before or after, any other wording), then by heading.
 2. The order of a year: the year's block ("1962"); then each month: the month's block ("May"), "Early May", May 1 ...
    May 10, "Mid-May", May 11 ... May 20, "Late May", May 21 ... May 31. A "before X" day stands straight before X's
    day (under X's week heading when X is a Sunday), an "after X" day straight after it, before any "before" day of
    the next (order_key: the day, then -2 the year, -1.5 a year's intercalary day, -1 the month, 0 before, 1 the day,
    2 after). "Year alone goes before 'January,' which is before 'early January,' which is before 'January 1.'" (the
    owner, Nov. 15, 2026.) A year's intercalary day stands before the block of the month its part opens in, never
    after it: "1962", "Early 1962", "January", "Early January", Jan. 1 ... ; "Mid-1962", "May", "Early May", May 1 ...
    (the owner, Nov. 19: "Are our ghost days not propagating?"). On the page the year's own heading, its block and its
    days that open with January stand before January's heading and indicators, and a year's later part before its
    month's heading and indicators (daybook.py, STYLE 17; the owner, Nov. 19: "The 'January 1960' heading and
    indicators table comes before '1960.' Can we fix that?").
 3. Thirds: the first day of third k (0, 1, 2) of a month of L days is floor(kL/3) + 1: 31 and 30 days the 1st, 11th,
    21st; February of 28 the 1st, 10th, 19th; of 29 the 1st, 10th, 20th (thirds). "For early, middle, and late,
    divide each month into thirds, and give entry the day *before* the first portion of that third falls on. 'Early
    May' after 'May' and before 'May 1.'" (the owner, Nov. 15.) "The first week" is early; "the second week" before
    the 8th, "the third week" before the 15th; "the last week", "the last days", "end", "about the end" late; "mid-"
    mid; a third's word before a comma governs ("late, the Thanksgiving holidays"; "early, by the 10th"). A year's
    thirds go by months, and only these words (YEAR_PARTS): early ("early in the year") and "first half" before
    January's block, mid-, mid, middle, "mid-year" before May's, late before September's; "second half" before July's.
    A year's weeks and days ("1962, the last week") are a reader's, or the owner's. A month's "first half" is a
    reader's too.
 3a. The rule (the owner's ask, Nov. 15): loosely dated entries are shown "at the earliest date implied by their
    range". Where that day is the month's or the year's first ("by the 15th", "early in the year" on a January entry,
    "Apr., spring", "1962, by the year's end"), the entry stays in the block. A wording that names a day (a festival,
    a lunar date, Christmas) is dated by a reader, not here (notes/proposals/loose-dates-days.md); one relative to an
    event not in EVENTS ("after his return") is set by a reader too. ./bib check warns [loose-at] where at_for gives an `at` an
    entry lacks; ./bib merge sets it on the entries of the sections a patch touched (merge.apply_patch).
 3b. Before and after (the owner, Jan. 1, 2027: a line "before the fall" of 1960 "is dated to an intercalary day but
    isn't placed under it"). A year's "before the fall" goes before the day the fall opens, and stands there before
    "Fall" itself (_rank); "after the summer" before the next season's day; "before May" before May's block; "after
    May" before June's; "before" or "after Apr. 19", that day; "end", "year's end" before December's block (the year's
    last month, as its "end"; never its late third, whose heading is "Late 1967"). Before or after an event whose days
    EVENTS gives (the conventions, the elections, the assassination, the missile crisis, the plenums), the day it
    opened or the day it closed: "after the conventions" of 1960, after July 28. "The convention" of a year with two
    is a reader's, unless the entry's month holds only one. "The transition" is after the election. Of a month's
    entry, only where the event's day is within the month. A year's span of months ("Mar.–Nov.", "from June") goes
    before the first one's block; its span of winters ("1963–64, winter"), before the winter's day. "By", "about",
    "at" and "during" are a reader's.
 3c. A part with a closer bound ("Jan., early, after the 5th"; "1967, autumn, before Nov. 10"): the bound's day, not the
    part's (the owner's ruling of Nov. 15 gives the part's where nothing bounds it more closely; Jan. 1, 2027). A bound
    with no day ("late, after the Shanghai meeting") leaves the entry's own `at`.
 4. Seasons: the day of the equinox or solstice that opens each (Meeus, *Astronomical Algorithms*, 2nd ed., ch. 27, the
    mean instant and its 24 periodic terms; ΔT by Espenak and Meeus's polynomials), in SEASON_ZONE (season_starts).
    "Winter" is the winter opening in December of its year; a reader who means the one ending in March sets `at` to the
    December solstice of the year before. A year's season: the same day (a year's "winter", December's).
    `./bib check` [loose-at-month] (an error; the audit, Nov. 19, 2026): an `at` whose day falls before the entry's
    own month or year, which would show it in the one before (STYLE 5), unless the entry is tagged ok:loose-at (or
    ok:loose-at-month), a reader's own day. The winter's is the one day the rule allows before the date: `before` the
    December solstice of the year before, that day and no earlier, on an entry dated January, February or March or
    to the year alone whose `when` names a winter ("Jan., winter"; at_findings).
 5. An entry with `at` (or a year alone) is shown in the dated section that holds its day, which may be another month's
    of the same list (hosts); its anchor and its part follow (place_iso). Files and sections are unchanged. Where no
    section holds the day (early January 1960, before the calendar's first day), it stays in its own, at the head.
 6. A page of a third (calsplit.py, STYLE 17) takes its days from STYLE 3's thirds, and its names here (third_of,
    third_names): "Early January 1960", "Mid-January 1960", "Late January 1960"; in Chinese, 上旬, 中旬, 下旬 after the
    month's numeral (一月中旬), or the first character alone in the top bar ("Jan. 中, 1960"). Half a third is named by
    its days ("January 11–15, 1960").
"""
import calendar
import datetime
import math
import re

# The day an equinox or solstice falls on is taken in Washington time. The owner has not ruled on the zone (Washington
# or UTC; notes/proposals/loose-dates.md, "Open"): change this one constant when he does.
SEASON_ZONE = "America/New_York"

AT = re.compile(r"^(before|after) (\d{4})-(\d\d)-(\d\d)$")
AT_MONTH = re.compile(r"^before (\d{4})-(\d\d)$")      # a year-dated entry's: before a month's block (STYLE 2)
MON = ["Jan.", "Feb.", "Mar.", "Apr.", "May", "June", "July", "Aug.", "Sept.", "Oct.", "Nov.", "Dec."]
MON_OF = {m: i + 1 for i, m in enumerate(MON)}
MONTH_HEAD = re.compile(r"^(Jan\.|Feb\.|Mar\.|Apr\.|May|June|July|Aug\.|Sept\.|Oct\.|Nov\.|Dec\.)(?=$|[,\s(])[,\s]*")
SEASONS = ("spring", "summer", "fall", "winter")
SEASON_MONTH = {"spring": 3, "summer": 6, "fall": 9, "winter": 12}
SEASON_WORD = {"spring": "spring", "summer": "summer", "fall": "fall", "autumn": "fall", "winter": "winter"}
ORD = r"(\d{1,2})(?:st|nd|rd|th)"


# ---------------------------------------------------------------- the days

def thirds(y, m):
    """The first day of each third of a month (STYLE 3)."""
    n = calendar.monthrange(y, m)[1]
    return [datetime.date(y, m, k * n // 3 + 1) for k in range(3)]


THIRDS = ("early", "mid", "late")             # a third in a page's name (cal1960-01-mid)
XUN = ("上", "中", "下")                       # 上旬, 中旬, 下旬
ZH_MONTHS = ("一月", "二月", "三月", "四月", "五月", "六月", "七月", "八月", "九月", "十月", "十一月", "十二月")


def third_spans(y, m):
    """[(first day, last day)] of a month's thirds (STYLE 3)."""
    a = thirds(y, m)
    ends = [d - datetime.timedelta(days=1) for d in a[1:]] + [datetime.date(y, m, calendar.monthrange(y, m)[1])]
    return list(zip(a, ends))


def ninths(a, b):
    """A third of a month in its own thirds, by the month's rule (STYLE 3: part k begins floor(kL/3) days in, so the days
    over go to the later parts): the 1st-3rd, 4th-6th, 7th-10th; of Jan. 21-31, 21-23, 24-27, 28-31."""
    n = (b - a).days + 1
    at = [a + datetime.timedelta(days=k * n // 3) for k in range(3)] + [b + datetime.timedelta(days=1)]
    return [(at[k], at[k + 1] - datetime.timedelta(days=1)) for k in range(3)]


def ninth_of(a, b):
    """Which third (0, 1, 2) of its third of a month a span of days lies in, by its first day."""
    k, _ = third_of(a, b)
    return next(j for j, (x, z) in enumerate(ninths(*third_spans(a.year, a.month)[k])) if x <= a <= z)


def third_of(a, b):
    """(k, whole) of a span of days within one third of a month: which third (0, 1, 2), and whether it is all of it;
    None for a span that is not within one."""
    for k, (x, z) in enumerate(third_spans(a.year, a.month)):
        if x <= a and b <= z:
            return k, (a, b) == (x, z)
    return None


def third_names(a, b):
    """The names of a page of a third, or of a third's third (STYLE 6): {words, name, short, h1, bar, xun}. `bar`, the
    top bar's units: "1960 / Nov. / 上", "1960 / Nov. / 上 / 下"."""
    k, whole = third_of(a, b)
    y, full, ab = a.year, calendar.month_name[a.month], MON[a.month - 1]
    bar = f"{y} / {ab} / {XUN[k]}"
    if whole:
        part = ["Early ", "Mid-", "Late "][k]
        return {"words": f"{part[0].lower()}{part[1:]}{full} {y}", "name": f"{part}{full} {y}", "short": f"{part}{ab} {y}",
                "h1": f"{y}, {part}{full} {ZH_MONTHS[a.month - 1]}{XUN[k]}旬", "bar": bar, "xun": XUN[k]}
    days = f"{a.day}–{b.day}"
    sub = XUN[ninth_of(a, b)]
    return {"words": f"{full} {days}, {y}", "name": f"{full} {days}, {y}", "short": f"{ab} {days}, {y}",
            "h1": f"{y} {full} {days}", "bar": f"{bar} / {sub}", "xun": sub}


_TERMS = [(485, 324.96, 1934.136), (203, 337.23, 32964.467), (199, 342.08, 20.186), (182, 27.85, 445112.039),
          (156, 73.14, 45036.886), (136, 171.52, 22518.443), (77, 222.54, 65928.934), (74, 296.72, 3034.906),
          (70, 243.58, 9037.513), (58, 119.81, 33718.147), (52, 297.17, 150.678), (50, 21.02, 2281.226),
          (45, 247.54, 29929.562), (44, 325.15, 31555.956), (29, 60.93, 4443.417), (18, 155.12, 67555.328),
          (17, 288.79, 4562.452), (16, 198.04, 62894.029), (14, 199.76, 31436.921), (12, 95.39, 14577.848),
          (12, 287.11, 31931.756), (12, 320.81, 34777.259), (9, 227.73, 1222.114), (8, 15.45, 16859.074)]
_MEAN = {   # Meeus, table 27.C (years 1000 to 3000): JDE0 = a + bY + cY^2 + dY^3 + eY^4, Y = (year - 2000) / 1000
    3: (2451623.80984, 365242.37404, 0.05169, -0.00411, -0.00057),
    6: (2451716.56767, 365241.62603, 0.00325, 0.00888, -0.00030),
    9: (2451810.21715, 365242.01767, -0.11575, 0.00337, 0.00078),
    12: (2451900.05952, 365242.74049, -0.06223, -0.00823, 0.00032),
}


def _delta_t(y):
    """ΔT in seconds (Espenak and Meeus, the polynomials for 1941-2005)."""
    if y < 1961:
        t = y - 1950
        return 29.07 + 0.407 * t - t * t / 233 + t ** 3 / 2547
    if y < 1986:
        t = y - 1975
        return 45.45 + 1.067 * t - t * t / 260 - t ** 3 / 718
    t = y - 2000
    return 63.86 + 0.3345 * t - 0.060374 * t ** 2 + 0.0017275 * t ** 3 + 0.000651814 * t ** 4 + 0.00002373599 * t ** 5


def season_instant(y, month):
    """The UTC instant of the March or September equinox or the June or December solstice of year y."""
    Y = (y - 2000) / 1000
    a, b, c, d, e = _MEAN[month]
    jde0 = a + b * Y + c * Y ** 2 + d * Y ** 3 + e * Y ** 4
    T = (jde0 - 2451545.0) / 36525
    W = math.radians(35999.373 * T - 2.47)
    dl = 1 + 0.0334 * math.cos(W) + 0.0007 * math.cos(2 * W)
    S = sum(A * math.cos(math.radians(B + C * T)) for A, B, C in _TERMS)
    jde = jde0 + 0.00001 * S / dl
    jd = jde - _delta_t(y) / 86400
    return datetime.datetime(1970, 1, 1, tzinfo=datetime.timezone.utc) + datetime.timedelta(days=jd - 2440587.5)


_SEASONS = {}


def season_starts(y, zone=None):
    """{'spring': date, 'summer': ..., 'fall': ..., 'winter': ...}: the day each season of year y opens, in zone
    (SEASON_ZONE)."""
    import zoneinfo
    zone = zone or SEASON_ZONE
    if (y, zone) not in _SEASONS:
        z = zoneinfo.ZoneInfo(zone)
        _SEASONS[(y, zone)] = {s: season_instant(y, SEASON_MONTH[s]).astimezone(z).date() for s in SEASONS}
    return _SEASONS[(y, zone)]


# ---------------------------------------------------------------- an entry's place

def parse_at(v):
    """'before 1962-05-21' -> ('before', date(1962, 5, 21)); 'before 1962-05' -> ('month', date(1962, 5, 1)), before
    the month's block; None if it is in neither form."""
    m = AT_MONTH.match(str(v or "").strip())
    if m:
        try:
            return "month", datetime.date(int(m.group(1)), int(m.group(2)), 1)
        except ValueError:
            return None
    m = AT.match(str(v or "").strip())
    if not m:
        return None
    try:
        return m.group(1), datetime.date(int(m.group(2)), int(m.group(3)), int(m.group(4)))
    except ValueError:
        return None


def date_of(e):
    """The entry's `date` as text ('1962', '1962-05', '1962-05-14')."""
    return str(e.get("date") or "")


def is_loose(e):
    return len(date_of(e)) in (4, 7)


def first_day(d):
    """The first day a date names: '1962' -> Jan. 1, '1962-05' -> May 1; None for anything else."""
    try:
        if re.fullmatch(r"\d{4}", d):
            return datetime.date(int(d), 1, 1)
        if re.fullmatch(r"\d{4}-\d\d", d):
            return datetime.date(int(d[:4]), int(d[5:7]), 1)
        if re.fullmatch(r"\d{4}-\d\d-\d\d", d):
            return datetime.date.fromisoformat(d)
    except ValueError:
        return None
    return None


def place_day(e):
    """The day an entry is shown at: its `at`'s day; else the first day its date names."""
    a = parse_at(e.get("at")) if is_loose(e) else None
    return a[1] if a else first_day(date_of(e))


def place_iso(e):
    """The place's day as text where `at` gives one, else the date as written: what the calendar's parts and anchors
    go by (calsplit.half_of_date takes either)."""
    a = parse_at(e.get("at")) if is_loose(e) else None
    return a[1].isoformat() if a else date_of(e)


def moves(e):
    """An entry shown in the section that holds its place's day, wherever it is filed (STYLE 5): one with `at`, or a
    year alone."""
    return is_loose(e) and (parse_at(e.get("at")) is not None or len(date_of(e)) == 4)


def _qualifier(e):
    """The words of `when` after its month or year ('May, late' -> 'late'; '1962, spring' -> 'spring')."""
    w = str(e.get("when") or "").strip()
    d = date_of(e)
    if len(d) == 4 and w.startswith(d):
        return w[4:].lstrip(" ,")
    m = MONTH_HEAD.match(w)
    return w[m.end():] if m else w


EARLY = ("early", "first week", "early in the year")
MID = ("mid", "mid-", "mid-month", "middle", "mid-year")
LATE = ("late", "last week", "last days", "end", "about the end")
YEARS = ("early in the year", "first half", "mid-year")          # a year's wordings: on a month's entry, its first day
BARE = {"early": 0, "mid": 1, "mid-": 1, "mid-month": 1, "middle": 1, "mid-year": 1, "late": 2}   # "Early May", "Mid-1962"
YEAR_PARTS = ("early", "mid", "mid-", "middle", "mid-year", "late", "early in the year", "first half", "second half")


def _kind(q):
    """(kind, value) of a qualifier: ('', None) none; ('third', 0|1|2); ('week', 1|2) the second or third week;
    ('half', 0|1) the first or second half; ('before'|'after', day); ('season', name) (STYLE 3)."""
    q = q.strip().rstrip(".").lower()
    q = re.sub(r"^the ", "", q)
    if not q:
        return "", None
    head, _, rest = q.partition(",")
    lead = head in ("early", "mid", "mid-", "late") and rest.strip() and not rest.strip().startswith("or ")
    for k, words in enumerate((EARLY, MID, LATE)):
        if q in words or (lead and head in words):
            return "third", k
    if q in ("second week", "third week"):
        return "week", 1 if q.startswith("second") else 2
    if q in ("first half", "second half"):
        return "half", 0 if q.startswith("first") else 1
    if q == "early fall":
        return "season", "fall"
    m = re.fullmatch(r"(before|after) the " + ORD, q)
    if m:
        return m.group(1), int(m.group(2))
    if q in SEASON_WORD:
        return "season", q
    return "other", q


OF = ("first week", "second week", "third week", "last week", "last days", "end", "about the end", "first half",
      "second half")                    # a part named by a noun: "Last week of October", "End of 1967"


def heading(e):
    """An intercalary day's heading: the loose date, from `when`, in its own words (STYLE 1): "Early May", "Mid-1962",
    "Late November, the Thanksgiving holidays", "Last week of October", "End of November", "First half of 1961",
    "Early fall"; "Before May 12", "After May 12"; any other wording as written."""
    w = str(e.get("when") or "").strip()
    d = date_of(e)
    q = _qualifier(e)
    k, v = _kind(q)
    full = calendar.month_name[int(d[5:7])] if len(d) == 7 else d
    low = re.sub(r"^the ", "", q.strip().rstrip(".").lower())
    if low in BARE:                     # the bare words: "Early May", "Mid-May", "Late 1962"
        return ["Early ", "Mid-", "Late "][BARE[low]] + full
    head, _, rest = q.strip().partition(",")
    if k == "third" and head.strip().lower() in BARE and rest.strip():     # "Late November, the Thanksgiving holidays"
        return ["Early ", "Mid-", "Late "][BARE[head.strip().lower()]] + full + ", " + rest.strip()
    if low in OF:
        return low[:1].upper() + low[1:] + " of " + full
    if k in ("before", "after") and len(d) == 7:
        return f"{k.capitalize()} {MON[int(d[5:7]) - 1]} {v}"
    if k == "season":
        return low[:1].upper() + low[1:]
    if not k:
        a = parse_at(e.get("at"))
        if a and a[0] == "after":
            return f"After {MON[a[1].month - 1]} {a[1].day}"
        if a and a[0] == "month":       # a year's, before a month's heading: "Before May"
            return f"Before {calendar.month_name[a[1].month]}"
        if a:
            return f"Before {MON[a[1].month - 1]} {a[1].day}"
        return full
    return w[:1].upper() + w[1:]


def _rank(e):
    if re.match(r"before (the )?(spring|summer|fall|autumn|winter)\b", _qualifier(e).lower()):
        return 0                        # "before the fall" stands before "Fall", on the same day (STYLE 3b)
    k = _kind(_qualifier(e))[0]
    return {"season": 1, "half": 1, "third": 2, "week": 2, "before": 3, "after": 3, "": 3}.get(k, 4)


def order_key(e):
    """The entry's place in the calendar's order (STYLE 2): (day, slot, rank, heading). Slots: -2 a year's block, -1.5
    a year's intercalary day before a month's block, -1 a month's block, 0 an intercalary day before the day, 1 the day
    itself, 2 an intercalary day after it."""
    d = date_of(e)
    a = parse_at(e.get("at")) if is_loose(e) else None
    if a:
        return (a[1], {"month": -1.5, "before": 0}.get(a[0], 2), _rank(e), heading(e))
    day = first_day(d)
    if day is None:
        return (datetime.date.max, 9, 0, "")
    if len(d) == 4:
        return (day, -2, 0, "")
    if len(d) == 7:
        return (day, -1, 0, "")
    return (day, 1, 0, "")


_D = datetime.date
EVENTS = {      # an event's words -> [(the day it opened, the day it closed)], for "before" and "after" it (STYLE 3b)
    "democratic convention": [(_D(1960, 7, 11), _D(1960, 7, 15)), (_D(1964, 8, 24), _D(1964, 8, 27)),
                              (_D(1968, 8, 26), _D(1968, 8, 29)), (_D(1972, 7, 10), _D(1972, 7, 13))],
    "republican convention": [(_D(1960, 7, 25), _D(1960, 7, 28)), (_D(1964, 7, 13), _D(1964, 7, 16)),
                              (_D(1968, 8, 5), _D(1968, 8, 8)), (_D(1972, 8, 21), _D(1972, 8, 23))],
    "los angeles convention": [(_D(1960, 7, 11), _D(1960, 7, 15))],
    "election": [(d, d) for d in (_D(1960, 11, 8), _D(1962, 11, 6), _D(1964, 11, 3), _D(1966, 11, 8), _D(1968, 11, 5),
                                  _D(1970, 11, 3), _D(1972, 11, 7), _D(1974, 11, 5))],
    "assassination": [(_D(1963, 11, 22), _D(1963, 11, 22))],        # 1968 has two: a reader's
    "missile crisis": [(_D(1962, 10, 16), _D(1962, 10, 28))],
    "tenth plenum": [(_D(1962, 9, 24), _D(1962, 9, 27))],
    "eleventh plenum": [(_D(1966, 8, 1), _D(1966, 8, 12))],
    "twelfth plenum": [(_D(1968, 10, 13), _D(1968, 10, 31))],
    "ninth congress": [(_D(1969, 4, 1), _D(1969, 4, 24))],
}
MONTH_WORD = {**{m.rstrip(".").lower(): i + 1 for i, m in enumerate(MON)},
              **{calendar.month_name[i].lower(): i for i in range(1, 13)}}
_MONTHS = "|".join(sorted(MONTH_WORD, key=len, reverse=True))


def _event(side, words, d):
    """`at` of "before" or "after" an event of EVENTS, for an entry dated d (a year or a month); None where the words
    name none, or more than one, in it (STYLE 3b)."""
    if words == "conventions":
        days = [x for k in ("democratic convention", "republican convention") for x in EVENTS[k]]
        days = [x for x in days if x[0].isoformat()[:4] == d[:4]]
        days = [(min(x[0] for x in days), max(x[1] for x in days))] if days else []
    elif words == "convention":
        days = EVENTS["democratic convention"] + EVENTS["republican convention"]
    else:
        days = EVENTS.get(words, [])
    days = [x for x in days if x[side == "after"].isoformat()[:len(d)] == d]
    return f"{side} {days[0][side == 'after'].isoformat()}" if len(days) == 1 else None


def finer(e):
    """Whether an entry's `at` is a reader's finer day under a wording of STYLE 3b that names no day: "1964, after
    October", `after 1964-10-13`, Khrushchev's fall. ./bib check [loose-at-differs] leaves it."""
    q = re.sub(r"^–\d\d", "", _qualifier(e))        # "1966–67, winter"
    b = BOUND.match(q.strip())
    if b and not re.search(r"\d", b.group("bound")) and AT.match(str(e.get("at") or "")):
        return True                     # "Dec., late, after the Shanghai meeting" (STYLE 3c)
    return bool(AT.match(str(e.get("at") or ""))) and not re.search(r"\d", q) and _before_after(_qualifier(e), date_of(e)) is not None


BOUND = re.compile(r"(?i)(?:the )?(?:early|mid|mid-|mid-month|middle|late|spring|summer|fall|autumn|winter), (?P<bound>(?:before|after) .+)$")


def _bound(q, d):
    """The place of a part of the month or year with a closer bound, "Jan., early, after the 5th" (STYLE 3c), or None."""
    b = BOUND.match(q.strip())
    if not b:
        return None
    w = re.sub(r"\bthe (?=\d)", "", b.group("bound").rstrip("."))
    m = re.fullmatch(rf"(before|after) (?:({_MONTHS})\.? )?(\d{{1,2}})(?:st|nd|rd|th)?", w.lower())
    if len(d) == 7 and m and (not m.group(2) or MONTH_WORD[m.group(2)] == int(d[5:])):
        try:
            return f"{m.group(1)} {datetime.date(int(d[:4]), int(d[5:]), int(m.group(3))).isoformat()}"
        except ValueError:
            return None
    return _before_after(w, d)


def _before_after(q, d):
    """`at` of a plain before, after, end or span of months (STYLE 3b), q a qualifier as written; None for any other
    wording."""
    low = re.sub(r"^the ", "", q.strip().rstrip(".").lower())
    if low == "transition":
        return _event("after", "election", d)
    m = re.fullmatch(r"(before|after) (?:the )?(.+)", low)
    if m and (at := _event(m.group(1), m.group(2), d)):
        return at
    if len(d) != 4:
        return None
    y = int(d)
    block = lambda n: f"before {y}-{n:02d}" if n <= 12 else None        # before a month's block
    if low in ("end", "year's end", "end of the year"):
        return block(12)
    if m and m.group(2) in SEASON_WORD:
        k = SEASONS.index(SEASON_WORD[m.group(2)]) + (m.group(1) == "after")
        return f"before {season_starts(y)[SEASONS[k]].isoformat()}" if k < 4 else None
    if m:
        n = re.fullmatch(rf"({_MONTHS})\.?(?: (\d{{1,2}}))?", m.group(2))
        if not n:
            return None
        month = MONTH_WORD[n.group(1)]
        if (m.group(1), n.group(2)) == ("before", "1"):
            return block(month)             # "before July 1": before July's heading (STYLE 2)
        if not n.group(2):
            return block(month + (m.group(1) == "after"))
        try:
            return f"{m.group(1)} {datetime.date(y, month, int(n.group(2))).isoformat()}"
        except ValueError:
            return None
    n = re.fullmatch(rf"(?:from )?({_MONTHS})\.?(?:–(?:{_MONTHS})\.?)?", low)
    if n and (low.startswith("from ") or "–" in low):
        return block(MONTH_WORD[n.group(1)])
    if re.fullmatch(r"–\d\d, winter", low):
        return f"before {season_starts(y)['winter'].isoformat()}"
    return None


def at_for(e):
    """The `at` the entry's own `when` gives unambiguously (tools/bib/loosedates.py), or None (STYLE 3, 3a). A
    month-dated entry's early, mid, late (the thirds, with the first and last week); its second or third week (before
    the 8th, the 15th); before or after the Nth of its month; or the season that opens in its month (spring in March,
    summer in June, fall in September, winter in December). A year-dated entry's early, mid-, late (before the block
    of January, May, September), its second half (July's), or a season (before the day it opens). Either's before or
    after an event of EVENTS; a year's before or after a season, a month or a day, its end, its span of months
    (STYLE 3b)."""
    d = date_of(e)
    if len(d) not in (4, 7) or e.get("at") or "when" not in e:
        return None
    q = _qualifier(e)
    k, v = _kind(q)
    if at := _bound(q, d) or _before_after(q, d):
        return at
    if len(d) == 4:
        y = int(d)
        low = re.sub(r"^the ", "", q.strip().rstrip(".").lower())
        lead = low.partition(",")[0].strip()
        if k == "third" and (low in YEAR_PARTS or (lead in BARE and lead != low)):
            return f"before {y}-{(1, 5, 9)[v]:02d}"   # a year's thirds; its weeks and days are a reader's
        if k == "half":
            return f"before {y}-{(1, 7)[v]:02d}"
        if k == "season":
            return f"before {season_starts(y)[SEASON_WORD[v]].isoformat()}"
        return None
    y, m = int(d[:4]), int(d[5:7])
    if k == "third":
        if re.sub(r"^the ", "", q.strip().rstrip(".").lower()) in YEARS:
            return None                 # a year's part on a month's entry: the month's first day (STYLE 3a)
        return f"before {thirds(y, m)[v].isoformat()}"
    if k == "week":
        return f"before {datetime.date(y, m, 1 + 7 * v).isoformat()}"
    if k == "half":                     # a month's halves: "Jan., first half" is the year's (STYLE 3a), a reader's
        return None
    if k in ("before", "after"):
        try:
            return f"{k} {datetime.date(y, m, v).isoformat()}"
        except ValueError:
            return None
    if k == "season":
        s = SEASON_WORD[v]
        if SEASON_MONTH[s] == m:
            return f"before {season_starts(y)[s].isoformat()}"
    return None


AT_OK = ("ok:loose-at", "ok:loose-at-month")     # a reader's own day, kept (check [loose-at-month])


def _winter(e):
    """The entry's `when` names a winter ("Jan., winter", "1962, winter", "Feb., late winter")."""
    return re.search(r"\bwinter\b", _qualifier(e).lower()) is not None


def at_findings(e):
    """For ./bib check: (rule, message) pairs. `at` in its form, on a year- or month-dated entry ("general"); its day
    within the date: an `at` after the date "general", one before it "loose-at-month" (it would show the entry in the
    month or year before its own, STYLE 5), unless the entry is tagged ok:loose-at or ok:loose-at-month (a reader's
    own day). The one day before the date in the rule: a winter's (STYLE 4), on an entry whose `when` names a winter
    and whose date is January, February or March or the year, `at: before` the December solstice of the year before,
    that day and no earlier."""
    v = e.get("at")
    if v is None:
        return []
    a = parse_at(v)
    if a is None:
        return [("general", f"at {v!r}: 'before YYYY-MM-DD' or 'after YYYY-MM-DD' (loose.py)")]
    d = date_of(e)
    if not is_loose(e):
        return [("general", "at on an entry dated to the day: at is for a date of a year or a month alone")]
    if a[0] == "month" and len(d) != 4:
        return [("general", f"at {v!r}: before a month's block is for a year-dated entry; a month's own takes "
                            "'before YYYY-MM-DD'")]
    if a[0] == "before" and len(d) == 4 and a[1].day == 1:     # the old day form: after the month's heading (STYLE 2)
        return [("general", f"at {v!r} on a year-dated entry: before the month's heading is "
                            f"'at: before {a[1].isoformat()[:7]}'")]
    if a[1].isoformat()[:len(d)] == d:
        return []
    if a[1] > first_day(d):
        return [("general", f"at {v!r} falls outside the entry's date {d}")]
    y = int(d[:4])
    solstice = season_starts(y - 1)["winter"]
    if a[0] == "before" and a[1] == solstice and _winter(e) and (len(d) == 4 or d[5:7] in ("01", "02", "03")):
        return []                       # the winter ending in March: its December solstice (STYLE 4)
    if any(t in AT_OK for t in e.get("tags") or []):
        return []
    what = "the year" if len(d) == 4 else "the month"
    return [("loose-at-month", f"at {v!r} falls before the entry's date {d}: it would show the entry in {what} "
                               f"before its own; at is a day within the date (a winter ending in March, on a "
                               f"January to March or a year's entry whose when names it: before {solstice.isoformat()}"
                               f", the December solstice), or keep a reader's own day with the tag ok:loose-at")]


def at_problems(e):
    """For ./bib check, the messages of at_findings: `at` in its form, on a year- or month-dated entry, its day within
    the date (a winter's, the December solstice before the year, too)."""
    return [msg for _, msg in at_findings(e)]


# ---------------------------------------------------------------- the sections that show them

_HOSTS = {}


def hosts(lst):
    """(guests, away): {section id: [entries shown there, filed elsewhere]} and the set of ids shown away from their
    own section (STYLE 5). The section that holds a moved entry's day: its own where it holds it, else the first dated
    section in the list's order that does; none (the entry stays home) where no section does."""
    key = (id(lst), tuple(len(s.entries) for s in lst.walk()))
    if _HOSTS.get(id(lst), (None,))[0] == key:
        return _HOSTS[id(lst)][1]
    spans = []
    for s in lst.walk():
        lo, hi = s.extra.get("from"), s.extra.get("to")
        if lo and hi:
            spans.append((s, str(lo), str(hi)))
    guests, away = {}, set()
    for sec, e in lst.entries():
        if "when" not in e or not moves(e):
            continue
        day = place_day(e)
        if day is None:
            continue
        iso = day.isoformat()
        mine = sec.extra.get("from") and str(sec.extra["from"]) <= iso <= str(sec.extra.get("to"))
        if mine:
            continue
        host = next((s for s, lo, hi in spans if lo <= iso <= hi), None)
        if host is None:
            continue
        guests.setdefault(host.id, []).append(e)
        away.add(e["id"])
    _HOSTS[id(lst)] = (key, (guests, away))
    return guests, away


def shown(lst, sec):
    """The entries a section shows (STYLE 5): its own, less those shown elsewhere, and its guests; of a piece of a month
    cut between two pages (calsplit.pieces), the piece's."""
    if getattr(sec, "cut_of", None) is not None:
        return sec.entries
    guests, away = hosts(lst)
    return [e for e in sec.entries if e.get("id") not in away] + guests.get(sec.id, [])
