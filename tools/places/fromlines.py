"""Places by script (ruling 88 as amended; rulings 92, 93; the owner, Nov. 28, 2026: "can we do this programmatically?
... it certainly shouldn't take 100 million readers"; Nov. 29: "Do everything by script that can be done by script").
It writes one patch: the place field of every calendar entry whose line opens with its place or places, and the
gazetteer rows those lines and the rest of the calendar need, looked up in the public gazetteers.

    python3 -I tools/places/fromlines.py --data DIR [--patch P] [--list T] [--stats] [--debug F]

DIR holds the downloads, as fetched and never unpacked (STYLE 6): the Census Bureau's 2023 Gazetteer Files for places
and counties (2023_Gaz_place_national.zip, 2023_Gaz_counties_national.zip) and its population estimates of places
(sub-est2023.csv); GeoNames' cities500.zip, admin1CodesASCII.txt and country files (VN.zip, CN.zip, LA.zip, KH.zip,
KR.zip, KP.zip, TW.zip, TH.zip). Writes the patch (inbox/2026-11-29-places-script.yaml) and the list for the owner
(notes/places/script-ambiguous-2026-11-29.tsv). Merges nothing.

STYLE
 1. Who takes a place. A calendar entry with no `place:` whose line opens with a gazetteer place: the line's first
    words (after "In " or "At ") a gazetteer name (a row's name, its dated names, its bare name before ", St.", an
    alias of one word, a spelling STYLE 4 found), whole, followed by ".", ":", ";", ",", " and" or " then", or by a
    State's abbreviation that ends the sentence ("Hainan Island, Feb. 6-10."; "Charlotte: ..."; "Peking, the Yinian
    Tang."; "Worcester, Mass. Edward Kennedy ..."); a row abroad also before " Island". A place named after it in the
    same run is another ("Warsaw, Berlin."; "Albuquerque, then California"), the last of a run of subjects too
    ("Heilongjiang, Shandong and Sichuan act"; "Hanoi and Moscow sign"); a State, province or nation right after a
    place is its qualifier, not another ("Luoding, Guangdong"; "Takhli, Thailand"; MUNICIPALITIES are places). Then
    every later sentence that opens with a place and a colon, a date before or after it allowed ("Durham: ...
    Winston-Salem: ..."; "Nov. 18, Los Angeles: ..."; "Seoul, June 19-20: ..."), in the line's order, each once, no
    cap. A line whose first sentence names no place takes the colon places where its second sentence opens with one
    and its first is short and names no one ("The sit-ins spread. Durham: ..."; not "Kennedy and Macmillan by
    telephone, 11 p.m. London: ..."). The op: `place: {id, at, basis: c}`.
 2. What stops a name (each stop is listed, with the reason):
    - a person's name: the entry's own `name:` tags give it as a surname, unless a tag of the place stands with it
      ("Houston, the CIA's General Counsel"; "Mansfield: ..."); LEAD_PEOPLE (read by eye, with its man); a name of
      placepages.NAMED_PEOPLE ("Washington", "Charlotte") stands only on a colon, a State after it or a tag of the place;
    - a code name: CODE_NAMES, a name in its subthread (read by eye: "Pennsylvania" in vietnam-pennsylvania);
    - a town's bare name ("Marion" for "Marion, Ill."): taken only where the entry has the town's tag or its State's,
      or lies in that State's thread, and the name is no calendar surname; a county name one State alone has
      ("Westchester County") needs none. Where the bare row was a U.S. place and the entry's nations are the United
      States alone, the name abroad is not taken in its place ("Athens." on a Georgia judge is not Greece);
    - the tags place it elsewhere: the entry has place tags (`city:`, `state:`, `place:`, `province:`), all abroad and
      the name American, or all American and the name abroad: an operation's name ("Buffalo" over
      `place:con-thien`, the Marines' operation of 1967);
    - two rows of one name are told apart by the entry's tags of place (a `city:` or `place:` tag of the row, a
      `state:` tag of its State), then by the nations of its threads and tags (polities.yaml, `threads`); a State and
      its city of one name: the State where the State is tagged and the city is not, else the city ("New York");
      where two still fit, no op, and the entry is listed.
 3. New gazetteer rows. Names in calendar lines (every entry, placed or not) that the forms below mark as places and
    that no row names (its name, its bare name, a dated name, an alias's words, its key's words):
    `colon` a sentence opening with the name and a colon, where another sentence of the line opens with a gazetteer
    place and a colon (places in turn: "Winston-Salem: ..."; not "Cosby: ..."); `lead` a line opening with the name
    and a full stop; `state` "X, Ala." (a Bluebook abbreviation, or the common variants); `county` "X County",
    "X Parish", and "X county" (China's, named "X county" as the gazetteer's county rows are; one of four letters or
    fewer only with its province); `province` "X province"; `at` "at X"; `in` "X, Thailand", "X, Guangdong" (a nation
    of the register, a PRC province of 1966, a Vietnamese province of the gazetteer). Quotations and titles are not
    read. Not a name: a possessive ("at Aung San's tomb"); a word of NOT_PLACE (an office, a body, a party, a
    month); REGIONS and the nations; a name with no lower-case letter or with a word of one letter ("CIA", "L.");
    a person's name (any run of the words of a calendar `name:` tag's key, sources/people.yaml); an institution's
    (the calendar writes "X University", "X College" ...) or a word the calendar writes in lower case three times
    or more ("Gas", "Branch"), unless a State follows it.
 4. The lookup. Where the name may lie: in a `state` or `county` form, that State; else the entry's `state:` tags and
    its State thread's State; else the United States if the nations of the entry's threads and tags hold it. Abroad:
    the nation or province the form names; else the nations of the entry's threads and tags. The Census rows (a
    place's name less its kind, "city", "CDP"; a county's name) and the GeoNames rows (class P or A; its name or its
    ASCII form, folded, less a kind word, "Xian", "Tỉnh"; a "county" form only a county-level unit or seat) of that
    name in those regions: rows within NEAR_KM of one another are one place. Spellings of one folded name are one
    name, written as the calendar writes it most often. Exactly one place: a `place-key` op. More than one: the name
    goes to the list for the owner, with its candidates; so too one name abroad that settles to two places in two
    lines (the build could not tell them apart). None: counted, not listed. The gazetteer's place under another
    spelling (a GeoNames town of the place that also bears a gazetteer name of its nation, close in spelling:
    "Quy Nhơn" is "Qui Nhơn", "Chợ Lớn" is "Cholon"; not "Puyang" for "Wanxian") takes no row: it is listed, and read
    as the gazetteer's place in STYLE 1.
 5. The row (G1-G3 of notes/briefs/places.md; notes/guide/entries.md, "Places"). United States: the name as the
    Census has it, with its State's Bluebook abbreviation where the place had under 75,000 people in the Census's
    2020 base (a place the estimates lack, a CDP, counts as under; 1960's census not read), or where another U.S. row,
    new or old, has the same name ("Fayetteville, Ark.", "Fayetteville, N.C."); a town under 75,000 takes a row only
    where a line writes it with its State, or opens with it on an entry of that State; a county "X County, Ala.";
    key the name folded (store.slug's folding), the State's code after where another State has a place of that name
    or the key is taken, a county's always; zone the State's (sources/daylight-time.yaml), in a State of two zones the
    zone GeoNames gives the nearest town of that State with one of them. Abroad: the line's form (its diacritics);
    key the name folded, the polity after where it is taken; `in` the polity (GeoNames' country, the register's
    code: VN north of 17 degrees `drv`, south `rvn`; CN `prc`; TW `roc`; KR `rok`; KP `dprk`; the Soviet republics
    `ussr`; DE's eastern Lander `ddr`; the rest by ISO_POLITY or the register; a polity the register lacks: listed);
    zone G3's (ZONE_OF), else GeoNames'.
 6. The downloads are read from their zip files and CSVs as data, by `python3 -I`; nothing in them is run.
"""
import argparse
import collections
import csv
import difflib
import io
import math
import os
import re
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PATCH = os.path.join("inbox", "2026-11-29-places-script.yaml")
LIST = os.path.join("notes", "places", "script-ambiguous-2026-11-29.tsv")
PATCH_ID = "2026-11-29-places-script"

BLUEBOOK = dict(AL="Ala.", AK="Alaska", AZ="Ariz.", AR="Ark.", CA="Cal.", CO="Colo.", CT="Conn.", DE="Del.",
                DC="D.C.", FL="Fla.", GA="Ga.", HI="Haw.", ID="Idaho", IL="Ill.", IN="Ind.", IA="Iowa", KS="Kan.",
                KY="Ky.", LA="La.", ME="Me.", MD="Md.", MA="Mass.", MI="Mich.", MN="Minn.", MS="Miss.", MO="Mo.",
                MT="Mont.", NE="Neb.", NV="Nev.", NH="N.H.", NJ="N.J.", NM="N.M.", NY="N.Y.", NC="N.C.", ND="N.D.",
                OH="Ohio", OK="Okla.", OR="Or.", PA="Pa.", RI="R.I.", SC="S.C.", SD="S.D.", TN="Tenn.", TX="Tex.",
                UT="Utah", VT="Vt.", VA="Va.", WA="Wash.", WV="W. Va.", WI="Wis.", WY="Wyo.")   # congress.py's
ABBR = {v: k for k, v in BLUEBOOK.items()}
ABBR.update({"Calif.": "CA", "Ore.": "OR", "N. Dak.": "ND", "S. Dak.": "SD", "N.Dak.": "ND", "S.Dak.": "SD",
             "W.Va.": "WV", "Penn.": "PA", "Wisc.": "WI", "Mass": "MA"})
del ABBR["Mass"]
STATE_NAME = dict(AL="Alabama", AK="Alaska", AZ="Arizona", AR="Arkansas", CA="California", CO="Colorado",
                  CT="Connecticut", DE="Delaware", DC="District of Columbia", FL="Florida", GA="Georgia", HI="Hawaii",
                  ID="Idaho", IL="Illinois", IN="Indiana", IA="Iowa", KS="Kansas", KY="Kentucky", LA="Louisiana",
                  ME="Maine", MD="Maryland", MA="Massachusetts", MI="Michigan", MN="Minnesota", MS="Mississippi",
                  MO="Missouri", MT="Montana", NE="Nebraska", NV="Nevada", NH="New Hampshire", NJ="New Jersey",
                  NM="New Mexico", NY="New York", NC="North Carolina", ND="North Dakota", OH="Ohio", OK="Oklahoma",
                  OR="Oregon", PA="Pennsylvania", RI="Rhode Island", SC="South Carolina", SD="South Dakota",
                  TN="Tennessee", TX="Texas", UT="Utah", VT="Vermont", VA="Virginia", WA="Washington",
                  WV="West Virginia", WI="Wisconsin", WY="Wyoming")
STATE_CODE = {v: k for k, v in STATE_NAME.items()}
BIG = 75000                     # STYLE 5: a U.S. place of this many people or more goes without its State

# STYLE 2: names that open lines as a man's, read by eye (Nov. 29, 2026).
LEAD_PEOPLE = {"Dearborn": "Henry Dearborn, the American consul in Ciudad Trujillo (1960-61)"}

# STYLE 2: a name that opens a subthread's lines as its code name, read by eye (Nov. 29, 2026): (name, thread).
CODE_NAMES = {("Pennsylvania", "vietnam-pennsylvania"): "the channel to Hanoi through Kissinger, Marcovich and Aubrac, "
                                                        "1967"}

# STYLE 3: words that make a capitalized run no place.
NOT_PLACE = set("""
The A An This That These Those Each Every All Some Both Several Six Seventeen One Two Three Four Five Ten
In At On Of By For From To With Without After Before Under Over Into Among Between Against
Mr Mrs Ms Dr Gen Lt Col Maj Capt Adm Sen Rep Gov Judge Justice President Vice Secretary Minister Premier Prince
Ambassador General Governor Mayor Senator Representative Chairman Director Chief Commander Bishop Father Pope King
Queen Emperor Chancellor Marshal Colonel Major Captain Admiral Sergeant Private Deputy Assistant Under Acting Speaker
Comrade Comrades Professor Reverend Rev Sir Lord Lady Madame Mme Crown
State States Department Defense Treasury Commerce Labor Interior Agriculture Navy Army Air Force Marines Marine
Corps Division Regiment Battalion Company Brigade Squadron Wing Group Fleet Command Headquarters Staff Joint Chiefs
Senate House Congress Committee Subcommittee Council Assembly Court Commission Board Bureau Office Agency Service
Administration Authority Conference Congress Convention Caucus Party Front League Union Association Federation
Society Institute University College School Academy Seminary Hospital Church Cathedral Temple Pagoda Mosque Hotel
Hall Building Center Centre Club Station Airport Base Camp Field Ranch Farm Plant Mill Works Mine Bank Company Inc
Corporation Club Press Radio Television News Times Post Journal Herald Tribune Daily Review Magazine Agency
Republican Republicans Democratic Democrats Democrat Independent Independents Socialist Socialists Communist
Communists Conservative Conservatives Liberal Liberals Labour Nationalist Nationalists Workers Party
Comment Present Decided Check Cleared Note Notes Also Absent Agreed Approved Passed Signed Text Yes No Not None
January February March April May June July August September October November December
Jan Feb Mar Apr Aug Sept Sep Oct Nov Dec Monday Tuesday Wednesday Thursday Friday Saturday Sunday
North South East West Northern Southern Eastern Western Central Upper Lower Greater Old New Middle
Tet Christmas Easter Day Week Year Month Plan Program Programme Operation Project Act Bill Law Treaty Pact Accord
Resolution Amendment Order Report Statement Communique Declaration Message Letter Memorandum Note Cable Telegram
American Americans British French German Germans Soviet Soviets Russian Russians Chinese Japanese Korean Koreans
Vietnamese Lao Laotian Cambodian Thai Indian Indians Cuban Cubans Israeli Arab Arabs Negro Negroes Black White
Catholic Catholics Protestant Buddhist Buddhists Jewish Jews Muslim Muslims Christian Christians
Viet Cong Minh Pathet Khmer Red Guards Guard Rebels Rebel Liberation Revolution Revolutionary Cultural Great Leap
God Lord Jesus Christ Bible Mass
""".split())

# STYLE 3: an institution the calendar names by its place's name ("Harvard", "Fisk").
INSTITUTION = re.compile(r"^(?:University|College|Institute|Seminary|Law School|Medical School|Academy|Divinity School|"
                         r"Business School|School of)\b")

# STYLE 5: the polity of a GeoNames country (ISO 3166-1), where it is not the code in lower case.
ISO_POLITY = {"CN": "prc", "TW": "roc", "KR": "rok", "KP": "dprk", "GB": "uk", "EG": "uar", "CD": "zr", "MM": "bu",
              "LK": "lk", "CZ": "cs", "SK": "cs", "RS": "yu", "HR": "yu", "SI": "yu", "BA": "yu", "MK": "yu",
              "ME": "yu", "XK": "yu", "BD": "pk"}
USSR = {"RU", "UA", "BY", "KZ", "UZ", "GE", "AM", "AZ", "LT", "LV", "EE", "MD", "KG", "TJ", "TM"}
DDR_ADMIN1 = {"Brandenburg", "Mecklenburg-Vorpommern", "Saxony", "Saxony-Anhalt", "Thuringia", "Sachsen",
              "Sachsen-Anhalt", "Thüringen"}
ZONE_OF = {"prc": "Asia/Shanghai", "rvn": "Asia/Ho_Chi_Minh", "drv": "Asia/Bangkok", "la": "Asia/Vientiane",
           "kh": "Asia/Phnom_Penh", "roc": "Asia/Taipei", "rok": "Asia/Seoul", "dprk": "Asia/Pyongyang",
           "th": "Asia/Bangkok"}
POLITY_ISO = {"prc": ["CN"], "roc": ["TW"], "rok": ["KR"], "dprk": ["KP"], "rvn": ["VN"], "drv": ["VN"],
              "srv": ["VN"], "nlf": ["VN"], "pathet-lao": ["LA"], "ussr": sorted(USSR), "uk": ["GB"], "uar": ["EG"],
              "zr": ["CD"], "bu": ["MM"], "cs": ["CZ", "SK"], "yu": ["RS", "HR", "SI", "BA", "MK", "ME"],
              "ddr": ["DE"], "de": ["DE"]}
NEAR_KM = 30
MUNICIPALITIES = {"Peking", "Beijing", "Shanghai", "Tianjin"}   # provinces of 1966 that are cities: places, not qualifiers

# ---------------------------------------------------------------------------------------------- the text (STYLE 1, 3)

CUT = re.compile(r"\{\d+[a-z]?\}")
MON = r"(?:Jan\.|Feb\.|Mar\.|Apr\.|May|June|July|Aug\.|Sept\.|Oct\.|Nov\.|Dec\.)"
DATE = rf"{MON} \d{{1,2}}(?:[–-]\d{{1,2}})?(?:, \d{{4}})?"
UP = "A-ZÀ-ÖØ-ÞĀĂĄĆĈĊČĎĐĒĔĖĘĚĜĞĠĢĤĦĨĪĬĮİĴĶĹĻĽĿŁŃŅŇŊŌŎŐŒŔŖŘŚŜŞŠŢŤŦŨŪŬŮŰŲŴŶŸŹŻŽƠƯẠ-Ỹ"
WORD = rf"(?:St\.|Ste\.|Ft\.|Mt\.|[{UP}][\w'’]*(?:-[\w'’]+)*)"
PARTICLE = r"(?:es|de|del|la|le|du|des|do|da|al|el|y|sur|am|an|der|den|di)"
RUN = rf"{WORD}(?: (?:{PARTICLE} )?{WORD})*"
ABBR_RX = "|".join(re.escape(a) for a in sorted(ABBR, key=len, reverse=True))


def clean(c):
    """A line as text: a link's words kept, its address and cards' ids dropped."""
    s = str(c or "")
    s = re.sub(r"\[([^\]]*)\]\(https?://[^)\s]*\)", r"\1", s)
    s = re.sub(r"https?://\S+", " ", s)
    s = re.sub(r"\[\[[^\]]*\]\]", " ", s)
    return s


def unquoted(s):
    """The text with quotations and titles (italics) blanked, lengths kept."""
    blank = lambda m: " " * len(m.group(0))
    s = re.sub(r"\*[^*\n]+\*", blank, s)
    s = re.sub(r"\"[^\"]*\"|“[^”]*”", blank, s)
    return s


def starts(s):
    """The offsets where a sentence may open: the line's start, after a cut mark, after a stop or a semicolon."""
    out = {0}
    for m in re.finditer(r"\{\d+[a-z]?\}\s*|[.;!?][\"”’)]?\s+", s):
        out.add(m.end())
    return sorted(i for i in out if i < len(s))


def fold(name):
    """A key: the name folded as store.slug folds it (no marks, no apostrophes; "Chang'an county" is
    changan-county), the letters NFKD leaves whole (ø, ł, æ, ß) given their plain forms."""
    t = _ascii(name).lower().replace("'", "")
    return "-".join(re.findall(r"[a-z0-9]+", t))


def _ascii(t):
    import unicodedata
    t = str(t).replace("Đ", "D").replace("đ", "d").replace("’", "'")
    for a, b in (("ø", "o"), ("Ø", "O"), ("ł", "l"), ("Ł", "L"), ("æ", "ae"), ("Æ", "Ae"), ("ß", "ss"), ("œ", "oe")):
        t = t.replace(a, b)
    return "".join(ch for ch in unicodedata.normalize("NFKD", t) if not unicodedata.combining(ch))


def ffold(name):
    """A name's comparison form: no marks, case, apostrophes or hyphens ("Chang'an" is "changan")."""
    return re.sub(r"[^a-z0-9]+", " ", _ascii(name).lower().replace("'", "")).strip()


# ------------------------------------------------------------------------------------------- the gazetteer (STYLE 1)

class Gaz:
    """The gazetteer's names: {form: [rows]}, and a pattern of them, the longest first."""

    def __init__(self, rows, extra=None):
        self.rows = {r["key"]: r for r in rows}
        self.forms = collections.defaultdict(list)
        self.known = set()
        self.bare = set()                        # (form, key): a town's name without the State its row's name gives
        for r in rows:
            for f in self._forms(r):
                if f != re.sub(r"^the ", "", str(r.get("name") or "")) and not any(
                        f == n.get("name") for n in r.get("names") or [] if isinstance(n, dict)):
                    self.bare.add((f, r["key"]))
                if r not in self.forms[f]:
                    self.forms[f].append(r)
                self.known.add(ffold(f))
            for a in r.get("aliases") or []:
                self.known.add(ffold(" ".join(str(a).split("-"))))
                if len(str(a)) > 3 and "-" not in str(a):          # an alias as a word ("beijing"), as placepages
                    w = str(a).capitalize()
                    if r not in self.forms[w]:
                        self.forms[w].append(r)
            self.known.add(ffold(" ".join(r["key"].split("-"))))
        for f, rs in (extra or {}).items():                  # another spelling of a row's name (STYLE 4)
            self.forms[f] += [r for r in rs if r not in self.forms[f]]
            self.known.add(ffold(f))
        self.by_nation = collections.defaultdict(set)           # folded name -> the nations of its rows
        for f, rs in self.forms.items():
            for r in rs:
                self.by_nation[ffold(f)] |= nation_of_row(r)
        self.nospace = collections.defaultdict(set)             # "cholon" for "Chợ Lớn"
        for f, n in self.by_nation.items():
            self.nospace[f.replace(" ", "")] |= n
        self.us_bare = collections.Counter(ffold(re.sub(rf", (?:{ABBR_RX})$", "", str(r.get("name") or "")))
                                           for r in rows if r.get("st") and r.get("kind") != "state")
        alts = "|".join(re.escape(f) for f in sorted(self.forms, key=len, reverse=True))
        self.rx = re.compile(rf"(?:{alts})(?![\w-])") if self.forms else None

    @staticmethod
    def _forms(r):
        names = [r.get("name")] + [n.get("name") for n in r.get("names") or [] if isinstance(n, dict)]
        out = []
        for n in names:
            n = re.sub(r"^the ", "", str(n or "")).strip()
            if not n:
                continue
            out.append(n)
            bare = re.sub(rf", (?:{ABBR_RX})$", "", n)
            if bare != n:
                out.append(bare)
        return out

    def at(self, s, i):
        """The longest name at offset i, as (form, rows), or None."""
        if self.rx is None:
            return None
        m = self.rx.match(s, i)
        return (m.group(0), self.forms[m.group(0)]) if m else None


def nation_of_row(r):
    """A row's nations: a U.S. place `us`; else its `in`."""
    if r.get("st"):
        return {"us"}
    v = r.get("in")
    return set(v) if isinstance(v, list) else {v} if v else set()


# --------------------------------------------------------------------------------------- an entry's evidence (STYLE 2)

class Ctx:
    """What the tree says of where an entry lies: its place tags, States, nations, own people, thread titles."""

    def __init__(self, threads, thread_pol, place_tag_pol, gaz, people_surnames):
        self.threads = threads                    # slug -> {s, parent}
        self.thread_pol = thread_pol              # slug -> [polities]
        self.place_tag_pol = place_tag_pol        # tag -> [polities]
        self.gaz = gaz
        self.surnames = people_surnames
        self.unique_counties = set()             # the Census's county names that one State alone has

    def pol_of_thread(self, slug):
        seen = set()
        while slug and slug not in seen:
            seen.add(slug)
            if slug in self.thread_pol:
                return set(self.thread_pol[slug])
            slug = (self.threads.get(slug) or {}).get("parent")
        return set()

    def root_title(self, slug):
        seen = set()
        while slug and slug not in seen and (self.threads.get(slug) or {}).get("parent"):
            seen.add(slug)
            slug = self.threads[slug]["parent"]
        return (self.threads.get(slug) or {}).get("s")

    def of(self, e):
        tags = [str(t) for t in e.get("tags") or []]
        d = {"states": set(), "keys": set(), "tagpol": set(), "own": set(), "pol": set()}
        for t in tags:
            ns, _, v = t.partition(":")
            if ns == "state":
                d["states"].add(v.upper())
                d["tagpol"].add("us")
            elif ns in ("city", "place", "province"):
                d["keys"].add(v)
                r = self.gaz.rows.get(v) if ns != "province" else None
                d["tagpol"] |= nation_of_row(r) if r else set(self.place_tag_pol.get(t) or
                                                              self.place_tag_pol.get(ns + ":*") or [])
            elif ns == "polity":
                d["pol"].add(v)
            elif ns == "name":
                parts = v.split("-")
                d["own"].add(parts[0])
                d["own"].add(" ".join(parts))
        d["has_place_tags"] = bool(d["states"] or d["keys"] or any(t.startswith("province:") for t in tags))
        for th in [e.get("thread")] + list(e.get("also") or []):
            if th:
                d["pol"] |= self.pol_of_thread(th)
        d["pol"] |= d["tagpol"]
        return d


def choose(rows, form, ev, strong, ctx, e):
    """STYLE 2: the row a lead's name means for this entry, or (None, reason)."""
    f1 = ffold(form)
    tagged = any(r["key"] in ev["keys"] or set(r.get("aliases") or []) & ev["keys"] or
                 (r.get("st") in ev["states"] and r.get("kind") != "state") for r in rows)
    if f1 in ev["own"] and not tagged:
        return None, "a person's name (the entry's name tag)"
    if form in LEAD_PEOPLE:
        return None, f"a person's name ({LEAD_PEOPLE[form]})"
    if (form, e.get("thread")) in CODE_NAMES:
        return None, f"a code name ({CODE_NAMES[(form, e.get('thread'))]})"
    if form in _named_people() and not strong and not tagged:
        return None, "a name that is also a person's, with nothing else to place it"
    root = ctx.root_title(e.get("thread"))
    before = rows
    rows = [r for r in rows if (form, r["key"]) not in ctx.gaz.bare or f1 in ctx.unique_counties or
            f1 not in ctx.surnames and (r["key"] in ev["keys"] or r.get("st") in ev["states"] or
                                        STATE_NAME.get(r.get("st")) == root)]
    if not rows or ev["pol"] == {"us"} and any("us" in nation_of_row(r) for r in before if r not in rows) and \
            not any("us" in nation_of_row(r) for r in rows):
        return None, "a town's name without its State, with nothing else to place it"     # "Athens." on a judge
    if ev["has_place_tags"]:                       # a U.S. name over tags abroad, or the reverse: an operation's name
        home = "us" in ev["tagpol"]
        rows2 = [r for r in rows if ("us" in nation_of_row(r)) == home or nation_of_row(r) & ev["tagpol"]]
        if not rows2:
            return None, "the entry's place tags lie in another nation"
        rows = rows2
    if len(rows) > 1:
        tagged = [r for r in rows if r["key"] in ev["keys"]]
        if len(tagged) == 1:
            return tagged[0], None
        st = [r for r in rows if r.get("st") and r.get("st") in ev["states"]]
        if len(st) >= 1 and len(st) < len(rows):
            rows = st
    if len(rows) > 1 and ev["pol"]:
        rows2 = [r for r in rows if nation_of_row(r) & ev["pol"]]
        if rows2:
            rows = rows2
    if len(rows) > 1:
        cities = [r for r in rows if r.get("kind") != "state"]
        states = [r for r in rows if r.get("kind") == "state"]
        if len(cities) == 1 and states and all(s.get("st") == cities[0].get("st") for s in states):
            city_tag = cities[0]["key"] in ev["keys"] or any(a in ev["keys"] for a in cities[0].get("aliases") or [])
            state_tag = cities[0].get("st") in ev["states"]
            return (states[0] if state_tag and not city_tag else cities[0]), None
    if len(rows) > 1:
        return None, "two rows of the name fit: " + ", ".join(r["key"] for r in rows)
    return rows[0], None


_NP = None


def _named_people():
    global _NP
    if _NP is None:
        try:
            from tools.bib import placepages
            _NP = set(placepages.NAMED_PEOPLE)
        except Exception:
            _NP = set()
    return _NP


# ------------------------------------------------------------------------------------------- the lead (STYLE 1)

def _holds(outer, inner):
    """Whether row `outer` (a State, province or nation) holds row `inner`: the qualifier after a place."""
    if outer is None or inner is None:
        return False
    if outer.get("kind") == "state" and inner.get("st") == outer.get("st") and inner is not outer:
        return True
    if outer.get("province") or outer.get("kind") == "province":
        return True
    return False


def lead(s, gaz, provinces=(), nations=()):
    """STYLE 1: [(form, rows, strong)] the places a line opens with, in order; strong where a colon or a State's
    abbreviation follows the name."""
    s = clean(s)
    out = []
    i = 0
    m = re.match(r"(?:In|At) ", s)
    if m:
        i = m.end()
    first_end = None
    hit = gaz.at(s, i)
    quals = (set(provinces) | set(nations)) - MUNICIPALITIES
    if hit:
        j = i
        while hit:
            form, rows = hit
            k = j + len(form)
            rest = s[k:]
            ab = re.match(rf", (?:{ABBR_RX})(?=[\s,.:;{{]|$)", rest)
            strong = bool(re.search(rf", (?:{ABBR_RX})$", form))          # "Rock Hill, S.C." whole
            if ab:
                k += ab.end()
                rest = s[k:]
                strong = True
            if rest.startswith(" Island") and not any(r.get("st") for r in rows):
                k += len(" Island")
                rest = s[k:]
            t = re.match(r":|\.|;|,| and | then |\{|$", rest) or (strong and re.match(r"\s", rest))
            if not t:                                       # "Worcester, Mass. Edward Kennedy": the stop is the State's
                if j > i and re.match(r" [a-z]", rest):       # the last of a run of subjects: "... and Sichuan act"
                    out.append((form, rows, strong))
                    first_end = k
                break
            if rest.startswith(":"):
                strong = True
            out.append((form, rows, strong))
            first_end = k
            # another place in the same run, or a qualifier
            n = re.match(r"(?:,? and |, then |, )", rest)
            if not n:
                break
            j2 = k + n.end()
            q = re.match(RUN, s[j2:])
            if q and q.group(0) in quals and form not in quals:
                break                                           # "Luoding, Guangdong", "Takhli, Thailand"
            nxt = gaz.at(s, j2)
            if not nxt:
                break
            if all(_holds(r2, r1) for r2 in nxt[1] for r1 in rows):
                break
            nr = s[j2 + len(nxt[0]):]
            if not re.match(rf":|\.|;|,| and | then |\{{|$|, (?:{ABBR_RX})| [a-z]", nr):
                break
            hit, j = nxt, j2
    # the later sentences that open with a place and a colon
    sts = starts(s)
    later = []
    for p in sts:
        if first_end is not None and p < first_end:
            continue
        q = p
        dm = re.match(rf"{DATE}, ", s[q:])
        if dm:
            q += dm.end()
        h = gaz.at(s, q)
        if not h:
            continue
        k = q + len(h[0])
        tail = re.match(rf"(?:, (?:{ABBR_RX}))?(?:, {DATE})?:", s[k:])
        if tail:
            later.append((p, (h[0], h[1], True)))
    if out:
        out += [x for _, x in later]
    elif later:
        second = sts[1] if len(sts) > 1 else None
        opening = s[:second] if second else s
        bare_opening = len(opening.split()) <= 6 and not re.search(rf"(?<=\s)[{UP}]", opening.strip())
        first_names = [x for x in later if x[0] == 0]
        if first_names or (second is not None and later[0][0] == second and bare_opening):
            out = [x for _, x in later]
    seen, res = set(), []
    for form, rows, strong in out:
        key = tuple(sorted(r["key"] for r in rows))
        if key not in seen:
            seen.add(key)
            res.append((form, rows, strong))
    return res


def colon_places(s, gaz):
    """The offsets of the sentences that open with a gazetteer place and a colon (STYLE 1, 3)."""
    out = []
    for p in starts(s):
        q = p
        dm = re.match(rf"{DATE}, ", s[q:])
        if dm:
            q += dm.end()
        h = gaz.at(s, q)
        if h and re.match(rf"(?:, (?:{ABBR_RX}))?(?:, {DATE})?:", s[q + len(h[0]):]):
            out.append(p)
    return out


def place_ops(entries, gaz, ctx, provinces=(), nations=()):
    """STYLE 1-2: ([op], [(id, form, reason)]) for the entries with no place."""
    ops, stopped = [], []
    for e in entries:
        if e.get("place") or not e.get("date"):
            continue
        hits = lead(e.get("c") or "", gaz, provinces, nations)
        if not hits:
            continue
        ev = ctx.of(e)
        keys, why = [], []
        for form, rows, strong in hits:
            r, reason = choose(rows, form, ev, strong, ctx, e)
            if r is None:
                why.append((form, reason))
                continue
            if r["key"] not in keys:
                keys.append(r["key"])
        for form, reason in why:
            stopped.append((e["id"], form, reason))
        if keys:
            ops.append({"place": {"id": e["id"], "at": keys[0] if len(keys) == 1 else keys, "basis": "c"}})
    return ops, stopped


# ---------------------------------------------------------------------------------------- the candidates (STYLE 3)

FORMS = [
    ("colon", re.compile(rf"(?P<n>{RUN})(?:, (?P<st>{ABBR_RX}))?(?:, {DATE})?:")),
    ("state", re.compile(rf"(?P<n>{RUN}), (?P<st>{ABBR_RX})(?=[\s,.:;)]|$)")),
    ("county", re.compile(rf"(?P<n>{RUN}) (?P<kind>County|Parish|county)(?:, (?P<st>{ABBR_RX}))?(?![\w])")),
    ("province", re.compile(rf"(?P<n>{RUN}) province\b")),
    ("at", re.compile(rf"(?<![\w])at (?P<n>{RUN})(?:, (?P<st>{ABBR_RX}))?(?=[\s,.:;)]|$)")),
]


def _trim(n):
    """A run less its possessive and its opening words ("In Kaiping" is Kaiping; "The Lowndes" is Lowndes)."""
    n = re.sub(r"['’]s$", "", n)
    words = n.split(" ")
    while words and words[0] in ("In", "At", "The", "A", "An", "On", "From", "To", "Near", "Outside", "And", "But"):
        words = words[1:]
    return " ".join(words)


NOT_FOLD = None
REGIONS = {"England", "Scotland", "Wales", "Ulster", "Greenland", "Siberia", "Kremlin", "Midwest", "Middle West",
           "Far West", "Deep South", "Southwest", "Northwest", "Northeast", "Southeast", "New England", "Appalachia",
           "Delta", "Panhandle", "Plains", "Riviera", "Balkans", "Mideast", "Middle East", "Far East", "Indochina",
           "Europe", "Asia", "Africa", "Caribbean", "Atlantic", "Pacific", "Arctic", "Antarctic", "Long Island",
           "Manhattan", "Capitol", "Capitol Hill", "Pentagon", "White House", "Lubyanka", "Zhongnanhai"}


def candidates(entries, gaz, ctx, people, institutions, provinces, nations, vn_provinces, lower_words=()):
    """STYLE 3: {name: [occurrence]} for names no row has; an occurrence {form, st, region, id, ckind, states, pol},
    region a nation's code or a province's name the form gives, else None."""
    global NOT_FOLD
    NOT_FOLD = NOT_FOLD or {ffold(w) for w in NOT_PLACE}
    out = collections.defaultdict(list)
    regions = {n: ("nation", c) for n, c in nations.items()}
    regions.update({p: ("province", p) for p in provinces})
    regions.update({p: ("vnprovince", p) for p in vn_provinces})
    reg_rx = "|".join(re.escape(r) for r in sorted(regions, key=len, reverse=True))
    in_form = re.compile(rf"(?P<n>{RUN}), (?P<r>{reg_rx})(?=[\s,.;:)]|$)") if regions else None
    for e in entries:
        if not e.get("date"):
            continue
        s = unquoted(clean(e.get("c") or ""))
        sts = set(starts(s))
        colons = colon_places(s, gaz)
        found = []
        for kind, rx in FORMS:
            for m in rx.finditer(s):
                if kind == "colon" and (m.start() not in sts or not [p for p in colons if p != m.start()]):
                    continue                                     # a colon form among places in turn only
                n = m.group("n")
                st = ABBR.get(m.groupdict().get("st") or "")
                if kind == "county":
                    if m.group("kind") == "county":              # "Xiyang county", as the gazetteer's rows
                        found.append((kind, _trim(n) + " county", st, ("nation", "prc"), "county"))
                    else:
                        found.append((kind, _trim(n) + " " + m.group("kind"), st, None, m.group("kind")))
                    continue
                found.append((kind, n, st, None, None))
        m = re.match(rf"(?:In |At )?(?P<n>{RUN})(?:\.|, {DATE}[.:])", s)
        if m:
            found.append(("lead", m.group("n"), None, None, None))
        if in_form:
            for m in in_form.finditer(s):
                found.append(("in", m.group("n"), None, regions[m.group("r")], None))
        ev = None
        for kind, n, st, region, ckind in found:
            if re.search(r"['’]s$", n) and kind != "state":
                continue                                         # "at Aung San's tomb", "at Johnson's ranch"
            n = _trim(n)
            if not n or n in regions or n in REGIONS:
                continue
            words = n.split(" ")
            core = words[:-1] if ckind else words
            if not core or any(ffold(w) in NOT_FOLD for w in core):
                continue
            if not re.search(r"[a-zà-ỹ]", n) or any(len(w.rstrip(".")) < 2 for w in core):
                continue                                         # "CIA", "UAR", "L."
            fn = ffold(n)
            if fn in gaz.known or ckind == "county" and ffold(" ".join(core)) in gaz.known:
                continue
            if fn in people or ffold(" ".join(core)) in people and len(core) > 1:
                continue
            if n in institutions and not st:
                continue
            if ckind == "county" and len(core) == 1 and len(core[0]) <= 4 and not region[0] == "province":
                continue                                         # "Xin county": many counties of one syllable
            if len(core) == 1 and ffold(core[0]) in lower_words and not st:
                continue                                         # "Gas", "Branch": a word before it is a place
            if ev is None:
                ev = ctx.of(e)
                root = STATE_CODE.get(ctx.root_title(e.get("thread")))
                states = sorted(ev["states"] | ({root} if root else set()))
            out[n].append({"form": kind, "st": st, "region": region, "id": e["id"], "ckind": ckind,
                           "states": states, "pol": sorted(ev["pol"])})
    return out


# ------------------------------------------------------------------------------------------- the lookup (STYLE 4)

def km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 6371 * 2 * math.asin(min(1, math.sqrt(h)))


def clusters(cands):
    """Candidates within NEAR_KM of one another as one place: [[cand]]."""
    out = []
    for c in sorted(cands, key=lambda c: -(c.get("pop") or 0)):
        for g in out:
            if c.get("nation") == g[0].get("nation") and c.get("st") == g[0].get("st") and \
                    any(km((c["lat"], c["lon"]), (x["lat"], x["lon"])) <= NEAR_KM for x in g):
                g.append(c)
                break
        else:
            out.append([c])
    return out


_LSAD = re.compile(r"(?:\s+(?:[a-z(][\w()/.-]*))+$")
_CN_KIND = re.compile(r"\s+(?:Xian|Shi|Zhen|Xiang|Qu|Shiqu|Zizhixian|Zizhiqi|Qi|Diqu|Meng|Zizhizhou|Sheng|"
                      r"County|City|District|Town|Township|Prefecture|Province)$", re.I)
_VN_KIND = re.compile(r"^(?:Tinh|Thanh pho|Huyen|Xa|Thi xa|Thi tran|Quan|Phuong|Thon|Ap|Ban|Lang|Khu pho|"
                      r"Province of|City of)\s+", re.I)
_VN_KIND2 = re.compile(r"\s+(?:Province|District|City|Town|Village)$", re.I)


def base_forms(name, cc):
    f = ffold(name)
    out = {f}
    if cc in ("CN", "TW"):
        out.add(ffold(_CN_KIND.sub("", _ascii(name))))
    if cc in ("VN", "LA", "KH"):
        g = _VN_KIND.sub("", _ascii(name))
        out.add(ffold(_VN_KIND2.sub("", g)))
    return {x for x in out if x}


class World:
    """The downloads, read (STYLE 6)."""

    def __init__(self, data, want, known=()):
        self.data = data
        self.want = want                                 # folded names wanted
        self.known = set(known)                          # the gazetteer's names, folded
        self.same = collections.defaultdict(list)        # a wanted name -> rows that also bear a gazetteer name
        self.us = collections.defaultdict(list)          # folded name -> [cand]
        self.us_names = collections.Counter()            # folded base name -> number of States with one
        self.geo = collections.defaultdict(list)
        self.us_towns = collections.defaultdict(list)    # st -> [(lat, lon, zone)]
        self.admin1 = {}
        self._census()
        self._geonames()

    def _open_zip(self, name):
        p = os.path.join(self.data, name)
        if not os.path.exists(p):
            return None
        zf = zipfile.ZipFile(p)
        inner = [n for n in zf.namelist() if n.endswith(".txt") and "readme" not in n.lower()][0]
        return io.TextIOWrapper(zf.open(inner), encoding="utf-8", errors="replace")

    def _census(self):
        pop = {}
        p = os.path.join(self.data, "sub-est2023.csv")
        if os.path.exists(p):
            with open(p, encoding="latin-1") as f:
                for r in csv.DictReader(f):
                    if r["SUMLEV"] in ("162", "170"):
                        try:
                            pop[r["STATE"] + r["PLACE"]] = int(r["ESTIMATESBASE2020"])
                        except ValueError:
                            pass
        f = self._open_zip("2023_Gaz_place_national.zip")
        seen_st = collections.defaultdict(set)
        if f:
            for r in csv.DictReader(f, delimiter="\t"):
                r = {k.strip(): v.strip() for k, v in r.items() if k}
                base = _LSAD.sub("", r["NAME"])
                fb = ffold(base)
                seen_st[fb].add(r["USPS"])
                if fb in self.want:
                    self.us[fb].append({"name": base, "st": r["USPS"], "nation": "us", "kind": "place",
                                        "lat": float(r["INTPTLAT"]), "lon": float(r["INTPTLONG"]),
                                        "pop": pop.get(r["GEOID"]), "lsad": r["NAME"][len(base):].strip(),
                                        "src": "Census places"})
        f = self._open_zip("2023_Gaz_counties_national.zip")
        counties = collections.Counter()
        if f:
            for r in csv.DictReader(f, delimiter="\t"):
                r = {k.strip(): v.strip() for k, v in r.items() if k}
                fb = ffold(r["NAME"])
                counties[fb] += 1
                if fb in self.want:
                    self.us[fb].append({"name": r["NAME"], "st": r["USPS"], "nation": "us", "kind": "county",
                                        "lat": float(r["INTPTLAT"]), "lon": float(r["INTPTLONG"]), "pop": None,
                                        "src": "Census counties"})
        self.us_names = {k: len(v) for k, v in seen_st.items()}
        self.unique_counties = {k for k, n in counties.items() if n == 1}

    def _geonames(self):
        p = os.path.join(self.data, "admin1CodesASCII.txt")
        if os.path.exists(p):
            with open(p, encoding="utf-8") as f:
                for l in f:
                    c = l.rstrip("\n").split("\t")
                    if len(c) >= 3:
                        self.admin1[c[0]] = c[1]
        files = ["cities500.zip"] + [f"{c}.zip" for c in ("VN", "CN", "LA", "KH", "KR", "KP", "TW", "TH")]
        seen = set()
        for fn in files:
            f = self._open_zip(fn)
            if not f:
                continue
            for l in f:
                c = l.rstrip("\n").split("\t")
                if len(c) < 19 or c[0] in seen:
                    continue
                cls, code, cc = c[6], c[7], c[8]
                if cc == "US":
                    if fn == "cities500.zip" and c[10] and c[17]:
                        self.us_towns[c[10]].append((float(c[4]), float(c[5]), c[17]))
                    continue
                if cls not in ("P", "A"):
                    continue
                forms = base_forms(c[1], cc) | base_forms(c[2], cc)          # its own name, not its other names
                hit = forms & self.want
                if not hit:
                    if c[3] and self.known and cls == "P":                  # a town that bears both names
                        alts = {ffold(a) for a in c[3].split(",") if a}
                        w, k = alts & self.want, (alts | forms) & self.known
                        if w and k:
                            row = {"cc": cc, "lat": float(c[4]), "lon": float(c[5]), "admin1": ""}
                            nat = polity_of(row)
                            for h in w:
                                self.same[h].append((nat, row["lat"], row["lon"], sorted(k)[0]))
                    continue
                seen.add(c[0])
                try:
                    pop = int(c[14] or 0)
                except ValueError:
                    pop = 0
                cand = {"name": c[1], "cc": cc, "cls": cls, "code": code, "lat": float(c[4]), "lon": float(c[5]),
                        "pop": pop, "zone": c[17], "admin1": self.admin1.get(f"{cc}.{c[10]}", ""),
                        "src": "GeoNames " + fn, "gid": c[0],
                        "alts": forms | {x for a in c[3].split(",") if a for x in base_forms(a, cc)}}
                cand["nation"] = polity_of(cand)
                for h in hit:
                    self.geo[h].append(cand)

    def zone_us(self, st, lat, lon, zones):
        if len(zones) == 1:
            return zones[0]
        best = None
        for la, lo, z in self.us_towns.get(st, ()):
            if z in zones:
                d = km((lat, lon), (la, lo))
                if best is None or d < best[0]:
                    best = (d, z)
        return best[1] if best else zones[0]


def polity_of(c):
    cc = c["cc"]
    if cc == "VN":
        return "drv" if c["lat"] >= 17.0 else "rvn"
    if cc in USSR:
        return "ussr"
    if cc == "DE":
        return "ddr" if c.get("admin1") in DDR_ADMIN1 else "de"
    return ISO_POLITY.get(cc, cc.lower())


def lookup(name, occ, world, provinces_admin):
    """STYLE 4: {region label: [clusters]} for one name's occurrence."""
    fn = ffold(name)
    us_ok = bool(occ["st"]) or bool(occ["states"]) or ("us" in occ["pol"] and not occ["region"])
    cands = []
    if us_ok and not (occ["region"] and occ["region"][0] != "state"):
        for c in world.us.get(fn, ()):
            if occ["form"] == "county" and c["kind"] != "county":
                continue
            if occ["form"] != "county" and c["kind"] == "county":
                continue
            if occ["st"] and c["st"] != occ["st"]:
                continue
            if not occ["st"] and occ["states"] and c["st"] not in occ["states"]:
                continue
            cands.append(c)
    region = occ["region"]
    abroad = set()
    if region and region[0] == "nation":
        abroad = {region[1]}
    elif region and region[0] == "province":
        abroad = {"prc"}
    elif region and region[0] == "vnprovince":
        abroad = {"rvn", "drv"}
    elif not occ["st"] and not occ["states"]:
        abroad = {p for p in occ["pol"] if p != "us"}
    if occ["form"] == "county" and occ["ckind"] in ("County", "Parish"):
        abroad = set()
    for c in world.geo.get(fn if occ["form"] != "county" else ffold(re.sub(r" (?:County|county)$", "", name)), ()):
        if c["nation"] not in abroad and not (c["nation"] in ("rvn", "drv") and abroad & {"rvn", "drv", "nlf"}):
            continue
        if region and region[0] == "province":
            if provinces_admin.get(region[1]) and ffold(c["admin1"]) not in provinces_admin[region[1]]:
                continue
        if occ["form"] == "county" and not (c["code"] in ("ADM2", "ADM3", "PPLA2", "PPLA3", "PPLA") or c["cls"] == "A"):
            continue
        cands.append(c)
    return clusters(cands)


# ---------------------------------------------------------------------------------------------- the rows (STYLE 5)

def row_for(name, cl, occ, world, gaz, zones, taken, forms):
    """The place-key body for a settled name, or None."""
    rep = max(cl, key=lambda c: (c.get("kind") == "place", c.get("cls") == "P", c.get("pop") or 0))
    if rep["nation"] == "us":
        st = rep["st"]
        z = zones.get(st)
        if not z:
            return None
        zone = world.zone_us(st, rep["lat"], rep["lon"], z)
        ab = BLUEBOOK[st]
        if rep["kind"] == "county":
            nm = f"{rep['name']}, {ab}"
            key = fold(rep["name"]) + "-" + st.lower()
        else:
            small = not rep.get("pop") or rep["pop"] < BIG
            nm = f"{rep['name']}, {ab}" if small else rep["name"]
            key = fold(rep["name"])
            if world.us_names.get(ffold(rep["name"]), 0) > 1 or key in taken:
                key += "-" + st.lower()
        if key in taken:
            return None
        return {"key": key, "name": nm, "zone": zone, "st": st}
    pol = rep["nation"]
    nm = collections.Counter(forms).most_common(1)[0][0]
    key = fold(nm)
    if key in taken:
        key += "-" + pol
    if key in taken:
        return None
    zone = ZONE_OF.get(pol) or rep.get("zone")
    return {"key": key, "name": nm, "zone": zone, "in": pol}


def _zone_ok(z):
    try:
        from zoneinfo import ZoneInfo
        ZoneInfo(str(z))
        return True
    except Exception:
        return False


def _same(name, cl, gaz, world):
    """A gazetteer name that a GeoNames row of this place also bears (STYLE 4: "Quy Nhơn" is the gazetteer's "Qui
    Nhơn"), or None."""
    rep = cl[0]
    if rep["nation"] == "us":
        return None
    flat = ffold(name).replace(" ", "")
    if rep["nation"] in gaz.nospace.get(flat, ()):
        return next(f for f, n in gaz.by_nation.items() if f.replace(" ", "") == flat and rep["nation"] in n)
    for c in cl:
        if c.get("cls") != "P":                          # an area's other names are often its towns'
            continue
        for a in sorted(c.get("alts", ())):
            if rep["nation"] in gaz.by_nation.get(a, ()) and a != ffold(name) and \
                    difflib.SequenceMatcher(None, a, ffold(name)).ratio() >= 0.6:
                return a
    for nat, la, lo, k in world.same.get(ffold(name), ()):
        near = km((la, lo), (rep["lat"], rep["lon"])) <= NEAR_KM
        if nat == rep["nation"] and nat in gaz.by_nation.get(k, ()) and near and \
                difflib.SequenceMatcher(None, k, ffold(name)).ratio() >= 0.6:       # a spelling, not a new name
            return k
    return None


def new_rows(cands, world, gaz, zones, polities, provinces_admin):
    """STYLE 4-5: ([place-key body], [(name, occurrences, clusters)] ambiguous, [(name, row name)] the gazetteer's
    under another spelling, Counter of reasons)."""
    taken = set(gaz.rows) | {a for r in gaz.rows.values() for a in r.get("aliases") or []}
    rows, ambiguous, variants, why = [], [], [], collections.Counter()
    by_key = {}
    groups = collections.defaultdict(list)               # one folded name, its spellings ("Bàu Cỏ", "Bầu Cỏ")
    for name, occs in cands.items():
        groups[ffold(name)].append((name, occs))
    merged = {}
    for g in groups.values():
        name = max(g, key=lambda x: (len(x[1]), sum(ord(ch) > 127 for ch in x[0]), x[0]))[0]
        merged[name] = [o for _, occs in g for o in occs]
    for name in sorted(merged):
        occs = merged[name]
        settled, open_ = {}, []
        for o in occs:
            cls = lookup(name, o, world, provinces_admin)
            if len(cls) == 1:
                rep = cls[0][0]
                sig = (rep["nation"], rep.get("st"), round(rep["lat"], 1), round(rep["lon"], 1))
                settled.setdefault(sig, (cls[0], []))[1].append(o)
            elif len(cls) > 1:
                open_.append((o, cls))
            else:
                why["no candidate"] += 1
        abroad = [sig for sig in settled if sig[0] != "us"]
        if len(abroad) > 1:                              # one name abroad, two places: the build could not tell them
            ambiguous.append((name, [o for sig in abroad for o in settled[sig][1]],
                              [settled[sig][0] for sig in abroad]))
            why["one name, two places abroad"] += 1
            settled = {sig: v for sig, v in settled.items() if sig[0] == "us"}
        if not settled and open_:
            o, cls = max(open_, key=lambda x: len(x[1]))
            other = [x for g in cls for x in [_same(name, g, gaz, world)] if x]
            if other:
                variants.append((name, other[0]))
                why["the gazetteer has it under another spelling"] += 1
            else:
                ambiguous.append((name, [x for x, _ in open_], cls))
        for sig, (cl, os_) in settled.items():
            rep = cl[0]
            other = _same(name, cl, gaz, world)
            if other:
                variants.append((name, other))
                why["the gazetteer has it under another spelling"] += 1
                continue
            if rep["nation"] == "us" and rep["kind"] == "place" and (rep.get("pop") or 0) < BIG and not any(
                    o["form"] == "state" or o["form"] in ("lead", "colon") and o["states"] for o in os_):
                why["a small U.S. town with no State in the line or the tags"] += 1
                continue
            body = row_for(name, cl, os_[0], world, gaz, zones, taken, [name])
            if not body:
                why["no row (key taken or no zone)"] += 1
                continue
            if "in" in body and body["in"] not in polities:
                ambiguous.append((name, os_, [cl]))
                why["nation not in the register"] += 1
                continue
            if not _zone_ok(body["zone"]):
                why["zone unknown"] += 1
                continue
            if body["key"] in by_key:
                continue
            taken.add(body["key"])
            by_key[body["key"]] = body
            body["_occ"] = sorted({o["id"] for o in os_})[:3]
            body["_forms"] = sorted({o["form"] for o in os_})
            body["_src"] = rep["src"]
            body["_bare"] = rep["name"] if rep["nation"] == "us" and rep["kind"] == "place" else None
            rows.append(body)
    # two U.S. places of one name take their States (notes/guide/entries.md, "Places")
    n = collections.Counter(ffold(r["_bare"]) for r in rows if r.get("_bare"))
    for r in rows:
        b = r.get("_bare")
        if b and r["name"] == b and (n[ffold(b)] + gaz.us_bare.get(ffold(b), 0)) > 1:
            r["name"] = f"{b}, {BLUEBOOK[r['st']]}"
    return rows, ambiguous, variants, why


# ---------------------------------------------------------------------------------------------- the patch

def _q(v):
    s = str(v)
    if re.match(r"^[^\W\d_][\w .()–-]*$", s) and not re.search(r"^(?:yes|no|on|off|true|false|null|y|n)$", s, re.I):
        return s
    return "'" + s.replace("'", "''") + "'"


def render(keys, places):
    lines = ["# Places by script (ruling 88 as amended; rulings 92, 93): tools/places/fromlines.py, its STYLE; the "
             "counts and the names left, notes/places/script-2026-11-29.md; the list for the owner, "
             "notes/places/script-ambiguous-2026-11-29.tsv.",
             f"patch: {PATCH_ID}",
             "by: 'the script tools/places/fromlines.py (ruling 88 as amended; rulings 92, 93), Nov. 29, 2026; "
             "no reader'",
             "ops:"]
    for b in keys:
        parts = [f"key: {b['key']}", f"name: {_q(b['name'])}", f"zone: {b['zone']}"]
        parts.append(f"st: {b['st']}" if b.get("st") else f"in: {_q(b['in'])}")
        lines.append("- place-key: {" + ", ".join(parts) + "}")
    for o in places:
        p = o["place"]
        at = p["at"] if isinstance(p["at"], str) else "[" + ", ".join(p["at"]) + "]"
        lines.append(f"- place: {{id: {p['id']}, at: {at}, basis: c}}")
    return "\n".join(lines) + "\n"


def render_list(ambiguous, stopped, variants=()):
    """The list for the owner: the names two or more places fit (`name`), the names the gazetteer holds under
    another spelling (`spelling`), the entries whose opening place was stopped (`entry`)."""
    out = ["kind\tname or entry\twhere met, or the name\tcandidates, the gazetteer's form, or the reason"]
    for name, occs, cls in ambiguous:
        cand = []
        for g in cls:
            c = g[0]
            if c["nation"] == "us":
                cand.append(f"{c['name']}, {c['st']} ({c['kind']}, {c['lat']:.2f}, {c['lon']:.2f})")
            else:
                cand.append(f"{c['name']}, {c['nation']}{(' ' + c['admin1']) if c.get('admin1') else ''} "
                            f"({c['code']}, {c['lat']:.2f}, {c['lon']:.2f})")
        out.append("\t".join(["name", name, ", ".join(sorted({o["id"] for o in occs})[:4]), "; ".join(cand[:8])]))
    for name, other in variants:
        out.append("\t".join(["spelling", name, "", other]))
    for i, form, reason in stopped:
        out.append("\t".join(["entry", i, form, reason]))
    return "\n".join(out) + "\n"


# ---------------------------------------------------------------------------------------------- main

def load(root):
    sys.path.insert(0, root)
    from tools.bib import store, placepages
    s = store.Series(root)
    entries, threads = [], {}
    for _, e in s.lists["cal"].entries():
        if str(e["id"]).startswith("cal.thread."):
            threads[e["id"][len("cal.thread."):]] = {"s": e.get("s"), "parent": e.get("parent")}
        elif e.get("date"):
            entries.append(e)
    gaz_rows = store.load_yaml(os.path.join(root, "sources", "places.yaml")) or []
    pol = store.load_yaml(os.path.join(root, "sources", "polities.yaml")) or {}
    thread_pol = {}
    for k, v in (pol.get("threads") or {}).items():
        thread_pol[k] = v.get("polities", []) if isinstance(v, dict) else v
    place_tag_pol = {k: (v.get("polities", []) if isinstance(v, dict) else v if isinstance(v, list) else [v])
                     for k, v in (pol.get("places") or {}).items()}
    polities = set(pol.get("polities") or {})
    nations = {}
    for k, v in (pol.get("polities") or {}).items():
        if isinstance(v, dict) and not v.get("org") and v.get("name"):
            n = re.sub(r" \(.*", "", str(v["name"]))
            nations[n] = k
    nations.update({"South Vietnam": "rvn", "North Vietnam": "drv", "Taiwan": "roc", "South Korea": "rok",
                    "North Korea": "dprk", "Burma": "bu", "Thailand": "th", "Laos": "la", "Cambodia": "kh",
                    "Egypt": "uar", "the Soviet Union": "ussr", "Russia": "ussr", "China": "prc",
                    "West Germany": "de", "East Germany": "ddr"})
    people = set()
    for e in entries:
        for t in e.get("tags") or []:
            t = str(t)
            if t.startswith("name:"):
                parts = t[5:].split("-")
                for a in range(len(parts)):
                    for b in range(a + 1, len(parts) + 1):
                        people.add(" ".join(parts[a:b]))
                if len(parts) > 1:
                    people.add(" ".join(parts[1:] + parts[:1]))
                    people.add(parts[1] + " " + parts[0])
    reg = store.load_yaml(os.path.join(root, "sources", "people.yaml")) or {}
    for k, v in reg.items():
        nm = ffold((v or {}).get("name") or k) if isinstance(v, dict) else ffold(k)
        w = nm.split(" ")
        for a in range(len(w)):
            for b in range(a + 1, len(w) + 1):
                people.add(" ".join(w[a:b]))
    provinces = placepages.provinces()
    vn = placepages._vn_units()
    zones = {}
    dl = store.load_yaml(os.path.join(root, "sources", "daylight-time.yaml")) or {}
    for st in dl.get("states") or []:
        zones[st["st"]] = list(st.get("zones") or [])
    return s, entries, threads, gaz_rows, thread_pol, place_tag_pol, polities, nations, people, provinces, vn, zones


def institutions_of(entries):
    out = set()
    rx = re.compile(rf"({RUN}) (?:University|College|Institute|Seminary|Law School|Medical School|Academy)\b")
    for e in entries:
        for m in rx.finditer(clean(e.get("c") or "")):
            out.add(_trim(m.group(1)))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True, help="the directory of the downloads (STYLE 6)")
    ap.add_argument("--patch", default=PATCH)
    ap.add_argument("--list", default=LIST)
    ap.add_argument("--stats", action="store_true")
    ap.add_argument("--debug", help="a file for each new row's evidence (ids, forms, source)")
    a = ap.parse_args(argv)
    (s, entries, threads, gaz_rows, thread_pol, place_tag_pol, polities, nations, people, provinces, vn,
     zones) = load(ROOT)
    gaz = Gaz(gaz_rows)
    ctx = Ctx(threads, thread_pol, place_tag_pol, gaz, people)
    inst = institutions_of(entries)
    lower = collections.Counter(w for e in entries
                                for w in re.findall(r"(?<![\w.])([a-z]+)(?![\w-])", clean(e.get("c") or "")))
    lower_words = {w for w, c in lower.items() if c >= 3}
    cands = candidates(entries, gaz, ctx, people, inst, list(provinces.values()), nations, list(vn.values()),
                       lower_words)
    want = set()
    for n in cands:
        want.add(ffold(n))
        want.add(ffold(re.sub(r" (?:County|county)$", "", n)))
    world = World(a.data, want, gaz.by_nation)
    prov_admin = {p: {ffold(p), ffold(p + " Sheng"), ffold(p + " Province")} for p in provinces.values()}
    prov_admin.update({"Guangxi": {ffold("Guangxi Zhuangzu Zizhiqu"), "guangxi"},
                       "Inner Mongolia": {ffold("Inner Mongolia"), ffold("Nei Mongol Zizhiqu")},
                       "Xinjiang": {"xinjiang", ffold("Xinjiang Uygur Zizhiqu")},
                       "Ningxia": {"ningxia", ffold("Ningxia Huizu Zizhiqu")}, "Tibet": {"tibet", "xizang"}})
    rows, ambiguous, variants, why = new_rows(cands, world, gaz, zones, polities, prov_admin)
    spelled = {}
    for name, k in variants:
        rs = [r for f, x in gaz.forms.items() if ffold(f) == k for r in x]
        if rs:
            spelled[name] = rs
    gaz2 = Gaz(gaz_rows + [{k: v for k, v in r.items() if not k.startswith("_")} for r in rows], spelled)
    ctx2 = Ctx(threads, thread_pol, place_tag_pol, gaz2, people)
    ctx2.unique_counties = world.unique_counties
    ops, stopped = place_ops(entries, gaz2, ctx2, list(provinces.values()), list(nations))
    used = {k for o in ops for k in ([o["place"]["at"]] if isinstance(o["place"]["at"], str) else o["place"]["at"])}
    keys = [{k: v for k, v in r.items() if not k.startswith("_")} for r in rows]
    with open(os.path.join(ROOT, a.patch), "w", encoding="utf-8") as f:
        f.write(render(keys, ops))
    with open(os.path.join(ROOT, a.list), "w", encoding="utf-8") as f:
        f.write(render_list(ambiguous, stopped, variants))
    if a.debug:
        with open(a.debug, "w", encoding="utf-8") as f:
            for r in rows:
                f.write(f"{r['key']}\t{r['name']}\t{r.get('st') or r.get('in')}\t{r['zone']}\t{','.join(r['_forms'])}\t"
                        f"{r['_src']}\t{' '.join(r['_occ'])}\n")
    if a.stats:
        several = sum(1 for o in ops if not isinstance(o["place"]["at"], str))
        print(f"place ops {len(ops)}; entries with several places {several}")
        print(f"new rows {len(rows)}; by nation {collections.Counter(r.get('in') or 'us' for r in rows).most_common()}")
        print(f"new rows used by place ops {len(used & {r['key'] for r in rows})}")
        print(f"ambiguous names {len(ambiguous)}; spellings {len(variants)}; stopped leads {len(stopped)}; {dict(why)}")
        print("stopped by reason",
              collections.Counter(re.sub(r" \(.*|: .*", "", r) for _, _, r in stopped).most_common())
    return rows, ambiguous, ops, stopped


if __name__ == "__main__":
    main()
