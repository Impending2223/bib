"""The places a calendar line names, kept as hidden `a:` tags (the owner, Dec. 16, 2026, his notes "# places:" and the
answers after them, rules/owner-words/2026-12.md: "establish a mechanical, automated process that adds place tags for
any place named in entry text"; "A separate hidden tag"; "Ideally we'd have separate lines "p" provenance and "a"
address for persons and places"). The place field is where the act was done (C14): a place's "In". An `a:` tag is a
place the line names: its "About". tools/places/about.py writes the tags; the build reads them (placepages.where).

STYLE
 1. The tags. `a:place:<key>` for each row of the gazetteer (sources/places.yaml) the line (`c`) names: a city, a
    U.S. State, a province of China (in Pinyin or in its characters), a region (a Land or Bezirk of the two Germanys, a
    State of India, Viet Bac: rows `kind: region`). `a:polity:<code>` for each nation of sources/polities.yaml the line
    names by name (its register name less its gloss, and the names of NATION_NAMES); never by an adjective ("Soviet")
    or an abbreviation ("U.S."), which name an actor more often than a place. The form leaves room for the persons
    (`a:name:<key>`) and for `p:` tags beside them. Stored, never shown on the site.
 2. How a name is found: whole words, case kept, the longest name first over all the names at once ("West Berlin" is
    not also Berlin; "New Mexico" is not Mexico; "Republic of China" is not China); a title's words (italics) and a
    link's address are not read (placepages.named_places' rules). Two rows of one name: the one that is no State
    ("New York" is the city), else the first by key.
 3. Exempt names, which may name no place here (the reason for each): placepages.NAMED_PEOPLE; a name of fewer
    than four letters (but SHORT_SAFE: "DMZ", "Huế"); a name that is the surname of a person the calendar tags (the first word of a `name:` tag's
    key: "Jackson", a gazetteer place's only); a nation's name that names two nations or a man (AMBIGUOUS); "Congo"
    where the line names Brazzaville (EXEMPT_IF_LINE); a place's one word that the calendar writes in lower case three
    times or more ("Split", "Mobile"), at a sentence's head or inside a quotation ("Negro Leaders Split."). "Guinea"
    after "New" is no name (NOT_AFTER). A place's name inside the name of another thing (PART_OF: "District of
    Columbia", "Independence Day", "Madison Square Garden", "Riverside Church", "Mobile Riverine Force"; and any name
    before "County" or "Parish": "Dallas County, Ala.") is exempt (the review of Dec. 17, 2026). An exempt name is tagged
    where the entry's own place field or place tags give the same place (nothing to decide); else it is a row of the
    list for the second pass by eye (tools/places/about.py writes it): the eye adds the tag, or leaves it off.
 4. An entry's `a:place:` and `a:polity:` tags are replaced by what its line names now, in the order met; its other tags
    are kept. A second run changes nothing.
"""
import re

from . import store

NS_PLACE, NS_POLITY = "a:place:", "a:polity:"
MIN = 4                                     # a shorter name is exempt (placepages.NAMED_MIN)

# The names a line gives a nation beyond its register name (STYLE 1): its other names in the span's usage. A name
# that is a nation's register name less its gloss comes from the register itself.
NATION_NAMES = {
    "ussr": ["Soviet Union", "Russia"],
    "prc": ["China", "People's Republic of China", "Communist China", "Red China", "mainland China"],
    "roc": ["Taiwan", "Formosa", "Nationalist China", "Republic of China"],
    "de": ["West Germany", "Federal Republic of Germany", "Federal Republic"],
    "ddr": ["East Germany", "German Democratic Republic"],
    "uk": ["Britain", "Great Britain", "United Kingdom"],
    "drv": ["North Vietnam", "Democratic Republic of Vietnam"],
    "rvn": ["South Vietnam", "Republic of Vietnam"],
    "rok": ["South Korea", "Republic of Korea"],
    "dprk": ["North Korea"],
    "uar": ["Egypt", "United Arab Republic"],
    "us": ["United States"],
    "nl": ["the Netherlands"],
}
# Names that name two nations, or a man as often as a nation (STYLE 3): exempt, to the list.
AMBIGUOUS = {"Korea", "Vietnam", "Viet Nam", "Germany", "Jordan", "Chad", "Holland", "Punjab",
             "Brandenburg"}                          # the Gate
# Names the line's own words settle (STYLE 3): "Congo" is the register's Congo (Leopoldville) but where the line names
# Brazzaville, then exempt; "Guinea" after one of these words is another place, and no name at all.
EXEMPT_IF_LINE = {"Congo": ("Brazzaville",)}
NOT_AFTER = {"Guinea": ("New", "Portuguese", "Spanish", "Equatorial", "Papua", "French")}
# A place's name inside the name of another thing (STYLE 3): the words before it, or after it, that make the longer name.
PART_OF_BEFORE = {"Columbia": ("District of", "British", "Radio")}
PART_OF_AFTER = {"Independence": ("Day", "Palace", "Hall", "Square", "Avenue", "Party"),
                 "Madison": ("Square", "Avenue"), "Riverside": ("Church", "Drive"), "Mobile": ("Riverine",)}
PART_OF_ANY_AFTER = ("County", "Parish")


def part_of(name, before, after):
    """True where the name at this place is a word of a longer name that names something else (STYLE 3)."""
    a = after.split()[:1]
    w = a[0].strip(".,;:)'\"") if a else ""
    if w in PART_OF_AFTER.get(name, ()) or w in PART_OF_ANY_AFTER:
        return True
    b = " ".join(before.split()[-2:])
    return any(b.endswith(x) for x in PART_OF_BEFORE.get(name, ()))


SHORT_SAFE = {"DMZ", "Huế", "Kép", "Qom"}          # short names that name nothing else


def _gazetteer_names():
    """{name: gazetteer key}: every row's name, dated names and aliases (as words, over three letters), the rows that
    are no State first (STYLE 2)."""
    from . import fields, places
    rows, _ = places._load()
    out = {}
    for r in sorted(rows, key=lambda r: (r.get("kind") == "state", str(r["key"]))):
        forms = [r.get("name")] + [n.get("name") for n in store.as_list(r.get("names")) if isinstance(n, dict)]
        forms += [fields._alias_words(a) for a in store.as_list(r.get("aliases")) if len(str(a)) > 3]
        for f in forms:
            f = re.sub(r"^the ", "", str(f or "")).strip()
            if f:
                out.setdefault(f, str(r["key"]))
    return out


def _nation_names():
    """{name: polity code}: each nation's register name less its gloss and NATION_NAMES (STYLE 1)."""
    from . import placepages, vis
    out = {}
    for k, v in vis.polities()["polities"].items():
        v = v or {}
        if v.get("org") or v.get("folded"):
            continue
        n = placepages.short_name(v.get("name") or "")
        if n and "(" not in n:
            out.setdefault(re.sub(r"^the ", "", n), k)
    for k, ns in NATION_NAMES.items():
        for n in ns:
            out[re.sub(r"^the ", "", n)] = k
    return out


def common_words(series, n=3):
    """{word}: the words the calendar's lines write in lower case n times or more ("split", "mobile"; STYLE 3)."""
    import collections
    c = collections.Counter()
    lst = series.lists.get("cal") if series is not None else None
    for _, e in (lst.entries() if lst is not None else []):
        c.update(re.findall(r"(?<![\w-])[a-z]{4,}(?![\w-])", _text(e.get("c"))))
    return {w for w, k in c.items() if k >= n}


def surnames(series):
    """{Surname}: the first word of every `name:` tag's key in the calendar, capitalized (STYLE 3)."""
    out = set()
    lst = series.lists.get("cal") if series is not None else None
    for _, e in (lst.entries() if lst is not None else []):
        for g in e.get("tags") or []:
            g = str(g)
            if g.startswith("name:"):
                w = g[5:].split("-")[0]
                if len(w) >= MIN:
                    out.add(w.capitalize())
    return out


class Index:
    """The names a line may give a place, one pattern (STYLE 2), and which are exempt (STYLE 3)."""

    def __init__(self, series=None, people=None, common=None):
        from . import placepages
        self.of = {}                                     # name -> (namespace, key)
        for n, k in _gazetteer_names().items():
            self.of[n] = (NS_PLACE, k)
        for n, k in _nation_names().items():
            self.of.setdefault(n, (NS_POLITY, k))
        people = surnames(series) if people is None else set(people)
        self.why = {}                                    # name -> the reason it is exempt
        for n in self.of:
            if n in placepages.NAMED_PEOPLE:
                self.why[n] = "a person's name (NAMED_PEOPLE)"
            elif len(n) < MIN and n not in SHORT_SAFE:
                self.why[n] = "under four letters"
            elif n in AMBIGUOUS:
                self.why[n] = "names two places, or a man"
            elif n in people and self.of[n][0] == NS_PLACE:
                self.why[n] = "a tagged person's surname"
        common = common_words(series) if common is None else set(common)
        self.common = {n for n, (ns, _) in self.of.items()       # a place's one word, a word of the language too
                       if ns == NS_PLACE and " " not in n and n.lower() in common and n not in self.why}
        alts = "|".join(re.escape(a) for a in sorted(self.of, key=len, reverse=True))
        self.rx = re.compile(rf"(?<![\w-])(?:{alts})(?![\w-])") if self.of else None
        self.provinces = {}                              # a province of China's unit -> its gazetteer key
        from . import cnmap
        for k, p in cnmap.gazetteer().items():
            if p.get("area") and p.get("unit"):
                self.provinces.setdefault(p["unit"], k)


def _text(c):
    from . import fields
    return re.sub(r"\*[^*\n]+\*", " ", fields._strip_markup(str(c or "")))


def held(e):
    """The tags an entry's place field and place tags give (STYLE 3): a:-form strings."""
    from . import places, placepages
    out = set()
    for k in places.keys(e):
        r = places.get(k)
        if r is not None:
            out.add(NS_PLACE + str(r["key"]))
    states = {str(r["st"]).lower(): str(r["key"]) for r in placepages.states().values()}
    for g in e.get("tags") or []:
        ns, _, k = str(g).partition(":")
        if ns in ("city", "place"):
            r = places.get(k)
            if r is not None:
                out.add(NS_PLACE + str(r["key"]))
        elif ns == "state" and k in states:
            out.add(NS_PLACE + states[k])
        elif ns == "polity":
            from . import vis
            out.add(NS_POLITY + vis.canon(k))
    return out


def about(e, idx):
    """(tags, exempt): the `a:` tags an entry's line gives, in the order met (STYLE 1, 2, 4), and the exempt names it
    holds that its own places do not settle, [(name, tag, reason, the words around it)]."""
    from . import placepages
    text = _text(e.get("c"))
    tags, exempt, have = [], [], None
    for m in (idx.rx.finditer(text) if idx.rx is not None and text else []):
        name = m.group(0)
        ns, k = idx.of[name]
        tag = ns + k
        if tag in tags:
            continue
        before = text[:m.start()].split()
        if before and before[-1] in NOT_AFTER.get(name, ()):
            continue
        why = idx.why.get(name)
        if why is None and part_of(name, text[:m.start()], text[m.end():]):
            why = "a word of a longer name that names another thing"
        if why is None and any(w in text for w in EXEMPT_IF_LINE.get(name, ())):
            why = "the line names another place of the name"
        if why is None and name in idx.common and (re.search(r'(?:^|[.!?]["\']?\s+|["(]\s*)$', text[:m.start()])
                                                   or text[:m.start()].count('"') % 2):
            why = "a word of the language, at a sentence's head or in a quotation"
        if why:
            if have is None:
                have = held(e)
            if tag not in have:
                if not any(x[1] == tag for x in exempt):
                    a, b = max(0, m.start() - 60), min(len(text), m.end() + 60)
                    exempt.append((name, tag, why, " ".join(text[a:b].split())))
                continue
        tags.append(tag)
    for unit in sorted(placepages.named_provinces(e.get("c") or "")):     # in characters too (placepages STYLE 2)
        k = idx.provinces.get(unit)
        if k and NS_PLACE + k not in tags:
            tags.append(NS_PLACE + k)
    return tags, exempt


def apply(e, tags):
    """Set an entry's `a:place:` and `a:polity:` tags to `tags` (STYLE 4). True where they changed."""
    cur = [str(g) for g in e.get("tags") or []]
    mine = [g for g in cur if g.startswith((NS_PLACE, NS_POLITY))]
    if mine == list(tags):
        return False
    rest = [g for g in cur if not g.startswith((NS_PLACE, NS_POLITY))]
    new = rest + list(tags)
    if new:
        e["tags"] = new
    else:
        e.pop("tags", None)
    return True
