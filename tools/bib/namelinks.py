"""Links from a person's name, as a source writes it, to the person's name entry (names-<letter>.html#<key>).

One person a name entry (tools/bib/lives.py, people): the names Part III, the Executive roster and the Congress
rosters write are each one person's. A name links only where it is one of those, exactly; where a source writes
the name otherwise (a calendar's 'Names:' surname, an election's candidate, a FRUS author, a work's author), the
caller finds the person first and passes one of the person's names.

STYLE: the links are muted (class "nm", templates: list.html, series.html, roster.css): the text keeps its color,
a faint underline shows the link. A name in the person's own entry is not linked (own=).
A calendar entry's 'Names:' link to a person whose name entry is split by years (pages.py, STYLE 6) opens the entry's
own place in his Life ('names-zhouenlai-1963-65.html#zhou-enlai~cal.1964-…'), on the page of the year the Life shows it
in; where his Life does not show the entry, the page of the entry's year (at_entry, from build.Linker.names_markup,
which every page that shows a calendar entry passes through).
"""
import html
import re

from . import lives as L
from . import pages


def index(series):
    """{name as written: (url, the person's name)} for everyone with a name entry."""
    def make():
        out = {}
        for p in L.everyone(series):
            url = pages.names_href(L.letter_of(p), L.key_of(p["name"]))
            for n in p["names"] | {p["name"]}:
                out.setdefault(n, (url, p["name"]))
        return out
    return L.cached("name-links", make)


def folded(series):
    """{name folded (no accents, case or punctuation): (url, the person's name)}, where the fold is one person's: a
    name a source writes without its diacritics ('Trinh Minh The') and another with them ('Trình Minh Thế')."""
    def make():
        out = {}
        for n, hit in index(series).items():
            out.setdefault(L.fold(n), set()).add(hit)
        return {k: next(iter(v)) for k, v in out.items() if len(v) == 1}
    return L.cached("name-links-folded", make)


def _hit(series, name):
    bare = re.sub(r"\s*\([^)]*\)\s*$", "", name).strip()
    return (index(series).get(bare) or index(series).get(name) or folded(series).get(L.fold(bare))
            or folded(series).get(L.fold(name)))


def url(series, name):
    """The name entry's address for a name as Part III or the rosters write it, or None."""
    hit = _hit(series, name)
    return (L.SITE + hit[0]) if hit else None


def person(series, name):
    """The name the person's entry is filed under, or None."""
    hit = _hit(series, name)
    return hit[1] if hit else None


def at_entry(series, url, e, linker=None):
    """A person's address (url) as the calendar entry e links it: where his name entry is split by years, the entry's
    place in his Life, or, where his Life does not show it, the page of its year; any other person's, unchanged."""
    if not e or not url:
        return url
    path, _, key = url.rpartition("#")
    years, shown = L.life_years(series, linker).get(key) or (None, None)
    here = f"{key}~{e.get('id')}"
    if not years or not pages.ENTRY_ANCHOR.match(here):      # not split; or no calendar entry (a thread's statement)
        return url
    i = pages.year_index(years, shown.get(e["id"]) or L.shown_year(e))
    if e["id"] not in shown:                                 # the page's top: his heading there
        here = f"{key}-y{years[i]['from']}" if i else key
    return f"{path[:path.rfind('/') + 1]}{years[i]['page']}.html#{here}"


def a(series, name, inner, own=None):
    """inner (html) linked to the person's name entry, muted; unchanged where the person has none or is `own`."""
    u = url(series, name)
    if not u or (own and person(series, name) == person(series, own)):
        return inner
    return f'<a class="nm" href="{u}">{inner}</a>'


def by_surname(series):
    """{folded surname: [person]} for everyone with a name entry."""
    def make():
        out = {}
        for p in L.cached("people", lambda: L.people(series)):
            out.setdefault(L.fold(p["sur"]), []).append(p)
        return out
    return L.cached("name-surnames", make)


def written(series, name):
    """The person a name written in running order names ('Theodore C. Sorensen', 'Lyndon B. Johnson'): the one
    person with an entry whose surname is its last word and whose given names agree with the rest. None for a bare
    surname, or where two persons fit."""
    name = name.strip()
    last = L.last_word(name)
    if not last or len(name.split()) < 2:
        return None
    hits = [p for p in by_surname(series).get(L.fold(last), []) if L.is_person(name, p["sur"], p["given"])]
    suf = re.search(r",?\s+(Jr\.?|Sr\.?|II|III|IV)$", name)       # a son with his suffix is never the man without it
    if suf:
        hits = [p for p in hits if re.search(r"\b" + re.escape(suf.group(1).rstrip(".")) + r"\b\.?", p["name"])]
    return hits[0]["name"] if len(hits) == 1 else None


def author_split(series, c, own=None):
    """(html of the citation's authors, each linked to his name entry, the rest of the citation) where any links;
    (None, c) otherwise. Not the person whose entry it is (own), not an author with no entry."""
    a = L.author_of(c)
    if not a or not c.startswith(a):
        return None, c
    out, linked = [], False
    for part in re.split(r"( & | and )", a):
        p = written(series, part) if part not in (" & ", " and ") else None
        if p and not (own and p == person(series, own)):
            out.append(f'<a class="nm" href="{url(series, p)}">{html.escape(part)}</a>')
            linked = True
        else:
            out.append(html.escape(part))
    return ("".join(out), c[len(a):]) if linked else (None, c)


def frus_sender(series, key):
    """The name entry's address for the sender of a FRUS document ('frus:frus1961-63v05/d110'), from the index of the
    documents each person sent (sources/frus-names, tools/lives/frus_names.py); or None."""
    def make():
        import glob
        import json
        import os
        out = {}
        for f in glob.glob(os.path.join(L.store.ROOT, "sources", "frus-names", "[A-Z].json")):
            for pk, vols in json.load(open(f, encoding="utf-8")).items():
                for vol, v in vols.items():
                    for row in v.get("sent") or []:
                        out.setdefault((vol, str(row[0])), set()).add(pk)
        return out
    m = re.match(r"frus:([^/]+)/d?(\w+)$", key or "")
    if not m:
        return None
    pks = L.cached("frus-senders", make).get((m.group(1), m.group(2))) or set()
    by_key = L.cached("name-keys", lambda: {L.key_of(p["name"]): p["name"] for p in L.everyone(series)})
    alias = L._CACHE.get("frus-alias", {})       # forms joined in one entry (lives.frus_groups): one sender
    whos = {by_key.get(alias.get(k, k)) for k in pks}
    if len(whos) != 1:
        return None
    who = next(iter(whos))
    return url(series, who) if who else None


CSS = ("a.nm{color:inherit;text-decoration:underline;text-decoration-color:color-mix(in srgb,var(--muted) 40%,"
       "transparent);text-decoration-thickness:1px;text-underline-offset:.2em}"
       "a.nm:hover{text-decoration-color:var(--accent,currentColor)}")
