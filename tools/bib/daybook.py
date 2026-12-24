"""The calendar by day: every day of each month, its entries, the day's Times, and its documents.

    daybook/<YYYY-MM>.yaml   every Public Papers (APP) and FRUS document dated that month, in order;
                             made by tools/daybook/make_daybook.py, which see
    daybook/abstracts.yaml   {key: one-sentence abstract}, kept apart so the generator never touches it
    daybook/sunday.yaml      the Sunday interview programs and their guests (tools/daybook/make_sunday.py)
    daybook/recordings/<YYYY-MM>.yaml   the White House recordings of the month, from the catalogue of the
                             Presidential Recordings Digital Edition (PRDE); made by tools/daybook/make_recordings.py
    daybook/committees/<YYYY-MM>.yaml   the committees' meetings, from the bound Record's Daily Digest
                             (tools/daybook/make_committees.py; tools/bib/committees.py renders them)
    daybook/recordings/millercenter.yaml   the same recordings' free pages and audio at the Miller Center (Secret White
                             House Tapes); made by tools/daybook/make_millercenter.py; matched to PRDE's by `free`

Each dated section of the calendar is laid out by day (section_days): the month's undated entries
first, then every day from the section's first to its last, each with its date, a link to that
day's New York Times under it, a pointer to any entry still running from an earlier day, the entries
that open that day, and the day's materials in two lists that open and close, the documents and the other records
("Expand all" and "Collapse all" under each month heading open or close both; STYLE 12).

STYLE:
 1. Day: "Monday, Apr. 17", bold sans; "New York Times" under it, muted, linked to that day's paper
    (by date only); during the newspaper strike of Dec. 8, 1962–Mar. 31, 1963 too, the Western Edition having
    gone on (the owner, Nov. 12, 2026).
 2. Entry: the thread as a rubric on its own line above the first line, muted small capitals in sans, each thread's
    name linked to its entry in the thread index at the top, in the rubric's own color, unmarked but on hover;
    other threads after a middle dot; a range or a month-only date after a comma ("Cuba, Apr.
    15–19"). The day's own date is not repeated (it shows in link previews and search).
 3. A ranged entry is filed under its first day; each later day of the range carries a muted
    "Continuing" line linking back to it, directly under the date and the New York Times.
 4. Document line: author, title (linked to the text), source in grey. Every list's titles (APP, FRUS, the
    recordings, the Bulletin) take "from" in lower case inside a title, by the Bluebook's rule 8(a) (the owner, Dec.
    19, 2026; tools/cites/title_case.py); the daybook's files keep the titles as their sources print them. Author: a person where the
    sources name one, by surname, or by full name where another person in the FRUS volumes' lists (or
    a President) shares the surname ("Rusk"; "McGeorge Bundy", "John F. Kennedy"); an office or body
    where no person signed ("Embassy in France"); the rules are in tools/daybook/make_daybook.py. FRUS
    citation with the volume's title: "FRUS 1961–63, XIV: Berlin Crisis, 1961–1962, doc. 177"; a time
    of day in grey where the document gives one; "through Mar. 9" for a dated range; an editorial note
    filed by its place in the volume says so.
 5. An abstract, where there is one, on its own line under the title: one sentence, the brief's
    register (what the document is and says; no judgment).
 6. The Sunday interview programs, one muted line under the date and the Times: "Face the Nation: John F. Kennedy;
    Meet the Press: Hubert H. Humphrey", no closing stop, Face the Nation first, each guest linked to his name entry; each
    program's network and source on hover; a Check in italics where the TV listings name another guest.
 7. Recordings, a third list after APP and FRUS: PRDE's title, linked to the recording's free page and audio at the
    Miller Center; the time in grey, then the tape cite ("Conversation WH6407-11-4288") and "PRDE", linked to the
    Edition's page (its transcripts need a subscription), "PRDE (PRDE only)" where the Miller Center has no copy. A
    recording PRDE does not catalogue shows by the Miller
    Center's title, its capitals put in title case ("Conversation with George Smathers"); one PRDE catalogues and the
    Miller Center does not give, PRDE's link alone. Machine noise and blank tape are left out. No transcript or
    editorial summary is shown: they are the Edition's text.
 8. The same recording (free): Johnson's by tape and citation number ("WH6407-11-4288": tape WH6407.11, citation
    4288; "Tape WH6407.11, Citations #4288 and #4289": either), his first tapes by tape and item ("Tape K6311.01A,
    PNO 3": the audio's item 3); Kennedy's by the day and the tape ("Tape 28.2", or "Tape 28", item 2), and where PRDE
    gives no item, the day's recordings on that tape in order, only where the two count alike.
 9. Under a FRUS document, muted: where its own text was printed at the time ("Printed: *Bulletin*, Jan. 15, 1962,
    p. 93") and where the texts its notes cite were ("In the notes: ..."), in the *Department of State Bulletin* and
    *American Foreign Policy: Current Documents*, read from FRUS's notes (daybook/printed.yaml; tools/bib/printed.py).
 10. Committees, a fourth list after the recordings: the Daily Digest's committee meetings of the day
    (daybook/committees, tools/daybook/make_committees.py; rendered by tools/bib/committees.py, its STYLE notes).
 11. Bulletin, a fifth list: the Department of State Bulletin's items, from each issue's own index (daybook/bulletin/
    <YYYY>.yaml, tools/daybook/make_bulletin.py), filed under the day its page says it was released ("Press release
    23 dated January 15"), else the issue's date ("filed by the issue's date"); the title as the index prints it,
    linked to the page in the archive.org copy; "Bulletin, Jan. 8, 1962, p. 43" in grey. Jan. 6, 1960, to Jan. 20, 1969, but vol. 59 (July-Dec.
    1968: no open copy).
 12. Two folded blocks a day, each closed by default and shown only where it holds something (the owner's request,
    Oct. 22, 2026: "separate the daily materials into two sets"): "Documents", the President's (APP, as "PPP"), FRUS,
    the opinions (STYLE 15) and the recordings, in that order; then "Other records", the committees' meetings and the Bulletin's items, where
    any further list goes too. Each summary counts its own lists ("Documents: PPP 3, FRUS 12, Recordings 4"; "Other
    records: Committees 9, Bulletin 2"). Expand all and Collapse all open or close both. The Sunday programs and the
    New York Times are not daily materials: they stay under the date, in neither block.
 13. The President's documents: APP's list of the day, each title linked to the Public Papers where an item of GPO's
    volume matches (tools/bib/ppp.py, STYLE 3), its first page, the cite in grey ("1961 Pub. Papers 1", the volume
    and item on hover), then " (APP)", the word linked to the row's own APP document (ppp.py, STYLE 5; the owner,
    Nov. 6, 2026); APP's link and "APP" where none does (the executive orders, the proclamations, the campaign
    of 1960).
 14. The two blocks are filled when opened (tools/bib/lazydays.py): the page keeps each day's closed summaries and
    a file a month beside it holds their contents (build/days/<page>-<YYYY-MM>-<hash>.json), fetched once at the first
    opening of any block of the month, by a tap, Expand all (the months from the button's on, two at a time; in the
    reader, the list's own blocks), or a link to an anchor inside one; "loading" after the summary meanwhile. Some 10 MB
    a calendar page, 26 MB the reader, stays out of the page (Oct. 22, 2026).
 15. Opinions, in the Documents block after FRUS and before the recordings: the opinions of the Attorney General and
    the Office of Legal Counsel of the day, from daybook/opinions.yaml (kept by hand; rendered by tools/bib/opinions.py,
    its STYLE notes): the signer, the title linked to the copy read, the cite in grey, the addressee, the holding.
 16. The week (the owner's ruling, Nov. 5, 2026: "Yes, by the MMWR week in a heading above each Sunday. The week
    heading should be one 'h' above the month heading (e.g., an h3 week to an h2 month), and styled accordingly.
    Remove the teal wash on Sundays."): above each Sunday a heading a level under the month's, "Week 12", the MMWR
    week (Sunday to Saturday; week 1 the first with four days in the year, so the week of Jan. 4: mmwr_week), its
    year added where it is not the Sunday's ("Week 1 of 1963" on Dec. 30, 1962), the week's span on hover, anchored
    `wk<date>`; the template's heading style, with the day's rule under it dropped. The Sunday wash of Nov. 4 is gone.
    Renamed (the owner, Nov. 12, 2026): "W42: Oct. 13–19", the span in the heading (week_label); "Week 42: Oct.
    13–19" again from Nov. 13, the weeks being out of the top bar; a week of another year's MMWR count reads by its
    own number ("Week 1: Dec. 30–Jan. 5"). Each day a heading too, a level under the week:
    the day's div carries `data-h`, `data-short` ("Wednesday, Oct. 16") and `data-crumb` ("16"), so the scroll's rail
    and the top bar take it (templates/list.html); the top bar reads "1963 / October / 16", the week left out of it.
 17. The year before its January (the owner, Nov. 19, 2026: "The 'January 1960' heading and indicators table comes
    before '1960.' Can we fix that?"; "'Early 1960' seems to come after 'January 1960'"): the section that opens a
    year (year_opened) is headed by the year, a heading of the month's level, anchored `y<year>` ("y1960"), its
    `data-short` and `data-crumb` the year, before the month's own heading; under it the year's block (its entries,
    no second "1960") and the year's intercalary days that open with January ("Early 1960", "First half of 1960");
    then the month's heading, its indicators, "January", "Early January", Jan. 1. A year's intercalary day at a later
    month stands before that month's heading and table ("Mid-1962" before "May 1962"). section_days gives the two
    apart, (lead, body): the lead goes before the section's heading (build.section_body), the body after it.
"""
import calendar
import datetime
import glob
import html
import os
import re


from . import dayblocks, loose, store


def fold(t):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFKD", str(t)) if not unicodedata.combining(c)).replace("“", "").replace("”", "")

DIR = os.path.join(store.ROOT, "daybook")
MON = ["Jan.", "Feb.", "Mar.", "Apr.", "May", "June", "July", "Aug.", "Sept.", "Oct.", "Nov.", "Dec."]
MON_RE = {m.rstrip("."): i + 1 for i, m in enumerate(MON)}
MON_RE["Sept"] = 9
TM = "https://timesmachine.nytimes.com/timesmachine/{y}/{m:02d}/{d:02d}/issue.html"


def week_label(n, sun, sat):
    """The MMWR week's heading (STYLE 16): "Week 42: Oct. 13–19"; across a month, "Week 40: Sept. 29–Oct. 5" (the
    owner, Nov. 12, 2026: "Rename the weeks from 'Week X' to 'WX: mmm d–d'"; Nov. 13, with the weeks out of the top
    bar: "we should restore the 'week' to the week headings")."""
    a = f"{MON[sun.month - 1]} {sun.day}"
    b = f"{sat.day}" if sat.month == sun.month else f"{MON[sat.month - 1]} {sat.day}"
    return f"Week {n}: {a}\u2013{b}"

_cache = {}


def esc(t):
    return html.escape(str(t), quote=True)


def load():
    if "docs" not in _cache:
        docs = []
        for f in sorted(glob.glob(os.path.join(DIR, "[0-9][0-9][0-9][0-9]-[0-9][0-9].yaml"))
                        + glob.glob(os.path.join(DIR, "recordings", "[0-9][0-9][0-9][0-9]-[0-9][0-9].yaml"))
                        + glob.glob(os.path.join(DIR, "bulletin", "[0-9][0-9][0-9][0-9].yaml"))):   # STYLE 11
            docs += (store.load_yaml(f) or {}).get("docs", [])      # the run's and the disk's parse cache
        ab = {}
        p = os.path.join(DIR, "abstracts.yaml")
        if os.path.exists(p):
            ab = store.load_yaml(p) or {}
        free(docs)
        by_day = {}
        for x in docs:
            by_day.setdefault(x["date"], []).append(x)
        _cache.update(docs=docs, ab=ab, by_day=by_day)
    return _cache["docs"], _cache["ab"]


def programs():
    """{date: [program]} from daybook/sunday.yaml (tools/daybook/make_sunday.py): the Sunday interview programs."""
    if "tv" not in _cache:
        p = os.path.join(DIR, "sunday.yaml")
        rows = (store.load_yaml(p) or {}).get("programs", []) if os.path.exists(p) else []
        by = {}
        for r in rows:
            by.setdefault(r["date"], []).append(r)
        _cache["tv"] = by
    return _cache["tv"]


def running_name(n):
    """'King, Martin Luther, Jr.' -> 'Martin Luther King, Jr.'; 'Kennedy, Robert F.' -> 'Robert F. Kennedy'."""
    parts = [x.strip() for x in n.split(",")]
    if len(parts) < 2:
        return n
    return f"{parts[1]} {parts[0]}" + (f", {parts[2]}" if len(parts) > 2 else "")


def program_html(r):
    """'Meet the Press: Hubert H. Humphrey and Thruston B. Morton' under the day's date, each guest linked to his name
    entry; the Library's call number on hover; a Check where the listings name another."""
    names = []
    for g in r.get("guests", []):
        shown = esc(running_name(g))
        if SERIES is not None:
            from . import lives, namelinks
            who = lives.person_named(SERIES, g)
            shown = namelinks.a(SERIES, who, shown) if who else shown
        names.append(shown)
    if not names:                      # a listing with no guests named (the 1969 sections opened Nov. 14)
        who = ""
    elif len(names) == 1:
        who = names[0]
    else:
        who = ", ".join(names[:-1]) + (" and " if len(names) == 2 else ", and ") + names[-1]
    if r.get("note"):
        who = f'{esc(r["note"])}: {who}' if who else esc(r["note"])
    src = (f'Library of Congress, Prints and Photographs, Spivak visual materials, LOT {r["lot"]}' if r.get("lot")
           else "Face the Nation, 1954–1970: Index (1972)" if r.get("src") == "FTN index"
           else "TV listings")
    check = f' <span class="tvc">{esc(r["check"])}</span>' if r.get("check") else ""
    hover = f'{r["network"]}. {src}' if r.get("network") else src      # the network on hover, not in the line
    return f'<span title="{esc(hover)}"><i>{esc(r["show"])}</i>' + (f": {who}" if who else "") + f'</span>{check}'


def day_label(d, year=True):
    return f"{MON[d.month - 1]} {d.day}" + (f", {d.year}" if year else "")


# ---------------------------------------------------------------- entries

def end_of(e):
    """Last day of a calendar entry, from its date and its "when" ("Apr. 15–19", "Apr. 30–May 2")."""
    d = str(e.get("date", ""))
    if len(d) != 10:
        return None
    start = datetime.date.fromisoformat(d)
    m = re.search(r"–\s*(?:([A-Z][a-z]+)\.?\s+)?(\d{1,2})\s*$", e.get("when", ""))
    if not m:
        return start
    mo = MON_RE.get(m.group(1), start.month) if m.group(1) else start.month
    y = start.year + (1 if mo < start.month else 0)
    try:
        end = datetime.date(y, mo, int(m.group(2)))
    except ValueError:
        return start
    return end if end >= start else start


def rubric(lst, e, thread_name):
    """The thread (and others after a middle dot), with the date when it is not simply the day's."""
    if "when" not in e or not e.get("thread"):
        return ""
    names = [thread_name(lst, t) for t in [e["thread"]] + e.get("also", [])]
    d = str(e.get("date", ""))
    single = len(d) == 10 and end_of(e) == datetime.date.fromisoformat(d)
    when = (f'<span class="rw same">, {esc(e["when"])}</span>' if single
            else f'<span class="rw">, {esc(e["when"])}</span>')
    from . import calsplit
    slugs = [e["thread"]] + e.get("also", [])
    half = calsplit.half_of_date(lst, loose.place_iso(e)) if calsplit.cfg(lst) else 1
    linked = [f'<a class="rt" href="#{esc(calsplit.thread_anchor(lst, s, half))}">{esc(n)}</a>' for s, n in zip(slugs, names)]
    return rubric_row(f'{" · ".join(linked)}{when}', e)


def rubric_row(left, e):
    """The rubric's line: `left` (the threads; on the Names pages, the entry's date: lives.py, STYLE 9) in the rubric's
    style, the entry's place and time at the right (tools/bib/dateline.py)."""
    rub = f'<span class="s rub">{left}</span>'
    from . import dateline
    dl = dateline.html_(e)
    return f'<span class="rubrow">{rub}{dl}</span>' if dl else rub


# ---------------------------------------------------------------- documents

def frus_cite(x):
    """'FRUS 1961–63, XXIV: Laos Crisis, doc. 4': the volume's title after its number."""
    vol, _, doc = x["cite"].rpartition(", doc. ")
    return f'{vol}: {x["vol"]}, doc. {doc}' if x.get("vol") and vol else x["cite"]


# ---------------------------------------------------------------- the recordings, free (STYLE 7-8)

NOISE = re.compile(r"^(MACHINE NOISE|BLANK|NO CONVERSATION|SILENCE|TAPE (?:ENDS|BLANK)|UNKNOWN)\b", re.I)


def _item(audio):
    m = re.search(r"_(\d+)\.mp3$", audio or "")
    return int(m.group(1)) if m else None


def prde_keys(x):
    """The (tape, number) pairs a PRDE row's tape cite names, Johnson's; or ('K', tape, item) for Kennedy's."""
    t = x.get("tape") or ""
    m = re.match(r"Conversation (WH\d{4})-(\d+)-([\d-]+)(?:, ([\d, ]+))?$", t)
    if m:
        nums = m.group(3).split("-") + re.findall(r"\d+", m.group(4) or "")
        return [(f"{m.group(1)}.{m.group(2)}", str(int(n))) for n in nums]
    m = re.match(r"Tape (WH\d{4}\.\d+[A-Z]?), Citations? (.*)$", t)
    if m:
        return [(m.group(1), str(int(n))) for n in re.findall(r"#(\d+)", m.group(2))]
    m = re.match(r"Tape (K\d{4}\.\d+[A-Z]?), PNO (\d+)$", t)
    if m:
        return [(m.group(1), "item", int(m.group(2)))]
    m = re.match(r"Tape (\d+[A-Z]?)(?:\.(\d+))?$", t)
    if m:
        return [("JFK", m.group(1), int(m.group(2)) if m.group(2) else None)]
    return []


def _words(t):
    return {w for w in re.findall(r"[a-z]{3,}", fold(t).lower())} - {"conversation", "with", "and", "office", "meeting",
                                                                      "lyndon", "johnson", "john", "kennedy", "the"}


def _gap(a, b):
    """Minutes between two times of day, a.m. and p.m. confused allowed (twelve hours apart counts as none)."""
    d = abs(int(a[:2]) * 60 + int(a[3:5]) - int(b[:2]) * 60 - int(b[3:5])) % 720
    return min(d, 720 - d)


def _near(a, b):
    """Two times of day within twenty minutes (_gap)."""
    return bool(a and b) and _gap(a, b) <= 20


def _norm(t):
    return re.sub(r"\W+", " ", fold(t).lower()).strip()


def free(docs):
    """Give each PRDE row the Miller Center's row for the same recording (x["free"]), and add the Miller Center's
    recordings PRDE does not catalogue (src 'mc'). PRDE's daily introductions (essays) go (STYLE 7-8)."""
    docs[:] = [x for x in docs if not (x.get("src") == "prde" and re.search(r": Introduction$", x.get("title") or ""))]
    p = os.path.join(DIR, "recordings", "millercenter.yaml")
    if not os.path.exists(p):
        return
    mc = [x for x in (store.load_yaml(p) or {}).get("docs", []) if not NOISE.match(x["title"])]
    cites = {}
    for y in mc:
        if y.get("cite"):
            cites.setdefault(str(int(y["cite"])), []).append(y)
    by_day = {}
    for y in mc:
        by_day.setdefault(y["date"], []).append(y)
    used = set()
    prde = [x for x in docs if x.get("src") == "prde"]

    def take(x, y):
        x["free"] = y
        used.add(y["key"])

    for x in prde:                      # 1. Johnson's: the citation number (unique; else the tape too)
        for k in prde_keys(x):
            if k[0] in ("JFK",) or k[1] == "item":
                continue
            ys = cites.get(k[1], [])     # one citation may hold two of PRDE's rows (the operator, then the call)
            ys = ys if len(ys) == 1 else [y for y in ys if y.get("tape") == k[0]]
            if len(ys) == 1:
                take(x, ys[0])
                for k2 in prde_keys(x):     # the row's other citations ("4291, 4292") are in it: not shown apart
                    used.update(y["key"] for y in cites.get(k2[1], []) if len(k2) == 2)
                break
    for x in prde:                      # 2. the day, the time (within twenty minutes), a name in both titles
        if x.get("free") or not x.get("time"):
            continue
        ys = [y for y in by_day.get(x["date"], []) if y["key"] not in used and _near(y.get("time"), x["time"])
              and _words(y["title"]) & _words(x["title"])]
        ys.sort(key=lambda y: _gap(y["time"], x["time"]))
        if len(ys) == 1 or (ys and _gap(ys[0]["time"], x["time"]) < _gap(ys[1]["time"], x["time"])):
            take(x, ys[0])
    for x in prde:                      # 3. the day and the same title (Kennedy's: the two give his titles alike)
        if x.get("free"):
            continue
        ys = [y for y in by_day.get(x["date"], []) if y["key"] not in used and _norm(y["title"]) == _norm(x["title"])]
        if ys:
            take(x, ys[0])
    for x in prde:                      # 4. Kennedy's: the day, the tape and the item ("Tape 36.3": MC's 36_3)
        if x.get("free"):
            continue
        for k in prde_keys(x):
            if k[0] == "JFK":
                want = f"{k[1]}_{k[2]}" if k[2] else k[1]
                ys = [y for y in by_day.get(x["date"], []) if y["key"] not in used and y.get("tape") == want]
                if len(ys) == 1:
                    take(x, ys[0])
    for y in mc:
        if y["key"] not in used:
            docs.append(dict(y, src="mc", title=mc_title(y["title"])))


def mc_title(t):
    """The Miller Center's title, its capitals (the names, as the LBJ Library's log writes them) in title case."""
    def word(m):
        w = m.group(0)
        out = w.capitalize()
        out = re.sub(r"^(Mc|Mac)([a-z])", lambda n: n.group(1) + n.group(2).upper(), out) if len(w) > 4 else out
        out = re.sub(r"(['’-])([a-z])", lambda n: n.group(1) + n.group(2).upper(), out)
        return out
    return re.sub(r"\b[A-Z][A-Z'’.-]+\b", lambda m: m.group(0) if len(m.group(0)) <= 2 and m.group(0).endswith(".")
                  else word(m), t)


def mc_cite(y):
    """The tape cite of a Miller Center row, in PRDE's forms."""
    t = y.get("tape") or ""
    if y.get("cite") and re.match(r"WH\d{4}\.\d+$", t):
        return f"Conversation {t.replace('.', '-')}-{y['cite']}"
    if y["president"] == "J" and _item(y["audio"]):
        return f"Tape {t}, PNO {_item(y['audio'])}"
    return f"Tape {t}" if t else ""


SERIES = None    # set by the build (build.py, run): the series, for the FRUS senders' name entries


def doc_html(x, ab):
    from .markup import lower_from
    url = x["free"]["url"] if x.get("free") else x.get("url")
    hint = ' title="Miller Center: the recording, free"' if x.get("free") or x["src"] == "mc" else ""
    pp = None
    if x["src"] == "ppp":                    # the Public Papers in GPO's volume, where an item matches (STYLE 13)
        from . import ppp
        pp = ppp.match(x.get("url"))
        if pp:
            url, hint = pp["url"], f' title="{esc(pp["hover"])}"'
    title = esc(lower_from(x["title"]))         # "from" in lower case inside a title (tools/cites/title_case.py)
    title = f'<a href="{esc(url)}"{hint}>{title}</a>' if url else title
    au = esc(x["author"]) if x.get("author") else ""
    if au and x["src"] == "frus" and SERIES is not None:
        from . import namelinks              # the sender's name entry, where the index names one person
        u = namelinks.frus_sender(SERIES, x["key"])
        au = f'<a class="nm" href="{esc(u)}">{au}</a>' if u else au
    au = f'<span class="au">{au}</span> ' if au else ""
    if x["src"] == "ppp":
        src, hover = (pp["cite"], pp["hover"]) if pp else ("APP", "American Presidency Project")
    elif x["src"] in ("prde", "mc"):
        src, hover = None, None
    elif x["src"] == "dsb":                  # the Bulletin: the issue and page (STYLE 11)
        iss = datetime.date.fromisoformat(x["issue"])
        src, hover = f'Bulletin, {day_label(iss)}, p. {x["page"]}', "Department of State Bulletin"
    else:
        src, hover = frus_cite(x), "Foreign Relations of the United States"
    bits = [f'<span class="src" title="{esc(hover)}">{esc(src)}</span>'] if src else []
    if pp and bits:                          # the cite, then its APP document (ppp.py, STYLE 5)
        bits[0] = bits[0][:-len("</span>")] + ppp.app_paren(x.get("url")) + "</span>"
    if x.get("time"):
        bits.append(f'<span class="src">{esc(x["time"])}</span>')
    if x["src"] in ("prde", "mc"):             # the tape cite, and PRDE's page (STYLE 7)
        cite = x.get("tape") if x["src"] == "prde" else mc_cite(x)
        if cite:
            bits.append(f'<span class="src">{esc(cite)}</span>')
        if x["src"] == "prde":
            bits.append(f'<a class="src" href="{esc(x["url"])}" title="Presidential Recordings Digital Edition '
                        f'(subscription)">PRDE</a>' + ("" if x.get("free") else '<span class="src">(PRDE only)</span>'))
    if x.get("until"):
        u = datetime.date.fromisoformat(x["until"])
        bits.append(f'<span class="src">through {esc(day_label(u, u.year != int(x["date"][:4])))}</span>')
    if x.get("placed"):
        bits.append('<span class="src">filed by its place in the volume</span>')
    if x["src"] == "dsb" and x.get("dated") == "issue":
        bits.append('<span class="src">filed by the issue\'s date</span>')
    a = ab.get(x["key"])
    abstract = f'<span class="ab">{esc(a)}</span>' if a else ""
    if x["src"] == "frus":                   # where it, or what its notes cite, was printed then (STYLE 9)
        from . import printed
        abstract += printed.lines(x["key"])
    return f'<li>{au}{title} {" ".join(bits)}{abstract}</li>'


def docs_html(docs, ab, iso=None):
    """The day's materials in two folded blocks (STYLE 12): the documents (APP, FRUS, the recordings), then the
    other records (the committees' meetings, the Bulletin's items, and any later list)."""
    from . import committees                # the committees' meetings, a fourth list (STYLE 10)
    from . import opinions                  # the Attorney General's and OLC's opinions, after FRUS (STYLE 15)
    cm = committees.for_day(iso) if iso else []
    ppp = [x for x in docs if x["src"] == "ppp"]
    frus = [x for x in docs if x["src"] == "frus"]
    rec = sorted([x for x in docs if x["src"] in ("prde", "mc")], key=lambda x: x.get("time") or "99")
    bul = [x for x in docs if x["src"] == "dsb"]

    def ol(xs, cls="dd fr"):
        return f'<ol class="{cls}">' + "".join(doc_html(x, ab) for x in xs) + "</ol>"

    def block(label, cls, lists):           # lists: (name, items, html of the items)
        lists = [(k, xs, f) for k, xs, f in lists if xs]
        if not lists:
            return ""
        return (f'<details class="{cls}"><summary>{label}: '
                + ", ".join(f"{k} {len(xs)}" for k, xs, f in lists) + "</summary>"
                + "".join(f(xs) for k, xs, f in lists) + "</details>")

    return (block("Documents", "docs", [
                ("PPP", ppp, lambda xs: ol(xs, "dd")),
                ("FRUS", frus, ol),
                ("Opinions", opinions.for_day(iso) if iso else [], lambda xs: opinions.list_html(xs, SERIES)),
                ("Recordings", rec, ol)])
            + block("Other records", "docs or", [
                ("Committees", cm, lambda xs: committees.list_html(xs, SERIES)),
                ("Bulletin", bul, ol)]))


# ---------------------------------------------------------------- a month, by day

def mmwr_week(d):
    """(week, year) of the MMWR week holding day d: weeks run Sunday to Saturday; week 1 of a year is the first that
    has four of its days in the year, so the year the week's Wednesday falls in (MMWR, Jan. 6, 1965, p. 472;
    notes/extensions/memos/week-numbering.md)."""
    sun = d - datetime.timedelta(days=(d.weekday() + 1) % 7)
    y = (sun + datetime.timedelta(days=3)).year
    jan4 = datetime.date(y, 1, 4)
    first = jan4 - datetime.timedelta(days=(jan4.weekday() + 1) % 7)
    return (sun - first).days // 7 + 1, y


_YEARS = {}


def year_opened(lst, sec):
    """The year a dated section opens (its first dated section in the list's order) where the year has entries of its
    own (a year-dated entry: 1960-69, not 1970 or the primaries' years), or None (STYLE 17)."""
    lo = str(sec.extra.get("from") or "")
    if not lo:
        return None
    key = tuple((id(s), len(s.entries)) for s in lst.walk())
    if _YEARS.get(id(lst), (None,))[0] != key:
        own = {loose.date_of(e) for _, e in lst.entries() if len(loose.date_of(e)) == 4 and "when" in e}
        firsts = {}
        for s in lst.walk():
            y = str(s.extra.get("from") or "")[:4]
            if y and y not in firsts:
                firsts[y] = s
        _YEARS[id(lst)] = (key, {y: s for y, s in firsts.items() if y in own})
    whole = getattr(sec, "cut_of", None)       # a month in thirds: the first opens the year (calsplit.py, STYLE 17)
    sec = sec if whole is None else whole if whole.id == sec.id else None
    return int(lo[:4]) if sec is not None and _YEARS[id(lst)][1].get(lo[:4]) is sec else None


def year_heading(lst, sec, year, prefix=""):
    """The year's heading over the section that opens it: the month's level, anchored y<year> (STYLE 17)."""
    tag = f"h{min(sec.level, 4)}"
    return f'<{tag} class="yh" id="{prefix}y{year}" data-short="{year}" data-crumb="{year}">{year}</{tag}>'


def ix_id(day, slot, n=1):
    """An intercalary day's anchor (loose.py): a year's at the month (ix-1962-05-month), a day's before or after it
    (ix-1961-04-15-before); the second in its slot, -2."""
    return (f"ix-{day.isoformat()[:7]}-month" if slot == -1.5 else
            f"ix-{day.isoformat()}-{'before' if slot == 0 else 'after'}") + (f"-{n}" if n > 1 else "")


def ix_anchors(lst, sec):
    """The anchors of the intercalary days section_days lays out in sec (its entries and guests, less those shown
    away): the split map's, by the data (calsplit.anchors), for a build that has not made the calendar's pages."""
    keys = {loose.order_key(e) for e in loose.shown(lst, sec)
            if "when" in e and len(str(e.get("date", ""))) != 10}
    seen, out = {}, []
    for day, slot, _, _ in sorted(k for k in keys if k[1] in (-1.5, 0, 2)):
        n = seen[(day, slot)] = seen.get((day, slot), 0) + 1
        out.append(ix_id(day, slot, n))
    return out


def sub_li(h):
    """An entry's li marked a subentry (subentries.py, STYLE 2): a hair indented."""
    head = h[:h.index(">") + 1]
    if ' class="' in head:
        return h.replace(' class="', ' class="sub ', 1)
    return h.replace("<li", '<li class="sub"', 1)


def day_open(d, dlv, with_year, aid):
    """A day's block opened and its heading's date ("Monday, Apr. 17"; the year added with_year), its heading left open
    for the day's lines (the Times, the programs) (STYLE 16)."""
    label = f"{calendar.day_name[d.weekday()]}, {day_label(d, with_year)}"
    if dlv is None:                     # no heading of the page's (the Names pages' Life: lives.py, STYLE 9)
        return f'<div class="day{" sun" if d.weekday() == 6 else ""}"><div class="dh"><span class="dn">{esc(label)}</span>'
    return (f'<div class="day{" sun" if d.weekday() == 6 else ""}" id="{aid}" data-h="{dlv}" '
            f'data-short="{esc(label)}" data-crumb="{d.day}"><div class="dh" role="heading" aria-level="{dlv}">'
            f'<span class="dn">{esc(label)}</span>')


def ix_open(head, dlv, aid):
    """An intercalary day's block opened, its heading the loose date ("Late May"; loose.py)."""
    return (f'<div class="day ix" id="{aid}" data-h="{dlv}" data-short="{esc(head)}" data-crumb="{esc(head)}">'
            f'<div class="dh" role="heading" aria-level="{dlv}"><span class="dn">{esc(head)}</span></div>')


def block_open(label, cls="mo"):
    """A month's (or a year's) undated block opened, its heading the month's name ("April") or the year."""
    dh = f'<div class="dh"><span class="dn">{esc(label)}</span></div>' if label else ""
    return f'<div class="day {cls}">{dh}'


def section_days(lst, sec, entry_li, thread_name, prefix=""):
    """HTML for a dated calendar section, laid out by day, as (lead, body): the lead, the year's heading, block and
    intercalary days, before the section's heading; the body after it (STYLE 17). entry_li(e, rubric_html) ->
    '<li ...>'; prefix, the reader's anchors' ('cal--')."""
    docs, ab = load()
    by_day = _cache["by_day"]
    lo = datetime.date.fromisoformat(str(sec.extra["from"]))
    hi = datetime.date.fromisoformat(str(sec.extra["to"]))
    lead = []
    out = ['<p class="dtog"><button type="button" data-docs="1">Expand all</button>'
           '<button type="button" data-docs="0">Collapse all</button> <span>the day\'s documents and other records</span></p>']
    ents = loose.shown(lst, sec)     # a year's block, the month's, the intercalary days (loose.py, STYLE 1-2, 5)
    undated, year_only, ix = [], [], {}
    dated = {}
    running = {}
    from . import chron              # the chronological sort: by place, then the day's order (chron.py; dayorder STYLE 1-2, 6)
    for k, rows in chron.groups(lst, ents):
        if k[1] == 1:                       # a day: its entries by time, thread and text, `follows` honored
            dated[k[0]] = rows
        elif k[1] in (-1.5, 0, 2):          # an intercalary day: a year's before a month's block, or a day's
            ix[k] = rows
        elif k[1] == -2:
            year_only += rows
        else:
            undated += rows
    before = {}                             # a later third of a month: the days of those before it, on their own pages
    if getattr(sec, "cut_of", None) is not None:       # (calsplit.py, STYLE 17), for "Continuing"
        early = [e for e in loose.shown(lst, sec.cut_of) if len(loose.date_of(e)) == 10 and loose.date_of(e) < lo.isoformat()]
        before = {k[0]: rows for k, rows in chron.groups(lst, early)}
    for d, rows in [*before.items(), *dated.items()]:           # "Continuing", in the same order
        for e, _ in rows:
            k = d + datetime.timedelta(days=1)
            while k <= min(end_of(e), hi):
                running.setdefault(k, []).append(e)
                k += datetime.timedelta(days=1)

    def li(e, sub):                  # a standing condition as any other entry: no label, no rule (standing.py, STYLE 1)
        h = entry_li(e, rubric(lst, e, thread_name))
        return sub_li(h) if sub else h
    wtag = f"h{min(sec.level + 1, 5)}"   # the week a level under the month (STYLE 16)
    dlv = min(int(wtag[1]) + 1, 6)
    seen_ix = {}
    def ix_days(keys, out=out):
        """The intercalary days of keys, in order: a heading in the day's style, the loose date its text (loose.py)."""
        for k in sorted(keys):
            day, slot, _, head = k
            n = seen_ix[(day, slot)] = seen_ix.get((day, slot), 0) + 1
            aid = ix_id(day, slot, n)
            out.append(ix_open(head, dlv, aid) + '<ol class="e">' + "".join(li(e, sub) for e, sub in ix[k]) + "</ol></div>")

    year = year_opened(lst, sec)            # the year, its block and its opening days before the month (STYLE 17)
    if year is not None:
        lead.append(year_heading(lst, sec, year, prefix))
    if year_only:                           # a year alone, before the month (loose.py, STYLE 2)
        dh = "" if year is not None and str(year_only[0][0]["date"]) == str(year) else str(year_only[0][0]["date"])
        lead.append(block_open(dh, "mo yr") + '<ol class="e">' + "".join(li(e, sub) for e, sub in year_only) + "</ol></div>")
    # a year's intercalary days at the section's month, before its heading: "Early 1962" after "1962", "Mid-1962"
    # before "May" (where the calendar opens after the 1st, early January 1960, those of the 1st too)
    lead_ix = [k for k in ix if k[1] == -1.5 and k[0] <= lo and (k[0].year, k[0].month) == (lo.year, lo.month)]
    if lead_ix:
        ix_days(lead_ix, lead)
    if undated:
        out.append(block_open(calendar.month_name[lo.month]) + '<ol class="e">' + "".join(li(e, sub) for e, sub in undated)
                   + "</ol></div>")

    ix_days([k for k in ix if k[0] < lo and k not in lead_ix])
    d = lo
    while d <= hi:
        iso = d.isoformat()
        if d != lo:
            ix_days([k for k in ix if k[0] == d and k[1] == -1.5])   # a year's, at a month that opens mid-section
        if d.weekday() == 6:                 # the MMWR week's heading above its Sunday (STYLE 16)
            n, y = mmwr_week(d)
            sat = d + datetime.timedelta(days=6)
            tip = (f"MMWR week {n} of {y}: Sunday, {day_label(d, True)}, to Saturday, {day_label(sat, True)}")
            wl = week_label(n, d, sat)
            out.append(f'<{wtag} class="wk" id="wk{iso}" data-short="{esc(wl)}" data-nocrumb="1" title="{esc(tip)}">'
                       f'{esc(wl)}</{wtag}>')
        ix_days([k for k in ix if k[0] == d and k[1] == 0])     # the intercalary days before it, under its week
        # each day a heading in the scroll and the top bar (STYLE 16)
        h = [day_open(d, dlv, d.year != lo.year, f"d{iso}")]
        h.append(f'<a class="tm" href="{TM.format(y=d.year, m=d.month, d=d.day)}"><i>New York Times</i></a>')
        tv = sorted(programs().get(iso, []), key=lambda r: r["show"] != "Face the Nation")
        if tv:                               # the day's programs on one line, Face the Nation first
            h.append('<span class="tv">' + "; ".join(program_html(r) for r in tv) + "</span>")
        h.append("</div>")
        if d in running:
            h.append('<p class="cont">Continuing: ' + "; ".join(
                f'<a href="#{esc(e["id"])}">{esc(thread_name(lst, e["thread"]))}, {esc(e["when"])}</a>'
                for e in running[d]) + "</p>")
        if d in dated:
            h.append('<ol class="e">' + "".join(li(e, sub) for e, sub in dated[d]) + "</ol>")
        h.append(dayblocks.marker(iso))         # a day block's place: the war table, Armed Forces Day (dayblocks.py)
        h.append(docs_html(by_day.get(iso, []), ab, iso))
        h.append("</div>")
        out.append("".join(h))
        ix_days([k for k in ix if k[0] == d and k[1] == 2])     # the intercalary days after it ("May 12 bis")
        d += datetime.timedelta(days=1)
    ix_days([k for k in ix if k[0] > hi])
    return lead, out


STYLE = """<style>
.day{padding:.55rem 0 .35rem;border-top:1px solid var(--rule)}
.wk{margin:1.6rem 0 0;padding-top:.5rem}
.wk+.day{border-top:0}
.day .dh{display:flex;flex-direction:column;font-family:var(--sans);line-height:1.3}
.day .dn{font-weight:700;font-size:.92rem}
.day .tm{font-size:.78rem;color:var(--muted);margin-top:.05rem}
.day a.tm{color:var(--muted);text-decoration-color:var(--rule)}
.day .tv{display:block;font-size:.78rem;color:var(--muted);margin-top:.05rem}
.day .tv .tvc{font-style:italic}
.day ol.e>li{padding:.8rem 0 .45rem;border-bottom:0}
.day ol.e>li+li{border-top:1px dotted var(--rule)}
.day ol.e>li.sub{margin-left:.7rem;padding-top:.5rem}
.day ol.e>li+li.sub{border-top:1px dotted var(--rule);border-top-color:color-mix(in srgb,var(--rule) 55%,transparent)}
.s.rub{display:block;font-family:var(--sans);font-size:.7rem;font-weight:600;letter-spacing:.06em;
  text-transform:uppercase;color:var(--muted);line-height:1.2;margin:0}
.s.rub .rw{letter-spacing:.02em}
.s.rub a.rt{color:inherit;text-decoration:none}
.s.rub a.rt:hover{text-decoration:underline;text-decoration-color:var(--rule)}
.tn{display:block;font-family:var(--sans);font-size:.72rem;line-height:1.35;color:var(--muted);margin-top:.15rem}
.tn .tnl a.tnb,.tn .tnl a.tnb:hover{text-decoration:none}
.tn .tnl{display:block}
.tn a{color:var(--muted)}
.tn.tp{font-style:italic}.tn.tp .tpv{font-style:normal}
.gl{display:block;margin-top:.45rem;font-size:.84rem;line-height:1.45;color:var(--note)}
.gl .glp{display:block}.gl .glp+.glp{margin-top:.3rem}
.day .rw.same{display:none}
#pv .rw.same{display:inline}
p.cont{font-family:var(--sans);font-size:.78rem;line-height:1.3;color:var(--muted);margin:.05rem 0 .2rem}
p.cont a{color:var(--muted)}
details.docs{font-family:var(--sans);font-size:.8rem;margin:.25rem 0 .1rem}
details.docs>summary{cursor:pointer;color:var(--muted);list-style-position:inside}
details.docs[open]>summary{margin-bottom:.25rem}
details.docs>summary+ol.dd{margin-top:0}
ol.dd{list-style:none;margin:0;padding:0;line-height:1.4}
ol.dd li{padding:.18rem 0;border-bottom:1px solid var(--rule)}
ol.dd.fr{margin-top:.4rem}
ol.dd .au{font-weight:600}
ol.dd .src{color:var(--muted);margin-left:.3rem}
ol.dd a.src{color:var(--muted);text-decoration-color:var(--rule)}
ol.dd .ab{display:block;font-family:var(--serif);font-size:.95rem;color:var(--note);margin-top:.1rem}
ol.dd .pr{display:block;color:var(--muted);font-size:.74rem;margin-top:.05rem}
ol.dd .pr a.src{margin-left:0}
p.dtog{font-family:var(--sans);font-size:.78rem;color:var(--muted);margin:.4rem 0 .6rem}
p.dtog button{font:inherit;font-weight:600;border:1px solid var(--rule);background:var(--panel);color:var(--ink);
  border-radius:6px;padding:.2rem .55rem;margin-right:.35rem;cursor:pointer}
</style>"""

SCRIPT = """<script>
document.addEventListener('click',function(ev){
  var b=ev.target.closest&&ev.target.closest('p.dtog button');
  if(!b) return;
  var open=b.getAttribute('data-docs')==='1';
  [].forEach.call((b.closest('section.list')||document).querySelectorAll('details.docs'),function(d){d.open=open;});
  window.dispatchEvent(new Event('resize'));
});
// headings move when a list opens or closes: let the outline and breadcrumb re-measure
document.addEventListener('toggle',function(ev){
  if(ev.target.matches&&ev.target.matches('details.docs')){
    clearTimeout(window.__dbT); window.__dbT=setTimeout(function(){window.dispatchEvent(new Event('resize'));},50);
  }
},true);
</script>"""


def inject(page):
    """The styles and the expand/collapse script, where the page has days."""
    if 'class="day' not in page:
        return page
    from . import committees, dateline, footnotes
    page = page.replace("</head>", STYLE + committees.STYLE + footnotes.STYLE + dateline.STYLE + "\n</head>", 1)
    return page.replace("</body>", SCRIPT + dateline.SCRIPT + "\n</body>", 1)


def problems():
    """For ./bib check: duplicate keys, malformed dates, abstracts for documents not in the daybook."""
    docs, ab = load()
    out, seen = [], set()
    for x in docs:
        k = x.get("key")
        if k in seen:
            out.append((k, "daybook: duplicate document key"))
        seen.add(k)
        try:
            datetime.date.fromisoformat(x["date"])
        except Exception:
            out.append((k, f"daybook: bad date {x.get('date')!r}"))
    for k in ab:
        if k not in seen:
            out.append((k, "daybook: abstract for a document not in daybook/"))
    from . import printed                    # daybook/printed.yaml (STYLE 9)
    out += printed.problems(seen)
    return out
