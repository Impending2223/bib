"""The Places pages (the owner, Nov. 26, 2026: "it's hard to follow any given national thread anywhere outside the
United States and China, and hard to follow any subnational or local thread anywhere"; ruling 66, the default taken;
notes/proposals/place-pages.md): a page for each nation, each U.S. State, each Chinese province of 1966 and each city
of CITY_MIN entries or more, built on every build from the entries' `place:`, their tags and the visibility register.
Nothing is stored: no entry is re-read or re-threaded for them.

    ./bib build places       build/places-<slug>.html, a page a place (and its parts); threads.html, whose section
                             "Places" lists them (threads.py, STYLE 7)

STYLE
 1. Which places have a page. A nation: each polity of sources/polities.yaml that is no organization (`org`) and
    stands for itself (FOLD: the National Liberation Front's entries go on both North and South Vietnam's pages, the owner, Nov. 26, 2026; the Pathet
    Lao, a polity of its own in the register, is Laos's here, since its acts are in Laos), with an entry. A State:
    each gazetteer row `kind: state` (the fifty), with an entry. A province: each provincial unit of the PRC as of
    1966 on the map of China (sources/china/units.json: the provinces, autonomous regions and the two
    municipalities), with an entry. A city: each other row of the gazetteer that is no province of China, with
    CITY_MIN entries or more; a city whose key is a nation's or a province's (Singapore; Peking and Shanghai, the
    municipalities) has that page alone.
 2. Which entries a page holds (every calendar entry with a `when`, a subentry too):
    a nation's: those that took place there (a `place:` key whose gazetteer row is `in` the nation, or has a State's
    `st` for the United States) and those that concern it (the visibility register's address, vis.address: the
    polities of the entry's name, place, State, city, province and `polity:` tags; and the nations its line names
    and the nations of the places it names, its `a:` tags, STYLE 11). A thread's nations are not taken (the owner,
    Dec. 16, 2026, of the "Places:" line: "A number of them seem to be backfilled from the thread nations"). Each
    line marked which in its rubric, before the threads: "In Laos" (the place field), "About Laos" (MARK).
    a State's: those that took place in it (a `place:` row whose `st` is the State's) and those tagged for it: its
    `state:` tag (its postal code, or its gazetteer key), or the `city:` or `place:` tag of a place in it.
    a province's: those that took place in it (a `place:` key the map of China puts in the province: cnmap.placed's
    points and units), those tagged `province:<the unit>`, and those whose line (`c`) names it, in Pinyin or in
    characters (named_provinces; the owner, Nov. 27, 2026: the provinces the entries name had no "Places:" link; the
    municipalities, Peking and Shanghai, by place only, since a line's "Peking" is the city).
    a city's: those whose `place:` is the city (a key or an alias of its row) or that carry its `city:` or `place:`
    tag.
 3. The page is a thread's page (threads.py): the same template and styles, the same day headings, year and month
    headings, the same entries rendered by the calendar's renderer, the same anchors (`t-<id>`, `t-d<date>`: threads
    STYLE 3), the same parts' bar, seam and forwarding, the same map at the head where the place lies on one of the
    two maps (maps.py; the place's own placed entries alone, MAP). What differs: no statement (a place has none);
    the head's line says what the page holds and why; a nation's rubric carries its mark.
 4. The budget (pages.py): a place's page over budget is in parts by date as a thread's is (threads.plan_parts, the
    same budget and fill), its own page then the index; pages.yaml `places:` holds a plan once `./bib pages --plan`
    has written it, so that the parts keep their names. A place with no plan yet whose page comes out over budget is
    planned at the build from its own entries' sizes (pages._thread_sizes), so no page is ever written over budget.
 5. The index: threads.html, after the threads, a section "Places" (h2#places): the nations, the States, the
    provinces, the cities, each a list in the threads' own markup (ol.e.thx), by name, each with its count and, for a
    split page, its parts by span.
 6. The dateline (the owner, Nov. 26, 2026, 9:19 p.m.; ruling 67): a place in an entry's dateline that has a page of
    its own links to it, in the one style of the calendar's links within the site (templates/list.html, the rule for
    `:where(main) a`: the text's own colour, a faint solid underline, darker on hover). No new style; the dateline is
    no longer than it was. A tap on the link follows it, though the rubric beside it is cut short (dateline.py,
    SCRIPT). The clock's city, given where the entry has no place, is not linked: it is not a place of record.
 7. "Places:" (the same ruling; China's provinces each a group with their cities, a semicolon after it, "Mainland China"
    at the end of the last: the owner, Dec. 29, 2026, "Suzhou, Wuxi, Jiangsu; Jingdezhen, Jiangxi; Shanghai; Hangzhou,
    Jinhua, Zhejiang, Mainland China"; PAIRED): in every calendar entry's citation block, just before "Names:" (else at its end), a
    sentence written by the build, never stored: the cities, provinces, States and nations with a page that the
    entry took place in or concerns (STYLE 2), in bundles, a nation's each, the smallest first, a semicolon between
    (the owner, Dec. 16, 2026: "Albany, Buffalo, New York City, New York, United States; Vienna, Austria"): in a
    bundle each region (a State, a province, a region: STYLE 12) after its cities, then the cities of no region
    listed, then the nation; each tier by name; the bundles of the nations the entry took place in first, then as the
    register lists them (_bundles). Each linked to its page as the names are; a place with no page in plain text.
    A city that bears a State's name in the line is "New York City"; a town's State's abbreviation goes where its
    State follows in the bundle ("Hyannis, Massachusetts": _bare). Some go by a short name there, their pages
    keeping the full one (LINE_NAME; the owner, Nov. 27, 2026): South Vietnam, North Vietnam, South Korea, North
    Korea; Mainland for China and Taiwan for the Republic of China, Egypt for the United Arab Republic (the owner,
    Dec. 16, 2026: "Just the places line"); and D.C. for Washington, which the line sorts among the States, the
    federal district being of their rank (LINE_AS; the owner, Nov. 27: "Shouldn't it be 'D.C., Washington' by the
    logic of the alphabetical sort?"). A place of the United Kingdom is listed by its part, the gazetteer row's
    `part` (Great Britain, Northern Ireland, a territory abroad), in place of "United Kingdom" and linked to its page,
    but for Great Britain in the British state's external affairs, which are the United Kingdom's (_uk_abroad; the
    owner, Dec. 29, 2026);
    a part that is itself a place listed (Hong Kong) is not written twice (the owner, the same day: "For now, just
    'Hong Kong' seems best").
 8. The place tags held to the entry (the owner, Nov. 26, 2026, 9:36 p.m.: "What would minimize error at least
    cost?"; ruling 67; notes/proposals/place-pages.md, "The States' tags"), in `./bib check` (check.entry_problems):
    an error, a tag that names nothing (tag_errors): `state:` not a postal code of the States or D.C. in lower case
    (sources.STATES), `polity:` not in sources/polities.yaml. A warning, a tag nothing else in the calendar entry
    supports (tag_findings; `ok:<rule>` on the entry where it is right): [polity-tag], a nation's tag (not an
    organization's) none of whose nations (FOLD both ways) the entry's place, its people (their register rows, private
    persons too), its threads, its other place tags, its `vis:` rulings or the gazetteer places its line names give,
    and whose name, adjective, capital or code (nation_words, NATION_WORDS) its line does not write; [state-tag], on an
    entry placed outside the State (in another State, D.C. or abroad), a State tag that no thread of the State (a
    thread or an ancestor whose slug is the State's), no city or place tag in it, no gazetteer place in it that the
    line names and no word of the line for it (state_words: its name, its Bluebook abbreviation) supports; [city-tag],
    on an entry placed only at other places, in another State or nation, a city tag whose city the line does not name.
    An entry with no place is never warned on its State or city tags. The line's words are the narrowing: without
    them the polity rule raised 2,883 warnings over the calendar, most of them right (the countries of a delegation
    Zhou receives, named in the line, their people untagged); the State and city rules, 266 and 68, most of them acts
    in Washington or at a convention about a State or a city the line names.
 9. What a place tag names (tag_name), for `./bib patch-check` (patchcheck.py, STYLE 15): a polity's register name, a
    State's name, a city's or place's gazetteer name, a province's on either map.
10. A nation's old id (ruling 67: the nations' tags moved to ISO 3166-1's codes of 1974, the old names kept as
    aliases, sources/polities.yaml `aliases`; tools/places/recode.py made the change): read as its polity wherever a
    tag or a row names it (vis.canon; a patch's `polity:cuba` is `polity:cu`), its words still support its tag
    (nation_words), a city that bears it is still the nation's (Singapore: STYLE 1), and its page's old address
    (`places-cuba.html`) is a page that forwards to the new one (`places-cu.html`), the anchor kept (moved). So too a city's whose row was folded into
    another's (MERGED: New York's two rows made one, Dec. 22, 2026).
11. The places a line names (ruling 88; the owner, Dec. 16, 2026: "A separate hidden tag"): the entry's `a:place:`
    and `a:polity:` tags, which tools/places/about.py writes from its `c` (tools/bib/about.py, its STYLE: the
    gazetteer's places and the nations a line names, the exempt names left to an eye); each a place the entry
    concerns, beside its place field and its tags, with no cap. The build reads the tags, not the line: an entry
    merged since the script last ran has none until it runs again. named_places, the line's gazetteer places, is kept
    for the scripts that read lines. A place with no page of its own (a city of fewer than CITY_MIN entries, a
    province of Vietnam, a region) is written in the "Places:" sentence as plain text in its tier (STYLE 7;
    _no_page), whether the line, the place field or a tag gives it.
12. Regions (the owner, Dec. 16, 2026). A place's region (regions_of): its province of China (the map's
    unit), its gazetteer `region:` (a Land, a Bezirk, a State of India, Viet Bac: places.py, STYLE 7) and that region's
    own ("Lemont, Downers Grove Township, DuPage County, Illinois": the owner, Dec. 31, 2026), its province
    of Vietnam (the map of Indochina's, where it is no city of that name). A region is of the province tier, and is in
    the entry beside its place.
13. Dated parents (T1; the owner, Dec. 20-21, 2026: "places inherit the "place:" tags of their de facto sovereigns"):
    the spans of sources/polities.yaml, under `places:` (parents.py), read for the entry's date, wherever a nation or
    a gazetteer row is taken (_row_polities, _with_parents): the entry is on the page of each parent, and of each
    parent's parent, as it is on the place's own ("In the United Kingdom" for an act at Nairobi in 1960). A place's
    own row comes first, then its region's, then its gazetteer row's `in`; a row `in` a nation and that nation's
    parent of some years (Damascus, Syria and Egypt) is the nation's alone outside them. In the line a place stands
    under its parent, however many there are between ("Salisbury, Southern Rhodesia, Rhodesia and Nyasaland, United
    Kingdom": _parent, _bundles); a nation under another has a bundle of its own, its parents after it, and the
    parent's own places another (the owner, Dec. 21, 2026: "Nairobi, Kenya, United Kingdom; London, United Kingdom");
    a place on its own heads a bundle; one contested heads its own where it is itself a contestant ("Algiers, Algeria;
    France"), else stands under the first, each other contestant a bundle of its own, right after it where nothing
    else in the line is the contestant's. The federations (parents.federations) have pages as the nations have. A nation's name in the line and in the
    rubrics is its name on the entry's date ("Tanganyika": line_name), its page titled by the last, the head giving
    the earlier. The visibility register is not touched (parents.py, STYLE 1).
"""
import datetime
import html
import json
import os
import re

from . import store

PREFIX = "t-"                    # the anchors of a thread's page (threads STYLE 3): the place pages are thread pages
PAGE = "places-"
MONTH = ["Jan.", "Feb.", "Mar.", "Apr.", "May", "June", "July", "Aug.", "Sept.", "Oct.", "Nov.", "Dec."]
CITY_MIN = 50                    # a city with this many entries or more has a page (ruling 66)
FOLD = {"nlf": ("drv", "rvn"), "pathet-lao": ("la",)}   # a polity on others' pages (STYLE 1)
KINDS = [("nation", "Nations"), ("state", "States"), ("province", "Provinces of China, 1966"), ("city", "Cities")]
_C = {}


def esc(t):
    return html.escape(str(t), quote=True)


def page_of(slug):
    return f"{PAGE}{slug}"


def reset():
    _C.clear()


# ---------------------------------------------------------------- what each entry is in (STYLE 2)

def _cal(series):
    return next((l for l in series.lists.values() if l.kind == "calendar"), None)


def _fold(p):
    """The pages a polity's entries go on: its own, or those FOLD names (an old id read as its polity's: ruling 67)."""
    from . import vis
    p = vis.canon(p)
    return FOLD.get(p, (p,))


def nations():
    """{polity id: name}: the polities that are nations (STYLE 1), in the register's order."""
    from . import vis
    out = {}
    for k, v in vis.polities()["polities"].items():
        if (v or {}).get("org") or (v or {}).get("folded") or k in FOLD:
            continue
        out[k] = short_name((v or {}).get("name") or k)
    return out


LINE_NAME = {                           # the "Places:" line's short names (the owner, Nov. 27, 2026), pages keeping theirs
    ("nation", "rvn"): "South Vietnam", ("nation", "drv"): "North Vietnam",
    ("nation", "rok"): "South Korea", ("nation", "dprk"): "North Korea",
    ("nation", "de"): "West Germany", ("nation", "ddr"): "East Germany",   # the owner, Nov. 28, 2026: "Shouldn't its short title be West Germany?"
    ("city", "washington"): "D.C.",
    ("nation", "prc"): "Mainland China", ("nation", "roc"): "Taiwan",     # the owner, Dec. 16, 2026: "Just the places line"; "Mainland China", Dec. 19
    ("nation", "uar"): "Egypt",                                            # the owner, the same day
}


def short_name(name):
    """A polity's name without its gloss: "China (the People's Republic)" -> "China"; a parenthesis that tells one
    from another kept ("Congo (Brazzaville)", "United Arab Republic (Egypt)")."""
    return re.sub(r"\s*\(the .*\)\s*$", "", str(name)).strip() or str(name)


THE = re.compile(r"^(United |Soviet |Republic |Democratic |German |Dominican |Central African |Congo\b|Netherlands$|"
                 r"Philippines$|Ivory Coast$|Vatican$|West Indies$)")


def in_words(pl):
    """A place's name as it reads after "in" or "about": "the United States", "the Congo"; "Laos", "Alabama"."""
    n = pl["name"]
    return f"the {n}" if pl["kind"] == "nation" and THE.match(n) else n


_STATES = {}


def states():
    """{postal code: gazetteer row}: the States (gazetteer rows `kind: state`)."""
    from . import places
    rows, _ = places._load()
    if _STATES.get("of") is not rows:                # once a reading of the gazetteer: every entry asks
        _STATES.update(of=rows, by={str(r["st"]).upper(): r for r in rows if r.get("kind") == "state" and r.get("st")})
    return _STATES["by"]


def provinces():
    """{unit id: name}: the PRC's provincial units of 1966 on the map of China (cnmap.units)."""
    from . import cnmap
    return {u["id"]: u["name"] for u in cnmap.units().values() if u.get("c") == "prc"}


def _row_polities(row, date=None):
    """A gazetteer row's nations: its `in`, folded; a U.S. place (`st`) the United States's. On a date, by the dated
    parents (STYLE 13): the row's own, else its region's, else its `in`'s, with each parent's parents."""
    if row.get("st"):
        return ["us"]
    ps = [q for p in store.as_list(row.get("in")) if p and p != "?" for q in _fold(str(p))]
    if not date:
        return ps
    from . import parents
    for k in (row.get("key"), region_of(row, date)):
        if k and parents.spans(k):
            return _with_parents(parents.of(k, date) or [], date)
    ps = [p for p in ps if not any(p in parents.ever(o) and p not in (parents.of(o, date) or []) for o in ps if o != p)]
    return _with_parents(ps, date)


def _with_parents(ps, date):
    """Nations, each followed by its parents on a date and theirs (STYLE 13), each once."""
    from . import parents
    out, todo = [], [str(p) for p in ps]
    while todo:
        p = todo.pop(0)
        if p not in out:
            out.append(p)
            todo = (parents.of(p, date) or []) + todo
    return out


def tag_row(tag):
    """The gazetteer row a `city:` or `place:` tag names, or None."""
    from . import places
    ns, _, k = str(tag).partition(":")
    return places.get(k) if ns in ("city", "place") and k else None


NAMED_SKIP = {"peking", "shanghai"}       # municipalities: a line's "Peking" is the city, its place's business


def _province_patterns():
    """[(unit id, compiled pattern)]: each PRC province's and region's name of 1966 as the calendar writes it (the
    map's name, in Pinyin) and in characters (its `made_of` name less 省 or 自治区), the municipalities left out."""
    from . import cnmap
    out = []
    for u in cnmap.units().values():
        if u.get("c") != "prc" or u["id"] in NAMED_SKIP:
            continue
        names = [u["name"]] + [re.sub(r"(省|维吾尔自治区|回族自治区|壮族自治区|自治区)$", "", str(m))
                                for m in (u.get("made_of") or [])]
        alts = "|".join(re.escape(n) for n in names if n)
        out.append((u["id"], re.compile(rf"(?<![A-Za-z])(?:{alts})(?![A-Za-z])")))
    return out


_PATS = None


def named_provinces(text):
    """The PRC provinces and regions a line names (STYLE 2): an entry that names Hebei is about Hebei, wherever it
    took place."""
    global _PATS
    from . import cnmap
    key = tuple(sorted(cnmap.units()))
    if _PATS is None or _PATS[0] != key:                # the map's units, read once while they stay the same
        _PATS = (key, _province_patterns())
    return {pid for pid, pat in _PATS[1] if pat.search(text)}


# The gazetteer's names that are also the names of people the calendar tags (STYLE 11; ruling 88): the `name:` tags'
# surnames and given names held against the gazetteer's names on Nov. 28, 2026, and read by eye. A line's "Scranton"
# is the governor, its "Eugene" McCarthy. An entry about one of these places needs a stored `city:` tag.
NAMED_PEOPLE = {
    "Washington", "Scranton", "Lincoln", "Cleveland", "Houston", "Montgomery", "Lawrence", "Gary", "Eugene",
    "Clifton", "Manchester", "Salisbury", "Whiting", "Laurel", "Charlotte", "Sydney", "Richmond", "Quincy",
}
NAMED_MIN = 4                           # a shorter name is left out (STYLE 11)
_NAMED = {}


def _named_index():
    """(pattern, {name: gazetteer key}): every gazetteer name (a row's `name`, its dated `names`, its aliases of more
    than three letters as words) of four letters or more, no State's (a row `kind: state`), no name in NAMED_PEOPLE,
    the longest first; built once, and again when the gazetteer changes (places.GEN,
    a patch's own rows: fields._place_index)."""
    from . import fields, places
    gen = (places.GEN, tuple(sorted(places.PENDING)), id(places._load()[0]))
    if _NAMED.get("gen") != gen:
        rows, idx = places._load()
        names = {}
        for r in list(rows) + [r for k, r in places.PENDING.items() if k not in idx and r.get("key")]:
            if r.get("kind") == "state":
                continue
            forms = [r.get("name")] + [n.get("name") for n in store.as_list(r.get("names")) if isinstance(n, dict)]
            forms += [fields._alias_words(a) for a in store.as_list(r.get("aliases")) if len(str(a)) > 3]
            for f in forms:
                f = re.sub(r"^the ", "", str(f or "")).strip()
                if len(f) < NAMED_MIN or f in NAMED_PEOPLE:
                    continue
                names.setdefault(f, r["key"])
        alts = "|".join(re.escape(a) for a in sorted(names, key=len, reverse=True))
        rx = re.compile(rf"(?<![\w-])(?:{alts})(?![\w-])") if names else None
        _NAMED.update(gen=gen, rx=rx, of=names)
    return _NAMED["rx"], _NAMED["of"]


def named_places(text):
    """[(name, gazetteer key)]: the gazetteer places a line names (STYLE 11), each once, in the order met: whole
    words, case kept, a hyphenated word whole ("Winston-Salem" is not Salem), the longest name first ("West Berlin"
    is not also Berlin); a title's words (italics) and links' addresses are not read."""
    from . import fields
    rx, of = _named_index()
    if rx is None or not text:
        return []
    s = re.sub(r"\*[^*\n]+\*", " ", fields._strip_markup(str(text)))
    out, seen = [], set()
    for m in rx.finditer(s):
        k = of[m.group(0)]
        if k not in seen:
            seen.add(k)
            out.append((m.group(0), k))
    return out


def where(series, lst, e):
    """What an entry is in (STYLE 2): {"there": {kind: set of slugs}, "tagged": {kind: set of slugs}}, kind one of
    nation, state, province, city; a nation's "tagged" its concern by the register and the line's `a:` tags. The
    province tier holds the regions too (STYLE 12)."""
    from . import cnmap, places, vis
    there = {k: set() for k, _ in KINDS}
    tagged = {k: set() for k, _ in KINDS}
    codes = states()
    ST = {c.lower(): c for c in codes}
    st_keys = {str(r["key"]): c for c, r in codes.items()}
    prov = provinces()
    G = cnmap.gazetteer()
    date = vis.iso(e.get("date")) or "1960-01-01"

    def put(into, r, city=True):
        """A row's place, State and region into one side (there or tagged)."""
        if str(r.get("st") or "").upper() in codes:
            into["state"].add(str(r["st"]).upper())
        into["province"] |= regions_of(r, date, prov, G)
        if r.get("kind") == "region":
            into["province"].add(str(r["key"]))
        elif city and r.get("kind") != "state":
            into["city"].add(r["key"])

    for k in places.keys(e):
        r = places.get(k)
        if r is None:
            continue
        there["nation"] |= set(_row_polities(r, date))
        put(there, r)
    named, named_nations = set(), set()                          # the places the line names (STYLE 11): its a: tags
    for g in e.get("tags") or []:
        g = str(g)
        ns, _, k = g.partition(":")
        if ns == "state":
            c = ST.get(k) or st_keys.get(k)
            if c:
                tagged["state"].add(c)
        elif ns in ("city", "place"):
            r = tag_row(g)
            if r is not None:
                put(tagged, r)
        elif ns == "province" and (k in prov or k in _vn_units()):   # a province of Vietnam has no page (STYLE 7)
            tagged["province"].add(k)
        elif g.startswith(("a:place:", "i:place:")):          # named, or implied or addressed (about.py, STYLE 6)
            r = places.get(g[8:])
            if r is None:
                continue
            named_nations |= set(_row_polities(r, date))
            p = G.get(r["key"])
            if p and p.get("area") and p.get("unit") in prov:  # a province named as a place: the province
                tagged["province"].add(p["unit"])
                continue
            put(tagged, r, city=False)
            if r.get("kind") not in ("state", "region"):
                named.add(r["key"])
        elif g.startswith(("a:polity:", "i:polity:")):
            named_nations |= set(_with_parents(_fold(g[9:]), date))
    tagged["city"] |= named
    held = []                       # the city and place tags whose nations a date changes: by the date, not the register
    for g in e.get("tags") or []:
        r = tag_row(g)
        if r is not None and _row_polities(r, date) != _row_polities(r):
            held.append(g)
            named_nations |= set(_row_polities(r, date))
    seen = dict(e, tags=[g for g in e["tags"] if g not in held]) if held else e
    addr, _, _, basis = vis.address(lst, seen, None, date)
    if basis == "thread":           # a thread's nations are no place of the entry's (the owner, Dec. 16, 2026: "A
        addr = []                   # number of them seem to be backfilled from the thread nations"); what
        #                         it concerns by its thread is an `a:` tag (about.py, STYLE 9)
    tagged["nation"] = {q for p in addr if not vis.is_org(p) for q in _with_parents(_fold(p), date)} | named_nations
    return {"there": there, "tagged": tagged, "named": named}


def region_of(r, date=None):
    """A gazetteer row's region (its `region:`: a key, or a list of {key, from, until}, ISO dates, either open), the
    region's gazetteer key on that date, or None (STYLE 12)."""
    v = r.get("region")
    if not v:
        return None
    if not isinstance(v, list):
        return str(v)
    d = str(date or "")[:10]
    for x in v:
        if isinstance(x, dict) and (not d or ((not x.get("from") or d >= str(x["from"]))
                                              and (not x.get("until") or d <= str(x["until"])))):
            return str(x.get("key"))
    return None


def regions_of(r, date, prov=None, G=None):
    """The province-tier places a row lies in (STYLE 12): its province of China (the map's unit; a province's own row,
    the province), its region (region_of), its province of Vietnam (the map of Indochina's unit, where it is no city of
    the same name)."""
    from . import cnmap, vnmap
    prov = provinces() if prov is None else prov
    G = cnmap.gazetteer() if G is None else G
    out = set()
    p = G.get(r["key"])
    if p and p.get("unit") in prov:
        out.add(p["unit"])
    from . import places
    rg = region_of(r, date)
    while rg and rg not in out:                  # a township, its county
        out.add(rg)
        rg = region_of(places.get(rg) or {}, date)
    v = vnmap.gazetteer().get(r["key"])
    vu = _vn_units()
    if v and v.get("province") in vu and v["province"] != r["key"] and \
            store.fold(vu[v["province"]]) != store.fold(str(r.get("name") or "")):
        out.add(v["province"])
    return out


def _vn_units():
    """{unit id: name}: the provinces of Vietnam of 1966 on the map of Indochina (vnmap.units), which have no page."""
    if "vn-units" not in _C:
        from . import vnmap
        _C["vn-units"] = {k: str(u.get("name") or k) for k, u in vnmap.units().items()}
    return _C["vn-units"]


def gather(series):
    """{(kind, slug): {"name", "kind", "slug", "ents": [entries in the calendar's order], "there": set of ids}} for
    every place with a page (STYLE 1, 2), and the order of the index: nations as the register lists them, the rest
    by name."""
    key = id(series)
    if _C.get("key") == key:
        return _C["got"]
    from . import chron, places, vis
    lst = _cal(series)
    got = {}
    if lst is None:
        return got
    from . import parents
    N, S, P = {**nations(), **parents.federations()}, states(), provinces()
    names = {"nation": N, "state": {c: r["name"] for c, r in S.items()}, "province": P}
    acc, each = {}, {}
    from . import par
    ents = [e for _, e in lst.entries() if "when" in e]
    for e in ents[:1]:                       # what they all read, made before the workers start (par.py)
        where(series, lst, e)
    for e, w in zip(ents, par.spread(lambda e: where(series, lst, e), ents, 500)):
        each[e["id"]] = w
        for kind, _ in KINDS:
            for slug in w["there"][kind] | w["tagged"][kind]:
                a = acc.setdefault((kind, slug), [[], set()])
                a[0].append(e)
                if slug in w["there"][kind]:
                    a[1].add(e["id"])
    taken = set(N) | set(P) | {a for a, p in vis.aliases().items() if p in N}   # Singapore by its old id too
    for (kind, slug), (ents, there) in acc.items():
        if kind == "city":
            r = places.get(slug)
            if r is None or len(ents) < CITY_MIN or slug in taken or r.get("kind") == "state":
                continue
            if slug in P or (cnmap_area(slug)):
                continue
            name = places.name_on(r, None)
        elif slug not in names[kind]:
            continue
        else:
            name = names[kind][slug]
        page = page_slug(kind, slug)
        got[(kind, slug)] = {"kind": kind, "slug": slug, "page": page_of(page), "name": name,
                             "ents": chron.sort(lst, ents), "there": there}
    order = {k: i for i, k in enumerate(N)}
    got = dict(sorted(got.items(), key=lambda kv: ([k for k, _ in KINDS].index(kv[0][0]),
                                                   order.get(kv[0][1], 0) if kv[0][0] == "nation" else 0,
                                                   store.fold(kv[1]["name"]).lower())))
    _C.update(key=key, got=got, each=each)
    return got


def cnmap_area(key):
    """A gazetteer key the map of China takes as a unit, not a point (a province named as a place)."""
    from . import cnmap
    p = cnmap.gazetteer().get(key)
    return bool(p and p.get("area"))


def page_slug(kind, slug):
    """A place's page's name after `places-`: a nation's polity id, a State's gazetteer key (alabama,
    new-york-state), a province's unit id, a city's gazetteer key."""
    if kind == "state":
        return str(states()[slug]["key"])
    return str(slug)


# ---------------------------------------------------------------- the pages (STYLE 3, 4)

def parts(page):
    """A place's parts where the plan splits it (pages.yaml `places:`; else as an earlier build divided it, kept in
    .cache: STYLE 4), else None: [{page, from, label}]."""
    from . import pages
    slug = page[len(PAGE):]
    if "planned" not in _C:                      # read once a run
        _C["planned"] = pages.planned("places")
    ps = (pages.conf().get("places") or {}).get(slug) or _C["planned"].get(slug)
    return [dict(p) for p in ps] if ps else None


def _mark(pl):
    """A nation's rubric's mark (STYLE 2): "In Laos" where the entry took place there, else "About Laos"."""
    if pl["kind"] != "nation":
        return None
    there = pl["there"]

    def mark(e):
        name = esc(in_words(dict(pl, name=_dated(pl["slug"], e.get("date")) or pl["name"])))
        return f"In {name}" if e["id"] in there else f"About {name}"
    return mark


def _dated(slug, date):
    """A place's name on a date by its spans (STYLE 13; parents.name), or None where they give none."""
    from . import parents, vis
    return parents.name(slug, vis.iso(date) or date)


def line_name(pl, date=None):
    """A place's name in the "Places:" line: its name of the date (STYLE 13), its short name there (LINE_NAME), or
    its page's."""
    return (pl["kind"] != "state" and _dated(pl["slug"], date)) or LINE_NAME.get((pl["kind"], pl["slug"]), pl["name"])


def _once(pl):
    """The head's sentence on a nation's earlier names (STYLE 13): "Named Tanganyika to Apr. 25, 1964.", or ""."""
    from . import parents
    ns = parents.names(pl["slug"]) if pl["kind"] == "nation" else []
    out = []
    for (_, n), (d, _) in zip(ns, ns[1:]):
        to = datetime.date.fromisoformat(str(d)) - datetime.timedelta(days=1)
        out.append(f"{esc(n)} to {MONTH[to.month - 1]} {to.day}, {to.year}")
    return f" Named {'; '.join(out)}." if out else ""


def _map(pl):
    """The map a place's page carries (STYLE 3): China's for China, the Republic of China, a province and a place on
    it; Indochina's for the two Vietnams, Laos and Cambodia and a place on it; else None."""
    from . import cnmap, vnmap
    k, s = pl["kind"], pl["slug"]
    if k == "province" or (k == "nation" and s in ("prc", "roc")):
        return cnmap
    if k == "nation" and s in ("rvn", "drv", "la", "kh"):
        return vnmap
    if k == "city":
        p = cnmap.gazetteer().get(s)
        if p and p.get("lat") is not None:
            return cnmap
        if s in vnmap.gazetteer():
            return vnmap
    return None


def figure(series, pl, ents, lo, hi):
    from . import maps
    m = _map(pl)
    if m is None or not m.ready():
        return ""
    return maps.figure(series, m, lo, hi, here=PREFIX, ids={e["id"] for e in ents})


def _what(pl, n, whole, n_there):
    """The head's line (STYLE 3): what the page holds and why."""
    name, k = esc(in_words(pl)), pl["kind"]
    here = "" if whole else " here"
    if k == "nation":
        why = (f"those that took place in {name}, marked <i>In {name}</i>, and those that concern it by its people, "
               f"its tags or the places its line names, marked <i>About {name}</i>")
        if whole:
            why = (f"{n_there:,} that took place in {name}, marked <i>In {name}</i>, and {n - n_there:,} that concern "
                   f"it by its people, its tags or the places its line names, marked <i>About {name}</i>")
    elif k == "state":
        why = f"those that took place in {name} and those that carry its tag or the tag of a city in it"
    elif k == "province":
        why = f"those that took place in {name}, the province as it was in 1966"
    else:
        why = f"those that took place in {name} and those that carry its tag"
    return f"{_n(n)}{here}, in the calendar's order: {why}. Each as the calendar gives it; its □ leads to it there.{_once(pl)}"


def _n(n):
    return f"{n:,} {'entry' if n == 1 else 'entries'}"


def _head(pl, n, whole, n_there):
    links = ['<a href="threads.html#places">All places</a>']
    return [f'<p class="logic">{_what(pl, n, whole, n_there)} ' + ". ".join(links) + ".</p>"]


def title(pl, part=None):
    return f"Places: {pl['name']}" + (f", {part['label']}" if part else "")


def place_page(series, linker, template, pl, ents, part=None, ps=None):
    """One page: the place's (part None), or a part of it (ps the parts, part its index): a thread's page (threads.py,
    thread_page), its head the place's."""
    from . import build, calsplit, chron, cjk, pages, threads, vispage
    me = ps[part]["page"] if ps else pl["page"]
    text_html = build.list_text_html(series, _cal(series).key, linker)
    lst = _cal(series)
    calsplit.CUR.update(half=None, mode="list")
    lo, hi = calsplit.part_range(lst, None)
    if ps:
        lo = max(lo, datetime.date.fromisoformat(threads._pad(ps[part]["from"]))) if part else lo
        if part + 1 < len(ps):
            hi = datetime.date.fromisoformat(threads._pad(ps[part + 1]["from"])) - datetime.timedelta(days=1)
    main = [f"<h1>{esc(pl['name'])}" + (f", {esc(ps[part]['label'])}" if ps else "") + "</h1>"]
    main += _head(pl, len(ents), not ps, sum(1 for e in ents if e["id"] in pl["there"]))
    if ps:
        main.append(pages.bar(pl["page"], ps, part))
    main += [f for f in [figure(series, pl, ents, lo, hi)] if f]
    main.append(vispage.MARK)
    vispage.begin()
    with cjk.as_page(series, lst, ents, me):
        body = threads._days(series, lst, chron.groups(lst, ents), text_html, build.thread_name, _mark(pl))
    if ps:
        body.append(pages.seam(pl["page"], ps, part))
    text = "\n".join(body)
    own = set(threads.IDS.findall("\n".join(main) + text))
    main.append(threads._rewrite(text, own))
    return threads._wrap(series, template, title(pl, ps[part] if ps else None), main, threads.onward(lst.key), "places")


def place_index(series, template, pl, ps, counts):
    """A split place's own page: its head, its map, its parts, and old links forwarded (threads.thread_index)."""
    from . import calsplit, pages, threads
    lst = _cal(series)
    lo, hi = calsplit.part_range(lst, None)
    main = [f"<h1>{esc(pl['name'])}</h1>"] + _head(pl, len(pl["ents"]), True,
                                                    sum(1 for e in pl["ents"] if e["id"] in pl["there"]))
    main += [f for f in [figure(series, pl, pl["ents"], lo, hi)] if f]
    main.append('<ul class="pgl">' + "".join(
        f'<li><a href="{esc(p["page"])}.html">{esc(p["label"])}</a>: {_n(n)}</li>' for p, n in zip(ps, counts)) + "</ul>")
    return threads._wrap(series, template, title(pl), main, pages.PART_CSS + threads.forward(ps, pl["page"]), "places")


def _split(pl, ps):
    from . import loose, threads
    by = [[] for _ in ps]
    for e in pl["ents"]:
        by[threads.part_index(ps, loose.place_iso(e))].append(e)
    return by


def plan(page_html, pl):
    """STYLE 4: the parts a page over budget is cut into, from its own entries' sizes (pages._thread_sizes; the
    threads' planner, threads.plan_parts), or None where it is within budget or holds one part's worth."""
    from . import pages, threads
    if len(page_html.encode("utf-8")) <= pages.budget(f"{pl['page']}.html"):
        return None
    sizes, rest = pages._thread_sizes(page_html)
    target = int(pages.budget(f"{pl['page']}.html") * pages.fill())
    ps = threads.plan_parts(pl["slug"], sizes, target - rest, page=pl["page"]) if sizes else []
    return ps if len(ps) > 1 else None


def shown(series):
    """(entries, page, part's index or None) for each page of entries the places have (threads.shown)."""
    for pl in gather(series).values():
        ps = parts(pl["page"])
        if not ps:
            yield pl["ents"], pl["page"], None
            continue
        for i, (p, ents) in enumerate(zip(ps, _split(pl, ps))):
            yield ents, p["page"], i


def pages_(series, linker, template, only=None, save=True):
    """(file name, html), one page at a time: every place's page (a split place's index and parts), and a part a
    later plan dropped (pages.yaml `retired`) as a page that forwards. only: these pages' slugs alone (a test, the
    preview: "la", "alabama", "shaanxi", "chicago"). save: keep a plan made at the build in .cache (STYLE 4)."""
    from . import pages, threads
    got = gather(series)
    for pl in got.values():
        slug = pl["page"][len(PAGE):]
        if only and slug not in only:
            continue
        ps = parts(pl["page"])
        if not ps:
            page = place_page(series, linker, template, pl, pl["ents"])
            ps = plan(page, pl)
            if not ps:
                yield f"{pl['page']}.html", page
                continue
            pl["planned"] = ps                   # planned at the build (STYLE 4): `./bib pages --plan` keeps it
            if save:
                pages.save_planned("places", slug, ps)
        by = _split(pl, ps)
        yield f"{pl['page']}.html", place_index(series, template, pl, ps, [len(b) for b in by])
        for i, p in enumerate(ps):
            yield f"{p['page']}.html", place_page(series, linker, template, pl, by[i], i, ps)
    live = set(pages.live_pages())
    for old in pages.conf().get("retired") or []:
        if not old.startswith(PAGE) or old in live:
            continue
        pl = retired_of(got, old)
        if pl and (not only or pl["page"][len(PAGE):] in only):
            ps = parts(pl["page"]) or pl.get("planned") or [{"from": "", "page": pl["page"]}]
            yield f"{old}.html", pages.stub("Places", pl["page"], {}, old).replace(
                pages.forward_script({}, old), threads.forward(ps, old))
    taken = {p["page"] for p in got.values()} | live
    for old, pl in moved(got).items():               # a page under its place's old key (STYLE 10)
        if old in taken or (only and pl["page"][len(PAGE):] not in only):
            continue
        ps = parts(pl["page"]) or pl.get("planned") or [{"from": "", "page": pl["page"]}]
        lead = (MOVED_LEAD if pl["kind"] == "nation" else MERGED_LEAD).format(page=pl["page"], name=esc(pl["name"]))
        yield f"{old}.html", pages.stub("Places", pl["page"], {}, old, lead=lead).replace(
            pages.forward_script({}, old), threads.forward(ps, old))


MOVED_LEAD = ('The page of {name} is now at <a href="{page}.html">{page}.html</a>, under the nation\'s code. This '
              'address forwards to it.')
# a city's page whose row of the gazetteer was folded into another's: {old key: the row's key}
MERGED = {"nyc": "new-york-city"}
MERGED_LEAD = ('The page of {name} is now at <a href="{page}.html">{page}.html</a>. This address forwards to it.')


def moved(got):
    """{old page: place}: each nation's page under each of its polity's old ids (sources/polities.yaml `aliases`;
    ruling 67), so that a link to `places-cuba.html` goes on to `places-cu.html`, its anchor kept."""
    from . import vis
    out = {}
    for a, p in vis.aliases().items():
        pl = got.get(("nation", p))
        if pl:
            out[page_of(a)] = pl
    for a, k in MERGED.items():
        if ("city", k) in got:
            out[page_of(a)] = got[("city", k)]
    return out


def retired_of(got, old):
    """The place a dropped part was a part of: the page's name less its unit (threads.retired_of)."""
    from . import threads
    m = threads.UNIT.search(old)
    base = old[:m.start()] if m else None
    return next((pl for pl in got.values() if pl["page"] == base), None)


# ---------------------------------------------------------------- the index's section (STYLE 5)

def index_section(series):
    """The section "Places" of threads.html: [html], or [] where no place has a page."""
    got = gather(series)
    if not got:
        return []
    out = ['<h2 id="places" data-short="Places" data-crumb="Places">Places</h2>',
           '<p class="logic">A page a place, built from the entries: a nation\'s holds the entries that took place '
           "there and those that concern it by its people, its tags or the places its line names, each marked which; "
           "a State's, a province's or a city's, those that took place there and those that carry its tag. A province is as it "
           f"was in 1966; a city has a page where it has {CITY_MIN} entries or more. Each page is laid out as a "
           "thread's, and a large one is in parts by date.</p>"]
    from . import readmarks
    for kind, head in KINDS:
        rows = []
        for pl in got.values():
            if pl["kind"] != kind:
                continue
            slug = pl["page"][len(PAGE):]
            readmarks.group("pl", slug, [e["id"] for e in pl["ents"]])     # its page's entries (readmarks.py)
            ps = parts(pl["page"]) or pl.get("planned")
            more = (": " + ", ".join(f'<a href="{esc(p["page"])}.html">{esc(p["label"])}</a>' for p in ps)) if ps else ""
            rows.append(f'<li id="pl-{esc(slug)}"><span class="s"><a href="{pl["page"]}.html" data-rg="pl:{esc(slug)}">'
                        f'{esc(pl["name"])}</a></span><span class="n">{_n(len(pl["ents"]))}{more}.</span></li>')
        if rows:
            out.append(f'<h3 id="places-{kind}" data-short="{esc(head)}" data-crumb="{esc(head)}">{esc(head)}</h3>')
            out.append('<ol class="e thx">' + "".join(rows) + "</ol>")
    return out


# ---------------------------------------------------------------- in every entry: the dateline and "Places:" (STYLE 6, 7)

def _series(series=None):
    """The series the place pages are gathered from: the one given, else the build's (daybook.SERIES), else None."""
    if series is not None:
        return series
    from . import daybook
    return daybook.SERIES


def _by_page(series):
    """{(kind, slug): place} for the places with a page, and {gazetteer key: place} for those a gazetteer row names: a
    city by its key, a State by its row, a province by its row as a whole."""
    got = gather(series)
    if _C.get("bykey_of") is not got:
        rows = {}
        for (kind, slug), pl in got.items():
            if kind == "city":
                rows[slug] = pl
            elif kind == "state":
                rows[str(states()[slug]["key"])] = pl
        for k, p in _province_rows().items():
            if ("province", p) in got:
                rows.setdefault(k, got[("province", p)])
        _C.update(bykey_of=got, bykey=rows)
    return got, _C["bykey"]


def _province_rows():
    from . import cnmap
    return {k: p["unit"] for k, p in cnmap.gazetteer().items() if p.get("area") and p.get("unit")}


def dateline_link(e, place, series=None):
    """STYLE 6: the page of the place a dateline names (dateline.py, STYLE 3), or None: the entry's first `place:`
    where that place itself has a page (a city, a State, a province named whole); else its `city:` or `state:` tag's,
    where the dateline names that. A clock's city (Washington for the eastern zone) is no place of record: no link."""
    from . import places
    series = _series(series)
    if series is None or not place:
        return None
    got, rows = _by_page(series)
    r = places.first(e)
    if r is not None:
        pl = rows.get(str(r["key"]))
        return pl["page"] if pl and places.name_on(r, e.get("date")) == place else None
    for g in e.get("tags") or []:
        ns, _, k = str(g).partition(":")
        if ns == "city":
            r = places.get(k)
            pl = rows.get(str(r["key"])) if r else None
        elif ns == "state":
            c = {c.lower(): c for c in states()}.get(k)
            pl = got.get(("state", c)) if c else None
        else:
            continue
        if pl and pl["name"] in (place, "the " + str(place)):     # the dateline drops the article (dateline._bare)
            return pl["page"]
    return None


def line(e, series=None):
    """STYLE 7: the "Places:" sentence of an entry's citation block, as HTML, or "": the places with a page the entry
    took place in or concerns, in bundles, a nation's each, the smallest first, a semicolon between ("Albany, Buffalo,
    New York City, New York, United States; Vienna, Austria"), each linked to its page. A city named as a State of
    the line is written "New York City" (the owner, Nov. 27, 2026)."""
    series = _series(series)
    if series is None or "when" not in e:
        return ""
    got = gather(series)
    w = (_C.get("each") or {}).get(e["id"])
    if w is None:
        return ""
    if _C.get("pos_of") is not got:
        _C.update(pos_of=got, pos={k: i for i, k in enumerate(got)})
    pos = _C["pos"]                     # the index's order: the nations as the register lists them, the rest by name
    keys = {(kind, slug) for kind, _ in KINDS for slug in w["there"][kind] | w["tagged"][kind] if (kind, slug) in pos}
    plain = _no_page(w, got, keys, e.get("date"))                     # a place with no page: its name, not linked
    here = {(k, s) for k in ("nation", "province", "city") for s in w["there"][k]}   # where it took place, before the others
    allp = {**plain, **{k: got[k] for k in keys}}
    from . import vis
    day = vis.iso(e.get("date")) or "1960-01-01"                      # as where() reads it
    uk = _uk_parts(e)
    if "Great Britain" in uk and _uk_abroad(e, allp):
        uk = [p for p in uk if p != "Great Britain"] + ["United Kingdom"]
    bundles = _bundles(allp, got, pos, here, day)
    if not bundles:
        return ""
    shown = [[(pl, line_name(pl, day)) for pl in b] for b in bundles]
    states = {n for b in shown for pl, n in b if pl["kind"] == "state"}   # beside the State of New York, "New York City"
    if uk:                              # the United Kingdom by its parts (the owner, Nov. 27, 2026)
        listed = {n for b in shown for _, n in b}
        own = lambda b: all(pl["kind"] != "nation" or pl["slug"] == "uk" for pl, _ in b)   # its bundle, not a colony's
        shown = [[x for pl, n in b for x in ([(pl, p) for p in uk if p not in listed or p == "United Kingdom"]
                                             if own(b) and (pl["kind"], pl["slug"]) == ("nation", "uk") else [(pl, n)])]
                 for b in shown]
    names = [[(pl, f"{n} City" if pl["kind"] == "city" and n in states else n) for pl, n in b] for b in shown]
    names = [[(pl, _bare(pl, n, b)) for pl, n in b] for b in names if b]
    if not names:
        return ""
    last = names[-1][-1][1]
    return "Places: " + "; ".join(", ".join(f'<a href="{pl["page"]}.html">{esc(n)}</a>' if pl["page"] else esc(n)
                                            for pl, n in b) for b in names) + ("" if last.endswith(".") else ".")


ABBR = re.compile(r"^(.+?), (?:[A-Z][a-z]*\.)(?: ?[A-Z][a-z]*\.)*$")     # "Anniston, Ala."; "Bismarck, N. Dak."


def _bare(pl, n, bundle):
    """A town's name without its State's abbreviation where its State follows in the bundle ("Hyannis, Massachusetts",
    not "Hyannis, Mass., Massachusetts"); nor its nation's ("Georgetown, British Guiana, United Kingdom")."""
    if pl["kind"] != "city":
        return n
    n = next((n[:-len(x) - 2] for q, x in bundle
              if q["kind"] in ("nation", "state") and n.endswith(", " + x)), n)
    from . import places
    r = places.get(pl["slug"]) or {}
    st = str(r.get("st") or "").upper()
    m = ABBR.match(n)
    if m and st and any(x["kind"] == "state" and x["slug"] == st for x, _ in bundle):
        return m.group(1)
    return n


def _no_page(w, got, keys, date=None):
    """{(kind, slug): place} for the places an entry took place in, is tagged for or names that have no page of their
    own (STYLE 7, 11, 12; ruling 88): a city of the gazetteer (by its name there), a province of Vietnam (by the
    map's), a region (by its gazetteer name); each "page" None. A place shown already under another tier (a city whose
    key is a nation's or a province's page, Singapore, Peking; a province named as a place) is not written again; keys
    gains the page it is shown by."""
    from . import places
    out = {}
    for slug in sorted(w["there"]["city"] | w["tagged"]["city"]):
        if ("city", slug) in got:
            continue
        other = next((k for k in (("nation", slug), ("province", slug)) if k in got), None)
        if other:
            keys.add(other)
            continue
        r = places.get(slug)
        if r is None or r.get("kind") in ("state", "region") or cnmap_area(slug):
            continue
        out[("city", slug)] = {"kind": "city", "slug": slug, "name": places.name_on(r, date), "page": None}
    vn = _vn_units()
    for slug in sorted(w["there"]["province"] | w["tagged"]["province"]):
        if ("province", slug) in got:
            continue
        r = places.get(slug)
        if slug in vn:
            out[("province", slug)] = {"kind": "province", "slug": slug, "name": vn[slug], "page": None}
        elif r is not None and r.get("kind") == "region":
            out[("province", slug)] = {"kind": "province", "slug": slug, "name": places.name_on(r, date), "page": None}
    seen = {line_name(got[k], date) for k in keys}
    for k in list(out):
        if out[k]["name"] in seen:
            del out[k]                                                # a name shown already: once
        else:
            seen.add(out[k]["name"])
    return out


LINE_AS = {("city", "washington"): "state"}   # the federal district goes with the States (the owner, Nov. 27, 2026)


def _up(slug, date):
    """A place's parent in the line by its spans (STYLE 13): the first of its parents on the date, or None where it is
    on its own, in whole or as a contestant."""
    from . import parents
    ps = parents.of(slug, date) or []
    return ("nation", ps[0]) if ps and not parents.alone(slug, date) else None


def _parent(k, allp, date):
    """The place a place of the line stands under, a (kind, slug) or None (STYLE 7, 12, 13): a city's region, the first
    of its regions the line lists, else its nation; a region's or a State's nation; a nation's parent on the date."""
    from . import parents, places
    kind, slug = k
    if kind == "nation":
        return _up(slug, date)
    if kind == "state" or LINE_AS.get(k) == "state":
        return "nation", "us"
    if kind == "province" and slug in provinces():
        return "nation", "prc"
    if kind == "province" and slug in _vn_units():
        return "nation", "rvn"
    if parents.on(slug, date):
        return _up(slug, date)
    r = places.get(slug)
    if r is None:
        return None
    ps = _row_polities(r, date)
    if kind in ("city", "province"):
        near = region_of(r, date)                     # the nearest first: its township, its county, its State
        regs = [("province", near)] if near else []
        regs += [("state", str(r["st"]).upper())] if r.get("st") else []
        regs += [("province", x) for x in sorted(regions_of(r, date))]
        region = next((x for x in regs if x in allp and x != k), None)
        if region is not None:
            return region
    ps = [p for p in ps if not any(p in _with_parents([o], date) for o in ps if o != p)]   # the nearest, not its parent
    return next((("nation", p) for p in ps if ("nation", p) in allp), ("nation", ps[0]) if ps else None)


def _bundles(allp, got, pos, here, date):
    """The line's places in bundles (the owner, Dec. 16, 2026: "pair localities with regions, regions with nations,
    and unpaired localities ... with their parent nations; separate each bundle with a semicolon"). A bundle is a
    nation's or a place's on its own, with what stands under it: its regions and States, each after its own; then its
    cities of no region listed; then itself. A nation under another on the date (STYLE 13) has a bundle of its own,
    its parents after it ("Nairobi, Kenya, United Kingdom; London, United Kingdom"); a parent with nothing of its own
    in the line has no other. Each tier by the name the line writes; the bundles of the places it took place in first,
    then as the register lists the nations; a place of no nation last. [[place]]."""
    from . import parents
    allp, par, todo = dict(allp), {}, list(allp)
    while todo:
        k = todo.pop(0)
        par[k] = up = _parent(k, allp, date)
        if up is not None and up not in allp and up in got:   # a nation the line's places lie in, though not listed
            allp[up] = got[up]
            todo.append(up)
    name = lambda k: store.fold(line_name(allp[k], date)).lower()
    regionish = lambda k: k[0] in ("state", "province") or LINE_AS.get(k) == "state"
    tier = lambda ks: sorted((k for k in ks if regionish(k)), key=lambda k: (name(k), k)) + \
        sorted((k for k in ks if not regionish(k)), key=lambda k: (name(k), k))
    under = {}
    for k in allp:
        if k[0] != "nation":
            under.setdefault(par[k], []).append(k)

    def whole(k):
        return [p for c in tier(under.get(k, [])) for p in whole(c)] + [allp[k]]

    def above(k):
        """The nations over a nation, the nearest first."""
        up = par[k] if k[0] == "nation" else None
        return [up] + above(up) if up in allp else []
    tops = [k for k in allp if k[0] == "nation" or (par[k] is None and parents.on(k[1], date))]
    over = {k: above(k) for k in tops}
    tops = [k for k in tops if under.get(k) or not any(k in over[o] for o in tops)]
    contested = {k: [o for o in tops if o != k and par[o] is None and k[1] in (parents.of(o[1], date) or [])] for k in tops}
    held = {k: contested[k] + [o for o in tops if k in over[o]] for k in tops}   # the places k is a parent of

    def within(k):
        """Whether the act was done in k: k itself there, but not only as the parent of a place that was."""
        return any((p["kind"], p["slug"]) in here for p in whole(k)[:-1]) or (k in here and not any(map(within, held[k])))
    rank = lambda k: (not within(k), pos.get(k, len(pos)), name(k), k)   # k: never a set's order

    def order(k):
        """A contestant with nothing of its own in the line, right after the place it contests (STYLE 13)."""
        of = contested[k] if not under.get(k) else []
        return (*min(map(rank, of)), 1) if of else (*rank(k), 0)
    out = []
    for k in sorted(tops, key=order):
        groups = [whole(c) for c in tier(under.get(k, []))] if k in PAIRED else []
        if any(len(g) > 1 for g in groups):          # China's: a province's cities and it, a semicolon after each
            loose = [p for g, c in zip(groups, tier(under[k])) if not regionish(c) for p in g]
            groups = [g for g, c in zip(groups, tier(under[k])) if regionish(c)] + ([loose] if loose else [])
            out += groups[:-1] + [groups[-1] + [allp[k]] + [allp[u] for u in over[k]]]
        else:
            out.append(whole(k) + [allp[u] for u in over[k]])
    shown = {u for k in tops for u in [k, *over[k]]}
    rest = [k for k in allp if k not in shown and par[k] not in allp]
    if rest:
        out.append([p for k in tier(rest) for p in whole(k)])
    return out


PAIRED = {("nation", "prc")}                 # the nations whose regions each make a group of their own (STYLE 7)
# the residuum of British affairs, in which London is "London, Great Britain" (STYLE 7)
ABROAD = re.compile(r"\b(?:Foreign|Colonial|Commonwealth|Ambassador|Embassy|embassy|High Commission\w*|sterling|Sterling|"
                    r"gold|dollars?|balance of payments|Common Market|Community|Communities|Six|EEC|EFTA|Free Trade|OEEC|OECD|NATO|"
                    r"alliance|Alliance|SEATO|CENTO|WEU|Ireland|Ulster|Belfast|Stormont|IRA|deterrent|nuclear|Polaris|Skybolt|"
                    r"Blue Streak|troops|forces|bases|Navy|Army|RAF|arms|Berlin|summit|treaty|disarmament|test ban|Rhodesia\w*|"
                    r"Suez|Aden|Cyprus|exports?|imports?|tariffs?|immigra\w+|immigrants|refugees?|visits?|delegation|FO|MI6|Defence)\b")


def _uk_abroad(e, allp):
    """Whether an entry of London's is of the British state's external relations, its foreign and colonial affairs, its
    posture in Northern Ireland or the European Community: "London, United Kingdom", not "London, Great Britain" (the
    owner, Dec. 29, 2026, rules/owner-words/2026-12.md: "only the residuum takes 'London, Great Britain'"). It is where
    the line holds another nation, where a thread but Britain's own is on the entry, or a word of ABROAD in the line."""
    if any(k[0] == "nation" and k[1] != "uk" for k in allp):
        return True
    ths = {e.get("thread"), *(e.get("also") or [])} - {None}
    if any(not str(t).startswith("britain") for t in ths):
        return True
    return bool(ABROAD.search(" ".join(str(c) for c in store.as_list(e.get("c")))))


def _uk_parts(e):
    """The parts of the United Kingdom an entry's places and place tags lie in (their gazetteer rows' `part`), in the
    order first met; [] where none has one."""
    from . import places
    rows = [places.get(k) for k in places.keys(e)]
    rows += [tag_row(str(g)) for g in e.get("tags") or [] if str(g).partition(":")[0] in ("city", "place")]
    out = []
    for r in rows:
        p = (r or {}).get("part")
        if p and p not in out:
            out.append(str(p))
    return out


def into_note(note_html, places_html):
    """The "Places:" sentence set into a citation block's last line (its HTML): just before "Names:", else at its
    end."""
    if not places_html:
        return note_html
    at = note_html.rfind("Names: ")
    if at >= 0:
        return note_html[:at] + places_html + " " + note_html[at:]
    return note_html + (" " if note_html else "") + places_html


# ---------------------------------------------------------------- the place tags held to the entry (STYLE 8, 9)

TAG_RULES = {"polity": "polity-tag", "state": "state-tag", "city": "city-tag"}     # check's warnings, ok:<rule>
# The words a line writes for a nation, beyond its register name, key and code (STYLE 8): its adjective where the
# name does not give it, its capital and the names the calendar's sources use. A support for a tag, never a tag.
NATION_WORDS = {
    "us": ["American", "U.S.", "USA", "United States", "Washington"],
    "ussr": ["Soviet", "Russian", "Russia", "Moscow", "Kremlin"],
    "prc": ["Chinese", "Peking", "Beijing", "Sino"],
    "uk": ["Britain", "British", "English", "England", "London", "Scottish"],
    "de": ["West German", "German", "Bonn", "Federal Republic"], "ddr": ["East German", "German", "DDR", "Pankow"],
    "fr": ["French", "Paris"],
    "drv": ["North Vietnam", "Hanoi", "Vietnam", "Vietnamese"], "rvn": ["South Vietnam", "Saigon", "Vietnam", "Vietnamese"],
    "nlf": ["Front", "Viet Cong", "Liberation"], "pathet-lao": ["Neo Lao"],
    "roc": ["Taiwan", "Formosa", "Nationalist", "Kuomintang", "Chiang", "Taipei", "GRC"],
    "rok": ["South Korea", "Korea", "Korean", "Seoul"], "dprk": ["Korea", "Korean", "Pyongyang"],
    "uar": ["Egypt", "Egyptian", "Cairo", "Nasser", "Syria", "Syrian"],
    "la": ["Lao", "Laotian", "Vientiane"], "kh": ["Khmer", "Sihanouk", "Phnom Penh"], "th": ["Thai"],
    "cu": ["Castro", "Havana"], "id": ["Sukarno", "Djakarta", "Jakarta"], "jp": ["Tokyo"], "in": ["Delhi"],
    "nl": ["Dutch", "Holland", "Hague"], "ch": ["Swiss", "Geneva", "Bern"],
    "ph": ["Filipino", "Philippine", "Manila"], "sv": ["Salvadoran"], "no": ["Norwegian"],
    "dk": ["Danish", "Dane"], "fi": ["Finnish", "Finn"], "pl": ["Polish", "Pole", "Warsaw"],
    "ie": ["Irish"], "gr": ["Greek"], "tr": ["Turkish", "Turk"], "cy": ["Cypriot"],
    "se": ["Swedish", "Swede"], "pt": ["Portuguese"], "is": ["Icelandic"],
    "va": ["Pope", "Holy See", "Paul VI", "John XXIII"], "sa": ["Saudi"],
    "yu": ["Yugoslav", "Tito", "Belgrade"], "cs": ["Czechoslovak", "Czech", "Slovak", "Prague"],
    "af": ["Afghan"], "zr": ["Congolese", "Leopoldville", "Léopoldville", "Kinshasa"],
    "cg": ["Brazzaville"], "ci": ["Ivorian"], "hv": ["Voltaic"],
    "ws": ["Samoan"], "yd": ["Aden", "Southern Yemen"], "do": ["Dominican"],
    "cf": ["Central African"], "my": ["Malaya", "Malayan"], "tz": ["Tanganyika", "Zanzibar"],
}
SUFFIX = r"(?:|e|n|an|ian|nian|ean|ese|lese|i|ish|ic|s|ns|ans|ians)(?:'s|’s)?"   # Cuban, Ghanaian, Nepalese, Iraqi
STATE_WORDS = {"CA": ["Calif."], "KS": ["Kans."], "NE": ["Nebr."], "OR": ["Ore.", "Oreg."], "NM": ["N.Mex.", "N. Mex."],
               "ND": ["N.Dak."], "SD": ["S.Dak."], "WV": ["W.Va."], "TX": ["Texan"]}   # beside the Bluebook's
_WORD = r"(?<![^\W\d_])(?:{})(?![^\W\d_])"


def _alts(forms):
    """A pattern's alternatives, the longest first: a form of capitals or with a stop as written ("UK", "U.S."),
    any other in any case, with a suffix."""
    out = []
    for f in forms:
        if f.isupper() or "." in f:
            out.append(re.escape(f))
        else:
            out.append(f"(?i:{re.escape(f)}{SUFFIX})")
    return "|".join(sorted(set(out), key=len, reverse=True))


WRITTEN_CODES = {"US", "UK", "FR", "NZ"}   # the two-letter codes the register had before ruling 67, read as words


def nation_words(pid):
    """The pattern of the words a line writes for a polity (STYLE 8): its register name, its name without its gloss,
    its key's and its old ids' words (ruling 67: `cu`, once `cuba`) and its code and old codes (of three to five
    letters, or WRITTEN_CODES: a new two-letter code, IN, IS, NO, IT, is a common word in capitals), each with an
    adjective's suffix and, past four letters, without its last vowel (Bulgaria, Bulgarian); and NATION_WORDS."""
    from . import vis
    reg = vis.polities()["polities"]
    pid = vis.canon(pid)
    key = ("words", pid, id(reg))
    if key not in _C:
        v = reg.get(pid) or {}
        old = [a for a, p in vis.aliases().items() if p == pid]
        forms = set(NATION_WORDS.get(pid, []))
        name = str(v.get("name") or pid)
        for f in {name, short_name(name), re.sub(r"\s*\(.*\)", "", name), pid.replace("-", " ")} | \
                {a.replace("-", " ") for a in old}:
            f = f.strip()
            if len(f) < 3:
                continue
            forms.add(f.lower())
            if f[-1] in "aeiouy" and len(f) >= 5:
                forms.add(f[:-1].lower())
        for code in [str(v.get("tag") or "")] + [a.upper() for a in old]:
            if 3 <= len(code) <= 5 or code in WRITTEN_CODES:
                forms.add(code.upper())
        _C[key] = re.compile(_WORD.format(_alts(forms)))
    return _C[key]


def state_words(code):
    """The pattern of the words a line writes for a State (STYLE 8): its name, its Bluebook abbreviation (congress.py)
    and STATE_WORDS."""
    from . import congress
    key = ("state-words", code)
    if key not in _C:
        forms = [congress.STATE.get(code, code).lower(), congress.BLUEBOOK.get(code, code)] + STATE_WORDS.get(code, [])
        _C[key] = re.compile(_WORD.format(_alts(forms)))
    return _C[key]


def tag_name(tag):
    """What a place tag names (STYLE 9): a polity's name in the register, a State's name (its postal code), a city's or
    place's in the gazetteer, a province's on the map of China or of Indochina; None for a tag that names nothing."""
    from . import congress, vis, vnmap
    ns, _, k = str(tag).partition(":")
    if ns == "polity":
        k = vis.canon(k)                         # an old id names its polity (ruling 67)
        v = vis.polities()["polities"].get(k)
        return str(v.get("name") or k) + (" (an organization)" if v.get("org") else "") if isinstance(v, dict) else None
    if ns == "state":
        c = k.upper()
        return ("District of Columbia" if c == "DC" else congress.STATE.get(c)) if k == k.lower() else None
    if ns in ("city", "place"):
        r = tag_row(tag)
        if r is not None:
            from . import places
            return places.name_on(r, None)
        if ns == "place":
            p = vnmap.gazetteer().get(k)
            return vnmap.shown(p) if p else None
        return None
    if ns == "province":
        if k in provinces():
            return provinces()[k]
        u = vnmap.units().get(k)
        return u.get("name") if u else None
    return None


def tag_errors(e):
    """[message] for an entry's place tags that name nothing (STYLE 8): a `state:` tag not a postal code of the
    States or D.C. (tools/bib/sources.py, STATES), in lower case; a `polity:` tag not in sources/polities.yaml (where
    the tree has the register)."""
    import difflib
    from . import sources, vis
    out = []
    reg = vis.polities()["polities"]
    st_keys = None
    for g in store.as_list(e.get("tags")):
        ns, _, k = str(g).partition(":")
        if ns == "state":
            if k.upper() in sources.STATES and k == k.lower():
                continue
            if st_keys is None:
                st_keys = {str(r["key"]): c for c, r in states().items()}
                from . import congress
                st_keys.update({store.fold(n).lower().replace(" ", "-"): c for c, n in congress.STATE.items()})
            fix = k.lower() if k.upper() in sources.STATES else (st_keys.get(k.lower()) or "").lower()
            out.append(f"{g}: not a State's postal code in lower case (state:al; state:dc for D.C.)"
                       + (f"; write state:{fix}" if fix else ""))
        elif ns == "polity" and reg and vis.canon(k) not in reg:
            by_tag = {str((v or {}).get("tag") or "").lower(): p for p, v in reg.items()}
            near = by_tag.get(k.lower()) or next(iter(difflib.get_close_matches(k, list(reg), n=1, cutoff=0.75)), None)
            out.append(f"{g}: no such polity in sources/polities.yaml"
                       + (f" (polity:{near}, {tag_name('polity:' + near)}?)" if near else "; add its row there first"))
    return out


def _nations_of_row(r):
    from . import vis
    return set(_row_polities(r)) | {vis.canon(p) for p in store.as_list(r.get("in")) if p and p != "?"}


def support(lst, e, named=True):
    """What an entry's place, people, threads, other tags and line give it (STYLE 8): {"nations": polities (folded
    both ways: the NLF's are North and South Vietnam's), "states": postal codes in lower case, from its place, its
    threads (a thread whose name is a State's, or a subthread of one) and its city and place tags, "named": the
    gazetteer keys its line names, "named_states": their States}. named=False leaves out the places its line names
    (fields.place_hits, the dearest part: tag_findings asks for it only where the rest does not do)."""
    from . import fields, places, vis
    tags = [str(g) for g in store.as_list(e.get("tags"))]
    date = vis.iso(e.get("date")) or "1960-01-01"
    nations, sts = set(), set()
    for r in [places.get(k) for k in places.keys(e)]:
        if r is not None:
            nations |= _nations_of_row(r)
            if r.get("st"):
                sts.add(str(r["st"]).lower())
    for g in tags:
        ns, _, k = g.partition(":")
        if ns == "name":
            p = vis.person_polity(k, date)
            if p:
                nations.add(p)
        elif ns in ("city", "place"):
            r = tag_row(g)
            if r is not None:
                nations |= _nations_of_row(r)
                if r.get("st"):
                    sts.add(str(r["st"]).lower())
            else:
                nations |= set(vis.place_polities(g))
        elif ns == "state":
            nations.add("us")
        elif ns == "province":
            nations |= {"prc"} if k in provinces() else set(vis.place_polities(g))
        elif ns == "vis":
            m = vis.RULE_RX.match(g)
            if m:
                nations |= {vis.canon(p) for p in m.group(2).split("+")}
    for slug in [e.get("thread")] + store.as_list(e.get("also")):
        if not slug:
            continue
        nations |= set(vis.thread_polities(lst, slug))
        sts |= {c for s in (lst.thread_line(slug) if lst is not None else [slug]) for c in [_state_thread(s)] if c}
    named = [places.get(k) for _, _, k in fields.place_hits(e)] if named else []
    named = [r for r in named if r is not None]
    for r in named:
        nations |= _nations_of_row(r)
    nations |= {q for p in list(nations) for q in _fold(p)}
    return {"nations": nations, "states": sts, "named": {r["key"] for r in named},
            "named_states": {str(r["st"]).lower() for r in named if r.get("st")}}


def _state_thread(slug):
    """The postal code (lower case) of the State a thread's slug names (alabama, south-carolina), or None."""
    if "state-slugs" not in _C:
        from . import congress
        m = {str(r["key"]): c.lower() for c, r in states().items()}
        m.update({store.fold(n).lower().replace(" ", "-"): c.lower() for c, n in congress.STATE.items()})
        _C["state-slugs"] = m
    return _C["state-slugs"].get(str(slug))


def _line(e):
    from .markup import plain
    return " ".join(plain(str(x)) for x in [e.get("c")] + store.as_list(e.get("c2")) + store.as_list(e.get("c3")) if x)


def _placed(r):
    """Where a row is, for a message: "in Alabama" for a State, else "at Atlanta, in Georgia"."""
    from . import places
    if r.get("kind") == "state":
        return f"in {places.name_on(r, None)}"
    return f"at {places.name_on(r, None)}, in {_where_words(r)}"


def _where_words(r):
    if r.get("st"):
        c = str(r["st"]).upper()
        return "the District of Columbia" if c == "DC" else (tag_name(f"state:{c.lower()}") or c)
    ns = [n for n in _nations_of_row(r)]
    return in_words({"name": short_name(tag_name(f"polity:{ns[0]}") or ns[0]), "kind": "nation"}) if ns else "no State"


def tag_findings(lst, e):
    """[(rule, message)]: an entry's place tags that nothing else in it supports (STYLE 8): a `polity:` tag (no
    organization's) none of whose nations its place, its people, its threads, its other tags or its line give; a
    `state:` tag on an entry placed outside that State, which no thread, city tag or word of its line ties to it; a
    `city:` tag on an entry placed only in other cities of another State or nation, whose line does not name it."""
    from . import places, vis
    tags = [str(g) for g in store.as_list(e.get("tags"))]
    if not any(g.partition(":")[0] in TAG_RULES for g in tags):
        return []
    with vis.held():
        return _tag_findings(lst, e, tags, vis.polities()["polities"], places)


def _supported(ns, k, sup, text, rows):
    if ns == "polity":
        return bool(set(_fold(k)) & sup["nations"]) or k in sup["nations"] or bool(nation_words(k).search(text))
    if ns == "state":
        return k in sup["states"] or k in sup["named_states"] or k.upper() not in _state_codes() or \
            bool(state_words(k.upper()).search(text))
    r = tag_row(f"{ns}:{k}")
    if r is None or r["key"] in sup["named"] or any(x["key"] == r["key"] for x in rows):
        return True
    cst = str(r.get("st") or "").lower()
    return any((str(x.get("st") or "").lower() == cst) if cst else bool(_nations_of_row(x) & _nations_of_row(r))
               for x in rows)


def _tag_findings(lst, e, tags, reg, places):
    rows = [r for r in (places.get(k) for k in places.keys(e)) if r is not None]
    sup, text, out = None, None, []
    from . import vis
    for g in tags:
        ns, _, k = g.partition(":")
        if ns not in TAG_RULES or f"ok:{TAG_RULES[ns]}" in tags:
            continue
        if ns == "polity":
            k = vis.canon(k)                      # an old id is its polity's (ruling 67)
        if ns == "polity" and (k not in reg or (reg.get(k) or {}).get("org")):
            continue                              # an unknown polity is an error (tag_errors); an organization no nation
        if ns != "polity" and not rows:
            continue                              # an entry the record does not place: nothing to set against the tag
        if sup is None:
            sup, text = support(lst, e, named=False), _line(e)
        if _supported(ns, k, sup, text, rows):
            continue
        if not sup.get("full"):                   # the places the line names, only now (support's dearest part)
            sup = dict(support(lst, e), full=True)
            if _supported(ns, k, sup, text, rows):
                continue
        name = tag_name(g)
        if ns == "polity":
            out.append(("polity-tag", f"{g} ({name}): nothing in the entry gives it (its place, its people's nations, "
                        "its threads, its other tags, a nation its line names): the code meant? (tag ok:polity-tag if "
                        "it is right)"))
        elif ns == "state":
            where = "; ".join(_placed(r) for r in rows)
            out.append(("state-tag", f"{g} ({name}): the entry is placed {where}, and no thread, city tag or word "
                        f"of its line ties it to {name} (tag ok:state-tag if it is right)"))
        else:
            r = tag_row(g)
            where = "; ".join(_placed(x) for x in rows)
            out.append(("city-tag", f"{g} ({name}, in {_where_words(r)}): the entry is placed {where}, and its line "
                        f"does not name {name} (tag ok:city-tag if it is right)"))
    return out


def _state_codes():
    from . import sources
    return sources.STATES
