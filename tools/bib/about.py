"""The places a calendar line names, kept as hidden `a:` tags (the owner, Dec. 16, 2026, his notes "# places:" and the
answers after them, rules/owner-words/2026-12.md: "establish a mechanical, automated process that adds place tags for
any place named in entry text"; "A separate hidden tag"; "Ideally we'd have separate lines "p" provenance and "a"
address for persons and places"). The place field is where the act was done (C14): a place's "In". An `a:` tag is a
place the line names: its "About". tools/places/about.py writes the tags; the build reads them (placepages.where).

STYLE
 1. The tags. `a:place:<key>` for each row of the gazetteer (sources/places.yaml) the line (`c`) names: a city, a
    U.S. State, a province of China (in Pinyin or in its characters), a region (a Land or Bezirk of the two Germanys, a
    State of India, Viet Bac: rows `kind: region`). `a:polity:<code>` for each nation of sources/polities.yaml the line
    names by name (its register name less its gloss, and the names of NATION_NAMES), or by its adjective or its thread
    (STYLE 9); never by an abbreviation ("U.S."). The form leaves room for the persons
    (`a:name:<key>`) and for `p:` tags beside them. Stored, never shown on the site.
 2. How a name is found: whole words, case kept, the longest name first over all the names at once ("West Berlin" is
    not also Berlin; "New Mexico" is not Mexico; "Republic of China" is not China); a title's words (italics) and a
    link's address are not read (placepages.named_places' rules). Two rows of one name: the one that is no State
    ("New York" is the city), else the first by key.
 3. Exempt names, which may name no place here (the reason for each): placepages.NAMED_PEOPLE; a name of fewer
    than four letters (but SHORT_SAFE: "DMZ", "Huế"); a name that is the surname of a person the calendar tags (the first word of a `name:` tag's
    key: "Jackson", a gazetteer place's only), or of a person its own entry tags, whichever end of the key the surname
    stands at (Michael Birmingham of Maryland; tagged_surnames); a nation's name that names two nations or a man (AMBIGUOUS); "Congo"
    where the line names Brazzaville and nothing settles which (STYLE 10); a place's one word that the calendar writes in lower case three
    times or more ("Split", "Mobile"), at a sentence's head or inside a quotation ("Negro Leaders Split."). "Guinea"
    after "New" is no name (NOT_AFTER). A place's name inside the name of another thing (PART_OF: "District of
    Columbia", "Independence Day", "Madison Square Garden", "Riverside Church", "Mobile Riverine Force"; and any name
    before "County" or "Parish": "Dallas County, Ala.") is exempt (the review of Dec. 17, 2026). An exempt name is tagged
    where the entry's own place field or place tags give the same place (nothing to decide); else it is a row of the
    list for the second pass by eye (tools/places/about.py writes it): the eye adds the tag, or leaves it off.
 4. An entry's `a:place:` and `a:polity:` tags are replaced by what its line names now, in the order met; its other tags
    are kept. A second run changes nothing.
 5. An agreement, a conference, a plan or a spirit called by a city ("the Geneva Agreements", "the Bandung principles",
    "the Warsaw Pact") is no naming of the city (CALLED); nor is a man or a street of the name ("Val Washington", "Phố
    Huế"), nor "ancient Rome" (PART_OF_BEFORE). The owner, Dec. 29, 2026.
 6. `i:place:<key>`, `i:polity:<code>`: a place the line does not name but concerns: implied (Capitol Hill, the site of
    a body named) or addressed (the state a note is sent to). A reader sets them, by patch or by hand; the "Places:" line
    reads them as `a:` tags (placepages.where), and no run here drops them. `x:place:<key>`, `x:polity:<code>`: a name
    the line gives that is no place of the entry's; no `a:` tag is made of it. Neither is shown.
 7. The seat (seat): an entry of a U.S. thread that tells a sitting, vote or bill of either house of Congress, a
    committee's hearing or report, or an act on Capitol Hill, and has no place field, lies at Washington: the run adds
    `i:place:washington`.
 8. An exempt name the words beside it settle (settled): "Washington" is the city but as a man's or the State's; a
    nation or city abroad whose name is a man's too (ABROAD) is itself in another country's thread; one two nations bear
    (TWO_NATIONS) no preposition settles, nor "in Germany" where the line speaks of the East (EAST); any other after "in",
    "at", "near" and the like, or alone at the head ("Montgomery. ") or with its State ("Montgomery, Ala."), is the place.
 9. A nation implied (the owner, Dec. 29, 2026: "places by necessary implication"; "a mechanical "addressed" tag applied
    to all entries in relevant threads"): the nation whose name the entry's own thread, or the nearest thread over it,
    bears ("Burma"; "China: Agriculture"); and the nation of an adjective in the line ("the Congolese negotiators",
    "Soviet missiles"; NATION_OF), but where the word is part of another thing's name or says a language or a descent
    (NOT_NATION_AFTER, NOT_NATION_BEFORE), or is a nickname, alone in quotation marks ("Dutch" Moore). An adjective two nations share ("German", "Korean", "Indian", "Dominican",
    "Guinean") implies none. They are `a:polity:` tags like the rest, and an `x:` tag takes one off.
    Three groups take no nation from their thread (the owner, Dec. 29, 2026: "Keep them, but take off those three
    groups"; thread_lends): the threads "Hong Kong" (it lent the People's Republic) and "West New Guinea" (it lent
    Indonesia), and an entry of the general thread "China" whose line concerns Taiwan, the offshore islands or Hong Kong
    (NOT_OF_CHINA, settled on the 186 such entries of that day). A reader tags those by hand, `i:polity:` (the list:
    notes/places/thread-nations-off-2026-12-30.tsv).
10. The two Congos (congo): "Congo" and "Congolese" are Congo (Brazzaville) where the word is so marked ("Congo
    (Brazzaville)", "Congo-Brazzaville", "Youlou's Congo", "Youlou of the Congo"); and, unmarked, where the entry's
    thread is congo-brazzaville, or the line marks the one Congo and not the other, or names Youlou, or the entry's own
    tags hold that Congo alone, but never in a thread of the other Congo. Else they are the register's Congo
    (Léopoldville); outside its threads, where the line names Brazzaville with none of these, "Congo" is exempt.
11. A town of another State than the gazetteer's town of the name ("Cleveland, Miss.", "Cairo, Ill.", "Lima, Ohio"), or
    a fort, a camp or a new town of it ("Fort Reno", "New Rockford"), is not that town (elsewhere): the line names the
    State, and the town where it has a row of its own (the queue session, Jan. 1, 2027). Where the entry's place field
    holds another town of the name (manchester-uk), that is the one the line names; else its thread's State or nation, its
    `state:` tags or its place's State choose ("Oxford" in a thread of Mississippi's), but for the great cities
    (namesake, regions, FAMOUS). "Columbia" is a town only
    with its State or where the entry's own place says so; else it is exempt (NEEDS_STATE).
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
# The two Congos (STYLE 10): the words that mark the one, and the other, after "Congo" or "Congolese" or before it.
CONGO_CG = re.compile(r"\s?[(–-]\s?(?:the )?Brazzaville")
CONGO_ZR = re.compile(r"\s?[(–-]\s?(?:the )?(?:L[ée]opoldville|Kinshasa)")
CONGO_CG_BEFORE = re.compile(r"Youlou(?:['’]s|,?(?: [\w-]+){0,3} of the(?: Republic of(?: the)?)?)\s$")
CONGO_WORD = re.compile(r"\bCongo(?:lese)?\b")
# The threads that lend no nation, and the words by which an entry of the general China thread is not the People's
# Republic's (STYLE 9): Taiwan, its government and men, its policy papers (NSC 5723), the offshore islands, the
# irregulars, Hong Kong and its papers (NSC 5717, 6007).
LENDS_NONE = {"hong-kong", "west-new-guinea"}
NOT_OF_CHINA = re.compile(
    r"Taiwan|台湾|臺灣|Taip|Formosa|[Oo]ffshore [Ii]sland|(?<!People's )(?<!People’s )Republic of China|\bthe Republic\b(?! of)|\bGRC\b|"
    r"Nationalist|Kuomintang|\bKMT\b|Chiang|Lei Chen|Chen Cheng|\bYeh\b|Tsiang|Drumright|McConaughy|irregulars|Quemoy|"
    r"\bMatsu\b|Pescadores|Penghu|Hong Kong|香港|Kowloon|\bNSC (?:5717|5723|6007)\b")
# "Guinea" after one of these words is another place, and no name at all (STYLE 3).
NOT_AFTER = {"Guinea": ("New", "Portuguese", "Spanish", "Equatorial", "Papua", "French")}
# A place's name inside the name of another thing (STYLE 3): the words before it, or after it, that make the longer name.
PART_OF_BEFORE = {"Columbia": ("District of", "British", "Radio"), "Huế": ("Phố", "phố"), "Moscow": ("Warren",),
                  "Houston": ("Sam",), "Rome": ("ancient", "Treaty of"), "Paris": ("Treaty of",),
                  "Washington": ("Val", "George", "Martha", "Booker", "Walter", "Bennetta", "T.", "Fort", "Port", "Mount"), "Berlin": ("Isaiah", "Irving"),
                  "London": ("Kurt", "Jack"), "Lincoln": ("Abraham", "President", "Evelyn", "Mrs.")}
# A pact, a meeting or a manner of thinking called by the city (STYLE 5).
CALLED = re.compile(r"^(?:['’]s)? ?(?:\d{4} )?(?:[Aa]greements?|[Aa]ccords?|[Pp]rotocols?|[Pp]rinciples?|[Dd]eclarations?|[Tt]reat(?:y|ies)|[Pp]acts?|"
                    r"[Ss]pirit|[Ff]ormula|Conferences?|Conventions?|[Cc]ommuniqu[eé]|[Pp]rogram(?:me)?|Club|"
                    r"Post|Evening|Star|Monument|Daily|News|Times|Herald|Tribune|Street|Avenue|[Ss]ettlement)\b")
PART_OF_AFTER = {"Independence": ("Day", "Palace", "Hall", "Square", "Avenue", "Party"),
                 "Madison": ("Square", "Avenue"), "Riverside": ("Church", "Drive"), "Mobile": ("Riverine",), "Ruhr": ("Zeitung",)}
PART_OF_ANY_AFTER = ("County", "Parish", "Hall", "Street", "Road", "House", "Room", "Angus")
# A town whose bare name is nearly always another thing's (Columbia: the university, the river, the network; STYLE 11)
NEEDS_STATE = {"Columbia"}
BARE_WHY = "a town's name that, without its State, is nearly always another thing's"


# An exempt name the words beside it settle (STYLE 8).
STATES = (r"Ala\.|Ariz\.|Ark\.|Cal(?:if)?\.|Colo\.|Conn\.|Del\.|Fla\.|Ga\.|Ill\.|Ind\.|Kans?\.|Ky\.|La\.|Me\.|Md\.|Mass\.|Mich\.|Minn\.|Miss\.|Mo\.|Mont\.|"
          r"Neb\.|Nev\.|N\.H\.|N\.J\.|N\.M\.|N\.Y\.|N\.C\.|N\.D\.|Okla\.|Oreg?\.|Pa\.|R\.I\.|S\.C\.|S\.D\.|Tenn\.|Tex\.|Vt\.|Va\.|Wash\.|W\. ?Va\.|Wisc?\.|Wyo\.|"
          r"Ohio|Iowa|Utah|Texas|Oregon|Idaho|Maine|Hawaii|Alaska")
SPELLED = {"Ala.": "Alabama", "Ariz.": "Arizona", "Ark.": "Arkansas", "Cal.": "California", "Calif.": "California",
           "Colo.": "Colorado", "Conn.": "Connecticut", "Del.": "Delaware", "Fla.": "Florida", "Ga.": "Georgia",
           "Ill.": "Illinois", "Ind.": "Indiana", "Kan.": "Kansas", "Kans.": "Kansas", "Ky.": "Kentucky",
           "La.": "Louisiana", "Me.": "Maine", "Md.": "Maryland", "Mass.": "Massachusetts", "Mich.": "Michigan",
           "Minn.": "Minnesota", "Miss.": "Mississippi", "Mo.": "Missouri", "Mont.": "Montana", "Neb.": "Nebraska",
           "Nev.": "Nevada", "N.H.": "New Hampshire", "N.J.": "New Jersey", "N.M.": "New Mexico", "N.Y.": "New York",
           "N.C.": "North Carolina", "N.D.": "North Dakota", "Okla.": "Oklahoma", "Or.": "Oregon", "Ore.": "Oregon",
           "Pa.": "Pennsylvania", "R.I.": "Rhode Island", "S.C.": "South Carolina", "S.D.": "South Dakota",
           "Tenn.": "Tennessee", "Tex.": "Texas", "Vt.": "Vermont", "Va.": "Virginia", "Wash.": "Washington",
           "W. Va.": "West Virginia", "Wis.": "Wisconsin", "Wisc.": "Wisconsin", "Wyo.": "Wyoming"}
STATE_AFTER = re.compile(rf"^, (?:{STATES})(?=\W|$)")
AFTER_AT = re.compile(r"^(?:[.,;:)]|$| (?!and\b|[A-Z(]))")
ABROAD = {"Jordan", "Chad", "Aden", "Goa", "Oran", "Colombo", "Holland"}
CITY_ALWAYS = {"Washington"}
TWO_NATIONS = {"Korea", "Vietnam", "Viet Nam", "Punjab"}      # "in Korea" does not say which
# "in Germany" is the Federal Republic, but where the line speaks of the East, of the Reich, or of Germany as a whole
EAST = re.compile(r"\bEast|\bUlbricht|\bPankow|\bDDR\b|\bGDR\b|\bHitler|\bNazi|\bReich\b|[Rr]eunifi|\b19[1-4]\d\b|\bboth\b|\btwo Germ"
                  r"|(?:Soviet|Russian)s?(?:['’]s?)? (?:[Tt]roops|[Ff]orces|[Dd]ivisions|[Aa]rm(?:y|ies)|[Mm]issiles)")




def settled(name, before, after, us):
    """True where an exempt name is the place (STYLE 8). us: the entry is a U.S. thread's (None: not known)."""
    if name in TWO_NATIONS or (name == "Germany" and EAST.search(before + name + after)):
        return False
    if name in CITY_ALWAYS:
        return not re.match(r"(?:['’]s)? (?:State|Territory|Gov\.|Irving|Platt)\b", after)
    if name in ABROAD and us is False:
        return not re.search(r"[A-Z][\w.]*\s$", before) or bool(re.search(r"[.:;]\s$", before))
    if STATE_AFTER.match(after) or (not before and after.startswith(". ")):
        return True
    m = re.search(r"\b(?:in|at|near|outside|around|visits?|leaves?|reach(?:es)?|northern|southern|eastern|western)\s$", before, re.I)
    return bool(m) and bool(AFTER_AT.match(after)) and not re.match(r"['’]s\b", after)


# A nation's adjective -> its code (STYLE 9).
NATION_OF = {a: k for k, v in {
    "af": "Afghan", "al": "Albanian", "dz": "Algerian", "ar": "Argentine", "au": "Australian", "at": "Austrian", "be": "Belgian",
    "bo": "Bolivian", "br": "Brazilian", "bg": "Bulgarian", "bu": "Burmese", "kh": "Cambodian", "ca": "Canadian", "lk": "Ceylonese",
    "cl": "Chilean", "co": "Colombian", "zr": "Congolese", "cu": "Cuban", "cy": "Cypriot", "cs": "Czechoslovak|Czechoslovakian",
    "dk": "Danish", "ec": "Ecuadorean|Ecuadorian", "uar": "Egyptian", "et": "Ethiopian", "fi": "Finnish", "fr": "French", "gh": "Ghanaian",
    "gr": "Greek", "gt": "Guatemalan", "ht": "Haitian", "hn": "Honduran", "hu": "Hungarian", "id": "Indonesian", "ir": "Iranian",
    "iq": "Iraqi", "il": "Israeli", "it": "Italian", "jm": "Jamaican", "jp": "Japanese", "jo": "Jordanian", "ke": "Kenyan",
    "kw": "Kuwaiti", "la": "Lao|Laotian", "lb": "Lebanese", "ly": "Libyan", "ml": "Malian", "mr": "Mauritanian", "mx": "Mexican",
    "mn": "Mongolian", "ma": "Moroccan", "np": "Nepalese|Nepali", "ni": "Nicaraguan", "ng": "Nigerian", "dprk": "North Korean",
    "drv": "North Vietnamese", "no": "Norwegian", "pk": "Pakistani", "pa": "Panamanian", "py": "Paraguayan", "pe": "Peruvian",
    "ph": "Philippine|Filipino", "pl": "Polish", "pt": "Portuguese", "rh": "Rhodesian", "ro": "Rumanian|Romanian", "sa": "Saudi",
    "sn": "Senegalese", "so": "Somali", "za": "South African", "rok": "South Korean", "rvn": "South Vietnamese", "ussr": "Soviet|Soviets|Russian|Russians",
    "es": "Spanish", "sd": "Sudanese", "se": "Swedish", "ch": "Swiss", "sy": "Syrian", "th": "Thai", "tn": "Tunisian", "tr": "Turkish",
    "uk": "British", "uy": "Uruguayan", "ve": "Venezuelan", "de": "West German", "ddr": "East German", "ye": "Yemeni",
    "yu": "Yugoslav|Yugoslavian", "prc": "Chinese", "nl": "Dutch", "is": "Icelandic", "ie": "Irish", "roc": "Chinese Nationalist|Nationalist Chinese",
}.items() for a in v.split("|")}
NATION_ADJ = re.compile(r"(?:(?<![\w-])|(?<=\b[Aa]nti-)|(?<=\b[Pp]ro-))(?:" + "|".join(sorted(map(re.escape, NATION_OF), key=len, reverse=True)) + r")(?![\w-])")
NOT_NATION_AFTER = re.compile(r"^(?:['’]s? | )?(?:Americans?|Canadians?|Columbia|Honduras|Guiana|Guinea|Togo|Somaliland|Cameroons?|Catholics?|"
                              r"Quarter|Room|Lick|Hill|Congo|Sudan|Equatorial|Polynesia|Cypriots?|language|speak\w*|text|"
                              r"restaurant|cuisine|cooking|food|wine|toast|horn|doors?|cheese|accent|descent|origin|ancestry|name|word|gives?|"
                              r"has|roulette|Tea|Orthodox|prints?|reads?|says?|Harlem|West Indies|Broadcasting|Petroleum|Leyland|Airways|and Creole|Embassy Row|War\b(?! Min| Off))\b")
NOT_NATION_BEFORE = re.compile(r"(?:\b(?:[Ii]n|into|from|speaks?|speaking|of|knows?|knowing|learn\w*|stud\w+|teach\w*|(?:French|English|German|Spanish) and|good|fluent|perfect|poor|the paper's|Pennsylvania|Overseas|overseas|the|[Aa]nti|pro|ethnic|born)|[\w.]+-) $")
LANGUAGE_AFTER = re.compile(r"^(?:[.,;:)]|$| (?:and|or|as|by|on|the|a|to|at)\b)")


SETTLES = ("a person's name (NAMED_PEOPLE)", "a tagged person's surname", "names two places, or a man", "under four letters")
TAGGED_WHY = "the surname of a person tagged on the entry"
SETTLES += (TAGGED_WHY,)
# a thread's code name that is a place's too: no place in the thread's entries, or in those it is also in
CODE_NAMES = {("Pennsylvania", "vietnam-pennsylvania")}       # the channel to Hanoi through Kissinger, 1967
CALLED_WHY = "a pact, a meeting or the like called by the city"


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
                head, _, st = f.rpartition(", ")          # "Freeport, Tex." where the line writes "Freeport, Texas"
                if head and st in SPELLED:
                    out.setdefault(f"{head}, {SPELLED[st]}", str(r["key"]))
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


class Names:
    """One pattern of all the names, the longest first (STYLE 2), as a compiled pattern's finditer; a word that begins no
    name is passed over without trying them (some three thousand)."""

    def __init__(self, names):
        by = {}
        for n in sorted(names, key=len, reverse=True):
            by.setdefault(re.match(r"\w+|\W", n).group(0), []).append(n)
        self.by = {w: re.compile(rf"(?:{'|'.join(map(re.escape, ns))})(?![\w-])") for w, ns in by.items()}
        self.word = re.compile(r"(?<![\w-])\w+|(?<![\w-])[^\w\s-]")

    def finditer(self, text):
        at = 0
        for w in self.word.finditer(text):
            rx = self.by.get(w.group(0)) if w.start() >= at else None
            m = rx.match(text, w.start()) if rx else None
            if m:
                at = m.end()
                yield m


class Index:
    """The names a line may give a place, one pattern (STYLE 2), and which are exempt (STYLE 3)."""

    def __init__(self, series=None, people=None, common=None):
        from . import placepages, places
        self.of = {}                                     # name -> (namespace, key)
        for n, k in _gazetteer_names().items():
            self.of[n] = (NS_PLACE, k)
        for n, k in _nation_names().items():
            r = places.get(self.of[n][1]) if n in self.of else None
            if r is None or r.get("kind") not in ("state", "region"):      # a nation with a row of its own (Belgium) is the nation
                self.of[n] = (NS_POLITY, k)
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
        self.cities = {n for n, (ns, k) in self.of.items() if ns == NS_PLACE    # a city's or town's name (STYLE 5)
                       and (places.get(k) or {}).get("kind") not in ("state", "region")}
        common = common_words(series) if common is None else set(common)
        self.common = {n for n, (ns, _) in self.of.items()       # a place's one word, a word of the language too
                       if ns == NS_PLACE and " " not in n and n.lower() in common and n not in self.why}
        self.rx = Names(self.of) if self.of else None
        self.provinces = {}                              # a province of China's unit -> its gazetteer key
        from . import cnmap
        for k, p in cnmap.gazetteer().items():
            if p.get("area") and p.get("unit"):
                self.provinces.setdefault(p["unit"], k)


def thread_lends(e, text):
    """False where the entry's thread is to lend it no nation (STYLE 9)."""
    t = str(e.get("thread"))
    return not (t in LENDS_NONE or (t == "china" and NOT_OF_CHINA.search(text)))


def congo(e, text, m):
    """The code of the Congo a match of "Congo" or "Congolese" in the line names, or None where nothing settles it
    (STYLE 10)."""
    def mark(x):
        after = text[x.end():]
        return "cg" if CONGO_CG.match(after) or CONGO_CG_BEFORE.search(text[:x.start()]) else "zr" if CONGO_ZR.match(after) else None
    own = mark(m)
    if own:
        return own
    t, stored = str(e.get("thread")), {str(g).split(":", 1)[-1] for g in e.get("tags") or [] if str(g).startswith(("polity:", "i:polity:"))}
    if t == "congo-brazzaville":
        return "cg"
    if t == "congo" or t.startswith("congo-"):
        return "zr"
    marks = {mark(x) for x in CONGO_WORD.finditer(text)} - {None}
    held = {g.split(":")[-1] for g in stored} & {"cg", "zr"}
    if marks == {"cg"} or held == {"cg"} or (not marks and "Youlou" in text):
        return "cg"
    return None if "Brazzaville" in text and not marks else "zr"


def implied(e, text, nation):
    """The codes of the nations an entry implies, its thread's (`nation`) and its adjectives' (STYLE 9)."""
    out = [nation] if nation and thread_lends(e, text) else []
    for m in NATION_ADJ.finditer(text):
        before, after = text[:m.start()], text[m.end():]
        if NOT_NATION_AFTER.match(after):                          # Greek and Turkish Cypriots are of Cyprus
            continue
        if before.endswith('"') and after.startswith('"'):          # a nickname: "Dutch" Moore
            continue
        if NOT_NATION_BEFORE.search(before) and LANGUAGE_AFTER.match(after) and m.group(0) not in ("Soviets", "Russians"):
            continue                                                # "in French", "from the Spanish"
        k = NATION_OF[m.group(0)]
        out.append((congo(e, text, m) or k) if m.group(0) == "Congolese" else k)
    return [NS_POLITY + k for k in dict.fromkeys(out)]


def thread_nations(cal, idx):
    """{thread: the code of the nation its name, or that of the nearest thread over it, is} (STYLE 9)."""
    T, out = cal.threads() if hasattr(cal, "threads") else {}, {}
    for t in T:
        for x in reversed(cal.thread_line(t)):
            hit = (NS_POLITY, "cg") if x == "congo-brazzaville" else idx.of.get(str((T.get(x) or {}).get("s")).split(":")[-1].strip())
            if hit and hit[0] == NS_POLITY:
                out[t] = hit[1]
                break
    return out


def _text(c):
    from . import fields
    return re.sub(r"\*[^*\n]+\*", " ", fields._strip_markup(str(c or "")))


def tagged_surnames(e):
    """{surname, small letters}: of the persons the entry's own `name:` tags give, whichever end of the key it stands
    at ("birmingham-michael-j", "michael-birmingham"; STYLE 3)."""
    out = set()
    for g in e.get("tags") or []:
        if str(g).startswith("name:"):
            ws = str(g)[5:].split("-")
            out |= {ws[0], ws[-1]}
    return out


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


def elsewhere(name, k, before, after):
    """(another town of the name?, its State's gazetteer key or None): the words beside a town's name give a State that is
    not its own ("Cleveland, Miss.", "Lima, Ohio, insurance"), or make it a fort's, a camp's or a new town's ("Fort
    Reno", "New Rockford") (STYLE 11). A State written in full counts only where it closes the phrase and no list runs
    there ("Minnesota, New York, Ohio and")."""
    from . import placepages, places
    row = places.get(k) or {}
    if row.get("kind") in ("state", "region") or "," in name:
        return False, None
    m = STATE_AFTER.match(after)
    st = m.group(0)[2:].strip() if m else ""
    if st and not st.endswith(".") and (not re.match(r"[,.:;)]|$", after[m.end():]) or re.search(r",\s*$", before)):
        st = ""
    if st:
        full = SPELLED.get(st.replace("W.Va.", "W. Va."), st)
        rows = {r["name"]: c for c, r in placepages.states().items()}
        code = next((c for n, c in rows.items() if n.split(",")[0] in (full, f"{full} State")), None)
        two = re.match(rf"^, (?:{STATES})[-–](?:{STATES})", after)           # "Bristol, Va.-Tenn.": a town of both
        if code and not two and str(row.get("st") or "").upper() != code:
            return True, str(placepages.states()[code]["key"])
    return bool(re.search(r"\b(?:Fort|Camp|New) $", before)), None


# Cities no thread turns into a lesser town of the name: London, Ohio, is written with its State (STYLE 11)
FAMOUS = {"amsterdam", "athens", "berlin", "cairo", "geneva", "london", "rome", "stuttgart", "venice"}
_SAME = {}


def namesakes(name):
    """The gazetteer's towns of a name ("Oxford": oxford, oxford-ms, oxford-oh), no State or region among them."""
    from . import places
    rows, _ = places._load()
    if _SAME.get("of") is not rows:
        by = {}
        for r in rows:
            if r.get("kind") not in ("state", "region"):
                by.setdefault(re.sub(r",.*", "", str(r.get("name"))), []).append(r)
        _SAME.update(of=rows, by=by)
    return _SAME["by"].get(name, [])


def regions(e, nation=None):
    """The States and nations an entry is about by its thread's name, its other threads', its `state:` tags and its place
    field: {"ms", "uk"} (STYLE 11)."""
    from . import placepages, places
    slug = {c.lower(): re.sub(r",.*", "", r["name"]).replace(" State", "").lower().replace(" ", "-") for c, r in placepages.states().items()}
    out = {nation} if nation else set()
    for t in [e.get("thread"), *(e.get("also") or [])]:
        ws = "-" + str(t) + "-"
        hit = {c for c, n in slug.items() if f"-{n}-" in ws}
        out |= hit - ({"va"} if "wv" in hit else set()) - ({"ks"} if "ar" in hit else set())
    out |= {str(g)[6:].lower() for g in e.get("tags") or [] if str(g).startswith("state:")}
    for k in places.keys(e):
        r = places.get(k) or {}
        out |= {str(r.get(f)).lower() for f in ("st", "in") if r.get(f)}
    return out


def namesake(e, name, k, nation=None):
    """The gazetteer key of the town of this name that the entry means, where it is not `k`: the one its place field holds
    (an entry at Manchester, England, that writes "Manchester"), else the one town of the name in the States and nations
    the entry is about, where `k` is in none of them ("Oxford" in a thread of Mississippi's; STYLE 11); or None."""
    from . import places
    if "," in name:
        return None
    rows, mine = namesakes(name), [places.get(x) for x in places.keys(e)]
    held = [str(r["key"]) for r in mine if r and re.sub(r",.*", "", str(r.get("name"))) == name]      # New York State too
    if held:
        return held[0] if k not in held else None
    if k in FAMOUS:
        return None
    here = regions(e, nation)
    near = [str(r["key"]) for r in rows if str(r.get("st") or r.get("in")).lower() in here]
    return near[0] if len(near) == 1 and k not in near else None


def about(e, idx, us=None, nation=None):
    """(tags, exempt): the `a:` tags an entry's line gives, in the order met (STYLE 1, 2, 4), and the exempt names it
    holds that its own places do not settle, [(name, tag, reason, the words around it)]."""
    from . import placepages
    text = _text(e.get("c"))
    tags, exempt, have = [], [], None
    for m in (idx.rx.finditer(text) if idx.rx is not None and text else []):
        name = m.group(0)
        ns, k = idx.of[name]
        which = congo(e, text, m) if name == "Congo" else k
        if ns == NS_PLACE:
            other, state = elsewhere(name, k, text[:m.start()], text[m.end():])
            if other and not state:
                continue
            which = state or namesake(e, name, k, nation) or which
        tag = ns + (which or k)
        if tag in tags or "x:" + tag[2:] in (e.get("tags") or []):
            continue
        before = text[:m.start()].split()
        if before and before[-1] in NOT_AFTER.get(name, ()):
            continue
        if any((name, t) in CODE_NAMES for t in [e.get("thread"), *(e.get("also") or [])]):
            continue
        why = idx.why.get(name)
        if why is None and name in idx.cities and CALLED.match(text[m.end():]):
            why = CALLED_WHY
        if why is None and ns == NS_PLACE and " " not in name and name.lower() in tagged_surnames(e):
            why = TAGGED_WHY
        if why is None and part_of(name, text[:m.start()], text[m.end():]):
            why = "a word of a longer name that names another thing"
        if why is None and which is None:
            why = "the line names another place of the name"
        if why is None and name in idx.common and (re.search(r'(?:^|[.!?]["\']?\s+|["(]\s*)$', text[:m.start()])
                                                   or text[:m.start()].count('"') % 2):
            why = "a word of the language, at a sentence's head or in a quotation"
        if why is None and name in NEEDS_STATE and not STATE_AFTER.match(text[m.end():]):
            why = BARE_WHY
        if why in SETTLES and settled(name, text[:m.start()], text[m.end():], us):
            why = None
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


# STYLE 7: the acts of Congress and its committees, by their usual words.
_BODY = (r"(?:the )?(?:U\.S\. )?(?:House|Senate|Congress|(?:House|Senate|Joint)(?: [A-Z][\w'’]+| and| on| of| the){1,7}? (?:[Cc]ommittee|[Ss]ubcommittee)|"
         r"House (?:Rules|Banking|Judiciary|Appropriations|Armed Services|Foreign Affairs|Labor|Commerce|Agriculture)|"
         r"Senate (?:Rules|Banking|Judiciary|Appropriations|Armed Services|Foreign Relations|Labor|Commerce|Finance|Interior)|Ways and Means)")
_ACT = (r"(?:passes|passed|rejects?|rejected|adopts?|adopted|votes?|voted|kills?|recommits?|tables?|tabled|approves?|approved|confirms?|confirmed|reports?|"
        r"reported|orders|clears?|cleared|opens|opened|convenes?|adjourns?|debates?|hears|agrees|sustains|overrides|refuses|sends|resumes|begins|cuts|adds|restores|invokes)")
SEAT = re.compile(rf"\bCapitol Hill\b|\bthe (?:House|Senate) floor\b|\b{_BODY}(?:,[^.;:]{{0,60}},)? {_ACT}\b|\b(?:House|Senate) hearings?\b|"
                  r"voteview\.com/rollcall|\bbills? introduced\b|\bCleared: ")
SEAT_NOT = re.compile(r"(?:Texas|Mississippi|Alabama|Georgia|Virginia|State|New York|California|Louisiana|Maryland|Florida|Carolina|Ohio|Michigan|Illinois|Indiana|Albany|Tennessee"
                      r"|Arkansas|Kansas|Pennsylvania|Hawaii|Jersey|Philippine|French|Belgian|legislature|Legislature|Assembly)")


def seat(e, us):
    """True where the entry is Congress's, by its line, and has no place of its own (STYLE 7). us: its thread is a U.S. one."""
    from . import places
    c = str(e.get("c") or "")
    if not us or str(e.get("thread")).startswith("elections") or places.keys(e) or re.match(r"(?:The President|Eisenhower|Kennedy|Johnson|Nixon) signs", c) \
            or not SEAT.search(c) or SEAT_NOT.search(_text(c)[:160]):
        return False
    tags = {str(t) for t in e.get("tags") or []}
    return not any(t.startswith("a:place:") for t in tags) and not tags & {"i:place:washington", "x:place:washington", "city:washington", "place:washington"} \
        and not any(t.startswith(("city:", "place:")) for t in tags)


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
