"""The threads rebuilt, first part: the owner's notes of Dec. 16, 2026 ("# threads") and the answers after them
(rules/owner-words/2026-12.md), and the scripted part of the regional re-filing
(notes/proposals/regional-threads-2026-11-28.md, Europe first). The queue's "Threads rebuilt".

    python3 -I tools/threads/rebuild.py --dry-run     what would change; the two lists written all the same
    python3 -I tools/threads/rebuild.py               the tree changed, the entries moved, the two lists written

STYLE
 1. The tree (RENAME, TREE, NEW): Britain, France, West Germany (Federal Republic renamed) and Turkey top-level; the
    Turkish coup renamed "1960 coup" and put under Turkey (the owner's answer: "Turkey: 1960 coup"); Overseas Chinese
    and Communist parties abroad top-level; under China: Industry out of Finance and economy, Machine building
    renamed Machinery and tools, Coal straight under China, Railways and transport renamed Railways and inland
    transport and put straight under China, and four new subthreads: Agriculture: Pigs, Agriculture: Irrigation,
    Forests, timber, lumber, Shipping. Europe and the alliance keeps NATO and the other security arrangements with
    non-Bloc European states to which the United States is a party. The 'U.S.:' prefix is not added here: it follows
    the filing of the first list (STYLE 6).
 2. A slug renamed keeps its old slug in `aliases:` on the thread (`cal.thread.<old>`), so old links and patches find
    it (check.thread_fix); every entry's `thread:` and `also:` is rewritten. No entry id changes.
 3. th.yaml is kept in alphabetical order of the threads' full names (check.thread_key; a stable sort).
 4. sources/polities.yaml: a renamed thread's row is renamed; a new thread gets the row NEW_POLITIES gives (a line
    edit, the file's comments kept).
 5. Filing by keyword (FILE), only in what a script can do with certainty. Each new thread has a strong pattern (a
    phrase checked by hand against its matches) and a weak one. A strong match: the thread goes into `also:`; where
    an ancestor of it is in `also:`, the new thread takes that ancestor's place (a thread never sits beside its own
    parent); where the entry is filed under an ancestor of it (Agriculture, China), nothing moves, and the entry is a
    row of the second list, for the filing pass to choose its primary thread. A weak match only, or a strong match
    the scope leaves in doubt, is a row of the second list. The China threads read only entries with a China thread;
    Overseas Chinese and Communist parties abroad read every entry. An entry filed under a promoted nation (Britain,
    France, West Germany, Turkey) with the alliance's strong words takes Europe and the alliance in `also:`. Nothing
    changes an entry's primary thread.
 6. The first list, the U.S. cut (notes/leftovers/threads-us-cut-<date>.tsv): the entries filed under a thread that is
    to take 'U.S.:' (US_THREADS: every top-level thread but the places abroad and the exceptions the owner named),
    that show a foreign sign (a place abroad in the place field or the line, a nation abroad its line names, a person
    of a nation abroad it tags, a polity tag abroad) and no U.S. place (the place field, a State or city tag); those
    with no U.S. word in the line first (`group` foreign), then those with one (`group` both). Columns: id, thread, the
    line's first 200 characters, the foreign sign found, the U.S. word found, group. For the filing pass, which files
    each by its actor (a foreign actor's entry to its nation's thread, the U.S. thread in `also:` where it addresses
    the U.S.).
 7. The second list (notes/leftovers/threads-to-file-<date>.tsv): every entry STYLE 5 could not file, the Turkish coup
    entries dated outside April-June 1960 (Turkey, or the coup?), and every entry of Europe and the alliance (primary
    or `also:`) with the nations its place, people and line give and a proposal: "stays" (the alliance's words), the
    one nation's thread, or "?". Columns: id, thread, also, proposed, why, line.
 8. A second run changes nothing and writes the same lists.
"""
import collections
import csv
import datetime
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..")))

from tools.bib import store  # noqa: E402

TODAY = datetime.date.today().isoformat()

# -- STYLE 1, 2: the tree ------------------------------------------------------------------------------------------------

RENAME = {
    "europe-and-the-alliance-britain": "britain",
    "europe-and-the-alliance-france": "france",
    "europe-and-the-alliance-federal-republic": "west-germany",
    "europe-and-the-alliance-turkey": "turkey-1960-coup",
    "china-industry-coal": "china-coal",
}
TOP = None   # a parent of None: the thread is top-level
TREE = {     # slug (after the renames) -> the fields set on it
    "britain": {"parent": TOP, "c": "The British government: the Cabinet, the Prime Minister, Parliament and the "
                "parties. {{1960-03|Macmillan at Camp David.}} {{1964-11|The sterling crisis.}} {{1967-11|Sterling "
                "devalued.}}"},
    "france": {"parent": TOP, "c": "The French government: the President, the Cabinet, the Assembly and the parties."},
    "west-germany": {"parent": TOP, "s": "West Germany"},
    "turkey-1960-coup": {"parent": "turkey", "s": "1960 coup"},
    "china-coal": {"parent": "china"},
    "china-industry": {"parent": "china"},
    "china-industry-machines": {"s": "Machinery and tools"},
    "china-transport": {"parent": "china", "s": "Railways and inland transport",
                        "c": "Railways, roads, rivers, canals and air lines: the lines built and the traffic carried; "
                             "the Ministries of Railways and of Communications, civil aviation."},
    "china-economy": {"c": "The plan, finance and trade: the commissions' and ministries' reports, the Center's papers "
                           "on them, the inspections of plants. {{1962-04-19|The Central Finance and Economic Group "
                           "under Chen Yun.}} {{1964-08-17|The trusts.}} {{1965-11|Deng Xiaoping in the Southwest's "
                           "plants.}}"},
    "europe-and-the-alliance": {"c": "NATO and the other security arrangements with non-Bloc European states to which "
                                     "the United States is a party: the alliance's councils and commands, its forces "
                                     "and its nuclear arms."},
}
NEW = [
    {"id": "cal.thread.turkey", "s": "Turkey", "c": "Turkey: its governments, its army and its parties."},
    {"id": "cal.thread.overseas-chinese", "s": "Overseas Chinese",
     "c": "The Chinese abroad: how the states they live in treat them, their remittances and returns, and Peking's "
          "and Taipei's dealings with them."},
    {"id": "cal.thread.communist-parties-abroad", "s": "Communist parties abroad",
     "c": "The Communist parties of the noncommunist states: their congresses, leaders, splits and campaigns, and "
          "their dealings with Moscow and Peking."},
    {"id": "cal.thread.china-agriculture-pigs", "s": "Pigs", "parent": "china-agriculture",
     "c": "The pig drives: the herds and their counts, breeding and the sows, the pig farms of the communes, the state "
          "farms and the towns, the feed."},
    {"id": "cal.thread.china-agriculture-irrigation", "s": "Irrigation", "parent": "china-agriculture",
     "c": "Water works and irrigation: wells, canals, reservoirs, dikes and dams for the fields and against floods, "
          "drainage, the winter drives for water conservancy."},
    {"id": "cal.thread.china-forests", "s": "Forests, timber, lumber", "parent": "china",
     "c": "The forests, their timber and lumber, logging, afforestation and tree planting; the Ministry of Forestry."},
    {"id": "cal.thread.china-shipping", "s": "Shipping", "parent": "china",
     "c": "Coasting and seaborne transport: the ports and harbors, the merchant fleet, ocean shipping."},
]
NEW_POLITIES = {   # STYLE 4: the rows the new threads take in sources/polities.yaml
    "turkey": "[tr]",
    "overseas-chinese": "{polities: [], region: true}",
    "communist-parties-abroad": "{polities: [], region: true}",
}

# -- STYLE 6: which threads take 'U.S.:' -------------------------------------------------------------------------------

ABROAD = {   # the top-level threads of places abroad, and the abroad-facing threads the owner named apart
    "africa", "australia-new-zealand", "burma", "cambodia", "china", "comecon", "congo", "cuba", "cyprus",
    "europe-and-the-alliance", "canada", "european-community", "indonesia", "singapore", "italy", "japan", "korea",
    "laos", "latin-america", "malaya", "middle-east", "mongolia", "philippines", "south-asia", "soviet-union",
    "thailand", "vietnam", "yugoslavia", "britain", "france", "west-germany", "turkey", "overseas-chinese",
    "communist-parties-abroad", "austria", "finland", "greece", "spain", "taiwan",   # nations abroad, top-level
}
EXCEPT = {   # the owner's exceptions (arms control and testing, Jewish diaspora, oil, the UN) and the queue's
    "testing", "jewish-diaspora", "oil", "united-nations", "berlin-and-vienna", "missile-crisis", "law-of-the-sea",
}

# -- STYLE 5: filing by keyword ----------------------------------------------------------------------------------------

CHINA = "china"
FILE = {     # new thread -> (scope, strong: filed when in the head, weak: a row of the second list, never a match)
    "china-agriculture-pigs": (CHINA,
        r"\bpig[- ]?(?:raising|breeding|drives?|counts?)\b|\brais(?:e|es|ed|ing) (?:more )?(?:pigs|hogs)\b|"
        r"\bpigs on hand\b|\bsow herds?\b",
        r"\b(?:pigs?|hogs?|swine|pork|sows?|piglets)\b", r"\bpig[- ]iron\b|\bBay of Pigs\b|\bguinea[- ]pigs?\b"),
    "china-agriculture-irrigation": (CHINA,
        r"\bwater[- ]conservancy\b(?! and [Ee]lectric| [Aa]nd [Pp]ower)|\birrigat\w*|\bwell[- ]drilling\b|"
        r"\bflood[- ]control\b",
        r"\breservoirs?\b|\bwells\b|\bdams?\b|\bcanals?\b|\bdikes?\b|\bdykes?\b|\bdrainage\b|\bsluices?\b|"
        r"\bpumping stations?\b|\bSanmenxia\b|\bHuai\b|\bHaihe\b|\bembankments?\b|\bwater (?:works|projects?)\b",
        r"\bSuez Canal\b|\bPanama Canal\b|\boil[- ]wells?\b"),
    "china-forests": (CHINA,
        r"\bforestry\b|\bForestry\b|\btimber\b|\blumber\b|\blogging\b|\bafforest\w*|\btree[- ]planting\b",
        r"\bforests?\b|\btrees\b|\bwoodlands?\b|\bsawmills?\b", r"\bforest of (?:red )?(?:flags|chimneys|hands)\b"),
    "china-shipping": (CHINA,
        r"\bocean[- ]going\b|\bocean shipping\b|\bseaborne\b|\bcoast(?:al|wise) (?:shipping|transport|trade)\b|"
        r"\bcoasting\b|\bmaritime\b|\bmerchant (?:fleet|marine)\b",
        r"\bships?\b|\bshipping\b|\bports?\b|\bharbou?rs?\b|\bvessels?\b|\bsteamers?\b|\bfreighters?\b|"
        r"\btankers?\b|\bnavigation\b|\bby sea\b|\bwharf|\bwharves\b|\bdocks?\b",
        r"\bshipyards?\b|\bship[- ]?building\b|\bwar ?ships?\b|\bPort Arthur\b|\bairports?\b"),
    "overseas-chinese": (None,
        r"\b[Oo]verseas Chinese\b|\bhuaqiao\b|\b[Rr]eturned [Oo]verseas\b",
        r"\bChinese (?:residents|nationals|community|communities|minority|merchants|traders|shops|schools) (?:in|of)\b|"
        r"\bethnic Chinese\b|\bChinese (?:in|of) (?:Indonesia|Malaya|Malaysia|Burma|Thailand|the Philippines|"
        r"Singapore|India|Cambodia|Vietnam|Laos)\b", None),
    "communist-parties-abroad": (None,
        r"\b(?:French|Italian|Indonesian|Japanese|Japan|Indian|Iraqi|Syrian|Lebanese|Israeli|Burmese|Malayan|Thai|"
        r"Philippine|Ceylonese|Ceylon|Nepalese|Nepali|Australian|New Zealand|Canadian|British|Chilean|Brazilian|"
        r"Argentine|Venezuelan|Colombian|Peruvian|Mexican|Uruguayan|Bolivian|Ecuadorian|Greek|Cypriot|Finnish|"
        r"Swedish|Norwegian|Danish|Belgian|Dutch|Austrian|Swiss|Spanish|Portuguese|Turkish|Iranian|Sudanese|"
        r"South African|Moroccan|Algerian|Tunisian|Jordanian|Pakistani|West German|Icelandic|Irish|Egyptian|"
        r"Guatemalan|Dominican|Haitian|Costa Rican|Paraguayan|Salvadoran|Honduran|Panamanian|Malaysian|Singapore|"
        r"Kenyan|Nigerian|Senegalese|Luxembourg) (?:Communists?|Communist [Pp]arty|Communist [Pp]arties|"
        r"Communist (?:leaders?|members?|deputies|delegation|congress))\b|"
        r"\bCommunist Party of (?:India|Indonesia|Japan|Italy|France|Great Britain|Britain|Burma|Malaya|Thailand|"
        r"the Philippines|Iraq|Syria|Lebanon|Israel|Ceylon|Nepal|Australia|New Zealand|Canada|Chile|Brazil|"
        r"Argentina|Venezuela|Colombia|Peru|Mexico|Uruguay|Bolivia|Ecuador|Greece|Cyprus|Finland|Sweden|Norway|"
        r"Denmark|Belgium|the Netherlands|Austria|Switzerland|Spain|Portugal|Turkey|Iran|Sudan|South Africa|"
        r"Morocco|Algeria|Tunisia|Jordan|Pakistan|Malaysia|Indochina)\b|"
        r"\b(?:PCF|PCI|PKI|JCP|CPI\(M\)|CPGB|KKE|AKEL|Tudeh|PKP)\b",
        r"\b(?:Aidit|Togliatti|Longo|Thorez|Waldeck Rochet|Duclos|Miyamoto|Nosaka|Dange|Namboodiripad|Gollan|"
        r"Corvalán|Prestes|Ghioldi|Ibárruri|Carrillo|Cunhal|Lava)\b", None),
}
CHECKED = {   # STYLE 5: the China threads' strong matches in the head, checked by hand one by one (Dec. 16, 2026); the
              # rest of their matches are rows of the second list
    "china-agriculture-irrigation": {
        "cal.1960-01-17.china-leadership-3", "cal.1960-03-05.china-leadership", "cal.1960-03-31.china-leadership",
        "cal.1960-05-26.china-leadership-2", "cal.1960-06.china-leadership", "cal.1960-09-02.china-leadership",
        "cal.1961-06-02.china-leadership-2", "cal.1961-06-18.china-leadership", "cal.1961-08-15.china-leadership-11",
        "cal.1962-05-09.china-leadership-9", "cal.1962-07-10.china-leadership", "cal.1962-09-08.china-leadership-9",
        "cal.1963-05-21.china-leadership", "cal.1963-10-17.china-leadership", "cal.1963-11.china-leadership",
        "cal.1963-12-08.china-leadership", "cal.1964-11-24.china-leadership", "cal.1965-08-28.china-leadership",
        "cal.1966-02-04.china-leadership", "cal.1966-06-01.china-leadership-4", "cal.1969-07-26.china-leadership-3",
    },
    "china-agriculture-pigs": {
        "cal.1960-03-25.china-leadership-5", "cal.1960-03-26.china-leadership-3",
    },
    "china-shipping": {
        "cal.1965-07-24.china",
    },
    "china-forests": {
        "cal.1960-01-10.china-propaganda-17", "cal.1960-02-02.china-economy", "cal.1960-02-17.china-agriculture",
        "cal.1960-03-16.china-agriculture", "cal.1960-07-15.china-economy-9", "cal.1960-07-28.china-agriculture-2",
        "cal.1960-08-19.china-agriculture", "cal.1960-09-09.china-agriculture", "cal.1960-09-30.china-agriculture-2",
        "cal.1960-11-16.china-leadership-12", "cal.1960-11.china-leadership-19", "cal.1960-12-09.china-economy",
        "cal.1960-12-09.china-economy-2", "cal.1960-12-09.china-economy-3", "cal.1961-01-25.china-leadership-5",
        "cal.1961-01-27.china-leadership-2", "cal.1961-01-27.china-leadership-9",
        "cal.1961-01-29.china-leadership-6", "cal.1961-04-07.china-leadership-7",
        "cal.1961-06-02.china-leadership-4", "cal.1961-06-26.china-leadership-6",
        "cal.1961-07-12.china-leadership-4", "cal.1961-07-20.china-leadership", "cal.1961-07-21.china-leadership-2",
        "cal.1961-07-23.china-leadership-2", "cal.1961-07-24.china-leadership-2",
        "cal.1961-07-25.china-leadership-3", "cal.1961-07-31.china-leadership", "cal.1961-08-03.china-leadership-2",
        "cal.1961-08-04.china-leadership-2", "cal.1961-08-06.china-leadership-3",
        "cal.1961-08-08.china-leadership-2", "cal.1961-10-11.china-leadership", "cal.1961-10-24.china-leadership-3",
        "cal.1961-10-25.china-leadership-2", "cal.1961-11-23.china-leadership-5",
        "cal.1961-11-23.china-leadership-7", "cal.1961-12-10.china-leadership", "cal.1962-06-10.china-leadership-2",
        "cal.1962-06-17.china-leadership-2", "cal.1962-08-26.china-leadership-3", "cal.1962-09-01.china-leadership",
        "cal.1962-09-08.china-leadership", "cal.1962-10-19.china-leadership", "cal.1962-11-02.china-leadership",
        "cal.1962-11-03.china-leadership-3", "cal.1962-11-18.china-leadership", "cal.1963-01-21.china-leadership-2",
        "cal.1963-03-18.china-leadership-3", "cal.1964-03-11.china-leadership-4", "cal.1964-05-07.china-leadership",
        "cal.1964-06-30.china-leadership-7", "cal.1964-07-13.china-leadership-6",
        "cal.1964-07-13.china-leadership-7", "cal.1964-07-15.china-leadership-8",
        "cal.1964-07-20.china-leadership-5", "cal.1965-05-22.china-leadership-3",
        "cal.1966-02-23.china-leadership-2", "cal.1969-05-20.china-leadership-3",
    },
}
ALLIANCE_STRONG = (r"\bNATO\b|\bNorth Atlantic (?:Council|Treaty|[Aa]lliance|Organization)\b|\bMLF\b|"
                   r"\bmultilateral (?:nuclear )?force\b|\bSACEUR\b|\bSHAPE\b|\bAtlantic [Aa]lliance\b|"
                   r"\bWestern [Aa]lliance\b")
ALLIANCE_WEAK = (r"\b[Aa]lliance\b|\b[Aa]llies\b|\b[Aa]llied\b|\bWestern powers\b|\bthe Four\b|\bJupiters?\b|"
                 r"\bPolaris\b|\bSkybolt\b|\bNassau\b|\bWarsaw Pact\b")
PROMOTED = ("britain", "france", "west-germany", "turkey-1960-coup")
NATION_THREAD = {"uk": "britain", "fr": "france", "de": "west-germany", "tr": "turkey", "it": "italy",
                 "ca": "canada", "cy": "cyprus", "yu": "yugoslavia"}
NOT_FOREIGN = re.compile(r"\b(?:American )?Indians?\b(?! (?:Ocean|government|Army|Prime Minister|Embassy|ambassador|Ambassador))|"
                         r"\bIndian (?:tribes?|affairs|Affairs|reservations?|lands?|claims?|Claims|education|health|"
                         r"rights|Health)\b|\bBureau of Indian Affairs\b|\bNew Mexico\b|\bNew England\b|"
                         r"\bNew Jersey\b|\bJapanese[- ]Americans?\b|\bMexican[- ]Americans?\b|"
                         r"\bPuerto Ric\w+|\bFrench Quarter\b|\bGerman measles\b|\bEnglish\b(?= (?:language|"
                         r"[Ll]iteracy|test))|\bParis, (?:Tex|Ky|Tenn)\w*")
US_WORDS = (r"\bU\.S\.|\bUnited States\b|\bAmericans?\b|\bWashington\b|\bCongress(?:ional|man|men)?\b|"
            r"\bWhite House\b|\bPentagon\b|\bState Department\b|\bDepartment of State\b|\bCIA\b|\bFBI\b|"
            r"\bthe President\b|\bKennedy\b|\bJohnson\b|\bEisenhower\b|\bNixon\b|\bHumphrey\b|\bRusk\b|"
            r"\bMcNamara\b|\bHerter\b|\bSenate\b|\bSenators?\b|\bHouse of Representatives\b|\bGallup\b|\bAFL-CIO\b")


def rx(p):
    return re.compile(p) if p else None


# -- the pure parts (tests/unit/test_threads_rebuild.py) ---------------------------------------------------------------

def rename(slug):
    return RENAME.get(slug, slug)


def renamed_threads(e):
    """An entry's thread and also with the renamed slugs; (thread, also), also without duplicates."""
    t = rename(e["thread"])
    also = []
    for a in store.as_list(e.get("also")):
        a = rename(a)
        if a != t and a not in also:
            also.append(a)
    return t, also


def line_of(slug, parent):
    """The slug and its ancestors, nearest first, by `parent` (slug -> parent slug or None)."""
    out = []
    while slug and slug not in out:
        out.append(slug)
        slug = parent.get(slug)
    return out


def file_one(thread, also, new, parent):
    """STYLE 5 for one strong match: (thread, also, what) where what is "has", "primary" (the entry is filed under an
    ancestor: nothing moves), "replaced" or "added"."""
    if new == thread or new in also:
        return thread, also, "has"
    anc = line_of(new, parent)[1:]
    if thread in anc:
        return thread, also, "primary"
    if new in line_of(thread, parent)[1:]:
        return thread, also, "has"          # filed under a subthread of it already
    if any(a in anc for a in also):
        out = [new if a in anc else a for a in also]
        return thread, [a for i, a in enumerate(out) if a not in out[:i]], "replaced"
    return thread, also + [new], "added"


def plain_line(e):
    from tools.bib import fields
    s = fields._strip_markup(str(e.get("c") or ""))
    return re.sub(r"\s+", " ", s).strip()


SENT = re.compile(r"(?<=[.!?:;])\s+(?=[A-Z\"'*(\u4e00-\u9fff])")


def head(text):
    """STYLE 5: the line's head, where its act is: its first sentence of five words or more, with the short ones
    before it (a place, an hour: "Changsha, 11 a.m."); the words in parentheses left out (a list in passing)."""
    out = []
    for s in SENT.split(text):
        out.append(s)
        if len(re.findall(r"[A-Za-z]+", s)) >= 5:
            break
    return re.sub(r"\([^()]*\)", " ", " ".join(out))


def clip(s, n=200):
    s = re.sub(r"[\t\n]+", " ", s)
    return s if len(s) <= n else s[:n]


# -- STYLE 1-4: the tree -------------------------------------------------------------------------------------------------

def rebuild_tree(cal, th):
    """th.entries changed in place (a new list): renames with aliases, the fields of TREE, the NEW threads, sorted."""
    have = {e["id"].split(".", 2)[2]: e for e in th.entries}
    changes = []
    out = []
    for e in th.entries:
        slug = e["id"].split(".", 2)[2]
        if slug in RENAME:
            new = RENAME[slug]
            if new in have:
                raise SystemExit(f"rename {slug} -> {new}: {new} is a thread already")
            e = dict(e)
            e["id"] = f"cal.thread.{new}"
            al = store.as_list(e.get("aliases"))
            if f"cal.thread.{slug}" not in al:
                e["aliases"] = al + [f"cal.thread.{slug}"]
            changes.append(f"renamed {slug} -> {new}")
            slug = new
        if slug in TREE:
            e = dict(e)
            for k, v in TREE[slug].items():
                if k == "parent" and v is TOP:
                    if "parent" in e:
                        e.pop("parent")
                        changes.append(f"{slug}: top-level")
                elif e.get(k) != v:
                    e[k] = v
                    changes.append(f"{slug}: {k} set")
        out.append(e)
    slugs = {e["id"].split(".", 2)[2] for e in out}
    for n in NEW:
        slug = n["id"].split(".", 2)[2]
        if slug not in slugs:
            out.append(dict(n))
            changes.append(f"new {slug}")
    th.entries = out                      # a new list: the threads() cache is rebuilt
    from tools.bib.check import thread_key
    keys = {e["id"]: thread_key(cal, e["id"].split(".", 2)[2]) for e in th.entries}
    th.entries = sorted(th.entries, key=lambda e: keys[e["id"]])
    return changes


def rebuild_polities(path, dry):
    """STYLE 4, by line: a renamed row's key renamed; a new thread's row after the threads: line's last row."""
    if not os.path.exists(path):
        return [], []
    text = open(path, encoding="utf-8").read()
    lines = text.split("\n")
    start = lines.index("threads:")
    end = next(i for i in range(start + 1, len(lines)) if lines[i] and not lines[i].startswith(" "))
    changed = []
    for i in range(start + 1, end):
        m = re.match(r"^  ([a-z0-9-]+):", lines[i])
        if m and m.group(1) in RENAME:
            lines[i] = f"  {RENAME[m.group(1)]}:" + lines[i][m.end():]
            changed.append(m.group(1))
    keys = {re.match(r"^  ([a-z0-9-]+):", l).group(1) for l in lines[start + 1:end] if re.match(r"^  ([a-z0-9-]+):", l)}
    add = [f"  {k}: {v}" for k, v in NEW_POLITIES.items() if k not in keys]
    last = max(i for i in range(start + 1, end) if lines[i].startswith("  "))
    lines[last + 1:last + 1] = add
    if (changed or add) and not dry:
        store.atomic_write(path, "\n".join(lines))
    return changed, add


# -- STYLE 5, 7: the entries -------------------------------------------------------------------------------------------

def rebuild_entries(cal, parent):
    """Every calendar entry: the renames, then the keyword filing. Returns (changed sections, counts, rows to file)."""
    pats = {t: (scope, rx(s), rx(w), rx(x)) for t, (scope, s, w, x) in FILE.items()}
    a_strong, a_weak = rx(ALLIANCE_STRONG), rx(ALLIANCE_WEAK)
    touched, counts, rows, moved = {}, collections.Counter(), [], []
    for sec, e in cal.entries():
        if "when" not in e:
            continue
        t0, a0 = e["thread"], list(store.as_list(e.get("also")))
        thread, also = renamed_threads(e)
        if (thread, also) != (t0, a0):
            counts["renamed"] += 1
        text = plain_line(e)
        hd = head(text)
        china = any(CHINA in line_of(s, parent) for s in [thread] + also)
        for new, (scope, strong, weak, never) in pats.items():
            if scope == CHINA and not china:
                continue
            t, h = (never.sub(" ", text), never.sub(" ", hd)) if never else (text, hd)
            if new in [thread] + also or new in line_of(thread, parent)[1:]:
                continue
            ms, mh = strong.search(t), strong.search(h)
            if mh:
                t2, a2, what = file_one(thread, also, new, parent)
                if what == "primary":
                    why = "strong in the head; filed under its parent: the primary thread?"
                elif scope == CHINA and e["id"] not in CHECKED.get(new, ()):
                    what, why = "to file", "strong in the head; not taken by the hand check"
                else:
                    thread, also = t2, a2
                    moved.append((e["id"], new, what, mh.group(0), clip(text)))
                    counts[f"{new} {what}"] += 1
                    continue
                counts[f"{new} {what}"] += 1
                rows.append((e, thread, also, new, f"{why}: {mh.group(0)!r}"))
                continue
            mw = ms or (weak.search(t) if weak else None)
            if mw:
                counts[f"{new} to file"] += 1
                rows.append((e, thread, also, new, f"{'strong, not in the head' if ms else 'weak'}: {mw.group(0)!r}"))
        if thread in PROMOTED or any(a in PROMOTED for a in also):
            ms, mh = a_strong.search(text), a_strong.search(hd)
            mw = ms or a_weak.search(text)
            if "europe-and-the-alliance" in [thread] + also:
                pass
            elif mh:
                also = also + ["europe-and-the-alliance"]
                counts["alliance added"] += 1
                moved.append((e["id"], "europe-and-the-alliance", "added", mh.group(0), clip(text)))
            elif mw:
                counts["alliance to file"] += 1
                rows.append((e, thread, also, "europe-and-the-alliance",
                             f"{'strong, not in the head' if ms else 'weak'}: {mw.group(0)!r}: the alliance's matter?"))
        if thread == "turkey-1960-coup" and not str(e.get("date") or "").startswith(("1960-04", "1960-05", "1960-06")):
            rows.append((e, thread, also, "turkey", "dated outside April-June 1960: Turkey, or the coup?"))
        if (thread, also) != (t0, a0):
            e["thread"] = thread
            if also:
                e["also"] = also
            else:
                e.pop("also", None)
            touched[id(sec)] = sec
            counts["entries changed"] += 1
    return list(touched.values()), counts, rows, moved


def europe_rows(cal, parent):
    """STYLE 7: every entry of Europe and the alliance, with its nations and a proposal."""
    from tools.bib import placepages
    a_strong, a_weak = rx(ALLIANCE_STRONG), rx(ALLIANCE_WEAK)
    fam = {s for s in parent if "europe-and-the-alliance" in line_of(s, parent)}
    rows = []
    for _, e in cal.entries():
        if "when" not in e or not ({e["thread"]} | set(store.as_list(e.get("also")))) & fam:
            continue
        text = plain_line(e)
        sup = placepages.support(None, {k: v for k, v in e.items() if k not in ("thread", "also")})
        nations = sorted(p for p in sup["nations"] if p != "us")
        mine = sorted({NATION_THREAD[p] for p in nations if p in NATION_THREAD})
        if a_strong.search(text):
            prop, why = "stays", f"alliance: {a_strong.search(text).group(0)!r}"
        elif len(mine) == 1:
            prop, why = mine[0], "one nation"
        else:
            prop, why = "?", "no alliance word"
            if a_weak.search(text):
                why = f"weak: {a_weak.search(text).group(0)!r}"
        rows.append((e, e["thread"], list(store.as_list(e.get("also"))), prop,
                     f"europe: {why}; nations {','.join(nations) or '-'}"))
    return rows


# -- STYLE 6: the U.S. cut ---------------------------------------------------------------------------------------------

class Signs:
    def __init__(self):
        from tools.bib import placepages, vis
        self.pp, self.vis = placepages, vis
        reg = vis.polities()["polities"]
        self.foreign = {p: placepages.nation_words(p) for p in reg
                        if p not in ("us", "nlf") and not vis.is_org(p)}
        self.foreign = {p: pat for p, pat in self.foreign.items() if not pat.search("")}   # a name too short: none
        self.us = rx(US_WORDS)

    def of(self, e):
        """(foreign signs, U.S. place, U.S. words): each a list of short strings."""
        from tools.bib import places
        pp, vis = self.pp, self.vis
        text = re.sub(r"\*[^*\n]+\*", " ", plain_line(e))
        foreign, us_place, us_word = [], [], []
        if NOT_FOREIGN.search(text):
            text = NOT_FOREIGN.sub(" ", text)
        if re.search(r"\bViet ?Cong\b", text):
            foreign.append("Viet Cong (nlf)")
            text = re.sub(r"\bViet ?Cong\b", " ", text)
        for k in places.keys(e):
            r = places.get(k)
            if r is None:
                continue
            ns = pp._nations_of_row(r)
            if r.get("st") or "us" in ns:
                us_place.append(f"place {k}")
            elif ns:
                foreign.append(f"place {k}")
        date = vis.iso(e.get("date")) or "1960-01-01"
        for g in store.as_list(e.get("tags")):
            ns, _, k = str(g).partition(":")
            if ns in ("state", "city"):
                us_place.append(str(g))
            elif ns == "name":
                p = vis.person_polity(k, date)
                if p and p != "us" and not vis.is_org(p):
                    foreign.append(f"person {k} ({p})")
                elif p == "us":
                    us_word.append(f"person {k}")
            elif ns == "polity" and vis.canon(k) != "us" and not vis.is_org(k):
                foreign.append(str(g))
        for name, k in pp.named_places(text):
            r = places.get(k)
            if r is None:
                continue
            if r.get("st") or "us" in pp._nations_of_row(r):
                us_word.append(f"names {name}")
            else:
                foreign.append(f"names {name}")
        for p, pat in self.foreign.items():
            m = pat.search(text)
            if m:
                foreign.append(f"{m.group(0)} ({p})")
        m = self.us.search(text)
        if m:
            us_word.insert(0, m.group(0))
        return foreign, us_place, us_word


def us_cut(cal, parent):
    """STYLE 6: the rows of the first list, foreign first, then both."""
    us = US_THREADS(parent)
    signs = Signs()
    rows = []
    for _, e in cal.entries():
        if "when" not in e:
            continue
        top = line_of(e["thread"], parent)[-1]
        if top not in us:
            continue
        foreign, us_place, us_word = signs.of(e)
        if not foreign or us_place:
            continue
        rows.append((0 if not us_word else 1, e["id"], e["thread"], clip(plain_line(e)),
                     "; ".join(dict.fromkeys(foreign)), "; ".join(dict.fromkeys(us_word)),
                     "foreign" if not us_word else "both"))
    rows.sort(key=lambda r: (r[0], r[2], r[1]))
    return [r[1:] for r in rows]


def US_THREADS(parent):
    """The top-level threads that take 'U.S.:': all but ABROAD and EXCEPT, and a thread that only points elsewhere."""
    return {s for s, p in parent.items() if p is None} - ABROAD - EXCEPT


# -- the run -----------------------------------------------------------------------------------------------------------

def write_tsv(path, header, rows):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_MINIMAL)
        w.writerow(header)
        for r in rows:
            w.writerow(r)


def main(argv):
    dry = "--dry-run" in argv
    date = next((a.split("=", 1)[1] for a in argv if a.startswith("--date=")), TODAY)
    series = store.Series(store.ROOT)
    cal = series.lists["cal"]
    th = cal.section(cal.data.get("threads_section"))
    changes = rebuild_tree(cal, th)
    parent = {s: e.get("parent") for s, e in cal.threads().items()}
    sections, counts, rows, moved = rebuild_entries(cal, parent)
    rows += europe_rows(cal, parent)
    pol_changed, pol_added = rebuild_polities(os.path.join(store.ROOT, "sources", "polities.yaml"), dry)
    seen, to_file = set(), []
    for e, _, _, prop, why in rows:              # the entry as it stands once filed (STYLE 8: a second run the same)
        key = (e["id"], prop, why)
        if key not in seen:
            seen.add(key)
            to_file.append((e["id"], e["thread"], ",".join(store.as_list(e.get("also"))), prop, why,
                            clip(plain_line(e))))
    to_file.sort(key=lambda r: (r[3], r[0]))
    cut = us_cut(cal, parent)
    notes = os.path.join(store.ROOT, "notes", "leftovers")
    p1 = os.path.join(notes, f"threads-us-cut-{date}.tsv")
    p2 = os.path.join(notes, f"threads-to-file-{date}.tsv")
    p3 = os.path.join(notes, f"threads-filed-by-script-{date}.tsv")
    write_tsv(p1, ["id", "thread", "line", "foreign_sign", "us_word", "group"], cut)
    write_tsv(p2, ["id", "thread", "also", "proposed", "why", "line"], to_file)
    if not dry and (moved or not os.path.exists(p3)):   # a second run, which files nothing, keeps the record
        write_tsv(p3, ["id", "thread", "how", "matched", "line"], sorted(moved, key=lambda r: (r[1], r[0])))
    for c in changes:
        print("tree:", c)
    print(f"polities.yaml: renamed {len(pol_changed)}, added {len(pol_added)}")
    for k, v in sorted(counts.items()):
        print(f"entries: {k}: {v}")
    g = collections.Counter(r[-1] for r in cut)
    print(f"{os.path.relpath(p1, store.ROOT)}: {len(cut)} rows ({g['foreign']} foreign, {g['both']} both)")
    print(f"{os.path.relpath(p2, store.ROOT)}: {len(to_file)} rows")
    print(f"{os.path.relpath(p3, store.ROOT)}: {len(moved)} rows")
    if dry:
        print("dry run: th.yaml and the entries not written")
        return 0
    series.save_section(th)
    for sec in sections:
        series.save_section(sec)
    print(f"written: th.yaml and {len(sections)} files")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
