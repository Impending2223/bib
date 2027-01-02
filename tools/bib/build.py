"""Render the store to HTML.

    build/<key>.html   one page per list, published to that list's artifact
    build/series.html  the compiled reader: every list, live cross-references,
                       "Elsewhere" lines, and the names index

Nothing in build/ is edited by hand; it is regenerated from lists/.
"""
import contextlib
import datetime
import functools
import glob
import html
import itertools
import json
import os
import re
import zlib

from . import calsplit, daybook, governors, legislatures, loose, maps, primaries, readmarks, specials, statefin, store, vispage
from . import chron, dayorder, documents
from . import permalink
from . import conventions
from . import oilworld
from . import plaintable
from . import religion
from . import scores
from . import boxscores
from . import budgets
from . import bills
from . import appropriations
from . import lazydays
from . import dayblocks          # blocks under a date: the war table, Armed Forces Day
from . import par                # work shared over the processors (tools/bib/par.py)
from . import smart
from . import feeds
from . import contents
from . import pages              # the pages' budget and splits (tools/bib/pages.py)
from . import runstate           # the stages a resumed build skips (tools/bib/runstate.py)
from .markup import to_html, plain, italics, ITAL_RE, REF_RE
from .refs import Refs, split_protected

TEMPLATES = os.path.join(store.ROOT, "templates")
OUT = os.path.join(store.ROOT, "build")


NUMBERS = {2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven", 8: "eight", 9: "nine", 10: "ten",
           11: "eleven", 12: "twelve"}


def esc(t):
    return html.escape(t, quote=False)


def attr(t):
    return html.escape(t, quote=True)


# ---------------------------------------------------------------- calendar helpers

US_PREFIX = "U.S.: "


def thread_label(s, shown=None):
    """A thread's own name as the site shows it: the stored 'U.S.: ' prefix (th.yaml; tools/threads/us_prefix.py)
    is a mark for the data and is not shown (the owner, Dec. 16, 2026: "on the site, the tags should read
    'defense,' 'economy,' etc., everywhere"). A row with `us: shown` keeps it, where a thread of every country's has the
    same name: "U.S.: Trade" beside "Trade" (the owner, Dec. 29, 2026)."""
    s = plain(str(s))
    if shown == "shown":
        return s
    return s[len(US_PREFIX):] if s.startswith(US_PREFIX) else s


def thread_name(lst, slug):
    """A thread's name; a subthread's after its parent's ("Defense: McNamara to Clifford"). Without the 'U.S.: '."""
    t = lst.threads().get(slug)
    if not t:
        return slug
    par = t.get("parent")
    if t.get("region"):                      # a nation, under its region in the order alone (region_title)
        return thread_label(t["s"], t.get("us"))
    if t.get("whole"):                       # its whole name, its parent's not said in full ("Kennedy: health")
        return thread_label(t["whole"], t.get("us"))
    return f"{thread_name(lst, par)}: {thread_label(t['s'], t.get('us'))}" if par and par != slug \
        else thread_label(t["s"], t.get("us"))


def sort_title(lst, slug):
    """The title a thread is filed by, where it is not the name it shows: a nation's under its region ("Africa: Congo"),
    a hidden `sort:` ("Elections of 1960"), a subthread's under such a parent ("Africa: Congo: Plot against Lumumba");
    else None (the owner, Jan. 1, 2027: the regions back for the order, "but suppress their inline display")."""
    T = lst.threads()

    def full(s):
        t = T[s]
        name = thread_label(t["s"], t.get("us"))
        us = US_PREFIX if plain(str(t["s"])).startswith(US_PREFIX) else ""
        if t.get("sort"):
            return us + plain(str(t["sort"])).removesuffix(" (U.S.)")
        if us:
            return us + thread_label(t["s"])
        if t.get("region"):
            return f"{t['region']}: {name}"
        return f"{full(t['parent'])}: {name}" if t.get("parent") in T and t["parent"] != s else name
    if slug not in T or T[slug].get("see"):
        return None
    got = full(slug)
    return got if got != thread_name(lst, slug) else None


def sort_title_html(lst, slug, head=False):
    """It, in light grey brackets: beside the name on the lists of the threads, each calendar
    page's own among them; head: a line of its own under the title
    of a thread's page (the owner, Jan. 1, 2027); nowhere else."""
    got = sort_title(lst, slug)
    if got and head:
        return f'<p class="srt">[{esc(got)}]</p>'
    return f' <span class="srt">[{esc(got)}]</span>' if got else ""


def entry_threads(lst, e):
    """An entry's threads, each followed by its ancestors (a subthread's entries are its parent's too), once each."""
    out = []
    for t in [e["thread"]] + list(e.get("also") or []):
        for s in lst.thread_line(t):
            if s not in out:
                out.append(s)
    return out


def entry_subject(lst, e):
    """The bold line. Calendar entries build it from when + thread."""
    if lst.kind == "calendar" and "when" in e:
        return f"{e['when']} ({thread_name(lst, e['thread'])})"
    if lst.kind == "calendar" and e.get("parent") and e["id"].startswith(f"{lst.key}.thread."):
        return thread_name(lst, e["id"].split(".", 2)[2])   # a subthread in the index by its full name
    if lst.kind == "calendar" and e["id"].startswith(f"{lst.key}.thread.") and e.get("s"):
        return thread_label(e["s"], e.get("us"))                        # a top-level thread, without the stored 'U.S.: '
    return e.get("s")


_MEMBERS = {}


def thread_members(lst):
    """thread slug -> entries in the calendar's order (primary thread or 'also'; chron.py). Kept for the list while
    its sections' entry counts stand (it is asked for under every thread entry and every `to:` line)."""
    return store.kept(("thread_members", id(lst)), lambda: _thread_members(lst), lst)


def _thread_members(lst):
    key = (id(lst), tuple(len(s.entries) for s in lst.walk()))
    if _MEMBERS.get(id(lst), (None,))[0] == key:
        return _MEMBERS[id(lst)][1]
    out = {}
    for sec, e in lst.entries():
        if "when" not in e:
            continue
        for t in entry_threads(lst, e):
            out.setdefault(t, []).append(e)
    for t, ms in out.items():             # in the calendar's order (chron.py)
        out[t] = chron.sort(lst, ms)
    _MEMBERS[id(lst)] = (key, out)
    return out


_OWN = {}


def index_members(lst):
    """thread slug -> the entries the thread index dates under it: those that name it as their `thread` or in `also`,
    in the calendar's order (chron.py). Not a subthread's: an entry filed under a subthread is dated on the
    subthread's line (a ghost's too), not its parent's, unless `also:` lists it in the parent (the owner's memo, Nov.
    4, 2026: volume.md, section 2; calsplit.py, STYLE 15). The thread-nav line, the highlight and the statements keep
    the family (thread_members)."""
    return store.kept(("index_members", id(lst)), lambda: _index_members(lst), lst)


def _index_members(lst):
    key = (id(lst), tuple(len(s.entries) for s in lst.walk()))
    if _OWN.get(id(lst), (None,))[0] == key:
        return _OWN[id(lst)][1]
    out = {}
    for sec, e in lst.entries():
        if "when" not in e:
            continue
        for t in dict.fromkeys([e["thread"]] + list(e.get("also") or [])):
            out.setdefault(t, []).append(e)
    for t, ms in out.items():             # in the calendar's order (chron.py)
        out[t] = chron.sort(lst, ms)
    _OWN[id(lst)] = (key, out)
    return out


_NAV = {}


def thread_nav(series, lst, e, year, text_html):
    """Under a calendar entry, for each of its threads, the entries before and after it in the thread:
    "⟨⟨ Testing ⟩⟩", the brackets the links (not underlined: .tnb), the date on hover (the year added where it differs). A thread's first
    entry has no ⟨⟨, its last no ⟩⟩. In the calendar's ebook alone since Nov. 27, 2026 (calbook.py, STYLE 7); the web
    pages' arrow keys take the same order from the page's data (calsplit.nav_data, STYLE 7)."""
    key = id(lst)
    if key not in _NAV:
        _NAV[key] = {t: ([m["id"] for m in ms], {m["id"]: i for i, m in enumerate(ms)})
                     for t, ms in thread_members(lst).items()}
    out = []
    for t in entry_threads(lst, e):
        ids, at = _NAV[key].get(t, ((), {}))
        if e["id"] not in at or len(ids) < 2:
            continue
        i = at[e["id"]]
        prev = f"[[{ids[i - 1]}|⟨⟨]] " if i > 0 else ""
        nxt = f" [[{ids[i + 1]}|⟩⟩]]" if i + 1 < len(ids) else ""
        h = text_html(f"{prev}{thread_name(lst, t)}{nxt}", "tn")
        for mark, j in (("⟨⟨", i - 1), ("⟩⟩", i + 1)):       # the date on hover
            if 0 <= j < len(ids) and series.get(ids[j]):
                h = re.sub(r"<a ([^>]*)>" + mark + "</a>", lambda m, d=date_label(series.get(ids[j])[2], year):
                           "<a " + (re.sub(r'class="', 'class="tnb ', m.group(1), count=1) if 'class="' in m.group(1)
                                    else m.group(1) + ' class="tnb"') + f' title="{attr(d)}">{mark}</a>', h, count=1)
        out.append(f'<span class="tnl" data-t="{attr(t)}">{h}</span>')
    return f'<span class="tn">{"".join(out)}</span>' if out else ""


def program_links(lst):
    """The calendar's To/From links: an entry that sets several threads going (a State of the Union, an address to
    Congress) names them in `to:` (a thread slug, which resolves to the thread's next entry after it, or
    {slug: entry id}; an entry of the thread's own before one it holds through `also`); `short:` names it for the other end. -> ({initiator id: [(slug, target id)]},
    {target id: [initiator id]}). Unresolved items are left out (check reports them)."""
    key = ("to", id(lst))
    if key in _NAV:
        return _NAV[key]
    members = thread_members(lst)
    fwd, back = {}, {}
    for sec, e in lst.entries():
        for item in e.get("to") or []:
            slug, tid = (next(iter(item.items())) if isinstance(item, dict) else (item, None))
            if tid is None:          # the thread's next entry of its own, before one it holds through `also` (a poll)
                later = [m for m in members.get(slug, []) if str(m.get("date", "")) > str(e.get("date", ""))
                         and m["id"] != e["id"]]
                tid = next((m["id"] for m in later if m["thread"] == slug), next((m["id"] for m in later), None))
            if tid:
                fwd.setdefault(e["id"], []).append((slug, tid))
                back.setdefault(tid, []).append(e["id"])
    _NAV[key] = (fwd, back)
    return _NAV[key]


def program_html(series, lst, e, year, text_html):
    """'To: Taxes, Jan. 24 · Health, Feb. 5' under an initiating entry; 'From: State of the Union, Jan. 14' under each
    entry it reaches."""
    fwd, back = program_links(lst)
    out = []
    if e["id"] in fwd:
        at = chron.position(lst, [series.get(t)[2] for _, t in fwd[e["id"]] if series.get(t)])   # (chron.py)
        items = sorted(fwd[e["id"]], key=lambda x: at.get(x[1], len(at)))
        out.append(("To:", " · ".join(f"{thread_name(lst, slug)}, [[{tid}]]" for slug, tid in items)))
    if e["id"] in back:
        names = []
        for iid in back[e["id"]]:
            ie = series.get(iid)[2]
            names.append(f"[[{iid}|{ie.get('short') or thread_name(lst, ie['thread'])}, {date_label(ie, year)}]]")
        out.append(("From:", "; ".join(names)))
    # the label in the line's italic, what follows it upright (.tn.tp .tpv)
    return "".join(f'<span class="tnl">{lab} <span class="tpv">{text_html(year_qualified(series, t, year), "tn")}</span></span>'
                   for lab, t in out)


def date_label(e, year=None):
    """A calendar entry's label: its "when", with the year added when it is not `year`."""
    y = (e.get("date") or "")[:4]
    if str(e["when"]).startswith(y):     # a year alone ("1962", "1962, spring") names its year
        return e["when"]
    return f"{e['when']}, {y}" if y and y != year else e["when"]


def year_qualified(series, text, year):
    """Give bare [[id]] links to calendar entries of another year their year,
    so "See Dec. 21–22" written in 1962 reads "See Dec. 21–22, 1961"."""
    def sub(m):
        if m.group(2):
            return m.group(0)
        hit = series.get(m.group(1).strip())
        if not hit or hit[0].kind != "calendar" or "when" not in hit[2]:
            return m.group(0)
        e = hit[2]
        label = date_label(e, year)
        if m.start() and OPENS_LABEL.match(label) and not text[:m.start()].rstrip().endswith((".", SEP_NOTES)):
            label = label[0].lower() + label[1:]
        return m.group(0) if label == e["when"] else f"[[{m.group(1)}|{label}]]"
    return REF_RE.sub(sub, text) if text and year else text


# A date that opens on a common word keeps its capital at the head of an entry, and takes a small letter in a sentence
# ("See by Mar. 4; after Apr. 1"; the owner, Dec. 29, 2026).
OPENS_LABEL = re.compile(r"(?:By|After|Before|About|Between|During|Since|Until|From|Early|Late|Mid|Spring|Summer|Fall|Autumn|Winter|Within|On|In)\b")
SEP_NOTES = "\n\n"


def label_of(series, eid):
    hit = series.get(eid)
    if not hit:
        return None
    lst, sec, e = hit
    return e.get("when") or plain(entry_subject(lst, e) or store.as_list(e.get("c"))[0])


# ---------------------------------------------------------------- entry markup

def thread_person(series, html):
    """A thread statement that opens with a person's name in running order, up to a comma or a full stop ("Robert F.
    Kennedy, Attorney General: ..."; "Martin Luther King, Jr. ..."; "Barry M. Goldwater. ..."): the name linked to his
    name entry. The longest opening that names one person."""
    from . import lives, namelinks
    if html.startswith('<a class="nm"'):        # linked already (a name in its own order): the suffix into the link
        return re.sub(r"^(<a [^>]*>[^<]*)</a>(, (?:Jr|Sr)\.)", r"\1\2</a>", html)
    for m in sorted(re.finditer(r"(?=([.,]))", html[:80]), key=lambda m: -m.start()):
        name = html[:m.start()]
        sfx = re.match(r"(.+), (Jr\.|Sr\.)$", name + ".")
        words = (sfx.group(1) if sfx else name).split()
        if len(words) < 2 or not all(re.match(r"[A-Z][\w'’-]*\.?$", w) for w in words):
            continue
        who = lives.person_named(series, f"{words[-1]}, {' '.join(words[:-1])}" + (f" {sfx.group(2)}" if sfx else ""))
        if who:
            end = m.start() + (1 if sfx else 0)
            return namelinks.a(series, who, html[:end]) + html[end:]
    return html


ONCE = None            # {entry id: (the entry, {what it prints differently by: (its HTML, what it told vispage)})}, in a
#                        build (run): an entry made once for all the pages that print it the same (entry_html)
#                        ; the HTML compressed (Dec. 31, 2026: at 186,672 entries the workers on the places were killed for
#                        want of memory, the process they share at 8.7 GB)
_RUB, _HOME, _ATTRS, _SPANS = "\ue0f0", "\ue0f1", "\ue0f2", "\ue0f3"   # private characters: the places left in that HTML


def entry_html(series, lst, sec, e, text_html, extra_attrs="", extra_spans="", rubric=None, home=None, site=""):
    """An entry as a page shows it (_entry_html). In a build a calendar entry is made once for all the pages on which it
    prints the same (the owner, Dec. 22, 2026: the build's design, step 5): those on which the same of its works, statutes,
    characters and items are the page's first (firsts.signature), the renderer, the site and whether it stands on a
    Names page being the same; the page's own rubric, anchor and marks are put into the copy."""
    if ONCE is None or lst.kind != "calendar" or not getattr(text_html, "shared", None) \
            or e["id"].startswith(f"{lst.key}.thread."):
        return _entry_html(series, lst, sec, e, text_html, extra_attrs, extra_spans, rubric, home, site)
    from . import firsts
    kept = ONCE.get(e["id"])
    if kept is None or kept[0] is not e:
        kept = ONCE[e["id"]] = (e, {})
    k = (text_html.shared, firsts.signature(series, e), rubric is None, not home, site)
    got = kept[1].get(k)
    if got is None:
        used, stats, merged = vispage.PAGE["used"], dict(vispage.STATS), len(vispage.MERGED)
        vispage.PAGE["used"] = set()
        try:
            h = _entry_html(series, lst, sec, e, text_html, _ATTRS, _SPANS, None if rubric is None else _RUB,
                            _HOME if home else None, site)
            told = (frozenset(vispage.PAGE["used"]), {x: n - stats[x] for x, n in vispage.STATS.items() if n != stats[x]},
                    vispage.MERGED[merged:])
        finally:
            vispage.PAGE["used"] = used
            vispage.STATS.update(stats)
            del vispage.MERGED[merged:]
        got = kept[1][k] = (zlib.compress(h.encode("utf-8"), 1), told)
    h, (used, stats, merged) = zlib.decompress(got[0]).decode("utf-8"), got[1]
    vispage.PAGE["used"] |= used
    for x, n in stats.items():
        vispage.STATS[x] += n
    vispage.MERGED.extend(merged)
    if home:
        h = h.replace(_HOME, attr(home))
    return h.replace(_ATTRS, extra_attrs, 1).replace(_SPANS, extra_spans, 1).replace(_RUB, rubric or "", 1)


@contextlib.contextmanager
def uncounted():
    """Entries made ahead of the pages, not counted as shown: the page that shows one counts it (entry_html)."""
    stats, merged, used = dict(vispage.STATS), len(vispage.MERGED), vispage.PAGE["used"]
    vispage.PAGE["used"] = set()
    try:
        yield
    finally:
        vispage.STATS.update(stats)
        del vispage.MERGED[merged:]
        vispage.PAGE["used"] = used


def ready(series, linker):
    """What every page of entries reads of the whole calendar, made once before the workers start (par.py): each
    entry's characters and keys (firsts.py), its places, its claims. The calendar, or None."""
    from . import firsts, placepages
    if linker is not None and getattr(series, "_cjk_linker", None) is None:
        series._cjk_linker = linker              # one Linker a run: the names read once (cjk._linker)
    firsts.warm(series)
    pages.settle()
    lst = next((x for x in series.lists.values() if x.kind == "calendar"), None)
    if lst is not None:
        for kind in firsts.KINDS:
            firsts.table(series, kind)
        placepages.gather(series)
        vispage.claims(series, {"id": None})
        first = next(((s, e) for s, e in lst.entries() if "when" in e), None)
        if first:
            with uncounted():
                entry_html(series, lst, *first, list_text_html(series, lst.key, linker), rubric="")
        from . import concepts, congress, indicators, maps     # what a worker's first page would make, for each worker
        congress.Pointers(series, linker)
        maps.days(series)
        if indicators.load():
            concepts.plan(series, indicators.load())
        store.for_tables(lst)                 # kept for every page (store.kept)
        for of in (thread_members(lst), index_members(lst)):
            for ms in of.values():
                calsplit.halves(lst, ms)
    return lst


def warm(series, linker):
    """ONCE filled, over the processors (par.py), with what the calendar's, the threads', the places' and the Names pages
    will show: every calendar entry in each form it takes on them. An entry missed here is made when a page asks."""
    from . import cjk, firsts, lives, placepages, threads
    lst = ready(series, linker)
    if lst is None:
        return
    want = {}                            # entry id -> (its section, the entry, {signature: the tables' answers})
    for sec, e in lst.entries():
        if "when" in e:
            want[e["id"]] = (sec, e, {firsts.signature(series, e): None})
    shown = [(ents, me) for ents, me, _ in threads.shown(lst)] + [(ents, me) for ents, me, _ in placepages.shown(series)]
    for ents, me in shown:
        with cjk.as_page(series, lst, ents, me):
            for e in ents:
                if e["id"] in want:
                    want[e["id"]][2].setdefault(firsts.signature(series, e))
    text_html = list_text_html(series, lst.key, linker)

    def make(row):
        sec, e, sigs = row
        out = []
        for sig in sigs:
            with firsts.answering(series, e, sig):
                entry_html(series, lst, sec, e, text_html, rubric="")
        if "Names:" in str(e.get("n") or ""):    # on a Names page, by the calendar's own firsts
            with firsts.answering(series, e, next(iter(sigs))):
                entry_html(series, lst, sec, e, text_html, rubric="", home="x", site=lives.SITE)
        return e["id"], ONCE.pop(e["id"])[1], readmarks.HASH[e["id"]]
    rows = list(want.values())
    with uncounted():
        for (_, e, _), (eid, got, rv) in zip(rows, par.each(make, rows, 200)):
            ONCE[eid] = (e, got)
            readmarks.HASH[eid] = rv


def apart(fn):
    """fn for a worker (par.py): fn(x) and what it told the build's own accounts (the visibility counts, the faults, the
    read marks), for joined() to add to this process's."""
    from . import faults

    def run(x):
        n = len(vispage.MERGED), len(faults.FAULTS), len(readmarks.HASH), len(readmarks.SCANS)
        stats, groups = dict(vispage.STATS), dict(readmarks.GROUPS)
        readmarks.GROUPS.clear()
        try:
            got = fn(x)
            told = ({k: v - stats[k] for k, v in vispage.STATS.items()}, vispage.MERGED[n[0]:], faults.FAULTS[n[1]:],
                    dict(itertools.islice(readmarks.HASH.items(), n[2], None)), readmarks.SCANS[n[3]:],
                    dict(readmarks.GROUPS))
        finally:                         # in this process itself where there are no workers: joined() adds them once
            vispage.STATS.update(stats)
            del vispage.MERGED[n[0]:], faults.FAULTS[n[1]:], readmarks.SCANS[n[3]:]
            readmarks.GROUPS.clear()
            readmarks.GROUPS.update(groups)
        return got, told
    return run


def joined(results):
    """The results of apart()'s workers, one at a time, what each told added here."""
    from . import faults
    for got, (stats, merged, fs, hashes, scans, groups) in results:
        for k, v in stats.items():
            vispage.STATS[k] += v
        vispage.MERGED.extend(merged)
        faults.FAULTS.extend(fs)
        readmarks.HASH.update(hashes)
        readmarks.SCANS.extend(scans)
        for fam, by in groups.items():
            for key, ids in by.items():
                have = readmarks.GROUPS.setdefault(fam, {}).get(key) or []
                readmarks.group(fam, key, have + ids)
        yield got


def _entry_html(series, lst, sec, e, text_html, extra_attrs="", extra_spans="", rubric=None, home=None, site=""):
    """rubric: for a calendar entry laid out by day, the thread line that opens its first sentence. home: on a Names
    page (lives.py, STYLE 9), the person's key: the entry's anchor and its footnotes' are his ('<key>~<id>', an entry
    two persons of a page give each its own); no claims' spans, no thread line or threads (the rubric the caller's,
    its date); site: the permalink's base."""
    if hasattr(text_html, "entry"):      # the page's renderer reads the entry's name: tags (a Names line's 'King')
        text_html.entry = e
    parts = []
    year = (e.get("date") or "")[:4] if lst.kind == "calendar" else None
    subj = None if rubric is not None else entry_subject(lst, e)
    if subj:
        parts.append(f'<span class="s">{text_html(subj, "s")}</span>')
    is_thread = lst.kind == "calendar" and e["id"].startswith(f"{lst.key}.thread.")
    if is_thread and subj and calsplit.CUR["mode"] != "series":     # the title it is filed by, in grey
        parts[-1] = parts[-1][:-len("</span>")] + sort_title_html(lst, e["id"].split(".", 2)[2]) + "</span>"
    if is_thread and e.get("see"):
        return redirect_thread_html(lst, e)  # an old name: a muted line linked to the thread's own (calsplit.py, STYLE 10)
    if is_thread and lst.is_ghost(e["id"].split(".", 2)[2]):
        return ghost_thread_html(lst, e)  # a ghost subthread: a muted line, its name and dates (calsplit.py, STYLE 9)
    statement = e.get("c")
    anchor = f"{home}~{e['id']}" if home else e["id"]
    if is_thread:                       # a thread's entry: its statement and dates in the half being built
        slug = e["id"].split(".", 2)[2]
        members = thread_members(lst).get(slug, [])
        half = calsplit.CUR["half"]
        first = min(calsplit.halves(lst, members), default=1)
        statement = calsplit.statement(lst, e, half, first, members)   # written once, chosen by the part's range
        if half and calsplit.cfg(lst):
            anchor = calsplit.thread_anchor(lst, slug, half)
    cjk_done = set()                    # a Names: person's characters: at their first on the page (cjk.py)
    zh_done = set()                     # a Chinese paper's item, the paper: long at their first on the page (zhcite.py)
    cj, later = None, frozenset()
    if lst.kind == "calendar" and not is_thread:
        from . import cjk
        later = cjk.later(series, e)
        cj = cjk.Entry(series, e).claim(cjk_done)   # its Names: persons' characters, its translations (STYLE 3, 7, 8)
    fns = None                          # the citation block as footnotes (tools/bib/footnotes.py)
    footed = lst.kind == "calendar" and not is_thread and isinstance(statement, str)
    pl = lst.kind == "calendar" and not is_thread   # its permalink mark (tools/bib/permalink.py, STYLE 1)
    pl_inlined = False
    from . import initials
    ini_c, ini_n = set(), set()         # the initials its line and its citation block have given (initials.py)
    statements = store.as_list(statement)
    for i, c in enumerate(statements):
        lead = rubric if (rubric and i == 0) else ""
        if cj:
            c = cjk.drop(c, later)        # out of the line (cjk.py, STYLE 2), a term's at its first (STYLE 8b)
        body = text_html(year_qualified(series, c, year), "c")
        if is_thread and i == 0:
            body = thread_person(series, body)
        elif lst.kind == "calendar" and i == 0:   # its claims, a span each (tools/bib/vispage.py, STYLE 2)
            spans = None if home else vispage.c_html(series, lst, e, body, _unit_renderer(series, text_html, year, later))
            if spans is not None:
                body = spans
                extra_attrs += ' data-cl="1"'
            if footed:                    # the marks, after each run's last claim (footnotes.py, STYLE 1, 2, 6)
                from . import footnotes
                body, fns = footnotes.apply(series, e, c, body, _unit_renderer(series, text_html, year, later), anchor)
        if pl:                                # initials at the page's first line with them: spelled out (initials.py)
            body = initials.spell(series, e, body, "_first_ini_c", ini_c)
        if pl and i == len(statements) - 1:   # inline: after the text, outside its claims and footnote marks
            body2 = permalink.in_text(body, e["id"], site)
            pl_inlined, body = body2 != body, body2
        parts.append(f'<span class="c">{lead}{body}</span>')
    if e.get("r"):
        parts.append(f'<span class="r">{text_html(e["r"], "r")}</span>')
    if lst.kind == "calendar" and e.get("polls_close"):   # "Polls close 6 p.m. CST: …" (tools/bib/dayorder.py, STYLE 7)
        parts.append(f'<span class="n">{text_html(e["polls_close"], "n")}</span>')
    n = e.get("n")

    docs_done, arch_done = set(), set()      # the documents and archives the entry has cited (documents.py, STYLE 3, 7)

    def note_html(t):                   # "De Gaulle" where a citation opens its sentence (citeform.py, STYLE 6)
        t = documents.named(series, e, t, arch_done)
        h = dayorder.folded_runs(documents.one_stop(text_html(t, "n")))
        if lst.kind != "calendar":
            return h
        from . import citeform
        return citeform.opening(h)
    if lst.kind == "calendar" and not is_thread and n and not fns:   # its cites in one run, by date (citeform.py, 3-5)
        from . import citeform
        n = citeform.block(series, n)
    if lst.kind == "calendar" and not is_thread and n:   # the unread records behind "To check:" (footnotes.py, STYLE 7)
        from . import footnotes
        n = footnotes.with_unread(series, e, n)
    if lst.kind == "calendar" and not is_thread:   # "See" both ways for `follows:` (tools/bib/dayorder.py, STYLE 8)
        from . import perhaps           # "Perhaps Mar. 4.", both ways (tools/bib/perhaps.py, STYLE 2)
        n = perhaps.with_line(lst, e, dayorder.with_see(lst, e, n or ""))
        if not fns:                     # the laws the line names, after the sources (publaw.py, STYLE 7)
            from . import publaw
            n = publaw.with_laws(e, n)
    n = year_qualified(series, n, year)
    fn_html = None
    printed = frozenset()               # the characters the block's full cites print (cjk.py, STYLE 3)
    if fns:                             # the footnotes, then the note's other sentences (footnotes.py, STYLE 1, 5)
        from . import cjk, works, footnotes
        bare = year_qualified(series, footnotes.SEP.join(map(cjk.words_pinyin, fns[1])), year)    # (cjk.py, STYLE 12)
        if lst.kind == "calendar":      # a Chinese paper's item or the paper cited again: the short form (zhcite.py)
            from . import zhcite
            bare = zhcite.page_form(series, e, bare, zh_done)
        joined = works.with_first_cites(series, e, documents.cited(series, e, bare, docs_done))    # (cjk.py, STYLE 4)
        printed = cjk.printed_by(bare, joined)
        fn_html = footnotes.notes_html(joined.split(footnotes.SEP), anchor, note_html)
        n = year_qualified(series, perhaps.with_line(lst, e, dayorder.with_see(lst, e, fns[2] or "")) if lst.kind == "calendar"
                           else fns[2] or "", year)   # (dayorder.py, STYLE 8)
    if cj:                              # the Names: persons' characters, the line's quoted originals (cjk.py, STYLE 3, 7)
        from . import works
        bare = (works.ordered(series, n) if fns or is_thread else n) if n else ""
        printed |= cjk.printed_by(bare, works.with_first_cites(series, e, bare) if bare else "")
        n = cj.tail(n, printed)
    if n and lst.kind == "calendar" and not is_thread:   # a Chinese paper's item cited again: short (zhcite.py)
        from . import zhcite
        n = zhcite.page_form(series, e, n, zh_done)
    if n and lst.kind == "calendar":    # a work's first citation in full (tools/bib/works.py, FIRST CITE)
        from . import works
        n = works.ordered(series, n) if fns or is_thread else n                                      # (citeform.block)
        n = works.with_first_cites(series, e, n if is_thread else documents.cited(series, e, n, docs_done))
    if is_thread:                       # the dates by year, and across the divide (tools/bib/calsplit.py)
        dates = calsplit.thread_dates_html(lst, slug, index_members(lst).get(slug, []), esc)   # its own (STYLE 15)
        if dates:
            parts.append(f'<span class="n">{dates}</span>')
        # its page of all its entries: linked from cal.html's list only (cal_index; the owner, Nov. 23, 2026)
        parts.append(contents.thread_slot(lst, slug))   # its tables and maps (tools/bib/contents.py, STYLE 4)
        parts.append(see_also_html(lst, e))
    else:
        if fn_html:
            parts.append(initials.spell(series, e, fn_html, "_first_ini_n", ini_n) if pl else fn_html)
        where = ""
        if lst.kind == "calendar":          # "Places:", before "Names:" (tools/bib/placepages.py, STYLE 7)
            from . import placepages
            where = placepages.line(e)
        if n or where:
            h = note_html(n) if n else ""
            h = initials.spell(series, e, h, "_first_ini_n", ini_n) if pl else h
            parts.append(f'<span class="n">{placepages.into_note(h, where) if where else h}</span>')
    if rubric is not None and lst.kind == "calendar" and e.get("thread"):   # the Names pages too (lives.py, STYLE 9)
        prog = program_html(series, lst, e, year, text_html)
        if prog:
            parts.append(f'<span class="tn tp">{prog}</span>')
        # no thread line on the web pages (the owner, Nov. 27, 2026: "Drop the threadlines from the bottom of the web
        # entries ... Keep the threadlines on the ebook"): calbook.py puts them back (thread_nav; calsplit.py, STYLE 7)
    if e.get("gloss"):
        # a gloss: a note on the entry, not an entry; under it, in a smaller size (.gl in daybook.py's style)
        gl = e["gloss"] if isinstance(e["gloss"], dict) else {"text": e["gloss"]}
        lead = f'<i class="glt">{text_html(gl["title"], "n")}.</i> ' if gl.get("title") else ""   # run in
        paras = "".join(f'<span class="glp">{lead if k == 0 else ""}{text_html(year_qualified(series, g, year), "n")}</span>'
                        for k, g in enumerate(store.as_list(gl.get("text"))))
        parts.append(f'<span class="gl">{paras}</span>')
    if e.get("conflict"):
        parts.append('<span class="n"><b>Unresolved merge conflict.</b></span>')
    if lst.kind == "calendar" and not home:   # its threads, for the highlight a reader turns on (calsplit.py, STYLE 7)
        if is_thread:
            extra_attrs += f' data-thread="{attr(slug)}"'
        elif e.get("thread"):
            from . import subentries    # a parent carries its subentries' threads (subentries.py, STYLE 3)
            extra_attrs += f' data-threads="{attr(" ".join(subentries.threads_of(lst, e, entry_threads(lst, e))))}"'
    if lst.kind == "calendar" and not is_thread:   # its version, the words the page shows (readmarks.py, STYLE 1)
        from . import readmarks
        extra_attrs += f' data-rv="{readmarks.version(series, e)}"'
    if pl:                              # corner: the box's bottom right
        extra_spans += permalink.in_box(e["id"], pl_inlined, site)
    return f'<li id="{attr(anchor)}"{extra_attrs}>' + "".join(parts) + extra_spans + "</li>"


def _unit_renderer(series, text_html, year, later=frozenset()):
    """A claim's unit rendered as the entry's `c` is, its characters dropped as the line's are (cjk.py, STYLE 6), the
    renderer's link count put back (vispage.py, STYLE 2)."""
    from . import cjk
    lk = getattr(text_html, "linker", None)

    def render(t):
        t = cjk.drop(t, later)
        if lk is None:
            return text_html(year_qualified(series, t, year), "c")
        n = lk.links
        try:
            return text_html(year_qualified(series, t, year), "c")
        finally:
            lk.links = n
    return render


def ghost_thread_html(lst, e):
    """A ghost subthread in the thread index: its full name ("Vietnam: Pennsylvania"), muted, nothing underlined, linked
    to its first entry in the part being built; then its dates as any thread's; nothing in a part it has no entries in
    (calsplit.py, STYLE 9)."""
    slug = e["id"].split(".", 2)[2]
    half = calsplit.CUR["half"]
    members = index_members(lst).get(slug, [])          # its dates: its own entries (calsplit.py, STYLE 15)

    def here(ms):
        return [m for m in ms if not half or not calsplit.cfg(lst) or calsplit.half_of_date(lst, loose.place_iso(m)) == half]
    mine = here(members) or here(thread_members(lst).get(slug, []))   # a line where its family has entries
    if not mine:
        return ""
    anchor = calsplit.thread_anchor(lst, slug, half)
    name = f'<a class="thgl" href="{calsplit.href(lst, half or 1, mine[0]["id"])}">{esc(thread_name(lst, slug))}</a>'
    if calsplit.CUR["mode"] != "series":
        name += sort_title_html(lst, slug)
    dates = calsplit.thread_dates_html(lst, slug, members, esc)
    return (f'<li id="{attr(anchor)}" class="thg" data-thread="{attr(slug)}"><span class="s">{name}</span>'
            f'<span class="n">{dates}</span></li>')


def redirect_thread_html(lst, e):
    """A thread's old name (`see:` in th.yaml, "Desegregation: schools"), in its own place in the index, with the thread
    it now goes by: one thread, the whole line muted, nothing underlined, a link to the thread's entry in the part
    ("Desegregation: schools: School desegregation"; the name alone where the two are the same, "Special elections",
    which sorts elsewhere); several, the old name in the text's color, then each thread muted and linked, a middle dot
    between ("Legislatures: Districting and apportionment · State legislatures"); only the threads with entries in the
    part, nothing where none has (calsplit.py, STYLE 10)."""
    half = calsplit.CUR["half"]
    def here(to):
        return any(not half or not calsplit.cfg(lst) or calsplit.half_of_date(lst, loose.place_iso(m)) == half
                   for m in thread_members(lst).get(to, []))
    tos = [to for to in store.as_list(e["see"]) if here(to)]
    if not tos:
        return ""
    def href(to):
        return "#" + calsplit.thread_anchor(lst, to, half)
    own = f'id="{attr(calsplit.thread_anchor(lst, e["id"].split(".", 2)[2], half))}"'
    if len(store.as_list(e["see"])) == 1:
        to = tos[0]
        name = to_html(e["s"]) if thread_name(lst, to) == e["s"] else f'{to_html(e["s"])}: {esc(thread_name(lst, to))}'
        return f'<li {own} class="thg thr"><span class="s"><a class="thgl" href="{attr(href(to))}">{name}</a></span></li>'
    links = " · ".join(f'<a class="thgl" href="{attr(href(to))}">{esc(thread_name(lst, to))}</a>' for to in tos)
    return f'<li {own} class="thg thr thm"><span class="s"><span class="tho">{to_html(e["s"])}:</span> {links}</span></li>'


def see_also_html(lst, e):
    """A thread statement's See also line (`see_also:` in th.yaml): at its foot, set right, "*See also* X · Y · Z", the
    threads in the thread names' type, each linked to its entry in the part; only those with entries in the part
    (calsplit.py, STYLE 11)."""
    half = calsplit.CUR["half"]
    tos = [to for to in store.as_list(e.get("see_also"))
           if any(not half or not calsplit.cfg(lst) or calsplit.half_of_date(lst, loose.place_iso(m)) == half
                  for m in thread_members(lst).get(to, []))]
    if not tos:
        return ""
    links = " · ".join(f'<a href="#{attr(calsplit.thread_anchor(lst, to, half))}">{esc(thread_name(lst, to))}</a>'
                       for to in tos)
    return f'<span class="tsa"><i>See also</i> {links}</span>'


def headings(lst, sec, idfmt):
    tag = f"h{min(sec.level, 4)}"
    cal = lst.kind == "calendar"          # the calendar's headings without their numerals: the dates do the work
    num = f'<span class="num">{esc(sec.num)}</span>' if sec.num and not cal else ""
    short = plain(sec.title) if cal else sec.label
    sid = idfmt(sec)
    old = sec.extra.get("old_id")        # a renamed section's old anchor still lands here (jan60 → 196001)
    alias = f'<span id="{sid[:-len(attr(sec.id))]}{attr(old)}"></span>' if old and sid.endswith(attr(sec.id)) else ""
    crumb = ""
    if cal:                               # the top bar's units for a month: "1963 / Oct." (the owner, Nov. 12, 2026)
        bar = getattr(sec, "bar", None)   # a third of a month: "1960 / Jan. / 中" (calsplit.py, STYLE 17)
        m = re.fullmatch(r"([A-Z][a-z]+) (\d{4})", plain((getattr(sec, "cut_of", None) or sec).title))
        if m:
            from . import contents
            ym = contents._month(sec)
            crumb = f' data-crumb="{attr(bar or f"{m.group(2)} / {calsplit.MON[ym[1] - 1]}")}"'
            if bar:                       # the month's and the third's first pages, where they are not this one's
                sibs = [p for p in calsplit.pieces(lst) if getattr(p, "cut_of", None) is sec.cut_of]
                day = lambda p: datetime.date.fromisoformat(str(p.extra["from"]))
                third = lambda p: loose.third_of(day(p), day(p))[0]
                ups = [sibs[0]] + [next(p for p in sibs if third(p) == third(sec))] * (bar.count(" / ") > 2)
                crumb += f' data-up="{attr(" ".join(contents._sec_href(lst, p, bool(calsplit.cfg(lst))) for p in ups))}"'
            # the year in the top bar goes to its year's first month (on its own page where the year is split; the
            # owner, Nov. 18, 2026: "clicking '1960' would navigate to the first calendar entry in 1960")
            firsts = [x for x in lst.sections if contents._month(x) and contents._month(x)[0] == int(m.group(2))]
            if firsts:                    # the year's own heading, over its first month (daybook.py, STYLE 17)
                whole = bool(calsplit.cfg(lst))
                y = int(m.group(2))
                top = (contents.year_href(lst, firsts[0], whole, y) if daybook.year_opened(lst, firsts[0]) == y
                       else contents._sec_href(lst, firsts[0], whole))
                crumb += f' data-ytop="{attr(top)}"'
    return f'{alias}<{tag} id="{sid}" data-short="{attr(short)}"{crumb}>{num}{to_html(sec.title)}</{tag}>'


def by_day(lst, sec):
    """A dated calendar section is laid out by day (tools/bib/daybook.py)."""
    return lst.kind == "calendar" and sec.extra.get("from") and sec.extra.get("to")


def id_prefix(sec, idfmt):
    """What idfmt puts before a section's id ('' on a page, 'cal--' in the reader): for the anchors a section adds."""
    sid = idfmt(sec)
    return sid[:-len(attr(sec.id))] if sid.endswith(attr(sec.id)) else ""


def day_layout(lst, sec, idfmt, li):
    """A dated calendar section's (lead, body) (daybook.py, STYLE 17), the seam's links set round them: its link back
    at the head of the lead where there is one (else of the body, under the heading), its link on at the foot of the
    body (calsplit.py, STYLE 4)."""
    before, after = calsplit.seam(lst, sec)
    lead, body = daybook.section_days(lst, sec, li, thread_name, id_prefix(sec, idfmt))
    if lead:
        return [before] + lead, body + [after]
    return [], [before] + body + [after]


def section_body(series, lst, sec, idfmt, text_html, li_extra=None):
    out = [headings(lst, sec, idfmt)]
    for p in sec.logic:
        out.append(f'<p class="logic">{text_html(p, "logic")}</p>')
    if by_day(lst, sec):
        def li(e, rub):
            a, s = li_extra(sec, e) if li_extra else ("", "")
            return entry_html(series, lst, sec, e, text_html, a, s, rub)
        lead, body = day_layout(lst, sec, idfmt, li)   # the year before its January's heading (daybook.py, STYLE 17)
        out = lead + out + body
    elif sec.entries:
        out.append('<ol class="e">')
        for e in sec.entries:
            a, s = li_extra(sec, e) if li_extra else ("", "")
            out.append(entry_html(series, lst, sec, e, text_html, a, s))
        out.append("</ol>")
    for c in sec.children:
        out.extend(section_body(series, lst, c, idfmt, text_html, li_extra))
    return out


# ---------------------------------------------------------------- one list, standalone

def half_sections(lst, half):
    """The top sections a half of the calendar shows: its own, and the threads section holding only the threads with
    entries in the half (in the second, under its own id, so both can stand in the reader)."""
    import copy
    if not half or not calsplit.cfg(lst):
        return lst.sections
    out = []
    members = thread_members(lst)
    for s in calsplit.sections(lst, half):
        if calsplit.half_of_section(lst, s) is None:
            c = copy.copy(s)
            c.entries = [e for e in s.entries if not e["id"].startswith(f"{lst.key}.thread.")
                         or any(half in calsplit.halves(lst, members[t])
                                for t in store.as_list(e.get("see") or e["id"].split(".", 2)[2]) if t in members)]
            if calsplit.index_page(lst):     # each year's under its page's name (th-cal1961), the index's th
                c.id = f"{s.id}-{calsplit.page_key(lst, half)}"
            elif half > 1:
                c.id = f"{s.id}{half}"
            out.append(c)
        else:
            out.append(s)
    return out


def page_text(lst, half):
    """The page's own fields (title, heading, lede, logic): the list's; for a part of the calendar the part's, its
    `logic` after the list's where the calendar has an index (the list's own fields; calsplit.py, STYLE 13), else in
    place of it; for the index (half 0), the list's, its `index_logic` after."""
    d = dict(lst.data)
    ix = calsplit.index_page(lst)
    if half == 0:
        d["logic"] = store.as_list(d.get("logic")) + store.as_list(d.get("index_logic"))
    elif half and calsplit.cfg(lst) and (half > 1 or ix):
        p = calsplit.cfg(lst)[half - 1]
        d.update({k: v for k, v in p.items() if k in ("page_title", "h1", "lede")})
        if ix:            # a year's page: its year and its one line; the list's paragraphs on the index alone (the
            d["logic"] = []   # owner, Nov. 4, 2026)
        elif p.get("logic"):
            d["logic"] = store.as_list(p["logic"])
    return d


def cal_index(lst):
    """The calendar's index (calsplit.py, STYLE 13), after its lede: the whole calendar's contents (the grid, the tables
    and maps: contents.fill) and its threads, each with the years it has entries in, each year linked to the thread in
    that year's index. On cal.html, and as the reader's Cal. block."""
    series_mode = calsplit.CUR["mode"] == "series"
    th = lst.section(lst.data.get("threads_section", "th"))
    out = [contents.nav(lst, [th] if th else [], 0)]
    members = thread_members(lst)
    hid = f"{lst.key}--{th.id}" if series_mode else th.id
    out.append(f'<h2 id="{attr(hid)}" data-short="Threads">Threads</h2>')
    out.append('<p class="logic">Each thread, and the years it has entries in, each year linked to the thread in that '
               'year\'s index: its statement there, and its dates; and its page of all its entries, <a href="threads.html">Threads</a>. '
               'Alphabetical.</p>')
    out.append('<ol class="e thx">')
    for slug, te in lst.threads().items():
        ms = members.get(slug)
        if te.get("see") or not ms:
            continue
        by = {}
        for m in ms:
            by.setdefault(calsplit.half_of_date(lst, loose.place_iso(m)), set()).add(loose.place_iso(m)[:4])
        hs = sorted(by)
        links = ", ".join(f'<a href="{attr(calsplit.href(lst, h, calsplit.thread_anchor(lst, slug, h)))}">{y}</a>'
                          for h in hs for y in sorted(by[h]))
        name = (f'<a href="{attr(calsplit.href(lst, hs[0], calsplit.thread_anchor(lst, slug, hs[0])))}">'
                f'{esc(thread_name(lst, slug))}</a>{sort_title_html(lst, slug)}')
        ghost = ' class="thg"' if lst.is_ghost(slug) else ""
        from . import threads           # its page of all its entries (tools/bib/threads.py, STYLE 8)
        out.append(f'<li id="{attr(lst.key)}.thread.{attr(slug)}"{ghost}><span class="s">{name}</span>'
                   f'<span class="n">{links}.</span>{threads.index_link(lst, slug)}</li>')
    out.append("</ol>")
    return out


def list_text_html(series, key, linker=None):
    """The renderer a list's own page uses for its text, text_html(t, field): a link to an entry of the list bare
    ('#id'), to another list's its label alone; the persons a line names linked to their name entries. The calendar's
    pages and the Threads pages (tools/bib/threads.py) render with it."""
    lst = series.lists[key]
    from . import namelinks

    def resolve(eid, shown):
        if eid.startswith("§nmx:"):      # a person's name entry (tools/bib/namelinks.py)
            return f'<a class="nm" href="{attr(eid[5:])}">{to_html(shown)}</a>'
        hit = series.get(eid)
        if not hit:
            return None
        tl, ts, te = hit
        text = esc(shown or label_of(series, eid))
        if tl.key == key:
            return f'<a href="#{attr(te["id"])}">{text}</a>'
        return text

    def text_html(t, field):
        # the persons a line names, linked to their name entries: a subject line's, a citation's authors, a note's
        # 'Names:' (tools/bib/namelinks.py)
        if field == "s":
            return "; ".join(namelinks.a(series, plain(part), part) for part in to_html(t, resolve).split("; "))
        if field == "c" and lst.kind != "calendar":   # a citation's authors; not a calendar entry's opening name
            lead, rest = namelinks.author_split(series, t)    # (the owner, Nov. 5, 2026: its Names: line links him)
            return (lead or "") + to_html(rest, resolve)
        if field == "n" and linker and "Names:" in t:
            e = text_html.entry or {}
            tags = {str(x)[5:] for x in e.get("tags") or [] if str(x).startswith("name:")}
            t = linker.names_markup(t, key, internal=False, tags=tags, entry=e)
        return to_html(t, resolve)
    text_html.entry = None
    text_html.shared = (key, linker is not None)     # every renderer of the list's prints an entry the same (entry_html)
    return text_html


def build_list(series, key, linker=None, half=None):
    lst = series.lists[key]
    text_html = list_text_html(series, key, linker)

    data = page_text(lst, half)
    main = [f"<h1>{calsplit.zh_marked(esc(data['h1'])) if lst.kind == 'calendar' else esc(data['h1'])}</h1>"]
    if data.get("lede"):
        main.append(f'<p class="lede">{calsplit.other_link(lst, text_html(data["lede"], "lede"))}</p>')
    for p in store.as_list(data.get("logic")):
        main.append(f'<p class="logic">{text_html(p, "logic")}</p>')
    if not (lst.kind == "calendar" and half and calsplit.index_page(lst)):   # not on a year's page (the owner, Nov. 4, 2026)
        main.append('<p class="logic">To navigate, use the Outline button, the contents below, or the handle on the right edge, which you can drag to see nearby headings. '
                    'All the lists in one reader: <a href="series.html">the series</a>. The elections and each Congress at its opening: <a href="congress.html">Elections</a>. '
                    'The Executive Branch at each inauguration: <a href="executive.html">Executive</a>.</p>')
    if lst.kind == "calendar" and half == 0:   # the calendar's index (calsplit.py, STYLE 13)
        main.extend(cal_index(lst))
    elif lst.kind == "calendar":           # the threads, the month grid, the tables and maps (tools/bib/contents.py)
        main.append(contents.nav(lst, half_sections(lst, half), half))
        main.append(vispage.MARK)            # the visibility panel, under the contents (tools/bib/vispage.py, STYLE 4)
        vispage.begin()
    else:
        main.append('<nav class="toc" aria-label="Contents">\n<h3 id="contents" style="border-top:0;margin-top:1.5rem" data-short="Contents">Contents</h3>\n<ol id="tocList"></ol>\n</nav>')
    for s in (half_sections(lst, half) if half != 0 else []):
        main.extend(section_body(series, lst, s, lambda sec: attr(sec.id), text_html))
    page = open(os.path.join(TEMPLATES, "list.html"), encoding="utf-8").read()
    page = page.replace("{{page_title}}", esc(data["page_title"])).replace("{{main}}", vispage.fill("\n".join(main)))
    if lst.kind == "calendar":
        page = calsplit.top_bar(lst, half, page)
    return page.replace("<head>", "<head>\n" + source_note(series, f"lists/{key}/"), 1)


def source_note(series, path):
    repo = series.data.get("source_repo", "")
    return (f"<!-- Generated from {repo} ({path}) by ./bib build. Do not edit this file: edit the data and rebuild. "
            "Each entry's id attribute is its id in the data; CLAUDE.md in the repository explains how to "
            "find, change, and merge entries. -->")


# ---------------------------------------------------------------- the compiled reader

# The full stop that ends a "Names:" line: not an initial's ("V. V. Kuznetsov", "N. Ye. Titov"), nor an abbreviation's.
NAMES_STOP = re.compile(r"\.\s+(?=(?:Check|See|Made public|Also|Characters)\b)|"
                        r"(?<!(?<![^\W_])[^\W\d_a-z])(?<!^Y[aeu])(?<![.,] Y[aeu])(?<!(?<![^\W_])(?:Jr|Sr|Mr|Dr|St|Lt))"
                        r"(?<!(?<![^\W_])(?:Mrs|Ste|Gen|Col|Adm))\.\s+(?=\S)|(?<=Mohammed V)\.\s+|(?<=Mohamed V)\.\s+")


def names_line(text):
    """A note's 'Names:' line parted: (where its names begin, the names, what follows them: the closing stop, or the
    sentences after the line, 'Check: the hotel.', 'The order: after [[...]].'), or None."""
    m = re.search(r"Names: (.*)$", text, re.S)
    if not m:
        return None
    body = m.group(1)
    cut = NAMES_STOP.search(body)
    if not cut:
        cut = re.search(r"[.\s']*$", body)
    return m.start(1), body[:cut.start()], body[cut.start():]


def names_tokens(body):
    """A 'Names:' line's names, each with the list and section written after its group, if any (the old form):
    'Heller, Tobin (K–J Adm. III.H); Dirksen' -> [('Heller', 'K–J Adm. III.H'), ('Tobin', ...), ('Dirksen', None)]."""
    out = []
    for g in re.split(r";\s*(?![^()]*\))", body):
        gm = re.match(r"^([^()]*?)\s*\(([^)]*)\)\s*$", g)
        names, ref = (gm.group(1), gm.group(2)) if gm else (g, None)
        for tok in re.split(r",\s*|\s+and\s+", names):
            if tok.strip():
                out.append((tok.strip(), ref))
    return out


# a title a 'Names:' line writes for a name, where the entry tags its bearer
TITLED = {"shah": "pahlavi-mohammed-reza", "harlech": "ormsby-gore-david", "caradon": "foot-hugh",
          "home": "douglas-home-alec", "avon": "eden-anthony"}


def loose_fit(token, key, names):
    """Whether a 'Names:' token is a tagged person written otherwise than his name entry is, asked only of a token
    nothing else settles and of a tag no other token of the line has taken: a State after a member's name ('Teague of
    Texas'), a middle name or initial left out on either side ('Clarence Jones' of Clarence B. Jones, 'Alexis Johnson'
    of U. Alexis Johnson), a suffix ('Herbst' of William Herbst Jr.), a surname of several words, a given name alone
    ('Farah'), a title (TITLED). Every word of the token must be a word of the name, or an initial of one, and one of
    them more than an initial."""
    tok = re.sub(r"\s+of\s+(?:New |North |South |West |Rhode )?[A-Z][a-z]+$", "", HONOR.sub("", token).strip())
    def cut(x):
        return store.fold(re.sub(r"['’]", "", x)).replace("-", " ").split()
    words = [w for w in cut(re.sub(r"^[Tt]he\s+", "", tok))
             if w.rstrip(".") not in ("jr", "sr", "ii", "iii", "iv")]
    words = [w.rstrip(".") for w in words]
    if not words:
        return False
    if len(words) == 1 and TITLED.get(words[0]) == key:
        return True
    for n in names:
        have = [w.rstrip(".") for w in cut(n.replace(",", " "))]
        if len(have) == 1 and have == words[-1:] and all(len(w) < 3 for w in words[:-1]):
            return True                                    # an entry under the surname alone, the line giving initials
        if any(len(w) > 2 and w in have for w in words) and all(
                w in have or len(w) == 1 and any(x.startswith(w) for x in have)
                or any(len(x) == 1 and w.startswith(x) for x in have) for w in words):
            return True
    return False


def _spelling(w):
    """A surname less what its romanizations differ in: Strauß and Strauss, Michałowski, Churayev and Churaev,
    Semyonov and Semenov, D'Aguiar."""
    w = store.fold(w.replace("ß", "ss").replace("ł", "l").replace("Ł", "L").replace("Đ", "D").replace("đ", "d"))
    w = re.sub(r"[^a-z]", "", w)
    w = re.sub(r"y(?=[eo])|(?<=[aeiou])y(?=a)", "", w.replace("yo", "e"))
    return re.sub(r"(.)\1", r"\1", w)


def spelled_fit(token, names):
    """Whether a token that fits no one in the series is a tagged person's surname otherwise romanized, asked as
    loose_fit is: the surnames alike by _spelling, or but one letter in eight apart, and no given name or initial of
    the token against the name's."""
    import difflib
    words = HONOR.sub("", re.sub(r"^[Tt]he\s+", "", token.strip())).split()
    if not words:
        return False
    sur, lead = _spelling(words[-1]), [store.fold(w).strip(".") for w in words[:-1]]
    if len(sur) < 4:
        return False
    for n in names:
        last, _, given = n.partition(",")
        if not given:
            last, given = n.split()[-1], " ".join(n.split()[:-1])
        has = _spelling(last)
        if not (sur == has or len(has) > 4 and sur[:1] == has[:1]
                and difflib.SequenceMatcher(None, sur, has).ratio() >= 0.875):
            continue
        g = [store.fold(x).strip(".") for x in given.split()]
        if all(not g or any(x[:1] == y[:1] for y in g) for x in lead):
            return True
    return False


@functools.lru_cache(maxsize=None)
def token_words(token):
    """A 'Names:' token's words, folded, a part in parentheses dropped (Linker._token_fits). Not to be changed."""
    return [w.strip(".") for w in store.fold(re.sub(r"\s*\([^)]*\)", "", token).strip()).split()]


@functools.lru_cache(maxsize=None)
def name_words(name):
    """A name's words, folded, for Linker._token_fits: (its words, None, None, None) for a name in its own order;
    else (None, the surname's, the given names', the suffix's). Not to be changed."""
    if "," not in name:
        return store.fold(name).split(), None, None, None
    sur, _, given = name.partition(",")
    gw = [w.strip(".") for w in store.fold(given).split()]
    suf = [w for w in gw if w in ("jr", "sr", "ii", "iii", "iv")]
    return None, store.fold(sur).split(), [w for w in gw if w not in suf], suf


PARTICLE = {"de", "di", "da", "du", "des", "von", "van", "der", "la", "le", "el", "al", "ben", "bin", "ibn"}
HONOR = re.compile(r"^(?:Mrs\.?|Mme\.?|Madame|Miss|Lady|Lord|Sir|Queen|King|Prince|Princess|Dr\.?|Gen\.?|General) (?=\w)")


class Linker:
    """Turns the prose conventions into links for the compiled reader."""

    def __init__(self, series):
        self.series = series
        self.refs = Refs(series)
        self.works = {}   # work key -> [(list, section, entry)]
        self.people = {}  # name key -> [(list, section, entry)]
        for lst in series.lists.values():
            for sec, e in lst.entries():
                for k in self.refs.work_keys(e):
                    self.works.setdefault(k, []).append((lst, sec, e))
                if self.refs.is_person(lst, sec, e):
                    for k, _ in self.refs.name_keys(e["s"]):
                        self.people.setdefault(k, []).append((lst, sec, e))
        self.links = 0
        self.n_elsewhere = 0
        self._calendar_citing = None      # calendar_entry_citing's index, made at its first call

    def sec_id(self, sec):
        return f"{sec.lst.key}--{sec.id}"

    def a(self, href, cls, inner):
        self.links += 1
        return f'<a class="x {cls}" href="#{attr(href)}">{inner}</a>'

    def same_thing(self, e, key):
        """The entry in list `key` for the same work or person as e."""
        for nk, _ in (self.refs.name_keys(e["s"]) if e.get("s") else []):
            for l, s, x in self.people.get(nk, []):
                if l.key == key:
                    return x
        for wk in self.refs.work_keys(e):
            for l, s, x in self.works.get(wk, []):
                if l.key == key:
                    return x
        return None

    def find_title(self, title, key, sec_code):
        """An entry in list `key` (section first) whose citation has this title.
        Short titles in prose match a longer cited title word for word."""
        k = re.sub(r"^(the|a|an) ", "", store.fold(title))
        if len(k) < 4:
            return None
        pad = f" {k} "
        art = re.compile(r"^(the|a|an) ")
        lst = self.series.lists.get(key)
        if not lst:
            return None
        sec = self.refs.section_for(key, sec_code)
        pools = ([sec] if sec else []) + [None]
        for pool in pools:
            for s, e in lst.entries():
                if pool is not None and s is not pool and s.parent is not pool:
                    continue
                for t in self.refs.full_titles(e):
                    t = art.sub("", t)
                    if t == k or pad in f" {t} " and (len(k) >= 8 or t.startswith(k)):
                        return e
        return None

    def calendar_entry_citing(self, e):
        """The first calendar entry whose note cites one of e's works (the notes' titles read once, for all works)."""
        mine = {k for _, k in self.refs.work_keys(e)}
        if not mine:
            return None
        if self._calendar_citing is None:
            first, n = {}, 0
            for lst in self.series.lists.values():
                if lst.kind != "calendar":
                    continue
                for s, x in lst.entries():
                    for t in italics(x.get("n") or ""):
                        k = re.sub(r"^(the|a|an) ", "", store.fold(re.split(r"[:?!]\s", t)[0]))
                        first.setdefault(k, (n, x))
                    n += 1
            self._calendar_citing = first
        hits = [self._calendar_citing[k] for k in mine if k in self._calendar_citing]
        return min(hits, key=lambda h: h[0])[1] if hits else None

    def find_person(self, token, key, codes, tags=None):
        def expand(c):                   # 'III.C–D': III.C and III.D
            m = re.match(r"^([IVX]+)\.([A-Z])–([A-Z])$", c)
            return [f"{m.group(1)}.{chr(x)}" for x in range(ord(m.group(2)), ord(m.group(3)) + 1)] if m else [c]

        lst = self.series.lists.get(key)
        if not lst:
            return None
        words = token.strip().split()
        if not words:
            return None
        suffix = None                    # 'Harry F. Byrd Jr.': the son, where the father is in the section too
        if len(words) > 1 and re.fullmatch(r"Jr\.?|Sr\.?|II|III|IV", words[-1]):
            suffix = store.fold(words.pop().rstrip("."))
            token = " ".join(words)
        sur = store.fold(words[-1])
        given = store.fold(words[0]) if len(words) > 1 else None
        codes = [x for c in codes for x in expand(c)]
        secs = [self.refs.section_for(key, c) for c in codes] or [None]
        cands = []
        from . import lives as L
        tok = store.fold(re.sub(r"\s*\([^)]*\)", "", token)).strip()
        natural, named = [], []          # names in their own order: by their last word; by a form that gives the word
        for s, e in lst.entries():
            if secs != [None] and s not in secs:
                continue
            if not e.get("s"):
                continue
            if "," not in e["s"]:        # a name in its own order ('Ngô Đình Diệm'): the whole, or the word it goes by
                if "group" in (e.get("tags") or []):
                    continue
                for n in re.split(r";\s*", plain(e["s"])):
                    n0 = re.sub(r"\s*\([^)]*\)", "", n).strip()
                    n = store.fold(n0)
                    if tok == n:
                        return e
                    if len(words) != 1:
                        continue
                    # the word it goes by: a form filed under it ('Diem, Ngo Dinh'; 'Ikeda, Hayato') or a title and it
                    # ('President Diem'); else the last word, where no other name of the section ends in it (Bui Diem)
                    forms = [f for f in (store.fold(f) for f in L.name_forms(n0)[1:]) if f != n]   # not its plain form
                    own = set(n.split())
                    if tok in own and any("," in f and f.split(",")[0].strip() == tok
                                          and set(f.split(",", 1)[1].split()) <= own
                                          or f.split()[1:] == [tok] and len(f.split()) == 2 for f in forms):
                        named.append(e)
                    elif n.split()[-1:] == [sur]:
                        natural.append(e)
                continue
            for one in re.split(r";\s*", plain(e["s"])):     # 'Huntley, Chet; Brinkley, David': each
                if "," not in one:
                    continue
                esur, egiven = one.split(",", 1)
                if store.fold(esur).strip() == tok:  # the whole surname, of several words ('de Gaulle', 'Van Pelt')
                    cands.append(e)
                    break
                if store.fold(esur).split()[-1:] == [sur] or store.fold(esur) == sur:
                    if given and not store.fold(egiven).strip().startswith(given):
                        continue
                    esuf = re.search(r"\b(jr|sr|ii|iii|iv)\s*$", store.fold(egiven))
                    if suffix and (esuf.group(1) if esuf else None) != suffix:
                        continue
                    cands.append(e)
                    break
        if len(cands) > 1 and tags:      # a surname two of the section share ('King'): the one the entry tags
            for c in cands:
                u = self.name_url(c, token)
                if u and u.rsplit("#", 1)[-1] in tags:
                    return c
        if cands:
            return cands[0]
        if len(named) == 1:
            return named[0]
        return natural[0] if len(natural) == 1 and not named else None

    def _named_index(self):
        """{folded surname, or a name in its own order whole and by its first and last words: [(entry, name as
        written)]} for every person entry in the series (Part III, and the subjects of Part II)."""
        if getattr(self, "_nidx", None) is None:
            idx = {}
            for lst in self.series.lists.values():
                for sec, e in lst.entries():
                    if not e.get("s") or "group" in (e.get("tags") or []) or not self.refs.is_person(lst, sec, e):
                        continue
                    for one in re.split(r";\s*", plain(e["s"])):
                        one = re.sub(r"\s*\([^)]*\)\s*$", "", one).strip()
                        if not one:
                            continue
                        if "," in one:
                            idx.setdefault(store.fold(one.split(",")[0]).strip(), []).append((e, one))
                        else:
                            f = store.fold(one).strip()
                            for k in {f, f.split()[0], f.split()[-1]}:
                                idx.setdefault(k, []).append((e, one))
            self._nidx = idx
        return self._nidx

    def _named_hits(self, token):
        """{name entry's address: entry} for every person the token's words can name: a name in its own order whole
        ('Ngô Đình Diệm', 'Makarios III'), by its first or last word ('Satō', 'Diệm'); else a surname of one or more
        words ('de Gaulle', 'Couve de Murville') with any given names and suffix before and after it agreeing."""
        from . import namelinks
        tok = re.sub(r"\s*\([^)]*\)", "", token).strip()
        words = tok.split()
        if not words:
            return {}
        idx = self._named_index()
        whole = store.fold(tok).strip()
        cands = [(e, n) for e, n in idx.get(whole, []) if "," not in n and store.fold(n).strip() == whole]
        if not cands and len(words) > 1:             # 'Haile Selassie' for 'Haile Selassie I'; 'Chang Myon'
            first = store.fold(words[0]).strip()
            rest = store.fold(" ".join(words[1:])).strip()
            cands = [(e, n) for e, n in idx.get(first, [])
                     if ("," not in n and store.fold(n).strip().startswith(whole + " "))
                     or ("," in n and store.fold(n.split(",")[0]).strip() == first
                         and store.fold(n.split(",", 1)[1]).strip() == rest)]
        if not cands:
            if len(words) == 1:
                cands = [(e, n) for e, n in idx.get(whole, []) if "," not in n]
            suffix = None
            if len(words) > 1 and re.fullmatch(r"Jr\.?|Sr\.?|II|III|IV", words[-1]):
                suffix = store.fold(words.pop().rstrip("."))
            for k in range(1, len(words) + 1):
                sur = store.fold(" ".join(words[-k:])).strip()
                gw = store.fold(" ".join(words[:-k])).split()
                for e, n in idx.get(sur, []):
                    if "," not in n:
                        continue
                    esur, eg = n.split(",", 1)
                    if store.fold(esur).strip() != sur:
                        continue
                    g = store.fold(eg).strip()
                    esuf = re.search(r"\b(jr|sr|ii|iii|iv)\s*$", g)
                    if suffix and (esuf.group(1) if esuf else None) != suffix:
                        continue
                    if gw and not any(x.startswith(gw[0][:1]) and (len(gw[0].rstrip(".")) == 1 or x.startswith(gw[0])
                                                                   or gw[0].startswith(x)) for x in g.split()[:1]):
                        continue
                    cands.append((e, n))
        hits = {}
        def rank(e):                                 # a Part III entry of the one person first
            return (".who." not in e["id"], ";" in (e.get("s") or ""))
        for e, n in cands:
            u = namelinks.url(self.series, n)
            if u and (u not in hits or rank(e) < rank(hits[u])):
                hits[u] = e
        return hits

    def _tag_names(self):
        """{name entry's key: (its address, [the names it is written by])} for everyone with a name entry (Part III,
        the rosters, FRUS's lists: lives.everyone)."""
        if getattr(self, "_tnames", None) is None:
            from . import lives as L
            out = {}
            for p in L.everyone(self.series):
                out[L.key_of(p["name"])] = (L.SITE + pages.names_href(L.letter_of(p), L.key_of(p["name"])),
                                            sorted(p["names"] | {p["name"]}))
            self._tnames = out
        return self._tnames

    @staticmethod
    def _token_fits(token, name):
        """Whether a 'Names:' token can name a person written `name`: a name in its own order whole or by its first or
        last word; else the token's last words the surname, any given names before them agreeing (an initial for a
        name) and any suffix the same. Asked millions of times a run of the same names: each is taken apart once
        (token_words, name_words)."""
        words = token_words(token)
        if not words:
            return False
        f, sw, gw, suf = name_words(name)
        if sw is None:
            return (words == f or (len(words) == 1 and words[0] in (f[0], f[-1])) or f[:len(words)] == words
                    or f[-len(words):] == words and bool(PARTICLE & set(words)))   # 'de Toledano' of Ralph de Toledano
        if words[-1] in ("jr", "sr", "ii", "iii", "iv"):
            if [words[-1]] != suf:
                return False
            words = words[:-1]
        if words[-len(sw):] != sw:
            return len(sw) > 1 and sw[:len(words)] == words    # a compound surname's first part ('Arosemena', 'Ayub')
        lead = words[:-len(sw)]
        return all(i < len(gw) and (a == gw[i] or (len(a) == 1 and gw[i].startswith(a)) or (len(gw[i]) == 1 and a.startswith(gw[i])))
                   for i, a in enumerate(lead))

    def tagged_named(self, token, tags=(), taken=()):
        """The person a 'Names:' token means among those the entry tags, found through every name entry, not Part
        III alone: (None, address), or None where no tagged person or several fit."""
        tn = self._tag_names()
        token = HONOR.sub("", token)                           # 'Mrs. Lodge', beside 'Lodge', her husband
        fits = [k for k in (tags or ()) if k in tn and any(self._token_fits(token, n) for n in tn[k][1])]
        if len(fits) > 1:
            left = {_u.rsplit("#", 1)[-1] for _u in taken}
            fits = [k for k in fits if k not in left] or fits
        return (None, tn[fits[0]][0]) if len(fits) == 1 else None

    def who_named(self, token, tags=(), taken=()):
        """The person a 'Names:' token means, as (entry, name entry's address), or None: of the persons the token can
        name (_named_hits), those the entry tags ('name:<key>'), less those another token of the line names
        ('taken'); else a person the entry tags who has a name entry but no Part III entry (tagged_named: then the
        entry is None); else the one all the fits are."""
        tags = set(tags or ())
        hits = self._named_hits(token)
        if not hits or not any(u.rsplit("#", 1)[-1] in tags for u in hits):
            th = self.tagged_named(token, tags, taken)
            if th and th[1] not in hits:
                return th
        if not hits:
            return None
        bare = not re.search(r"\b(Jr\.?|Sr\.?|II|III|IV)\s*$", token.strip())
        for pool in ([u for u in hits if u.rsplit("#", 1)[-1] in tags],
                     [u for u in hits if u.rsplit("#", 1)[-1] in tags and u not in taken],
                     list(hits), [u for u in hits if u not in taken]):
            if len(pool) == 1:
                return hits[pool[0]], pool[0]
            plain_ = [u for u in pool if not re.search(r"-(jr|sr|ii|iii|iv)$", u)]
            if bare and len(pool) > 1 and len(plain_) == 1 and all(u.rsplit("#", 1)[-1] in tags for u in pool):
                return hits[plain_[0]], plain_[0]      # a father written bare, his son by the suffix
        return None

    def names_resolved(self, tokens, tags=()):
        """who_named for each token of a 'Names:' line, a token settled only once the line's other tokens are
        ('Johnson' beside 'Lady Bird Johnson', both tagged, is the President). Kept for each line and set of tags on
        the linker, which serves one series (code review C, PERF 8); a new list each call."""
        try:
            key = (tuple(tokens), frozenset(tags or ()))
        except TypeError:
            return self._names_resolved(tokens, tags)
        memo = self.__dict__.setdefault("_names_resolved_memo", {})
        if key not in memo:
            memo[key] = tuple(self._names_resolved(tokens, tags))
        return list(memo[key])

    def _names_resolved(self, tokens, tags=()):
        if tags:                                           # a tag's key that is a form joined in another entry: his
            self._tag_names()
            from . import lives as L
            alias = L._CACHE.get("frus-alias", {})
            tags = {alias.get(k, k) for k in tags}
        out = [self.who_named(t, tags) for t in tokens]
        for _ in range(2):
            taken = {h[1] for h in out if h}
            out = [h or self.who_named(t, tags, taken) for t, h in zip(tokens, out)]
        if tags and not all(out):
            tn, used = self._tag_names(), {h[1].rsplit("#", 1)[-1] for h in out if h}
            free = [k for k in tags if k in tn and k not in used]
            for i, h in enumerate(out):                    # a name the line lists and the entry tags, written otherwise
                fits = [] if h else [k for k in free if loose_fit(tokens[i], k, tn[k][1])]
                if not h and not fits:
                    fits = [k for k in free if spelled_fit(tokens[i], tn[k][1])]
                    if fits and self._named_hits(tokens[i]):        # the series has the name as it is written: his, or no one's
                        fits = []
                if len(fits) == 1:
                    out[i] = (None, tn[fits[0]][0])
        return out

    def names_markup(self, chunk, key, internal=True, tags=None, entry=None):
        """A calendar note's 'Names: Heller, Tobin': each name linked to the person's name entry (or, failing one and
        where internal, to his Part III entry in the reader). The person is found by who_named: the entry's name: tags
        and the name index (the owner's ruling of Oct. 14, 2026, that the list and section not be written). A line still
        written the old way ('Heller, Tobin (K–J Adm. III.H)') shows without the parentheses, and its section helps
        where the tags do not settle a name. entry: the calendar entry whose line it is, whose place in a person's Life
        the link opens where his name entry is split by years (namelinks.at_entry)."""
        parts = names_line(chunk)
        if not parts:
            return chunk
        head, body, tail = chunk[:parts[0]], parts[1], parts[2]
        from . import cjk, namelinks, nametip
        toks = names_tokens(body)
        cjs = [cjk.peel(t)[1] for t, _ in toks]            # a name's characters after it (cjk.py, STYLE 3)
        toks = [(cjk.peel(t)[0], r) for t, r in toks]
        out = []
        for (tok, ref_part), hit, cjs_ in zip(toks, self.names_resolved([t for t, _ in toks], tags or ()), cjs):
            u, x = (hit[1], hit[0]) if hit else (None, None)
            if not hit and ref_part:                 # the old form: its section as a hint
                scanned = list(self.refs.scan(ref_part, key))
                if scanned:
                    x = self.find_person(tok, scanned[0][2], [c for _, _, k, c in scanned if c], tags)
                    u = self.name_url(x, tok) if x else None
            shown_ = nametip.shown(self.series, entry, u, tok, cjs_) if u else tok + cjs_     # in full at his first
            u = namelinks.at_entry(self.series, u, entry, self)
            # the characters inside the link, with the name (the owner, Dec. 16, 2026: "link and underline both
            # transliteration and CJK in Names: links")
            out.append(f"[[§nmx:{u}|{shown_}]]" if u else f"[[§nm:{x['id']}|{tok}{cjs_}]]" if x and internal
                       else tok + cjs_)
        return head + ", ".join(out) + tail

    def name_url(self, x, tok=None):
        """The name entry of the person a Part III entry names (the name of its subject line that tok's surname
        matches, where it names several), or None."""
        from . import namelinks
        names = [re.sub(r"\s*\([^)]*\)\s*$", "", n).strip() for n in re.split(r";\s*", plain(x.get("s") or ""))]
        names = [n for n in names if n]  # 'Rusk, Dean'; a name in its own order too ('Ngô Đình Diệm')
        if not names:
            return None
        if tok:
            sur = store.fold(tok.strip().split()[-1])
            names = [n for n in names if store.fold(n.split(",")[0]).split()[-1:] == [sur]] or names
        return namelinks.url(self.series, names[0])

    # -------------------------------------------------------- text
    def text_html(self, lst, sec, e):
        """A text renderer bound to one entry (or section prose when e is None)."""
        series, refs = self.series, self.refs

        def resolve(eid, shown):
            if eid.startswith("§"):
                cls, href = eid[1:].split(":", 1)
                if cls == "nmx":         # a person's name entry, on its own page (tools/bib/namelinks.py)
                    return f'<a class="nm" href="{attr(href)}">{to_html(shown)}</a>'
                return self.a(href, cls, to_html(shown))
            hit = series.get(eid)
            if not hit:
                return None
            return self.a(hit[2]["id"], "xd", esc(shown or label_of(series, eid)))

        def link_plain(chunk, field):
            out, pos = [], 0
            for a, b, key, code in refs.scan(chunk, lst.key):
                tgt_list = series.lists.get(key)
                if not tgt_list:
                    continue
                shown = chunk[a:b]
                if code:
                    s = refs.section_for(key, code)
                    if not s:
                        continue
                    out.append(chunk[pos:a] + f"[[§xr:{self.sec_id(s)}|{shown}]]")
                else:
                    target = f"{key}--top"
                    cls = "xl"
                    before = chunk[max(0, a - 40):a]
                    if e is not None and re.search(r"Also(?: in)?(?:[^.;()]*?)$", before) and key != lst.key:
                        x = self.same_thing(e, key)
                        if x:
                            target, cls = x["id"], "xr"
                    elif e is not None and tgt_list.kind == "calendar" and key != lst.key:
                        x = self.calendar_entry_citing(e)
                        if x:
                            target, cls = x["id"], "xr"
                    out.append(chunk[pos:a] + f"[[§{cls}:{target}|{shown}]]")
                pos = b
            out.append(chunk[pos:])
            return "".join(out)

        def link_titles(chunk):
            # *Title* followed (in the same clause) by a list and section
            def sub(m):
                tail = chunk[m.end():m.end() + 200]
                for a, b, key, code in refs.scan(tail, lst.key):
                    if re.search(r"\*|;|[a-z]\.\s", tail[:a]):
                        break  # the reference belongs to a later clause
                    if code:
                        x = self.find_title(m.group(1), key, code)
                        if x and (e is None or x["id"] != e["id"]):
                            return f"[[§xr xt:{x['id']}|*{m.group(1)}*]]"
                    break
                return m.group(0)
            return ITAL_RE.sub(sub, chunk)

        tags = {str(t)[5:] for t in (e or {}).get("tags") or [] if str(t).startswith("name:")}

        def link_names(chunk):
            return self.names_markup(chunk, lst.key, tags=tags, entry=e)

        def render(t, field):
            if field in ("s",):
                h = to_html(t, resolve)
                if e is not None and refs.is_person(lst, sec, e):
                    from . import namelinks   # the subject's name entry, each name of a shared line its own
                    h = "; ".join(namelinks.a(series, plain(part), part) for part in h.split("; "))
                return h
            lead = ""
            if field == "c" and lst.kind != "calendar":   # the citation's authors, linked to their name entries;
                # not a calendar entry's opening name, which its Names: line links (the owner, Nov. 5, 2026)
                from . import namelinks
                lead, t = namelinks.author_split(series, t)
                lead = lead or ""
            pieces = []
            for prot, chunk in split_protected(t):
                if prot:
                    pieces.append(chunk)
                    continue
                if field == "n":
                    chunk = link_names(chunk)
                    sub = []
                    for p2, c2 in split_protected(chunk):
                        sub.append(c2 if p2 else link_titles(c2))
                    chunk = "".join(sub)
                sub = []
                for p2, c2 in split_protected(chunk):
                    sub.append(c2 if p2 else link_plain(c2, field))
                pieces.append("".join(sub))
            return lead + to_html("".join(pieces), resolve)

        render.linker = self             # its link count, put back after a claim's units are rendered (vispage.py)
        return render

    def elsewhere(self, lst, sec, e):
        if lst.kind == "calendar":
            return ""
        seen, out = set(), []
        hits = []
        if self.refs.is_person(lst, sec, e):
            for k, _ in self.refs.name_keys(e["s"]):
                hits += self.people.get(k, [])
        for wk in self.refs.work_keys(e):
            hits += self.works.get(wk, [])
        for l, s, x in hits:
            if l.key == lst.key or l.kind == "calendar" or x["id"] in seen:
                continue
            seen.add(x["id"])
            out.append(self.a(x["id"], "xr", esc(f"{l.abbr} {s.code}")))
        if not out:
            return ""
        self.n_elsewhere += 1
        return '<span class="x2">Elsewhere: ' + ", ".join(out) + "</span>"


def names_index(series, linker):
    people = {}
    for lst in series.lists.values():
        for sec, e in lst.entries():
            if not linker.refs.is_person(lst, sec, e):
                continue
            part = (sec.code or "").split(".")[0]
            for k, shown in linker.refs.name_keys(e["s"]):
                rec = people.setdefault(k, {"name": shown, "lines": []})
                role = plain(e["r"]) if part == "III" and e.get("r") else "Memoir or biography"
                rec["lines"].append((lst, sec, e, role))
    order = {k: i for i, k in enumerate(series.lists)}
    for rec in people.values():
        rec["lines"].sort(key=lambda x: (order[x[0].key], 0 if (x[1].code or "").startswith("III") else 1))
    by_letter = {}
    for k, rec in sorted(people.items(), key=lambda kv: store.fold(kv[1]["name"])):
        by_letter.setdefault(store.fold(rec["name"])[:1].upper(), []).append((k, rec))
    out = [f'<section class="list" id="L-nx" data-key="nx" hidden><h1 id="nx--top">{esc(series.data["names_index"]["title"])}</h1>',
           '<p class="lede">Every person in Part III of the lists, and every subject of a memoir or biography in Part II, merged by name. Each line gives the list, the section, and the role recorded there.</p>',
           '<p class="logic">Merged on surname and first given name. Two people who share both are run together; the roles will show it.</p>']
    for letter, recs in by_letter.items():
        out.append(f'<h2 id="nx--{letter}" data-short="{letter}">{letter}</h2><ol class="e nx">')
        for k, rec in recs:
            lines = "".join(
                f'<span class="o">{linker.a(e["id"], "xr", esc(f"{l.abbr} {s.code}"))} {esc(role)}</span>'
                for l, s, e, role in rec["lines"])
            out.append(f'<li id="nx--{attr(k.replace(" ", "-"))}"><span class="s">{esc(rec["name"])}</span>{lines}</li>')
        out.append("</ol>")
    out.append("</section>")
    return "\n".join(out), len(people)


def build_series(series):
    linker = Linker(series)
    body = []
    meta, order = {}, ["home"]
    calsplit.CUR["mode"] = "series"
    for lst in series.lists.values():
        m = lst.meta
        split = calsplit.cfg(lst) if lst.kind == "calendar" else None
        ix = calsplit.index_page(lst) if split else None
        for half in ([0] if ix else []) + (list(range(1, len(split) + 1)) if split else [None]):
            key = lst.key if half == 0 else split[half - 1]["page"] if split else lst.key
            data = page_text(lst, half)
            p = split[half - 1] if split and half else {}
            meta[key] = {"abbr": p.get("abbr", m["abbr"]), "title": p.get("title", m["title"]),
                         "span": p.get("span", m.get("span", "")), "group": m.get("group", "")}
            order.append(key)
            calsplit.CUR["half"] = half
            out = [f'<section class="list" id="L-{key}" data-key="{key}" hidden><h1 id="{key}--top">{calsplit.zh_marked(esc(data["h1"]))}</h1>']
            prose = linker.text_html(lst, None, None)
            if data.get("lede"):
                out.append(f'<p class="lede">{calsplit.other_link(lst, prose(data["lede"], "lede"))}</p>')
            for p in store.as_list(data.get("logic")):
                out.append(f'<p class="logic">{prose(p, "logic")}</p>')
            if half == 0:                    # the calendar's index (calsplit.py, STYLE 13)
                out.extend(cal_index(lst))
                out.append("</section>")
                body.append("\n".join(out))
                continue

            def li_extra(sec, e):
                return f' data-sec="{linker.sec_id(sec)}"', linker.elsewhere(lst, sec, e)

            if lst.kind == "calendar":       # the block's visibility panel, above its threads (vispage.py, STYLE 4)
                out.append(vispage.MARK)
                vispage.begin()
            for s in half_sections(lst, half):
                out.extend(_section_series(series, lst, s, linker, li_extra))
            out.append("</section>")
            body.append(vispage.fill("\n".join(out), f"{key}--"))
    calsplit.CUR.update(half=None, mode="list")
    meta["home"] = {"abbr": "Series", "title": series.data["title"], "span": "", "group": ""}
    meta["nx"] = {"abbr": "Names", "title": series.data["names_index"]["title"], "span": "", "group": ""}
    order.append("nx")
    nx, n_people = names_index(series, linker)

    # home page, written last so it can quote the counts
    h = series.data["home"]
    home = [f'<section class="list" id="L-home" data-key="home" hidden><h1 id="home--top">{esc(h["h1"])}</h1>',
            f'<p class="lede">{to_html(h["lede"])}</p>']
    for p in h.get("logic", []):
        p = p.replace("{counts}", f"{linker.links} links and {linker.n_elsewhere} such lines in all.")
        home.append(f'<p class="logic">{to_html(p)}</p>')
    groups = {}
    for lst in series.lists.values():
        groups.setdefault(lst.meta.get("group", ""), []).append(lst)
    for g, lsts in groups.items():
        gid = "home--" + (g.split("–")[0] if g else "other")
        lines = []
        for l in lsts:
            halves = list(range(1, len(calsplit.cfg(l)) + 1)) if l.kind == "calendar" and calsplit.cfg(l) else [None]
            if l.kind == "calendar" and calsplit.index_page(l):
                halves = [0] + halves
            for half in halves:
                k = l.key if half == 0 else calsplit.page_key(l, half) if half else l.key
                n = sum(1 for s, e in l.entries() if half in (None, 0) or calsplit.half_of_entry(l, s, e) == half
                        and not e["id"].startswith(f"{l.key}.thread."))
                lines.append(f'<li><a class="lk" href="#{k}--top"><span class="ab">{esc(meta[k]["abbr"])}</span>'
                             f'<span class="tt">{esc(meta[k]["title"])}, {esc(meta[k].get("span", ""))}</span></a>'
                             f'<span class="r">{n} entries</span></li>')
        home.append(f'<h2 id="{gid}" data-short="{attr(g)}">{esc(g)}</h2><ol class="e lists">' + "".join(lines) + "</ol>")
    home.append('<h2 id="home--nx" data-short="Names">Names</h2><ol class="e lists"><li><a class="lk" href="#nx--top">'
                f'<span class="ab">Names</span><span class="tt">Every person across the {NUMBERS.get(len(series.lists), len(series.lists))} lists, merged</span></a>'
                f'<span class="r">{n_people} names</span></li></ol>')
    from . import threads                # the threads with a page (tools/bib/threads.py, STYLE 9)
    home.append('<h2 id="home--th" data-short="Threads">Threads</h2><ol class="e lists"><li><a class="lk" href="threads.html">'
                '<span class="ab">Threads</span><span class="tt">A page a thread: every entry of the thread, in the calendar\'s order</span></a>'
                f'<span class="r">{sum(len(threads.slugs(l)) for l in series.lists.values() if l.kind == "calendar")} threads</span></li></ol>')
    home.append('<h2 id="home--wk" data-short="Works">Works</h2><ol class="e lists"><li><a class="lk" href="works.html">'
                '<span class="ab">Works</span><span class="tt">Every work the series cites, A to Z, with where it is cited</span></a>'
                f'<span class="r">{len(series.works.cards):,} works</span></li></ol>')
    home.append('<h2 id="home--cg" data-short="Elections">Elections</h2><ol class="e lists"><li><a class="lk" href="congress.html">'
                '<span class="ab">Elections</span><span class="tt">The elections, 1958–1974: President, House, Senate, governors, legislatures; each Congress at its opening, 1961–1973</span></a>'
                '<span class="r">87th–93rd</span></li></ol>')
    home.append('<h2 id="home--ix" data-short="Indicators">Indicators</h2><ol class="e lists"><li><a class="lk" href="indicators.html">'
                '<span class="ab">Indicators</span><span class="tt">The economic indicators under each calendar month, 1960–1969: concepts and sources, and every series in full</span></a>'
                '<span class="r">1960–69</span></li></ol>')
    home.append('<h2 id="home--ex" data-short="Executive">The Executive Branch</h2><ol class="e lists"><li><a class="lk" href="executive.html">'
                '<span class="ab">Executive</span><span class="tt">The Executive Branch at each inauguration, 1953–1974: every office, its authority, its holders</span></a>'
                '<span class="r">1953–74</span></li></ol>')
    for m, gid in zip(maps.modules(), ("home--ic", "home--cn")):     # the two maps, each as maps.html lists it
        home.append(f'<h2 id="{gid}" data-short="{m.NAME}">{m.NAME}</h2><ol class="e lists">{maps.listing(m)}</ol>')
    home.append('<h2 id="home--eb" data-short="Ebooks">Ebooks and feeds</h2><ol class="e lists"><li><a class="lk" href="ebooks.html">'
                '<span class="ab">Ebooks</span><span class="tt">The daybook\'s documents, an ebook a month: FRUS in full, the Public Papers by title; the free White House recordings, a podcast feed a year</span></a>'
                '<span class="r">1960–69</span></li></ol>')
    home.append("</section>")

    page = open(os.path.join(TEMPLATES, "series.html"), encoding="utf-8").read()
    page = (page.replace("{{title}}", esc(series.data["title"]) + ": bibliographies and calendar")
                .replace("{{main}}", "\n".join(home) + "\n" + "\n".join(body) + "\n" + nx)
                .replace("{{meta}}", json.dumps(meta, ensure_ascii=False))
                .replace("{{order}}", json.dumps(order)))
    page = page.replace("<head>", "<head>\n" + source_note(series, "lists/"), 1)
    return page, linker


FRONT_CSS = """<style id="frontcss">
/* the front page: README.md's site section, its tables as the lists' rows (build.front_page) */
table.fp{width:100%;border-collapse:collapse;margin:.4rem 0 1.6rem}
table.fp th{font-family:var(--sans);font-size:.72rem;font-weight:600;letter-spacing:.03em;text-transform:uppercase;color:var(--muted);text-align:left;padding:.2rem .9rem .35rem 0;border-bottom:1px solid var(--rule)}
table.fp td{vertical-align:baseline;padding:.55rem .9rem .55rem 0;border-bottom:1px solid var(--rule)}
table.fp td:first-child{font-family:var(--sans);font-weight:800;width:14rem;padding-right:1.2rem}
table.fp td:first-child a{color:var(--ink);text-decoration:none}
table.fp td:first-child a:hover{color:var(--accent);text-decoration:underline}
table.fp td+td a{white-space:nowrap}
</style>"""


def _front_inline(t):
    """README Markdown's inline marks as HTML: links (the site's own made relative), code, bold, italics, <br>."""
    from . import readme
    t = esc(t).replace("&lt;br&gt;", "<br>")
    t = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{attr(m.group(2).replace(readme.URL, "") or "./")}">{m.group(1)}</a>', t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", t)
    return re.sub(r"(?<![\w*])\*([^*\s][^*]*)\*(?![\w*])", r"<i>\1</i>", t)


def front_page(series):
    """The site's front page, series.html (and index.html, the deploy's copy): README.md's site section, kept current
    by tools/bib/readme.py, in the site's style (the owner, Dec. 19, 2026: "bring the whole thing into alignment with
    the readme.md layout ... in the better-looking CSS we have here"); the one-page reader retired the same day. The lede
    is the README's opening sentence; the reader's row, the repository's notes and the commands are left out."""
    from . import readme
    rp = os.path.join(store.ROOT, "README.md")
    text = readme.render(series, open(rp, encoding="utf-8").read()) if os.path.exists(rp) else "# \n\n\n## The site\n"
                                                    # (a tree without a README, the tests' fixture: the title alone)
    lede = re.split(r"\n\n", text.split("\n", 1)[1].strip(), 1)[0]
    lede = re.split(r"\s+Kept here as data", lede)[0]
    lede = re.sub(r"^The 1968 series:\s*(\w)", lambda m: m.group(1).upper(), lede)      # the h1 says it
    site = text.split("## The site", 1)[1].split("\n## ", 1)[0]
    main = [f'<h1>{esc(series.data["title"])}</h1>', f'<p class="lede">{_front_inline(lede)}</p>', '<h2 id="home--the-site">The site</h2>']
    rows = []

    def flush():
        if not rows:
            return
        head = [c.strip() for c in rows[0].strip().strip("|").split("|")]
        body = [r for r in rows[2:] if "[The reader]" not in r]
        out = ['<table class="fp"><thead><tr>' + "".join(f"<th>{esc(h)}</th>" for h in head) + "</tr></thead><tbody>"]
        for r in body:
            cells = [c.strip() for c in r.strip().strip("|").split("|")]
            out.append("<tr>" + "".join(f"<td>{_front_inline(c)}</td>" for c in cells) + "</tr>")
        main.append("".join(out) + "</tbody></table>")
        rows.clear()
    for line in site.split("\n"):
        if line.startswith("|"):
            rows.append(line)
            continue
        flush()
        line = line.strip()
        if not line or line.startswith("<!--") or "series.yaml" in line:
            continue
        if line.startswith("### "):
            main.append(f'<h2 id="{attr("home--" + re.sub(r"[^a-z0-9]+", "-", line[4:].lower()).strip("-"))}">{esc(line[4:])}</h2>')
            continue
        line = re.sub(r"\s*\(`\./bib[^)]*\)", "", line)
        main.append(f'<p class="logic">{_front_inline(line)}</p>')
    flush()
    page = open(os.path.join(TEMPLATES, "list.html"), encoding="utf-8").read()
    page = page.replace("{{page_title}}", esc(series.data["title"]) + ": a calendar and bibliography").replace("{{main}}", "\n".join(main))
    page = page.replace("</head>", FRONT_CSS + "\n</head>", 1)
    return page.replace("<head>", "<head>\n" + source_note(series, "lists/"), 1)


def _section_series(series, lst, sec, linker, li_extra):
    out = [headings(lst, sec, linker.sec_id)]
    prose = linker.text_html(lst, sec, None)
    for p in sec.logic:
        out.append(f'<p class="logic">{prose(p, "logic")}</p>')
    if by_day(lst, sec):
        def li(e, rub):
            a, s = li_extra(sec, e)
            return entry_html(series, lst, sec, e, linker.text_html(lst, sec, e), a, s, rub)
        lead, body = day_layout(lst, sec, linker.sec_id, li)   # the year before its January (daybook.py, STYLE 17)
        out = lead + out + body
    elif sec.entries:
        out.append('<ol class="e">')
        for e in sec.entries:
            a, s = li_extra(sec, e)
            out.append(entry_html(series, lst, sec, e, linker.text_html(lst, sec, e), a, s))
        out.append("</ol>")
    for c in sec.children:
        out.extend(_section_series(series, lst, c, linker, li_extra))
    return out


def write_calendar(series, lst, linker, held, routed):
    """The calendar a page a year (calsplit.py, STYLE 13), once every part is built: each part's contents filled with the
    whole calendar's tables and maps, routed and written; the anchors each page holds (calsplit.REAL), for the pages
    built after; the index (cal.html) and the old parts' pages, forwarding a link by its anchor."""
    out = []
    calsplit.REAL.clear()
    seen = {}
    for half, name, path, page in held:
        for a in set(calsplit.ID.findall(page)):
            seen[a] = None if a in seen else half - 1
    calsplit.REAL.update({a: h for a, h in seen.items() if h is not None})
    firsts = {f"{name}.html": contents.tops(page) for half, name, path, page in held}   # the pages' first year, month


    def one(row):                                                                       # and day (contents STYLE 9)
        half, name, path, page = row
        calsplit.CUR.update(half=half, mode="list")
        page = contents.fill(page, lst, half)
        page = routed(page, half)
        page = contents.to_top(page, firsts, f"{name}.html")
        readmarks.scan(page, half)              # its entries and headings, for the read marks' file (readmarks.py)
        page = lazydays.split(page, name, OUT)   # the days' blocks, a file a month (tools/bib/lazydays.py)
        smart.write(path, page)
        return path
    out += joined(par.each(apart(one), held))
    fwd = calsplit.forward(lst)                 # old links, by anchor (calsplit STYLE 14)
    calsplit.CUR.update(half=0, mode="list")
    page = build_list(series, lst.key, linker, 0)
    page = contents.fill(page, lst, 0)
    page = contents.to_top(page, firsts, f"{lst.key}.html")
    # no register of the standing conditions on the index (the owner, Nov. 18, 2026: standing.py, STYLE 2)
    page = page.replace("</head>", calsplit.STYLE + "\n</head>", 1)
    page = page.replace("</body>", calsplit.forward_script(lst, fwd, lst.key) + "\n</body>", 1)
    path = os.path.join(OUT, f"{lst.key}.html")
    smart.write(path, page)
    out.append(path)
    for old in calsplit.old_pages(lst):
        if old == lst.key:
            continue
        path = os.path.join(OUT, f"{old}.html")
        smart.write(path, calsplit.stub(lst, fwd, old))
        out.append(path)
        for f in glob.glob(os.path.join(OUT, lazydays.SUB, f"{old}-[0-9][0-9][0-9][0-9]-[0-9][0-9]-*.json")):
            os.remove(f)                        # the old parts' month files
    for f in glob.glob(os.path.join(OUT, lazydays.SUB, f"{lst.key}-[0-9][0-9][0-9][0-9]-[0-9][0-9]-*.json")):
        os.remove(f)                            # the index has no days
    calsplit.CUR.update(half=None)
    return out


TITLES = {"executive": "The Executive Branch, 1953–1974", "congress": "Elections and Congress"}


def retired(fam):
    """The pages a later plan replaced in a family (pages.yaml `retired`): each forwards a link by its anchor."""
    out = []
    amap = pages.MAPS.get(fam) or ({c: p for c, p in pages.WORKS.items()} if fam == "works" else {})
    for old in pages.conf().get("retired") or []:
        if old.startswith(fam + "-") and amap and old not in pages.live_pages():   # never over a live page
            path = os.path.join(OUT, f"{old}.html")
            smart.write(path, pages.stub(TITLES.get(fam, fam.title()), fam, amap, old))
            out.append(path)
    return out


# ---------------------------------------------------------------- the run, in stages (runstate.py, STYLE 3)

PROGRESS = None     # callable(path): told of each page as it is written (cli.cmd_build: the time, the page, its size)
STAGE = None        # callable(name, seconds): told as each stage ends (seconds None: finished before, skipped)


class Written(list):
    """The pages a run wrote, each told to PROGRESS as it is added, so that a killed build's log shows how far it got."""

    def append(self, p):
        super().append(p)
        if PROGRESS:
            PROGRESS(p)

    def extend(self, ps):
        for p in ps:
            self.append(p)

    def __iadd__(self, ps):
        self.extend(ps)
        return self


def carry(base):
    """What the stages still to come read of those finished (runstate.py, STYLE 3): the anchors each calendar page
    holds (calsplit.REAL), the pages cut at their sections (pages.MAPS), the read marks gathered (readmarks.carry);
    since the run began (base), the visibility counts and the faults."""
    from . import faults
    return {"real": dict(calsplit.REAL), "maps": dict(pages.MAPS), "readmarks": readmarks.carry(),
            "vis": {k: v - base["vis"].get(k, 0) for k, v in vispage.STATS.items()},
            "merged": vispage.MERGED[base["merged"]:], "faults": faults.FAULTS[base["faults"]:]}


def uncarry(c):
    """The state carry() kept, taken up by a resumed run."""
    from . import faults
    calsplit.REAL.clear()
    calsplit.REAL.update(c["real"])
    pages.MAPS.update(c["maps"])
    readmarks.uncarry(c["readmarks"])
    for k, v in c["vis"].items():
        vispage.STATS[k] = vispage.STATS.get(k, 0) + v
    vispage.MERGED.extend(c["merged"])
    faults.FAULTS.extend(c["faults"])


def run(series, which=None, state=None):
    """_run, with what it makes once and keeps to its end: each entry (ONCE), and each work's short and full form."""
    global ONCE
    from . import markup
    held = markup.WORKS, markup.WORKS_FULL
    ONCE, store.MEMO = {}, {}
    markup.WORKS, markup.WORKS_FULL = [f and functools.lru_cache(None)(f) for f in held]
    try:
        return _run(series, which, state)
    finally:
        ONCE = store.MEMO = None
        markup.WORKS, markup.WORKS_FULL = held


def _run(series, which=None, state=None):
    """Every page (which None), or one page or family; the pages written, in order. A stage at a time (each list; each
    part of the calendar, held for its contents; the series page; Congress; the Executive; the maps; the indicators;
    the works; the names; places; threads; the ebooks; the feeds; the read marks): state (runstate.Build) records each
    as it ends and skips those finished before on the same inputs, so that a resumed run writes what one run would."""
    from . import faults
    import time
    os.makedirs(OUT, exist_ok=True)
    st = state or runstate.Stages()
    written = Written()
    readmarks.reset()                     # the read marks: the versions, the pages' groups (tools/bib/readmarks.py)
    base = {"vis": dict(vispage.STATS), "merged": len(vispage.MERGED), "faults": len(faults.FAULTS)}
    PAGES = ("series", "congress", "executive", "names", "lives", "works", "indochina", "china", "maps", "indicators",
             "ebooks", "feeds", "threads", "places")
    for l in series.lists.values():       # the calendar's later parts are built with its first
        if which and l.kind == "calendar" and calsplit.cfg(l) and which in [p["page"] for p in calsplit.cfg(l)]:
            which = l.key
    keys = [which] if which and which not in PAGES else ([] if which in PAGES else list(series.lists))
    from . import congress, executive, indicators
    daybook.SERIES = series                  # the FRUS senders' name entries
    linker = None
    cal = next((l for l in series.lists.values() if l.kind == "calendar"), None)

    def lk():
        nonlocal linker
        linker = linker or Linker(series)
        return linker

    def routed(page, own=None):          # links into the calendar's other half (tools/bib/calsplit.py); to the
        page = calsplit.route(page, cal, own) if cal is not None else page   # parts of a split page (pages.py)
        return pages.route(page)

    def stage(name, fn):
        """fn run as the stage `name`, unless the record has it finished on these inputs."""
        if st.skip(name):
            if STAGE:
                STAGE(name, None)
            return
        t0, n0 = time.time(), len(written)
        fn()
        st.finish(name, written[n0:], carry(base))
        if STAGE:
            STAGE(name, time.time() - t0)

    def put(page, name):                 # a page of the family, routed and written
        path = os.path.join(OUT, name)
        smart.write(path, routed(page))
        written.append(path)
    # the splits the pages' budget directs (tools/bib/pages.py, pages.yaml): the works' letters from the cards; a page cut
    # at its sections (the Executive, Congress) built first where this build writes it, so that every page links to
    # its parts; else the last build's map (.cache), or built here for the map alone
    pages.reset()
    pages.prepare(series)
    kept = st.restore()
    if kept:
        uncarry(kept)
    early = {}
    makers = {"executive": lambda: executive.page(series, lk(), os.path.join(TEMPLATES, "list.html")),
              "congress": lambda: congress.page(series, lk(), os.path.join(TEMPLATES, "list.html"))}

    def cut():
        for fam, make in makers.items():
            if not pages.sections_plan(fam):
                continue
            if which in (None, fam):
                early[fam] = make()
                if early[fam]:
                    early[fam] = pages.cut(fam, early[fam], TITLES[fam])
                    pages.save_cache(fam)
            else:
                pages.ensure_map(fam, make)
        st.put("early", early)           # the cut pages, written after the calendar (a resumed run takes them up)
    stage("cut", cut)

    def one_list(k):
        nonlocal written
        lst = series.lists[k]
        halves = range(1, len(calsplit.cfg(lst)) + 1) if lst.kind == "calendar" and calsplit.cfg(lst) else (None,)
        whole = lst.kind == "calendar" and calsplit.index_page(lst)   # a page a year and the index (calsplit STYLE 13)
        held = []
        contents.FOUND.clear()
        def a_part(half):
            """A page of the list, its tables and maps in it: (its HTML, the calendar's contents found on it, seconds)."""
            t0 = time.time()
            calsplit.CUR.update(half=half, mode="list")
            page = build_list(series, k, lk(), half)
            if lst.kind == "calendar":
                page = congress.inject(page, series, linker, "list")
                page = executive.inject(page, series, linker, "list")
                page = specials.inject(page, series)
                page = primaries.inject(page, series)
                page = conventions.inject(page, series)
                page = governors.inject(page, series)
                page = legislatures.inject(page, series)
                page = oilworld.inject(page, series)
                page = plaintable.inject(page, series)
                page = religion.inject(page, series)
                page = scores.inject(page, series)
                page = boxscores.inject(page, series)
                page = statefin.inject(page, series)
                page = budgets.inject(page, series)
                page = bills.inject(page, series)
                page = appropriations.inject(page, series)
                page = maps.inject(page, series, "list")   # the two maps, on the page's range (tools/bib/maps.py)
                page = indicators.inject(page, series, "list")
                page = dayblocks.inject(page, series, "list")   # day blocks: the war table, Armed Forces Day
                page = daybook.inject(page)
                page = permalink.inject(page)            # the permalink mark's style (tools/bib/permalink.py)
                page = feeds.inject(page, lst, half)     # the months' feeds (tools/bib/feeds.py)
                # the tables and maps listed (tools/bib/contents.py): the page's, or the whole calendar's once all are built
                page = contents.finish(page, lst, half or 1, defer=bool(whole))
                if half:
                    page = page.replace("</head>", calsplit.STYLE + "\n</head>", 1)
                    page = page.replace("</body>", calsplit.nav_data(page, lst) + calsplit.SCRIPT + "\n</body>", 1)
                page = vispage.inject(page)              # the panel's style and script (tools/bib/vispage.py)
            return page, contents.FOUND.get(half), time.time() - t0
        halves = list(halves)
        if whole:                         # a part held for the whole calendar's contents: a stage of its own, the
            names = {h: calsplit.page_key(lst, h) for h in halves}                # parts shared out (par.py)
            todo = [h for h in halves if not st.skip(f"{k}:{names[h]}")]
            lk()
            made = joined(par.each(apart(a_part), todo))
            for half in halves:
                part = f"{k}:{names[half]}"
                secs = None
                if half in todo:
                    page, found, secs = next(made)
                    if found is not None:
                        contents.FOUND[half] = found
                    st.put(part, (page, found))
                    st.finish(part, [], carry(base))
                else:
                    page, contents.FOUND[half] = st.get(part)
                held.append((half, names[half], os.path.join(OUT, f"{names[half]}.html"), page))
                if STAGE:
                    STAGE(part, secs)
            made.close()
        for half in [] if whole else halves:
            name = calsplit.page_key(lst, half) if half else k
            path = os.path.join(OUT, f"{name}.html")
            page, _, _ = a_part(half)
            page = routed(page, half) if lst.kind == "calendar" and half else routed(page)
            if lst.kind == "calendar":
                readmarks.scan(page, half or 0)     # its entries and headings, for the read marks' file
            calsplit.CUR.update(half=None)
            page = lazydays.split(page, name, OUT)   # the days' blocks, a file a month (tools/bib/lazydays.py)
            smart.write(path, page)
            written.append(path)
        if whole:
            written += write_calendar(series, lst, lk(), held, routed)
        if lst.kind == "calendar":           # e.html and e.json, the permalinks' resolver (tools/bib/permalink.py)
            written += permalink.write(OUT, lst)
            readmarks.seal()                 # the read marks need its pages' headings alone from here (readmarks.py)
        calsplit.CUR.update(half=None)
    if which is None and cal is not None:
        t0 = time.time()
        warm(series, lk())               # not a stage: a resumed run makes them again
        if STAGE:
            STAGE("entries", time.time() - t0)
    elif cal is not None and which in (cal.key, "names", "lives", "places", "threads"):
        ready(series, lk())
    for k in keys:
        stage(k, lambda: one_list(k))
        st.drop(f"{k}:")                     # the parts held: the calendar is written

    def series_page():                       # the front page; the one-page reader retired (the owner, Dec. 19, 2026)
        path = os.path.join(OUT, "series.html")
        smart.write(path, routed(front_page(series)))
        written.append(path)
    if which in (None, "series"):
        stage("series", series_page)

    def family(fam):
        nonlocal written
        lk()
        if fam in early or (pages.sections_plan(fam) and which in (None, fam)):   # cut at its sections (pages.py):
            if fam not in early:                                                  # the index and a page a part
                early.update(st.get("early"))
            got = early[fam] or {}
        else:
            page = makers[fam]()
            got = {f"{fam}.html": page} if page else {}
        for name, page in got.items():
            put(page, name)
        written += retired(fam)
    for fam in ("congress", "executive"):
        if which in (None, fam):
            stage(fam, lambda: family(fam))

    def indochina_page():                # the map of Indochina on its own (tools/bib/indochina.py)
        from . import indochina
        page = indochina.page(series, os.path.join(TEMPLATES, "list.html"))
        if page:
            put(page, "indochina.html")

    def china_page():                    # the map of China on its own (tools/bib/china.py)
        from . import china
        page = china.page(series, os.path.join(TEMPLATES, "list.html"))
        if page:
            put(page, "china.html")

    def maps_page():                     # the page that lists the two maps (tools/bib/maps.py)
        page = maps.page(series, os.path.join(TEMPLATES, "list.html"))
        if page:
            put(page, "maps.html")

    def indicators_page():               # the indicators' master: concepts, sources, tables (tools/bib/concepts.py)
        from . import concepts
        page = concepts.page(series, os.path.join(TEMPLATES, "list.html"))
        if page:
            put(page, "indicators.html")

    def works_pages():                   # the A–Z bibliography (tools/bib/bibliography.py)
        nonlocal written
        from . import bibliography
        for name, page in bibliography.pages_(series, lk(), os.path.join(TEMPLATES, "list.html")).items():
            put(page, name)              # works.html; or the index and a page a letter (pages.py)
        written += retired("works")

    def put_one(row):                    # put, in a worker (par.py): the page's path
        name, page = row
        path = os.path.join(OUT, name)
        smart.write(path, routed(page))
        return path

    def names_pages():
        nonlocal written
        from . import lives
        got = lives.pages(series, lk(), os.path.join(TEMPLATES, "list.html"))
        written += joined(par.each(apart(lambda name: put_one((name, got[name]))), list(got), 4))

    def places_pages():                  # a page a place (tools/bib/placepages.py): first, so that the threads' index
        nonlocal written                  # lists the parts the build divided
        from . import placepages
        tpl = os.path.join(TEMPLATES, "list.html")
        got = placepages.gather(series)

        def one(key):                    # a place's pages, and the parts planned for it at the build
            pl = got[key]
            slug = pl["page"][len(placepages.PAGE):]
            return ([put_one(x) for x in placepages.pages_(series, lk(), tpl, only=[slug], save=False)], pl.get("planned"))
        lk()
        order = sorted(got, key=lambda x: -len(got[x]["ents"]))     # the largest first, so that none is left for last
        for key, (paths, ps) in zip(order, joined(par.each(apart(one), order))):
            written += paths
            if ps:
                got[key]["planned"] = ps
                pages.save_planned("places", got[key]["page"][len(placepages.PAGE):], ps)

    def threads_pages():                 # a page a thread (tools/bib/threads.py); with places alone, the index alone:
        nonlocal written                 # its "Places"
        from . import threads
        tpl = os.path.join(TEMPLATES, "list.html")
        put(threads.index_page(series, tpl, cal), f"{threads.INDEX}.html")
        if which == "places":
            return

        def one(slug):
            return [put_one(x) for x in threads.pages_(series, lk(), tpl, only=[slug], index=False)]
        lk()
        for paths in joined(par.each(apart(one), sorted(threads.slugs(cal), key=lambda x: -len(threads.members(cal, x))))):
            written += paths

    def ebooks_files():                  # the documents, an EPUB a month (tools/bib/ebooks.py)
        nonlocal written
        from . import ebooks
        from . import calbook                # the whole calendar, one EPUB, from the pages just built (calbook.py)
        days = ebooks.calendar_days(series)

        def one(month):                  # a month's book; the whole calendar's (None), the longest, first
            if month:
                return [p for p, _, _ in ebooks.build(series, only=[month], cal=days)]
            p, _, _ = calbook.build(series=series)
            errs = ebooks.validate(p)
            if errs:
                print(f"calbook: {len(errs)} problems in {p}:", *errs[:10], sep="\n  ")
            return [p]
        whole = [None] if os.path.exists(os.path.join(OUT, "cal1960H1.html")) else []
        for paths in par.each(one, whole + list(ebooks.months())):
            written += paths

    def feeds_files():                   # the recordings' feeds and the page of both (tools/bib/feeds.py)
        nonlocal written
        written += feeds.build(series)
        put(feeds.page(series, os.path.join(TEMPLATES, "list.html")), feeds.PAGE)

    def marks_file():                    # every entry's version and the pages' groups (readmarks.py, STYLE 2)
        nonlocal written
        written += readmarks.write(OUT, series)
        from . import nametip
        written += nametip.files(series, OUT)          # the names behind the "Names:" links (nametip.py, STYLE 3)
    has_cal = cal is not None
    for name, fn, on in (("indochina", indochina_page, ("indochina",)), ("china", china_page, ("china",)),
                         ("maps", maps_page, ("maps", "indochina", "china")), ("indicators", indicators_page, ("indicators",)),
                         ("works", works_pages, ("works",)), ("names", names_pages, ("names", "lives")),
                         ("places", places_pages, ("places",) if has_cal else ()),
                         ("threads", threads_pages, ("threads", "places") if has_cal else ()),
                         ("ebooks", ebooks_files, ("ebooks",)), ("feeds", feeds_files, ("ebooks", "feeds"))):
        if which in on or (which is None and (has_cal or name not in ("places", "threads"))):
            stage(name, fn)
    stage("read marks", marks_file)
    st.complete(carry(base))
    return written
