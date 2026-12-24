"""Read marks (notes/proposals/read-flags.md, the owner, Dec. 6, 2026: "Could we have a "read" flag on the entries, keyed
to the version, pushed and updated somewhere in the browser's user storage?"; "I don't want to have to click 80,000
entries"; "don't give me "mark all as read" or "mark this page read" buttons"; "do give me unread items counts
somewhere. (everywhere? ...)").

    tools/bib/readmarks.py    the version on each entry, the file of every entry's version, the assets
    tools/bib/readmarks.js    the script: marks kept in the browser, counts at the headings   } written once a build as
    tools/bib/readmarks.css   the counts, the "changed" line, the button, the panel's one rule } build/read/<name>-<hash>
    tools/bib/vendor/idb-keyval-6.2.1/umd.js   idb-keyval 6.2.1 (Apache-2.0, LICENCE beside it), as published on npm

STYLE
 1. The version. Each calendar entry the build renders (not a thread's statement), on every page that shows it (the
    calendar, the reader, the Names, Threads and Places pages), carries `data-rv`, the first 8 hex digits of a SHA-1 of
    the words the pages show for it: its date (`date`, `when`, the dateline's words), its line as shown (its glossing
    runs dropped, cjk.drop), its note with the records behind "To check:" (footnotes.with_unread) and its "Places:"
    line, `r`, the polls' line, the gloss; the markup read as the page reads it (markup.plain: a link to another entry
    by the date it shows, a work by its short form, a link by its words), the spaces made one. Not the hidden tags,
    the claims' cuts, a link's address, the rubric (a page's own: "In Laos", the thread names) or the permalink's
    mark; and not the forms that differ from page to page (a work's first citation in full, a statute's, a name's
    characters: a thread's or a place's page has its own firsts, cjk.as_page), so that one entry has one version on
    every page. Computed from the entry, once a run, the same whatever page asks.
 2. The file. At the end of a build, build/read/marks-<hash>.json (named by its content's hash, as the day files are,
    lazydays.py) holds every calendar entry: `e`, [id, version] in the calendar's order; `c`, each anchored heading of
    the calendar's pages (a year y1961, a month 196104, a week, a day d1961-04-12, an intercalary day) as [first,
    count] in `e`, the entries under it by the pages' own headings (the rule of STYLE 4, the year's heading the whole
    year across its parts); `g`, the entries of each person's Names page ("nm:<key>"), each thread's page
    ("th:<slug>"), each place's page ("pl:<slug>"), as indexes in `e`. build/read/now.json names the current file;
    the script asks for it fresh at each load (a small file, revalidated) and keeps the big one as the browser caches
    it. A build of one page (`./bib build names`) keeps what it did not build from the last build's
    (.cache/readmarks.json): the calendar's order and headings, the other families' groups, the versions.
 3. Links that count: an index's link to a person (names_list), a thread (threads.html, a parent's subthreads, the
    calendar index's "All entries") or a place (threads.html's "Places") carries `data-rg="nm:<key>"`, `th:<slug>`,
    `pl:<slug>`; the calendar's contents (`.tocc`) link by `data-id` (a year, a month, a day), each a year's link too.
 4. In the browser (readmarks.js): the marks in IndexedDB (idb-keyval; database `bib-read`, store `marks`: an entry's
    id to the version read), `navigator.storage.persist()` asked once marks are first written; every call guarded:
    with storage blocked the page works, the marks lasting until it is closed, and the panel says so. An entry is
    marked read by being read: on the screen 2 seconds (six tenths of it, or half the screen), or scrolled past (out
    at the top after a second on the screen); nothing to click, no bulk marks. A read entry can be marked unread again:
    a pointer over it, a tap on it or the keys' focus in it brings a "Mark unread" button to its corner; the entry then
    stays unread for the rest of the page's visit. An entry read at another version is "Changed since read" above its
    rubric, and counted unread. Counts: beside every heading (h1-h6, a day's and an intercalary day's, `.day .dn`), the
    unread entries under it by the page's order (a heading holds what follows it to the next heading of its level or
    higher; a day's level its `data-h`, else 4; a year's heading, `.yh`, half a level above its months); a calendar
    heading the file knows takes the file's (a year across its parts); beside every counting link (STYLE 3); on a page
    with no entries of its own (an index), a heading holds the links under it. Unread: no mark, or a mark at another
    version. A count of none is not shown. One mark an entry, so a mark made on one page counts on all. Entries that
    arrive after the page loads (the reader's months) are taken in as they come. A count is a link to the first
    unread entry it counts, in its order (the owner, Dec. 16, 2026: "clicking the unread counts anywhere on any page
    should navigate to the first relevant unread entry"): the entry on this page under the heading; else, for a link
    to a person, a thread or a place, the entry on that page ('names-k.html#<key>~<id>', 'threads-cuba.html#t-<id>',
    a split page's forwarding taking it on; on an index, a heading's count by the link under it that holds the entry);
    else its permalink (e.html#<id>), which finds its calendar page. The
    link is made again as the count changes. The panel's count is such a link too. The count keeps its class and
    look, but takes the site's faint underline for links.
 5. The panel, "Read", in the visibility panel's markup and style (vispage.css; the CSS linked where the page has no
    panel of its own): the page's count ("Unread here: 1,204 of 3,310 entries; 12 changed."; on an index, the
    calendar's), "Export" (a file of the marks, read-marks-<date>.json) and "Import" (such a file: a mark taken where
    this browser has none, or where it is the entry's current version). After the visibility panel where the page has
    one (#vis), else after the page's title and its opening paragraphs.
"""
import hashlib
import html
import json
import os
import re

from . import store

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(store.ROOT, "build")
SUB = "read"
CACHE = os.path.join(store.ROOT, ".cache", "readmarks.json")
IDB = os.path.join(HERE, "vendor", "idb-keyval-6.2.1", "umd.js")
TAG = re.compile(r"<[^>]+>")
WS = re.compile(r"\s+")

HASH = {}                  # id -> version, every calendar entry rendered in this run (STYLE 1)
SCANS = []                 # (order, page html) of the calendar's pages, as written (STYLE 2)
GROUPS = {}                # family -> {key: [ids]}, the families built in this run
_C = {}


def reset():
    HASH.clear()
    SCANS.clear()
    GROUPS.clear()
    _C.clear()


def _plain(series, text, year):
    from . import build
    from .markup import plain
    return plain(build.year_qualified(series, str(text), year), lambda i: build.label_of(series, i))


def words(series, e):
    """The words the pages show for the entry (STYLE 1), one string."""
    from . import cjk, dateline, footnotes, placepages
    year = (e.get("date") or "")[:4] or None
    try:
        dl = dateline.parts(e)[1] or ""
    except Exception:              # noqa: BLE001: an entry the dateline cannot read has none
        dl = ""
    out = [str(e.get("date") or ""), str(e.get("when") or ""), dl]
    out += [_plain(series, cjk.drop(c), year) for c in store.as_list(e.get("c")) if isinstance(c, str)]
    for k in ("r", "polls_close"):
        if e.get(k):
            out.append(_plain(series, e[k], year))
    n = e.get("n")
    if n:
        out.append(_plain(series, footnotes.with_unread(series, e, n), year))
    try:
        out.append(TAG.sub("", placepages.line(e, series) or ""))
    except Exception:              # noqa: BLE001: no places line where the register cannot give one
        pass
    gl = e.get("gloss")
    if gl:
        gl = gl if isinstance(gl, dict) else {"text": gl}
        out += [_plain(series, g, year) for g in [gl.get("title") or ""] + store.as_list(gl.get("text"))]
    return WS.sub(" ", html.unescape("\x1f".join(out))).strip()


def version(series, e):
    """The entry's version (STYLE 1), once a run."""
    h = HASH.get(e["id"])
    if h is None:
        h = HASH[e["id"]] = hashlib.sha1(words(series, e).encode("utf-8")).hexdigest()[:8]
    return h


def group(family, key, ids):
    """A page's entries, for the index links that name it (STYLE 3)."""
    GROUPS.setdefault(family, {})[key] = list(dict.fromkeys(ids))


def member(family, key, eid):
    g = GROUPS.setdefault(family, {}).setdefault(key, [])
    if eid not in g:
        g.append(eid)


def scan(page, order):
    """A calendar page as written: its entries and headings, for the file (STYLE 2)."""
    SCANS.append((order, page))


def seal():
    """The calendar's pages scanned read for their entries and headings now, and let go: the file needs no more of
    them (build.run, once the calendar is written: the state a resumed build takes up, runstate.py)."""
    if SCANS and "heads" not in _C:
        _C["heads"] = headings([p for _, p in sorted(SCANS, key=lambda x: x[0])])
        SCANS.clear()


def carry():
    """What the file needs of the pages built so far (build.carry)."""
    return {"hash": dict(HASH), "groups": {f: dict(g) for f, g in GROUPS.items()}, "scans": list(SCANS),
            "heads": _C.get("heads"), "report": _C.get("report")}


def uncarry(c):
    HASH.update(c["hash"])
    GROUPS.update(c["groups"])
    SCANS.extend(c["scans"])
    for k in ("heads", "report"):
        if c.get(k) is not None:
            _C[k] = c[k]


HEAD = re.compile(r'<h([1-6])\b([^>]*)>|<div class="day(?: [^"]*)?"([^>]*)>|<li id="([^"]+)"[^>]*\sdata-rv="([0-9a-f]+)"')
ATTR_ID = re.compile(r'\sid="([^"]+)"')
ATTR_H = re.compile(r'\sdata-h="(\d)"')
YH = re.compile(r'\sclass="[^"]*\byh\b')


def headings(pages):
    """(order [(id, version)], {anchor: [first, count]}) over the calendar's pages in order, by STYLE 4's rule; the
    pages' own titles (h1) left out, so that a year's heading holds its year across its parts."""
    order, seen, ranges, stack = [], set(), {}, []

    def close(lv):
        while stack and stack[-1][0] >= lv:
            _, a, first = stack.pop()
            if a and len(order) > first:
                ranges.setdefault(a, [first, len(order) - first])
    for page in pages:
        for m in HEAD.finditer(page):
            if m.group(4):
                if m.group(4) not in seen:
                    seen.add(m.group(4))
                    order.append((m.group(4), m.group(5)))
                continue
            if m.group(1):
                lv = int(m.group(1))
                if lv == 1:
                    continue
                attrs = m.group(2)
                lv -= 0.5 if YH.search(attrs) else 0
            else:
                attrs = m.group(3)
                h = ATTR_H.search(attrs)
                lv = int(h.group(1)) if h else 4
            close(lv)
            a = ATTR_ID.search(attrs)
            stack.append((lv, a.group(1) if a else None, len(order)))
    close(-1)
    return order, ranges


def _load_cache():
    try:
        return json.load(open(CACHE, encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def write(out=None, series=None):
    """The file of every entry's version, the pointer to it, the cache (STYLE 2). Returns the paths written."""
    out = out or OUT
    if not (HASH or SCANS or GROUPS or "heads" in _C):
        return []
    cache = _load_cache()
    seal()
    if "heads" in _C:
        order, ranges = _C["heads"]
    else:
        order, ranges = [tuple(x) for x in cache.get("e") or []], cache.get("c") or {}
    hashes = dict(cache.get("h") or {})
    hashes.update({i: h for i, h in order if h})
    groups = dict(cache.get("g") or {})
    groups.update(GROUPS)
    if series is not None:               # every entry's, from the data (STYLE 1); a gone entry's dropped
        for l in series.lists.values():
            if l.kind == "calendar":
                for _, e in l.entries():
                    if "when" in e and not e["id"].startswith(f"{l.key}.thread."):
                        version(series, e)
        hashes = dict(HASH)
        groups = {f: {k: [i for i in ids if i in hashes] for k, ids in g.items()} for f, g in groups.items()}
    else:
        hashes.update(HASH)
    order = [(i, hashes.get(i, "")) for i, _ in order]     # a gone entry keeps its place, no version (the ranges)
    ids = [i for i, _ in order]
    have = set(ids)
    for f in sorted(groups):
        for k in groups[f]:
            for i in groups[f][k]:
                if i not in have and i in hashes:
                    have.add(i)
                    ids.append(i)
    for i in hashes:
        if i not in have:
            have.add(i)
            ids.append(i)
    ix = {i: n for n, i in enumerate(ids)}
    data = {"v": 1, "e": [[i, hashes.get(i, "")] for i in ids], "c": ranges,
            "g": {f"{f}:{k}": [ix[i] for i in groups[f][k] if i in ix] for f in sorted(groups) for k in sorted(groups[f])
                  if groups[f][k]}}
    text = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    name = f"marks-{hashlib.sha1(text.encode('utf-8')).hexdigest()[:10]}.json"
    d = os.path.join(out, SUB)
    os.makedirs(d, exist_ok=True)
    path = os.path.join(d, name)
    if not os.path.exists(path):
        store.atomic_write(path, text)
    for f in os.listdir(d):
        if re.fullmatch(r"marks-[0-9a-f]{10}\.json", f) and f != name:
            os.remove(os.path.join(d, f))
    now = os.path.join(d, "now.json")
    store.atomic_write(now, json.dumps({"marks": name}))
    os.makedirs(os.path.dirname(CACHE), exist_ok=True)
    store.atomic_write(CACHE, json.dumps({"e": [[i, hashes.get(i, "")] for i, _ in order], "c": ranges,
                                          "h": hashes, "g": groups}, ensure_ascii=False, separators=(",", ":")))
    _C["report"] = (len(data["e"]), len(ranges), {f: len(g) for f, g in groups.items()}, f"{SUB}/{name}")
    return [path, now]


def report():
    if "report" not in _C:
        return ""
    n, c, g, name = _C["report"]
    fams = ", ".join(f"{f} {k:,}" for f, k in sorted(g.items()))
    return f"read marks: {n:,} entries, {c:,} calendar headings, groups: {fams or 'none'}; {name}"


# ---------------------------------------------------------------- the assets (vispage.py, STYLE 7)

def _put(rel, data, out):
    path = os.path.join(out, rel)
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        tmp = f"{path}.{os.getpid()}.tmp"
        with open(tmp, "wb") as f:
            f.write(data)
        os.replace(tmp, path)
    return rel


def assets(out=None):
    """(css, idb-keyval, script): their paths from a page in build/, written once a build."""
    out = out or OUT
    key = ("assets", out)
    if key not in _C:
        got = []
        for src, stem in ((os.path.join(HERE, "readmarks.css"), "readmarks"), (IDB, "idb-keyval-6.2.1"),
                          (os.path.join(HERE, "readmarks.js"), "readmarks")):
            data = open(src, "rb").read()
            ext = src.rsplit(".", 1)[1]
            got.append(_put(f"{SUB}/{stem}-{hashlib.sha1(data).hexdigest()[:10]}.{ext}", data, out))
        _C[key] = tuple(got)
    return _C[key]


MARKS = ('data-rv="', 'data-rg="', 'class="tocc"')


def inject(page, out=None):
    """The assets linked from a page that shows entries or links that count (and the visibility panel's CSS, whose
    markup the panel "Read" takes, where the page has no panel of its own)."""
    if 'class="rd-css"' in page or "</body>" not in page or not any(m in page for m in MARKS):
        return page
    css, idb, js = assets(out)
    head = f'<link class="rd-css" rel="stylesheet" href="{css}">'
    if 'class="vis-css"' not in page:
        from . import vispage
        head = f'<link class="vis-css" rel="stylesheet" href="{vispage.assets()[0]}">\n' + head
    page = page.replace("</head>", head + "\n</head>", 1)
    return page.replace("</body>", f'<script src="{idb}"></script>\n<script src="{js}"></script>\n</body>', 1)
