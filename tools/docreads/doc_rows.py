"""The parts of each printed document's citation, one row each, for the template (notes/guide/documents.md; C21).

    python3 -I tools/docreads/doc_rows.py [--report] [--show N]     writes sources/printed-docs/rows.tsv

These are the register's rows for the documents a volume prints whole or in part: tools/bib/documents.py reads them, and
writes the citation from them wherever a note cites the document. A person's hand corrects a row in
sources/printed-docs/rows-fixed.tsv (the same columns; a row there stands in place of the script's).

The columns: key (frus1961-63v14/d82; aapd-1962/2; ddf-1960/I/4), kind (as the citation prints it), no (the document's own
number), by (who wrote it), to (its recipients), parties (of a conversation), body (whose meeting), title, date, undated ("1"
where the document bears none), post (where a telegram was sent from, if a person sent it), sure (what the script could not
read: by, to, parties, date, kind). A person is "Full Name|Surname|key"; an office, "the words|short words|@"; several
are parted by "; ".

STYLE
1. The heading of the volume supplies the parts: "Telegram From the Embassy in Vietnam to the Department of State". Its kind is
   kept in its own words ("Circular telegram", "Information memorandum"), but a memorandum of conversation, which is a record
   of one. The document's number is read in its first line ("1351. Embassy telegrams ...").
2. A person: the surname the heading prints, found among the persons the volume's own index gives as sending the document,
   then as named in it, then in the calendar's tags on the entries that cite it, then in the volume's list of persons,
   where one alone bears it or one alone holds the office the heading names. None, or more than one: the surname as printed, and no key.
3. "The President", "the Secretary of State", "the Secretary of Defense": the man who held the office on the document's day
   (HELD). An acting officer is always named by the heading.
4. An embassy goes by its city, which is where its telegrams in these volumes were written; where none of them says, by
   its country, as the heading has it.
5. A conversation's parties: its list of participants. Two persons: both. More: the first of each country's list where the
   list is by country, else the first two, "and others".
6. An editorial note is no document: its row says so and nothing else. No row has a document whose heading the script cannot read: it is
   listed (--report), and is cited by its volume alone until a row is written for it.
7. AAPD: from sources/printed-docs/aapd.tsv. A message to or from a post is a telegram; between two persons in Bonn, a letter. The
   surnames are found among the persons the calendar tags on the entries that cite the document, then the volumes;
   failing that, the one person of the surname whom two in three of the entries citing the AAPD or the DDF tag.
8. DDF: from ddf.tsv, the same way. The minister's own number(s) are kept: "nos. 12–21". An office is given
   in English (FR_OFFICE). A circular's number, and a note's own day, come from the heading as notes/ddf-reading has it.
9. The surname a later citation gives goes without "von" or "de" ("Etzdorf", "La Tournelle"; but "de Gaulle", "du
   Gardier"); a surname of two parts is given whole ("Couve de Murville", BOTH).
"""
import argparse
import collections
import csv
import difflib
import glob
import html
import json
import lzma
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))

from bib import vis                          # noqa: E402
OUT = os.path.join(ROOT, "sources", "printed-docs", "rows.tsv")
COLS = ("key", "kind", "no", "by", "to", "parties", "body", "title", "date", "undated", "post", "sure")

HELD = {"president": [("1960-01-01", "eisenhower-dwight-d"), ("1961-01-20", "kennedy-john-f"), ("1963-11-22", "johnson-lyndon-b"),
                      ("1969-01-20", "nixon-richard-m")],
        "secretary of state": [("1960-01-01", "herter-christian-a"), ("1961-01-21", "rusk-dean"), ("1969-01-22", "rogers-william-p")],
        "secretary of defense": [("1960-01-01", "gates-thomas-s"), ("1961-01-21", "mcnamara-robert-s"), ("1968-03-01", "clifford-clark-m"),
                                 ("1969-01-22", "laird-melvin-r")]}
# Whom a phrase of these volumes always means: (the office's words, the surname) -> the key. The office alone would leave two.
FAMOUS = [(r"Deputy Secretary of Defense", "Douglas", "douglas-james-h-jr"), (r"^President", "Johnson", "johnson-lyndon-b"), (r"^President", "Kennedy", "kennedy-john-f"), (r"External Affairs", "Green", "green-howard-c"), (r"^Colonel", "Legere", "legere-lawrence-j"), (r"^President", "Eisenhower|Elsenhower", "eisenhower-dwight-d"),
          (r"^Vice President", "Johnson", "johnson-lyndon-b"), (r"^Vice President", "Humphrey", "humphrey-hubert-h"), (r"^Vice President", "Nixon", "nixon-richard-m"),
          (r"^(?:Acting |Under |)Secretary of State", "Rusk", "rusk-dean"), (r"^Secretary of Defense", "McNamara", "mcnamara-robert-s"),
          (r"Under Secretary|Acting Secretary", "Ball", "ball-george-w"), (r"^Secretary of State", "Herter", "herter-christian-a"),
          (r"President.s (?:Deputy )?Special Assistant|Counselor|Policy Planning", "Rostow", "rostow-walt-w"), (r"President.s Special Assistant", "Bundy", "bundy-mcgeorge"),
          (r"Under Secretary of State for Political Affairs", "Rostow", "rostow-eugene"), (r"Assistant Secretary", "Bundy", "bundy-william"),
          (r"Deputy Under Secretary", "Johnson", "johnson-u-alexis"), (r"^Prime Minister", "Nehru", "nehru-jawaharlal"), (r"Chairman|Premier", "Khrushchev", "khrushchev-nikita-s"),
          (r"Intelligence and Research", "Hughes", "hughes-thomas-l"), (r"Deputy Director of Central Intelligence", "Carter", "carter-marshall-s"),
          (r"Ambassador in Peru", "Chapin", "chapin-selden"), (r"Ambassador (?:in|to) the Dominican Republic", "Martin", "martin-john-bartlow"),
          (r"Secretary of State.s Assistant", "Cutler", None)]
NOT_NAME = {"Plans", "Intelligence", "Administration", "Support", "Operations", "Policy", "Programs", "Management", "Rear", "Provisional", "Acting", "Designate"}
RANKS = (r"(?:(?:Acting |Deputy |Under |Assistant |Associate |Vice |Prime |Foreign |First |Former |Field |Brigadier |Major |Lieutenant |"
         r"Rear |Air |Special |Provisional |State |Interior |Economics |Finance |Defense |Tunisian |[A-Z][a-z]+(?:an|ish|ese) )*"
         r"(?:President-elect|President|Secretary of (?:State|Defense|the Treasury|Commerce|Agriculture|Labor|the Interior|the Army|the Navy|the Air Force)|"
         r"Secretary|Minister|Premier|Chancellor|Chairman|Ambassador|Senator|Governor|General|Admiral|Colonel|Marshal|"
         r"Attorney General|Director|Prince|King|Shah|Emperor|Queen|Pope|Archbishop|Mayor|Judge|Justice|Congressman|Representative|"
         r"Representative|Consul General|Chargé|Dr\.|Mr\.|Mrs\.|Miss|Sir|Lord|Professor|Captain|Commander|Lt\. Gen\.|Gen\.|Adm\.|Col\.|"
         r"Maj\. Gen\.|Brig\. Gen\.|Amb\.|Sen\.|Sec\.|Under Secretary of State|Assistant Secretary of State|Lt\. Col\.|Maj\.|Capt\.|Tunku|Tun|Tan Sri))")
NAME = r"(?:(?:[A-Z][\w'’.-]*|de|van|von|al-?\w*|bin|U|el|du|der|den|la|le|ben|Ben|Nu|Haj)(?: |$)){1,6}"


def text(x):
    x = re.sub(r"<sup.*?</sup>", "", x or "", flags=re.S)
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", x))).replace("­", "").replace("ʼ", "’").strip()


def docs():
    out = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "sources", "frus-text", "*.json.xz"))):
        for k, v in json.load(lzma.open(f))["docs"].items():
            out[k.removeprefix("frus:")] = v
    return out


TITLE_WORDS = (r"\b(?:Chairm[ae]n|Governing|Mayor|Honorable|Sheikh|Shaikh|Secretary-General|Rostow|Califano|Bundy|Anderson|and|Presidency|Presidents?(?:-Elect)?|Monsignor|Defense|Crown|Prince|Special|Assistant|Press|"
               r"Spokesman|Postmaster|General|Plans|Messrs\.|Major|Madame|International|Development|Foreign|External|Economic|Affairs|First|Dep\.|Deputy|Premier|Minister|PriMin|Under|Asst\.|Secy|Central|Intelligence|"
               r"Colonel|Ambassadors?|Mr\.|Dr\.|Sir|Lord)(?= |$)")
NOT_HIM = {"Messrs. Brand", "Colonel Smith", "Edward T. Long"}


class People:
    """The persons, by surname, by the documents they sent or are named in, and by the entries that cite a document."""

    def __init__(self):
        from bib import lives, nametip, store
        self.series = store.Series()
        self.full = lambda k: nametip.full(self.series, k)
        self.rows = {}
        self.sur = collections.defaultdict(set)
        for p in lives.everyone(self.series):
            k = lives.key_of(p["name"])
            self.rows[k] = p
            for n in {p["name"]} | set(p.get("names") or ()):
                self.sur[self.fold(self.surname(n))].add(k)
        self.alias = lives._CACHE.get("frus-alias", {})       # the keys of one person's other spellings -> his own (lives.everyone)
        self.by_series = {}
        self.votes, self.elected = collections.defaultdict(collections.Counter), {}
        self.sent, self.named, self.vol = (collections.defaultdict(set) for _ in range(3))
        self.role, self.roles = {}, collections.defaultdict(list)
        for f in glob.glob(os.path.join(ROOT, "sources", "frus-names", "?.json")):
            d = json.load(open(f, encoding="utf-8"))
            for k, vs in (d.items() if isinstance(d, dict) else d):
                first, k = self.fold(k.split("-")[0]), self.alias.get(k, k)
                for v, r in vs.items():
                    self.vol[v].add(k)
                    self.role[v, k] = r.get("role") or ""
                    self.roles[k].append((v, r.get("role") or ""))
                    self.sur[first].add(k)
                    for x in r["named"]:
                        self.named[f"{v}/d{x[0]}"].add(k)
                    for x in r["sent"]:
                        self.sent[f"{v}/d{x[0]}"].add(k)
        self.tags = collections.defaultdict(set)
        for _, e in self.series.lists["cal"].entries():
            ks = {self.alias.get(t[5:], t[5:]) for t in e.get("tags") or [] if t.startswith("name:")}
            n = e.get("n") or ""
            for u in re.findall(r"historicaldocuments/(frus[\w-]+/\w+)", n):
                self.tags[u] |= ks
            for y, no in re.findall(r"\[\[w\.aapd-(\d{4})\]\], no\. (\d+)", n):
                self.tags[f"aapd-{y}/{no}"] |= ks
            for y, t, no in re.findall(r"\[\[w\.ddf-(\d{4})\]\], ([IVX]+), no\. (\d+)", n):
                self.tags[f"ddf-{y}/{t}/{no}"] |= ks

    def one(self, sur):
        """Whether one person alone of all the series holds bears the surname."""
        ks = {self.alias.get(k, k) for k in self.sur.get(self.fold(sur), ())}
        return len({k for k in ks if k != self.fold(sur).replace(" ", "-")}) == 1

    @staticmethod
    def fold(s):
        import unicodedata
        s = "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))
        return re.sub(r"[^a-z]+", " ", s.lower().replace("đ", "d").replace("’", "").replace("'", "")).strip()

    def surname(self, name):
        if "," in name:
            return name.split(",")[0]
        return name

    def named_as(self, key, sur):
        """Whether the person is known by this surname (or, a name in its own order, by one of its words)."""
        f = self.fold(sur)
        p = self.rows.get(key)
        names = {p["name"]} | set(p.get("names") or ()) if p else {key.replace("-", " ")}
        for n in names:
            s = self.fold(self.surname(n))
            if s == f or "," not in n and f and f in s.split() or "," not in n and f and s.endswith(" " + f):
                return True
        return bool(p is None and (key == f.replace(" ", "-") or key.startswith(f.replace(" ", "-") + "-")))

    def find(self, sur, key, office="", sender=False, given=""):
        """The person's key, or None (STYLE 2)."""
        k = self._find(sur, key, office, sender, given)
        if k and given and k in self.sent[key] | self.named[key] and re.match(r"[A-Z][a-z]{3}", given) and self._denied(k, given):
            w = self.fold(re.sub(TITLE_WORDS, "", given)).split()
            names = [x for n in {self.rows[k]["name"], self.full(k) or ""} | set(self.rows[k].get("names") or ()) for x in self.fold(n).split()]
            if w and len(w[0]) > 3 and not any(difflib.SequenceMatcher(None, x, w[0]).ratio() >= 0.6 for x in names) or f"{given} {sur}" in NOT_HIM:
                return None                                                       # the volume's own index leads "Cledwyn Hughes" to Thomas L.
        if k and k not in self.sent[key] | self.named[key]:                  # the entry's tag, or the volume's list: no one the heading's words deny
            if given and self._denied(k, given):
                return None
            if office and not given and k not in self.vol.get(key.split("/")[0], ()) and self.roles.get(k) and self._fits(k, office) < 0.2:
                k = None
        if k and office and not given and self._fits(k, office) < 0.34:       # another of the name held the office
            k = self._anywhere(sur, office) or k
        if office:
            self.votes[self.fold(office), self.fold(sur)][k] += 1
            best = self.elected.get((self.fold(office), self.fold(sur)))
            if best and best != k:
                return best
        return k

    def _find(self, sur, key, office, sender, given):
        v = key.split("/")[0]
        off = re.sub(r"^(?:the|The) ", "", office.strip())
        if not given:
            for o, n, k in FAMOUS:
                if re.fullmatch(n, sur) and re.search(o, off):
                    return k
        if given:
            g = self.fold(given).split()
            c = {k for k in self.sur.get(self.fold(sur), ()) if self._given(k, g)}
            near = c & (self.sent[key] | self.named[key] | self.tags[key] | self.vol.get(v, set()))
            if len(near) == 1:
                return next(iter(near))
            same = {k for k in c if self._given(k, g, True)}         # no tie to the document: the whole given name alone
            if not near and len(same) == 1:
                return next(iter(same))
        pools = ([self.sent[key]] if sender else []) + [self.named[key], self.tags[key]]
        for pool in pools:
            c = {k for k in pool if self.named_as(k, sur)}
            if len(c) == 1:
                return next(iter(c))
            if len(c) > 1 and office:
                got = self._by_office(c, v, office)
                if got:
                    return got
        c = {k for k in self.vol.get(v, ()) if self.named_as(k, sur)}
        if len(c) == 1:
            return next(iter(c))
        got = self._by_office(c, v, office) if c and office else None
        return got or (self._anywhere(sur, office) if office else None)

    def _denied(self, k, given):
        """Whether the given name printed is not this person's: "Duk Shin" Choi for Choi Kyu-hah, "David E." Murphy for Daniel J."""
        g = self.fold(re.sub(r"(?<=[A-Z])\.(?=[A-Z])", ". ", given)).split()
        p = self.rows.get(k)
        if not p or not g or g[0] in ("intelligence", "speaker", "senators", "congressmen", "senator", "baron", "sir", "lord", "m", "mr", "dr", "sr", "eng", "rt", "his", "h", "cia", "german", "national", "excellence", "lieut"):
            return False
        names = [self.fold(n).split() for n in {p["name"], self.full(k) or p["name"]} | set(p.get("names") or ())]
        same = [w for n in names for w in n if w[0] == g[0][0]]
        if not same or len(g[0]) > 3 and not any(len(w) < 4 or w.startswith(g[0][:3]) or difflib.SequenceMatcher(None, w, g[0]).ratio() >= 0.5 for w in same):
            return True                                          # "Admiral Francisco Castro" is not Fidel
        two = {n[i + 1] for n in names for i, w in enumerate(n[:-1]) if w == g[0] and len(n[i + 1]) == 1}
        return len(g) > 1 and len(g[1]) == 1 and bool(two) and g[1] not in two

    def _fits(self, k, office):
        """How much of the office's words the person's descriptions hold, at best (1 where the office says too little)."""
        w = {x for x in self.fold(office).split() if len(x) > 3}
        if len(w) < 2 or not self.roles.get(k):
            return 1
        return max(len(w & set(self.fold(r).split())) / len(w) for _, r in self.roles[k])

    def _anywhere(self, sur, office):
        """The one person of the surname whose description in any volume holds the office's words."""
        w = {x for x in self.fold(office).split() if len(x) > 3}
        if len(w) < 2:
            return None
        best = collections.Counter()
        for k in self.sur.get(self.fold(sur), ()):
            for v, r in self.roles.get(k, ()):
                best[k] = max(best[k], len(w & set(self.fold(r).split())) / len(w))
        top = best.most_common(2)
        return top[0][0] if top and top[0][1] >= 0.6 and (len(top) == 1 or top[0][1] - top[1][1] >= 0.25) else None

    def near(self, sur, key, series, given=""):
        k = self._near(sur, series)
        return None if k and given and self._denied(k, given) else k         # "Henri Roux" is not Jacques

    def _near(self, sur, series):
        """The one person of the surname tagged on the entries that cite the series, two in three of them (AAPD, DDF: no index)."""
        if series not in self.by_series:
            c = self.by_series[series] = collections.defaultdict(collections.Counter)
            for d, ks in self.tags.items():
                if d.startswith(series):
                    for k in ks:
                        names = {self.fold(x) for n in {self.rows[k]["name"]} | set(self.rows[k].get("names") or ()) for x in (self.surname(n), bare(n.split(",")[0] if "," in n else _split(n)[1]))} if k in self.rows else set()
                        for s in names:
                            c[s][k] += 1
        c = self.by_series[series][self.fold(sur)].most_common(2)
        if not c and series == "ddf" and len(sur) > 5:              # a letter misread in the volume's text layer: "Aephand"
            m = difflib.get_close_matches(self.fold(sur), [s for s, n in self.by_series[series].items() if sum(n.values()) >= 12], 1, 0.8)
            c = self.by_series[series][m[0]].most_common(2) if m else []
        return c[0][0] if c and c[0][1] >= 2 and (len(c) == 1 or c[0][1] >= 2 * c[1][1]) else None

    def elect(self):
        """What the first pass found for an office and a surname, where nine in ten agree: the second pass's answer for the rest."""
        for w, c in self.votes.items():
            k, n = max(((k, n) for k, n in c.items() if k), key=lambda x: x[1], default=(None, 0))
            if k and n >= 0.9 * sum(m for x, m in c.items() if x):
                self.elected[w] = k
        self.votes.clear()

    def _given(self, k, g, strict=False):
        p = self.rows.get(k)
        if not p:
            return False
        for n in {p["name"]} | set(p.get("names") or ()):
            h = self.fold(n.split(",", 1)[1]).split() if "," in n else []
            if strict and (h[:1] != g[:1] or len(g[0]) < 2 and h[1:2] != g[1:2]):
                continue
            if h and g and (h[0] == g[0] or len(g[0]) == 1 and h[0].startswith(g[0]) or len(h[0]) == 1 and g[0].startswith(h[0])):
                if all(a[0] == b[0] for a, b in zip(h[1:], g[1:])):
                    return True
        return False

    def _by_office(self, c, v, office):
        w = {x for x in self.fold(office).split() if len(x) > 3 and x not in ("special", "assistant", "president", "deputy", "acting")}
        n = sorted(((len(w & set(self.fold(self.role.get((v, k), "")).split())), k) for k in c), reverse=True)
        return n[0][1] if n and n[0][0] and (len(n) == 1 or n[0][0] > n[1][0]) else None

    def show(self, key, sur):
        """Full Name|Surname|key."""
        own = self.alias.get(key, key)
        if own != key and "-" not in key and not self.one(sur or key):
            return f"{sur or key.title()}|{sur or key.title()}|"             # a bare surname that several bear: "Castro", "Nehru"
        key = own
        full = self.full(key) or ""
        if not full:
            p = self.rows.get(key)
            from bib import lives
            full = lives.natural(p["name"]) if p else sur
        full = re.sub(r" \[[^\]]*\]| \([^)]*\)", "", full).strip()
        full = re.sub(r"^([A-Z][\w'’-]+) ((?:[A-Z][\w'’-]+ )*[A-Z]\.)$", r"\2 \1", full)      # "Sullivan William H."
        p = self.rows.get(key)
        s = p["name"].split(",")[0] if p and "," in p["name"] else re.sub(r"^von (?=[A-Z])", "", sur)
        if re.match(r"Chargé |Ambassador ", full):                    # a row that gives an office for the given name
            return f"{sur}|{sur}|"
        return f"{full}|{s}|{key}"


CITIES = {}
PLACES_ALONE = {"USUN", "CIA", "Moscow", "London", "Paris", "Bonn", "Rome", "Vienna", "Ankara", "Mexico", "Caracas", "Bogota", "Lima", "Santiago", "Buenos Aires",
                "Ottawa", "San Salvador", "Brussels", "Tokyo", "Athens", "Belgrade", "Warsaw", "Oslo", "New Delhi", "Lisbon", "Madrid", "Copenhagen", "The Hague"}      # the supplements': "Telegram 1524 from Bonn"
SHORT = [("the Department of State", "State"), ("the Department of Defense", "Defense"), ("the Central Intelligence Agency", "CIA"),
         ("the Joint Chiefs of Staff", "Joint Chiefs of Staff"), ("the National Security Council", "NSC"), ("the White House", "White House")]


def office(words):
    """An office as "words|short|@" (STYLE 4)."""
    w = re.sub(r"\s+", " ", words).strip(" ,")
    w = re.sub(r"^(?:The|the) ", "the ", w)
    if re.fullmatch(r"(?:the )?Mission (?:at|to) the United Nations|(?:the )?Mission at (?:the )?United Nations", w):
        return "the Mission to the United Nations|Mission to the UN|@"
    m = re.match(r"^(the (?:Embassy|Legation|Consulate General|Consulate|Mission|Embassy Office|Interests Section)) (?:in|at|to) (.+)$", w)
    if m:
        city = CITIES.get(w) or CITIES.get(re.sub(r" (?:at|to) ", " in ", w))
        if city and not m.group(1).endswith("Mission"):
            return f"{m.group(1)} in {city}|{city}|@"
        place = m.group(2)
        if m.group(1).endswith("Mission"):
            return f"{w}|{re.sub('^the ', '', w) if place.startswith('the ') else 'Mission in ' + place}|@"
        place = re.sub(r", .*", "", place)
        return f"{m.group(1)} in {place}|{place}|@"
    if re.match(r"^(?:the )?(?:Mission|Delegation)\b", w) and re.search(r"(?:to|at) the United Nations$", w):
        return f"{w}|Mission to the UN|@"
    if re.match(r"^(?:Certain|All)\b", w):
        w = w[0].lower() + re.sub(r"\b(?:Posts|Missions|Diplomatic|Consular|And)\b", lambda m: m.group(0).lower(), w[1:])
        return f"{w}|{w}|@"
    if re.match(r"^(?:the )?(?:Mission|Office of the Permanent Representative) (?:at|to) the North Atlantic Treaty Organization", w):
        return "the Mission to the North Atlantic Treaty Organization and European Regional Organizations|Mission to NATO|@"
    for a, b in SHORT:
        if w.lower() in (a.lower(), a[4:].lower()):
            return f"{a}|{b}|@"
    if re.match(r"^(?:Office|Bureau|Department|Embassy|Mission|Policy|Joint|Central|National|Interdepartmental|Board|Council|Division|Directorate)\b", w):
        w = "the " + w
    return f"{w}|{re.sub(r'^the ', '', w)}|@"


def party(ppl, phrase, key, date, sender=False):
    """The persons or office of a phrase of the heading: ([tokens], post, sure?)."""
    p = re.sub(r"\s+", " ", phrase).strip(" ,.;")
    p = re.sub(r"^(?:from|to|by|with) ", "", p, flags=re.I)
    out, sure, post = [], True, ""
    m = re.match(r"^(?P<n>[A-Z][^()]*?) of the (?P<o>(?:National Security Council|White House) [Ss]taff)$", p)
    p = m["n"] if m and not m["n"].startswith("the ") else p         # "John Foster and Harold H. Saunders of the National Security Council Staff"
    p = re.sub(r"\((" + "|".join(NOT_NAME) + r")\)", r"for \1", p)
    p = re.sub(r"\bDepartment of the State\b", "Department of State", re.sub(r"^be (?=Department)", "the ", p))
    p = re.sub(r"^(?=Embassy in )", "the ", p)
    p = re.sub(r"^the(?=[A-Z])", "the ", p)
    p = re.sub(r"^the (Files?|Record)$", lambda m: "the " + m.group(1).lower(), p)
    p = re.sub(r" \([A-Z]{2,}[^)]*\)", "", p)
    p = re.sub(r",? (?:Jr|Sr)\.,?(?= of\b|$|\))", "", p)
    two = re.match(r"^(.*\([A-Z][^()]*\)),? and ([A-Z][^()]*?),? of the (?:National Security (?:Council )?|White House )Staff$", p) or \
        re.match(r"^(President [A-Z]\w+),? and (the .*\([A-Z][^()]*\))$", p)
    row_ = re.match(r"^((?:Secretary of [A-Z][\w ]+? [A-Z]\w+, )+)and (the .*\([A-Z][^()]*\))$", p)
    if two:                                  # "the ... Special Assistant ... (Bundy) and Robert W. Komer of the National Security Council Staff"
        bits = [b for b in re.split(r"(?<=\)),? and (?:to )?|(?<=\)), (?!in\b|at\b)(?:to )?", two[1]) if b.strip()] + [two[2]]
    elif row_:                               # "Secretary of State Rusk, Secretary of Agriculture Freeman, and the Administrator ... (Bell)"
        bits = row_[1].strip(" ,").split(", ") + [row_[2]]
    elif re.search(r"\([A-Z]", p) and len(re.findall(r"\([A-Z][^)]*\)", p)) > 1:
        bits = [b for b in re.split(r"(?<=\)),? and (?:to )?|(?<=\)), (?!in\b|at\b)(?:to )?", p) if b.strip()]
    elif re.search(r" and ", p) and not re.search(r"\(", p) and all(re.match(RANKS + " " + NAME + "$", x + " ") or re.match(NAME + "$", x + " ") for x in p.split(" and ")) \
            and not re.match(r"the ", p):
        bits = p.split(" and ")
    elif not re.search(r"\(", p) and len(bits := [x for x in re.split(r",? and |, ", p) if x]) > 1 and \
            all(re.fullmatch(r"(?:the )?(?:Acting )?(?:Secretary of (?:State|Defense|the Treasury|Commerce|Agriculture)|Ambassador(?: at Large)?|President|Prime Minister|General|Under Secretary of State) [A-Z][a-z]\w+", x) for x in bits):
        pass                                 # "Secretary of State Rusk, Secretary of Defense McNamara, and Secretary of the Treasury Dillon"
    else:
        bits = [p]
    for b in bits:
        t, po, ok = _one(ppl, b.strip(" ,"), key, date, sender)
        out.append(t)
        post = post or po
        sure = sure and ok
    return out, post, sure


def _one(ppl, b, key, date, sender):
    b = RANK_FIRST.sub("", b)
    m = re.match(r"^(?P<office>.*?)\((?P<n>[A-Z][^()]*)\)(?:,? ?(?:in|at) (?P<post>.+))?(?P<rest>.*)$", b)
    if m and m.group("n") not in NOT_NAME and not re.search(r"\d|Supp|Ad Hoc|[A-Z]{3,}", m.group("n")):
        n = m.group("n").strip()
        k, sur = _who(ppl, n, key, m.group("office"), sender)
        given = _split(n)[0]
        post = (m.group("post") or "").strip(" ,")
        return (ppl.show(k, sur) if k else f"{n}|{sur}|"), post, bool(k)
    post = ""
    m = re.match(r"^(.*?),? (?:in|at) ((?:the )?[A-Z][\w' ,-]+)$", b)
    if m and (re.match("^(?:the )?" + RANKS + " " + NAME + "$", m.group(1) + " ") or re.sub("^the ", "", m.group(1)) in ("Secretary of State", "President", "Vice President", "Acting Secretary of State")
              or re.fullmatch(r"(?:President|Secretary of State|Vice President) [A-Z][a-z]\w+", m.group(1))):
        b, post = m.group(1), m.group(2)
    if b in PLACES_ALONE or b in CITIES.values() or FIX.get(b) in CITIES.values() or b in ("Mexico City", "Guatemala City", "San Jose", "Geneva"):
        c = FIX.get(b, b)
        emb = next((w for w, x in CITIES.items() if x == c and "Embassy in" in w), None)
        return (f"the Embassy in {c}|{c}|@" if emb or b in PLACES_ALONE else f"{c}|{c}|@") if b not in ("USUN", "CIA") else {"USUN": "the Mission to the United Nations|Mission to the UN|@", "CIA": "the Central Intelligence Agency|CIA|@"}[b], post, True
    low = re.sub(r"^the ", "", b.lower())
    if low in HELD and date:
        k = [k for d, k in HELD[low] if date >= d]
        if k:
            return ppl.show(k[-1], ""), post, True
    m = re.match(r"^(?P<n>" + NAME + r")(?:of|for|, )\b ?(?P<office>.+)$", b)
    if m and not re.match(r"^(?:the|The|Office|Department|Embassy|Bureau|Board|Policy|Joint|Members?|Director|Chief|Chairman)\b", b) and len(m.group("n").split()) > 1 \
            and not re.match(RANKS + r"\b", b):
        n, off = m.group("n").strip(" ,"), m.group("office")
        k, sur = _who(ppl, n, key, off, sender)
        given = _split(n)[0]
        return (ppl.show(k, sur) if k else f"{n}|{sur}|"), post, True
    m = re.match("^(?:the )?" + RANKS + r"(?: of [A-Z][\w ]+?)? (?P<n>" + NAME + ")$", b + " ")
    if m:
        n = m.group("n").strip()
        k, sur = _who(ppl, n, key, b, sender)
        given = _split(n)[0]
        return (ppl.show(k, sur) if k else f"{n}|{sur}|"), post, bool(k)
    if not re.match(r"^(?:the|The|All|Certain)\b", b) and re.match("^" + NAME + "$", b + " ") and len(b.split()) <= 4 and \
            not re.search(r"\b(?:Record|Members|Chiefs|Leaders|Augmented|Diplomatic|Consular|Personnel|Ambassadors|Counter Insurgency|Under Secretary|Government|Governments|Files?|Posts|Missions|Office|Department|Embassy|Bureau|Board|Agency|Staff|Committee|Council|Government|Group|Mission|Division|Principals|Command|Headquarters|Commission|Delegation|Force|House|Consulate)\b", b):
        given, sur = _split(b)
        k = ppl.find(sur, key, "", sender, given)
        return (ppl.show(k, sur) if k else f"{b}|{sur}|"), post, bool(k or given)
    return office(b), post, True


def _who(ppl, n, key, office_="", sender=False):
    """(key or None, the surname) of a name as printed: its last word, or its last two ("Lopez Mateos", "Gordon Walker")."""
    if re.fullmatch(r"(?:Maurice )?Couve de Murville", n):
        return "couve-de-murville-maurice", "Couve de Murville"
    given, sur = _split(n)
    two = " ".join(n.split()[-2:])
    if given and len(n.split()) > 2 and ppl.fold(two) in ppl.sur:               # "Mohammad Ayub Khan"
        k = ppl.find(two, key, office_, sender, " ".join(n.split()[:-2]))
        if k:
            return k, two
    k = ppl.find(sur, key, office_, sender, given)
    if not k and given:
        w = n.split()
        two = " ".join(w[-2:])
        k2 = ppl.find(two, key, office_, sender, " ".join(w[:-2]))
        if k2:
            return k2, two
    return k, sur


BOTH = re.compile(r"(?:Couve de Murville|(?:Fornier )?Seydoux de Clausonne|Trützschler von Falkenstein|Herwarth von Bittenfeld|Krafft von Dellmensingen|Girard de Charbonnières?|Courson de la Villeneuve|"
                  r"Leusse de Syon|Lefebvre de Laboulaye|Vyau de Lagarde|Jacquin de Margerie|Sanz de Santamaría|Guillier de Chalvron|Garnier des Garets|Marcotte de Sainte[ -]Marie|Merry [Dd]el Val|"
                  r"Aguirre de Carcer|Daufresne de la Chevalerie|Robert du Gardier|Souvanna Phouma)$")           # surnames of two parts


def bare(s):
    """A surname without its "von" or "de": "Etzdorf", "La Tournelle"; "de Gaulle", "du Gardier", "van Scherpenberg" stand."""
    if re.fullmatch(r"de Gaulle|de Zulueta", s):
        return s
    s = re.sub(r"^[Dd]e [Ll]a (?=[A-ZÉ])", "La ", s)
    return re.sub(r"^(?:von|de) (?=[A-ZÉ])", "", s)


RANK_FIRST = re.compile(r"^(?:Vice Presidential Aide|Major|Colonel|Captain|Commander|Lieutenant|Brigadier|Rear|Vice|General|Admiral|Honorable|Rostow and|Bundy and|Messrs\.|Dr\.|Mr\.|Mrs\.)(?: General| Admiral| Colonel)? (?=[A-Z][\w.]+ [A-Z])")


# Short names the headings give otherwise than the name has them.
SURNAME = {"park-chung-hee": "Park", "gerard-raoul-duval": "Raoul-Duval", "shen-chang-huan": "Shen", "lee-ton-won": "Lee", "rafael-caldera": "Caldera", "chung-il-kwon": "Chung",
         "nguyen-van-thieu": "Thiệu", "alexander-boker": "Böker", "leon-mba": "M'ba", "maurice-bokanowski": "Bokanowski", "etienne-burin-des-roziers": "Burin des Roziers",
         "alfred-h-von-klemperer": "Klemperer", "chang-chang-kuk": "Chang",
           "chiang-kai-shek": "Chiang", "chiang-ching-kuo": "Chiang", "chen-cheng": "Ch’en", "kim-song-un": "Kim", "yen-chia-kan": "Yen", "lee-kuan-yew": "Lee", "norodom-sihanouk": "Sihanouk",
           "phoumi-nosavan": "Phoumi", "sarit-thanarat": "Sarit", "thanat-khoman": "Thanat", "thanom-kittikachorn": "Thanom", "sarasin-pote": "Pote", "u-thant": "U Thant", "u-nu": "U Nu", "claude-lebel": "Lebel",
           "etienne-de-crouy-chanel": "Crouy-Chanel", "jean-paul-boncour": "Paul-Boncour", "tran-van-chuong": "Chuong"}


def _bare(s):
    import unicodedata
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).replace("đ", "d").replace("Đ", "D")


def surnames(tok):
    """A person's token with the surname as the later citation gives it."""
    p = tok.split("|")
    if len(p) != 3 or p[2] in ("@", "+"):
        return tok
    if p[1] == "Couve de Murville" or p[0] == "Couve de Murville":
        return "Maurice Couve de Murville|Couve de Murville|couve-de-murville-maurice"
    if p[1] == "Home":                       # in these volumes always the one man
        return "Alec Douglas-Home|Douglas-Home|douglas-home-alec"
    if p[2] in SURNAME:
        p[1] = SURNAME[p[2]]
        return "|".join(p)
    if p[1] not in p[0]:                     # the short name keeps its marks: "Satō", "Diệm"
        a, b = p[0].split(), _bare(p[1]).split()
        for i in range(len(a) - len(b) + 1):
            if [_bare(x) for x in a[i:i + len(b)]] == b:
                p[1] = " ".join(a[i:i + len(b)])
                break
    m = BOTH.search(p[0])
    if m and (p[1] in m.group(0) or p[1].split()[-1] == m.group(0).split()[-1]):
        p[1] = re.sub(r"^Fornier ", "", m.group(0))
    elif re.match(r"(?:von|de|de la) ", p[1], re.I) and p[1] != "De Rose":
        p[1] = bare(p[1])
    return "|".join(p)


def _split(n):
    """(given, surname) of a name in running order."""
    n = re.sub(r",? (?:Jr|Sr)\.?$|,? (?:II|III|IV)$", "", n.strip(" ,"))
    m = BOTH.search(n)
    if m:
        return n[:m.start()].strip(), m.group(0)
    w = n.split()
    i = len(w) - 1
    while i > 0 and w[i - 1].lower() in ("de", "van", "von", "der", "den", "la", "le", "du", "al", "el", "ben", "bin", "di"):
        i -= 1
    return " ".join(w[:i]), " ".join(w[i:])


TALK = re.compile(r"^(?:(?:Draft |Uncleared |Partial )?(?:Memorand(?:um|a)|Record|Notes?|Summary|Transcript|Report|Minutes|Notes on)(?: of)?(?: (?:the )?(?:Substance|Highlights) of)?(?: an?| the)? ?)?"
                  r"(?P<k>Telephone Conversations?|Conversations?|Teleconference|Telephone Call|Luncheon Conversation)\b(?P<rest>.*)$", re.I)
MEET = re.compile(r"^(?P<k>(?:Draft |Preliminary |Personal |U\.S\. Delegation |Department of State |Uncleared )*(?:Memorandum|Record|Notes?|Minutes|Summary Record|Summary Notes|Summary Minutes|Summary|Memorandum for the Record|Highlights|Report|Transcript|Memoranda)(?: of (?:Discussion|Conference|Decisions?|Actions?))?)"
                  r"(?: of| on| at| From)?(?: an?| the)?(?P<m>.*\b(?:Meetings?|Conference|Session|Discussion|Briefing)\b.*)$", re.I)
PLACE_DATE = re.compile(r", (?:Washington|[A-Z][\w. ’-]+(?:, [A-Z][\w. ]+)?), (?:January|February|March|April|May|June|July|August|September|October|November|December) \d.*$|"
                        r",? (?:January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}(?:[–-]\d+)?(?:, 19\d\d)?(?:, [\d: –-]+[ap]\.m\.)?.*$")


POSTED = re.compile(r"(?:Delegation|Mission|Representative|Ambassador|Assistant|Adviser|Advisor|Deputy|Minister|Observer|Counselor|Liaison|Consul General|Chargé|Envoy|Consultant|Aide)$")


def halves(words):
    """"the Mission to the United Nations to the Department of State" -> the sender and the recipient."""
    at, depth = [], 0
    for m in re.finditer(r"[()]| to (?=\S)", words):
        depth += {"(": 1, ")": -1}.get(m.group(0), 0)
        if m.group(0) == " to " and not depth:
            at.append(m.start())
    if not at:
        return words, ""
    i = next((i for i in at if not POSTED.search(words[:i]) and not re.search(r"Designate$", words[:i])), at[0] if len(at) == 1 and not POSTED.search(words[:at[0]]) else None)
    return (words, "") if i is None else (words[:i], words[i + 4:])


def lower(kind):
    """A kind as the citation opens it: "Circular telegram"."""
    w = kind.strip().split()
    if w and w[0] in ("Aide-Mémoire", "Aide-Memoire"):
        w[0] = "Aide-mémoire"
    return " ".join([w[0]] + [x if x.isupper() or re.search(r"[A-Z]\.|/", x) else x.lower() for x in w[1:]]) if w else ""


FOREIGN = re.compile(r"\b(?:Foreign (?:Minister|Secretary)|Prime Minister|Premier|Chancellor|H\. ?E\.|His (?:Excellency|Majesty)|Ambassador of|Minister (?:of|for) |USSR|U\.S\.S\.R|Soviet|First Secretary, (?!American|U)"
                     r"|(?!American|United|Asian|African|European|Inter)[A-Z][a-z]+(?:an|ian|ese|ish|ch|i|sh|ani|ak|ek|ne) (?:Ambassador|Embassy|Minister|Charg|Delegation|Foreign|President)|Embassy of (?!the United States)"
                     r"|External Affairs|President of (?!the United States)|Deputy Premier|(?:Great Britain|United Kingdom|France|Germany|Italy|Japan|India|Pakistan|Israel|Iran|Turkey|Greece|Belgium|Netherlands|Canada|Australia|Mexico|Brazil)$)")


# An American by the words beside the name: a bureau ("EUR—Mr. Kohler", "Mr. McGhee, S/P"), an office only this Government has.
OURS = re.compile(r"^(?:US|U\.S\.|United States)(?:—|–|:)|^(?:The )?(?:Acting |Under )?(?:Secretary|President|Vice President)(?: of (?:State|the United States))?(?:$|, (?:Mr\. )?[A-Z])|, (?:Acting |Under )?Secretary(?: of State)?$|"
                  r"^(?:The )?(?:Acting )?Secretary(?: of State| of Defense)? (?:Rusk|Herter|McNamara|Gates|Dillon|Fowler|Anderson)\b|"
                  r"^(?:The )?(?:President|Vice President|President-elect) (?:Kennedy|Johnson|Eisenhower|Nixon|Humphrey)\b|^(?:The )?(?:Acting )?(?:Under )?Secretary (?!General|of|for)[A-Z]|^Secretary of State [A-Z]|\bCounsel to the President\b|\bLegal Adviser\b|"
                  r"\bWhite House\b|\b(?:American|U\.S\.|US|United States) (?:Embassy|Ambassador|Mission|Delegation|Charg|Minister|Representative)|\bAmembassy|\bPresident of the United States")
BUREAU = re.compile(r"^(?:[A-Z]{1,5}(?:/[A-Za-z-]{1,6})*|State|Treasury|Defense|Commerce)(?:—|–| ?- ?)|(?:—|–| - |, )(?:[A-Z]{1,4}/[A-Z-]{1,6}|EUR|ARA|NEA|FE|AF|WE|GER|SOV|BNA|RA|IO|EA|S/S|INR|ACDA|AID|OSD|JCS|NSC|[SULG])\b(?! of)|"
                    r"\bDepartment of (?:State|Defense)\b|\b(?:Assistant|Under) Secretary\b|\bAsst\. Secy|, Secretary of (?:State|Defense|the Treasury|Commerce|Agriculture|Labor|the Interior|the Army|the Navy)$|\bAmbassador at Large\b")


def ours(x):
    """Whether a line of the list is of an American."""
    return bool(OURS.search(x) or BUREAU.search(x) and not FOREIGN.search(x) and not re.search(r"\b(?:Foreign Office|Ministry|Permanent Under|Parliamentary Under)\b", x))


def between(ppl, h, key, date):
    """The two sides a talk's own first lines name: "Memorandum of Conversation between the President and Ambassador Dobrynin"."""
    t = text(re.sub(r"<h3.*?</h3>", "", re.sub(r"</(?:li|p|ul)>", " ¶ ", h), flags=re.S))[:900]
    m = re.search(r"\b(?:Conversation|Meeting|Discussion|Talk)s? [Bb]etween (?P<a>[^¶;]{3,90}?) and (?P<b>[^¶;,()]{3,90}?)(?=,| ¶|;| on\b| at\b| \(|\. )", t)
    if not m:
        return [], False
    out = [participant(ppl, x, key, date) for x in (m.group("a"), m.group("b"))]
    if not all(x[0] for x in out) or out[0][0] == out[1][0]:
        return [], False
    return [x[0] for x in out], all(x[1] for x in out)


def polity(ppl, tok):
    """The nation the register gives a token's person, or None."""
    k = tok.split("|")[2]
    v = vis.polities()["names"].get(k) if k and k not in "@+" else None
    return v.get("polity") if isinstance(v, dict) and not v.get("doubtful") and v.get("polity") != "?" else None


def other_side(ppl, toks, ok, flat, key, date):
    """Where the register puts both persons chosen of a list on one side, the second is the first of another nation, or, of a
    list of foreigners, the first the list marks as an American: "Yifru, Haile-Mariam, Palmer": Yifru and Palmer."""
    a = [polity(ppl, t) for t in toks]
    if len(toks) != 2 or not a[0] or a[0] != a[1]:
        return toks, ok
    for x in flat[1:]:
        if COUNTRY.match(x) or HEAD.match(x) or re.search(r"[Ii]nterpreter", x):
            continue
        t, good = participant(ppl, x, key, date)
        if not t or t in toks:
            continue
        p = polity(ppl, t)
        if p and p != a[0] or not p and (ours(x) if a[0] != "us" else FOREIGN.search(x) and not ours(x) and not re.search(r"\bAmbassador to\b|U\.S\.|American", x)):
            return [toks[0], t], ok and good
    return toks, ok


def participants(ppl, h, key, date):
    m = re.search(r'<ul class="tl participants">(.*?)</ul>(?=<p|<div|$|<ul class="tl(?: subject)?"|<h)', h, re.S)
    if not m:
        return between(ppl, h, key, date)
    body = m.group(1)
    groups = re.findall(r"<ul[^>]*>(.*?)</ul>", body, re.S)
    lists = [[text(x) for x in re.findall(r"<li>(.*?)(?=</li>|<li>|$)", g, re.S)] for g in groups] if groups else \
        [[text(x) for x in re.findall(r"<li>(.*?)</li>", body, re.S)]]
    lists = [[x for x in g if x] for g in lists if g]
    lists = [[x for x in g if not re.fullmatch(r"(?:State|Defense|Treasury|CIA|White House|Agriculture|Commerce|AID|JCS):?", x)] for g in lists]
    lists = [g for g in lists if g]
    flat = [x for g in lists for x in g]
    if not flat or any(re.search(r"\[|Tab |[Ss]ee |list", x) for x in flat[:2]):
        same = re.search(r"same (?:list|participants).{0,40}?Document (\d+)", " ".join(flat[:3]))
        if same:                             # "[Here follows the same list of participants as Document 322.]"
            d2 = ppl.ds.get(f"{key.split('/')[0]}/d{same.group(1)}")
            return participants(ppl, d2, f"{key.split('/')[0]}/d{same.group(1)}", date) if d2 else ([], False)
        return between(ppl, h, key, date)
    head = [i for i, x in enumerate(flat) if HEAD.match(x) or COUNTRY.match(x) and not i]
    if len(lists) == 1 and head[:1] == [0] and (len(head) > 1 or any(COUNTRY.match(x) for x in flat[2:])):       # "Germany, Chancellor Adenauer ..., United States, President Kennedy"
        head = sorted({*head, *(i for i, x in enumerate(flat) if COUNTRY.match(x))})
        lists = [flat[a + 1:b] for a, b in zip(head, head[1:] + [len(flat)]) if b > a + 1]
        flat = [x for g in lists for x in g]
    toks, ok, heads = [], True, 0
    if len(lists) > 1:                       # by country: the first person of each list, a heading within it passed over
        for g in lists[:3]:
            got = next(((t, good) for t, good in (participant(ppl, x, key, date) for x in g[:4] if not COUNTRY.match(x)) if t), None)
            if not got:
                return [], False
            if got[0] in toks:
                continue
            heads += sum(1 for x in g if re.fullmatch(r"(?:[A-Z][\w.]* ?){1,3}:?", x) and not re.search(r"\b(?:Mr|Secretary|Ambassador)", x) and x == g[0] and got[0].split("|")[0] not in x)
            toks.append(got[0])
            ok = ok and got[1]
    else:                                    # one list: its first person, and the first of the other side, if its words tell one
        side = [bool(FOREIGN.search(x)) and not ours(x) for x in flat]
        us = next((x for x in flat[1:] if ours(x)), None) if side[0] else None      # "Hallstein, his assistant, Mr. Ball": Ball
        other = us or next((x for x, s in zip(flat[1:], side[1:]) if s != side[0]), flat[1] if len(flat) > 1 else "") if len(flat) > 2 else "".join(flat[1:2])
        for x in [flat[0], other]:
            t, good = participant(ppl, x, key, date)
            m = re.fullmatch(r"(?:The )?([A-Z][a-z]+(?:an|ian|ese|ish|ch|i) (?:Ambassador|Foreign Minister|Prime Minister|Minister|Chargé|President))", x.strip(" .,"))
            if not t and m and toks:         # "The French Ambassador", no name given
                t, good = f"the {m[1]}|{m[1]}|@", True
            if not t:                        # an office with no name in it: the next who is named
                t, good = next(((a, b) for a, b in (participant(ppl, y, key, date) for y in (flat if HEAD.match(x) or COUNTRY.match(x) else sorted(flat, key=lambda y: ours(y) != ours(x))) if y not in (flat[0], other)) if a and a not in toks), (None, False))
            if not t or t in toks:
                return [], False
            toks.append(t)
            ok = ok and good
        toks, ok = other_side(ppl, toks, ok, flat, key, date)
    if len(toks) < 2:
        return [], False
    if len(set(toks)) < len(toks):
        return [], False
    if len(flat) - heads > len(toks):
        toks.append("others||+")
    return toks, ok


HEAD = re.compile(r"^(?:For (?:the )?[A-Z][\w ]+|US|UK|U\.S\.|U\.K\.|USSR|FRG|United States|State|Defense|Department of State):?$")
COUNTRY = re.compile(r"^(?:Argentina|Canada|Panama|Cuba|Ghana|Guinea|Korea|Burma|China|Costa Rica|Venezuela|Kenya|Libya|Turkey|Sweden|Denmark|Norway|(?:The )?Netherlands|"
                     r"Cyprus|Laos|Honduras|Peru|Chile|(?:The )?Congo|Morocco|Mexico|Viet-?[Nn]am|(?:The )?Philippines|UAR|U\.A\.R\.|Israel|Iran|Iraq|Kuwait|Yemen|Ecuador|Brazil|Portugal):?$|^(?:The )?(?:(?:United|Federal|Great|Soviet|New|South|Saudi|West|East|Republic|of|the|and|[A-Z]\.) ?)*(?:States|Kingdom|Britain|Republic|Germany|Union|France|Italy|US|UK|USSR|FRG|America|Americans?|British|French|Germans?|"
                     r"[A-Z][a-z]+(?:ia|land|an|ay|il|co|ey|ce|el|on|ypt|aq|ish|ese|ians?|ans?))(?: (?:Side|Delegation|Participants))?:?$")


def participant(ppl, x, key, date):
    x = re.sub(r" of (?:the )?(?:[A-Z]\w+ ?){1,3}$", "", x.strip(" .;,")) if re.match(r"^(?:The )?(?:Foreign |Prime )?(?:Minister|Ambassador|Senator|Chancellor|President|Premier|King) [A-Z]\w+ [A-Z]\w+ of ", x) else x
    x = re.sub(r"^(?:US|UK|U\.S\.|U\.K\.|FRG|USSR|France|[A-Z][a-z]+)(?:—|:) ?(?=(?:Mr|Lord|Sir|Dr|Amb|The|M)\b)", "", x)
    x = re.sub(r"^[A-Z][a-z]+ (?=(?:Foreign Minister|Ambassador|Prime Minister|Minister|President|Chargé) [A-Z][a-z]+ [A-Z])", "", x)      # "Thailand Foreign Minister Thanat Khoman"
    x = re.sub(r"^The Honorable, ", "", x)
    x = re.sub(r"^(?:[A-Z]{1,5}(?:/[A-Z]{1,5})*)-(?=[A-Z][a-z]+ [A-Z][a-z])", "", x)                        # "NEA-Phillips Talbot"
    x = re.sub(r" (?:2nd|2d|II)(?=,|$)", "", x)
    x = re.sub(r"^The Under Secretary$", "The Under Secretary of State", x.strip(" .;,"))
    x = re.sub(r"^The (?:President of the United States|President)$", "The President", x.strip(" .;,"))
    x = re.sub(r"^The Presiden$", "The President", x)
    if re.match(r"^The Secretary(?: of State)?(?:$|,)", x):
        x = "The Secretary of State"
    x = re.sub(r"\([^)]*\)", "", x).strip(" .;")
    x = x.split(":")[-1].strip() if ":" in x else x
    low = re.sub(r"^the ", "", x.lower())
    if low in HELD and date:
        k = [k for d, k in HELD[low] if date >= d]
        return (ppl.show(k[-1], ""), True) if k else (None, False)
    parts = [p.strip() for p in re.split(r"—|–(?=[A-Z ])|, | - ", x) if p.strip()]
    best = None
    for p in parts:
        q = re.sub(r"^(?:the )?(?:H\. ?E\. |His Excellency |The Honorable |Hon\. )", "", p, flags=re.I)
        q = RANK_FIRST.sub("", q)
        m = re.match(r"^(?:the )?(?P<t>" + RANKS + r" )*(?P<n>" + NAME + ")$", q + " ")
        if not m:
            continue
        n = m.group("n").strip()
        if re.search(r"\b(?:Department|State|Office|Embassy|Ministry|Affairs|Secretary|Minister|Ambassador|House|Bureau|Staff|Desk|Director|Division|Adviser|Chief|Country|Counselor|EUR|UNP|NASA|President|Council)\b|^General$", n) or n.isupper():
            continue
        rank = re.sub(r"^the ", "", q[:m.start("n")].strip())
        k = next((k for o, s, k in FAMOUS if rank and re.fullmatch(s, n) and re.search(o, rank)), None)        # "Prime Minister Nehru"
        k, sur = (k, n) if k else _who(ppl, n, key, " ".join(y for y in parts if y != p), False)
        given = _split(n)[0]
        if k:
            return ppl.show(k, sur), True
        best = best or (f"{n}|{sur}|", bool(given))
    return best if best else (None, False)


# "1894. ", "Secto 38. ", "JCS 3385-63. ", "MAGCH–CS 1438. ", "3192/Secto 26. "; not a day and hour ("141726Z. ")
NUMBER = re.compile(r"((?:[A-Z][A-Za-z/]{1,9}(?:[–-][A-Z]{1,4})? )?(?:[A-Z]{1,3}[–-])?\d{1,6}(?:/\d+|/[A-Z][a-z]+ \d+|-\d\d)?)\. |"
                    r"(Dir \d{5}|\d{4})(?= \((?:Out|In) \d+\))|(MAC J[-–]?\w{1,2} \d+|CAS Saigon \d+|Polto Circular \d+)\. |((?:Secto|Tosec|Todel) \d+)\.(?=[A-Z])|"
                    r"(\d{6}Z)\. |Text of Cable [Ff]rom Ambassador \w+ \(\w+,? (\d{3,5})\)|(\d{3,4})(?:, In| 1\. [A-Z])")


def row(ppl, key, heading, date, h):
    """The row of a FRUS document, or None (STYLE 6)."""
    r = dict.fromkeys(COLS, "")
    r["key"], r["date"] = key, date or ""
    doubt = []
    hd = re.sub(r"^(?:[A-Z]{1,4}[–-])?[\w]+\. ?(?=[A-Z])", "", heading).strip()
    hd = re.sub(r"\b(?:Air gram)\b", "Airgram", hd)
    if not hd:
        return None
    if re.match(r"Editorial Note", hd, re.I):
        r["kind"], r["date"] = "Editorial note", ""      # the editors' words: no document (documents.py, STYLE 4)
        return r
    body = re.sub(r"<h3.*?</h3>|<div class=\"opener\">.*?</div>", "", h, flags=re.S)
    firsts = [text(x) for x in re.findall(r'<(?:p(?! class="(?:dl|lh|c)\b)[^>]*|div class="p")>(.*?)(?=</p>|</div>|<ul|<div|<p\b)', body, re.S)[:4]]
    first = next((x for x in firsts if NUMBER.match(x + " ")), firsts[0] if firsts else "")
    bare = PLACE_DATE.sub("", hd).strip(" ,") or hd
    bare = re.sub(r"-[Dd]esignate\b", "", bare)            # "Secretary of State-Designate Rusk": the man, whose office is not printed
    bare = re.sub(r"^((?:Draft )?Memorandum)s? for (?:the )?(?:[Rr]ecord)\b", r"\1 for the Record", bare)
    m = re.match(r"^Telegram (?P<no>(?:[A-Z][a-z]{3,6} )?\d+) (?P<w>to|from) (?P<c>[A-Z][\w ]+?)(?:, [A-Z][a-z]+ \d+)?$", bare)       # a supplement's
    if m and m.group("c") not in ("Department of State", "State", "Department"):
        t, _, ok = _one(ppl, m.group("c"), key, date, False)
        r.update(kind="Telegram", no=m.group("no"), **{"by" if m.group("w") == "from" else "to": t})
        return r
    m = re.match(r"^(National Security Action Memorandum|National Security Study Memorandum) No\. ?(\d+)", bare)
    if m:
        r.update(kind=m.group(1), no=f"No. {m.group(2)}")
        return r
    bare = re.sub(r"^((?:Telegram|Airgram|Despatch) .+ [Ff]rom the Mission) (?=to (?:the )?(?:United|North|European))", lambda x: x.group(1).replace(" the Mission", " the Mission_"), bare)
    bare = re.sub(r"((?:From|from) the Mission) to (?=the (?:United|North|European))", r"\1 at ", bare).replace("at  ", "at ")
    m = re.match(r"^((?:Special )?National Intelligence Estimate|Special National Intelligence Estimate)\b", bare)
    if m:
        n = re.search(r"\b(S?NIE)[ –-]*(\d[\d.–/-]*\d)", hd) or re.search(r"\b(S?NIE)[ –-]*(\d[\d.–/-]*\d)", text(re.sub(r"<h3.*?</h3>", "", h, flags=re.S))[:400])
        r.update(kind=m.group(1), no=n.group(2).replace("–", "-") if n else "")
        return r
    m = TALK.match(bare)
    if m:
        phone = re.search(r"tele", m.group("k"), re.I)
        r["kind"] = "Record of telephone conversation" if phone else "Record of conversation"
        rest = re.sub(r"^ (?:Between|With|Among) ", "", m.group("rest"), flags=re.I) if re.match(r"^ (?:Between|Among) ", m.group("rest"), re.I) else ""
        toks, ok = [], False
        if rest:
            got, _, ok = party(ppl, rest, key, date)
            if len(got) == 1 and " and " in rest:
                a, b = rest.split(" and ", 1)
                x, y = party(ppl, a, key, date), party(ppl, b, key, date)
                got, ok = x[0] + y[0], x[2] and y[2]
            toks = got if len(got) > 1 else []
        if not toks:
            toks, ok = participants(ppl, h, key, date)
        r["parties"] = "; ".join(toks)
        if not toks or not ok:
            doubt.append("parties")
        r["sure"] = " ".join(doubt)
        return r
    m = MEET.match(bare)
    if m and not re.match(r"^(?:Memorandum|Notes?|Summary|Report|Transcript) (?:From|Prepared|by)\b", bare):
        what = m.group("m").strip(" ,")
        k = lower(m.group("k").strip())
        r["kind"] = "Memorandum of meeting" if k == "Memorandum" else "Record of meeting" if k == "Record" else k
        b = re.sub(r"^(?:Meeting|Conference|Discussion|Session|Briefing)$", "", what, flags=re.I)
        if r["kind"] in ("Memorandum of meeting", "Record of meeting") and re.search(r"\bMeetings?$|\bConference$", b):
            r["kind"] = r["kind"].split(" of ")[0]
        r["body"] = re.sub(r"^(?:of|at|on) (?:the |a )?", "", b).strip()
        if r["kind"] == "Memorandum" and re.search(r"Substance of Discussion|Discussion at", bare):
            r["kind"] = "Memorandum of discussion"
        r["body"] = r["body"].replace("State-Joint", "State–Joint")
        r["body"] = re.sub(r"^(?:the )?Discussion at (?:the |an? )?(?=.*Meeting)", "", r["body"])
        r["body"] = re.sub(r"^(Special|Informal|Regular|Joint|Emergency) (?=Meeting)", lambda x: x.group(0).lower(), r["body"])
        r["body"] = re.sub(r"^Substance of Discussions? (?:at|of) (?:an? |the )?(?:Meeting of the )?", "", r["body"])
        r["body"] = re.sub(r"^for the Record of (?:Discussion at |a |the )*", "", r["body"]).strip()
        if r["body"].lower() in ("meeting", "meetings"):
            r["body"] = ""
        r["body"] = re.sub(r"\bNSC\b", "National Security Council", r["body"])
        r["body"] = re.sub(r"\bMeeting\b", "meeting", re.sub(r"\bConference\b", "conference", r["body"]))
        r["body"] = re.sub(r"\b(?:With|Between|Of|In|At|Among)\b", lambda x: x.group(0).lower(), r["body"])
        r["body"] = re.sub(r"\([A-Z][^)]*\)", "", r["body"]).replace("  ", " ").strip()
        return r
    m = re.match(r"^(?P<k>(?:Draft |Action |Information |Briefing )?Memorandum(?: for the Record| for the Files?)?|Memorandum for the Record)(?: (?:by|From) (?P<by>.+))?$", bare)
    if m and "for the" in m.group("k"):
        r["kind"] = re.sub("Memorandum for the Record", "Memorandum for the record", re.sub(r"for the File", "for the file", m.group("k")))
        by = m.group("by")
        if by:
            t, _, ok = party(ppl, by, key, date, True)
            r["by"] = "; ".join(t)
        else:
            c = ppl.sent[key]
            if len(c) == 1:
                k = next(iter(c))
                r["by"] = ppl.show(k, k.split("-")[0].title())
            else:
                doubt.append("by")
        r["sure"] = " ".join(doubt)
        return r
    m = re.match(r"^(?P<k>(?:Draft )?(?:Memorandum|Paper|Notes?|Briefing Notes?|Draft Memorandum)(?: Prepared)?) (?:for|to|To) (?P<to>.+)$", bare)
    if m and not re.search(r"\b(?:From|by|By)\b", bare):
        r["kind"] = lower(m.group("k").replace(" Prepared", ""))
        t, _, ok = party(ppl, m.group("to"), key, date)
        r["to"] = "; ".join(t)
        c = ppl.sent[key]
        if len(c) == 1:
            k = next(iter(c))
            r["by"] = ppl.show(k, k.split("-")[0].title())
        else:
            doubt.append("by")
        if not ok:
            doubt.append("to")
        r["sure"] = " ".join(doubt)
        return r
    k = r"^(?P<kind>[A-Z][\w’'.é-]*(?: (?!to\b|by\b|for\b|in\b|at\b|of\b|on\b|[Ff]rom\b|[Pp]repared\b)[\w’'.é-]+)*?(?: for the (?:President|File|Files))?(?: of Telegram)?)(?: (?P<no>(?:No\. )?\d[\w/–-]*|[A-Z]{1,5}[–-]\d+|Didel \d+|Deldi \d+))? "
    m = re.match(k + r"(?:From|from) (?P<rest>.+)$", bare) or re.match(k + r"(?:to|To) (?P<to>.+)$", bare) or \
        re.match(k + r"(?:[Pp]repared )?(?:by|By|[Pp]repared [Ii]n) (?P<by>.+?)(?: for (?P<to>.+))?$", bare)
    if m and "rest" in m.groupdict():
        by, to = halves(m.group("rest"))
    elif m:
        by, to = m.groupdict().get("by") or "", m.group("to") or ""
        if to and re.search(r"\bfor " + re.escape(to) + "$", bare) and re.search(r"\([A-Z][^)]*\)", to) and "(" not in by.rsplit(")", 1)[-1] and \
                re.search(r"\b(?:Assistant|Secretary|Director|Adviser|Advisor|Deputy|Counselor|Representative|Chief|Coordinator|Officer|Office|Bureau|Desk|Secretary of (?:State|Defense))$", by):
            by, to = f"{by} for {to}", ""        # "the President's Special Assistant for National Security Affairs (Bundy)": one person
    if not m:
        if re.fullmatch(r"(?:Draft |Action |Intelligence |Current Intelligence |Research |Briefing |Scope )?(?:Memorandum|Paper|Note|Report|Notes)", bare):
            r["kind"] = lower(bare)
            return r
        r["title"] = bare                    # "President's Daily Brief": its own name, and no more is said of it
        return r
    r["kind"] = lower(m.group("kind"))
    if by:
        t, post, ok = party(ppl, by, key, date, True)
        r["by"], r["post"] = "; ".join(t), post
        if not ok:
            doubt.append("by")
    if to:
        t, _, ok = party(ppl, to, key, date)
        r["to"] = "; ".join(t)
        if not ok:
            doubt.append("to")
    r["no"] = m.group("no") or ""
    if not r["no"] and re.match(r"(?:Circular )?(?:telegram|airgram)|Telegram|Airgram|Despatch", r["kind"]):
        n = NUMBER.match(first + " ")
        n = next(filter(None, n.groups())) if n else ""
        if n and not re.match(r"(?:" + "|".join(MONTHS) + r"|No|Para|Part|Page|Section) \d{1,2}$", n) and not (n.isdigit() and int(n) < 3):
            r["no"] = n.replace("–", "-")
    if r["by"] and r["by"] == r["to"] and not r["by"].endswith("|@"):      # two of one name read as one man: Robert Kennedy to the President
        r["by"] = ""
        doubt.append("by")
    r["sure"] = " ".join(doubt)
    return r


FIX = {"Hong-Kong": "Hong Kong", "Djakarta": "Jakarta", "Jidda": "Jidda", "Bogota": "Bogotá", "Lome": "Lomé", "Leopoldville": "Léopoldville", "Capetown": "Cape Town", "Brasilia": "Brasília",
       "Elizabethville": "Elisabethville", "Dar-es-Salaam": "Dar es Salaam", "Ciudad Trujillo": "Ciudad Trujillo", "Hue": "Huế"}


def signed(ppl, h, key):
    """The writer a memorandum's own signature gives, or its source note ("Drafted by", "Prepared by"): a token or ""."""
    m = re.search(r'<p class="sg">(.*?)</p>', h, re.S)
    n = text(re.split(r"<br|<sup", m.group(1))[0]) if m else ""
    n = re.sub(r"^(?:/s/|s/) ?", "", n).strip(" .,;")
    if not re.match("^" + NAME + "$", n + " ") or len(n) < 5 or re.search(r"\b(?:Secretary|Director|Staff)\b", n) or len(n.split()) < 2:
        m = re.search(r"\b(?:Drafted|Prepared) by (" + NAME.replace("{1,6}", "{1,5}") + r")", text((re.search(r'<div class="fns">(.*?)</aside>', h, re.S) or ["", ""])[1]) + " ")
        n = m.group(1).strip(" .,;") if m else ""
        n = re.split(r"(?<=[a-z]{3})\. ", n)[0].strip(" .,;")
    if not n or re.search(r"\b(?:The|Department|Office|Embassy|Bureau|CIA|Staff|Force)\b", n):
        return ""
    if n.isupper():
        n = n.title()
    given, sur = _split(n)
    if not given and not re.fullmatch(r"[A-Z][\w'’-]{2,}", sur) or re.fullmatch(r"(?:[A-Z]\.?)+", sur):
        return ""
    k = ppl.find(sur, key, "", True, given)
    return ppl.show(k, sur) if k else (f"{n}|{sur}|" if given else "")


def finish(ppl, r, h, key):
    """What the page gives beside its heading: the writer by the signature, the post by the dateline, "undated"."""
    if r["kind"] == "Editorial note":
        return r
    if r["kind"] in ("Notes", "Record", "Report") and not any(r[c] for c in ("by", "to", "parties", "body", "title")):
        m = re.match(r"(?:[\w–-]+\. )?(?:Notes|Record|Report) of (?:an? )?(Meetings?|Conference)\b", r.get("_h") or "")
        r["kind"] += f" of {m.group(1).lower()}" if m else ""
    if r["kind"].startswith("Memorandum for the ") and " by " not in (r.get("_h") or "") and r["by"] and 'class="sg"' in h:      # the name it is signed with, over the index's
        k = signed(ppl, h, key)
        r["by"] = k if k and not k.endswith("|") else r["by"]
    if r["sure"].split()[:1] == ["by"] and not r["by"]:
        r["by"] = signed(ppl, h, key)
        if r["by"]:
            r["sure"] = r["sure"][2:].strip()
    if r["kind"].lower().endswith("airgram") and not r["no"]:        # its number stands above or below the dateline: "A–898"
        i = h.find("</h3>")
        m = re.match(r"(?:.{0,70}?\b19\d\d ?(?:[—–,.]? ?\d{1,2}(?::\d\d)? ?[ap]\.m\.)?[.,]? )?(?:Airgram )?(?:No\. )?((?:CA|CG|A|G) ?[–-] ?\d+)(?!\d)", text(h[i + 5:i + 1500]))
        r["no"] = re.sub(r" ?[–-] ?", "-", m[1]) if m else ""
    if r["kind"] == "Despatch" and not r["no"]:                      # "No. 497", above or below the dateline
        m = re.match(r"(?:.{0,60}?\b19\d\d\.? )?No\. (\d+)(?!\d)", text(h[h.find("</h3>") + 5:][:1500]))
        r["no"] = f"no. {m[1]}" if m else ""
    dl = re.search(r'<p class="dl[^"]*">(.*?)</p>', h, re.S)
    d = text(dl.group(1)) if dl else ""
    if re.search(r"\bundated\b", d, re.I):
        r["undated"] = "1"
    # the day it bears, where it was written: the index has some telegrams at Washington's day, one off
    days = {f"{y}-{MONTHS[m]:02d}-{int(n):02d}" for m, n, y in re.findall(r"\b(" + "|".join(MONTHS) + r") (\d{1,2}), (19\d\d)", d)}
    if len(days) == 1:
        r["date"] = days.pop()
    elif not days and not r["date"]:
        m = re.search(r"\b(" + "|".join(MONTHS) + r"),? (19\d\d)", d)
        r["date"] = f"{m.group(2)}-{MONTHS[m.group(1)]:02d}" if m else ""
    if re.match(r"(?:Telegram|Airgram|Despatch|Message)", r["kind"]) and r["by"] and not r["by"].endswith("|@") and not r["post"]:
        c = d.split(",")[0]
        if re.match(r"^[A-Z][^\d]{2,25}$", c) and c not in ("Washington", "Undated") and "undated" not in c.lower():
            r["post"] = FIX.get(c, c)
    r["post"] = FIX.get(r["post"], r["post"]) if r["post"] != "Washington" else ""
    return r


def under(ppl):
    """[(from, key)]: the Under Secretaries of State (executive/state.yaml), whom these volumes often name by the office alone."""
    import yaml
    from bib import lives
    with open(os.path.join(ROOT, "executive", "state.yaml"), encoding="utf-8") as f:
        t = f.read()
    i = t.index("title: Under Secretary of State\n")
    b = t[i:re.compile(r"^  - ", re.M).search(t, i).start()]
    return sorted((str(p["from"]), lives.key_of(p["name"])) for p in _persons(yaml.safe_load("  " + "  " + b)) if p.get("from") and not p.get("acting"))


def _persons(x):
    if isinstance(x, dict):
        if "name" in x and "from" in x:
            yield x
        for v in x.values():
            yield from _persons(v)
    elif isinstance(x, list):
        for v in x:
            yield from _persons(v)


def cities(ds):
    c = collections.defaultdict(collections.Counter)
    for k, h in ds.items():
        hd = re.sub(r"^[\w–-]+\. ", "", text(re.search(r"<h3[^>]*>(.*?)</h3>", h, re.S).group(1)))
        m = re.match(r"^(?:Circular )?(?:Telegram|Airgram|Despatch)s? From (the (?:Embassy Office|Embassy|Legation|Consulate General|Consulate|Mission) (?:in|at|to) [^,()]*?)(?: to\b|$)", hd)
        dl = re.search(r'<p class="dl[^"]*">(.*?)</p>', h, re.S)
        if m and dl:
            city = text(dl.group(1)).split(",")[0]
            if re.match(r"^[A-Z][^\d]+$", city) and city != "Washington":
                c[m.group(1)][city] += 1
    out = {}
    for w, n in c.items():
        top = n.most_common(1)[0]
        if top[1] / sum(n.values()) >= 0.65:
            out[w] = FIX.get(top[0], top[0])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--show", type=int, default=0)
    a = ap.parse_args()
    tsv = {}
    for x in csv.DictReader(open(os.path.join(ROOT, "sources", "printed-docs", "frus.tsv"), encoding="utf-8"), delimiter="\t"):
        tsv[f"frus{x['volume']}/d{x['number']}"] = x["date"]
    ds = docs()
    CITIES.update(cities(ds))
    ppl = People()
    ppl.ds = ds
    HELD["under secretary of state"] = under(ppl)
    for k, h in ds.items():                  # the first pass: whom an office and a surname mean (People.elect)
        row(ppl, k, text(re.search(r"<h3[^>]*>(.*?)</h3>", h, re.S).group(1)), tsv.get(k, ""), h)
    ppl.elect()
    out = []
    for k, h in ds.items():
        hd = text(re.search(r"<h3[^>]*>(.*?)</h3>", h, re.S).group(1))
        r = row(ppl, k, hd, tsv.get(k, "") or day_of(h, hd), h)
        if r:
            r["_h"] = hd
            finish(ppl, r, h, k)
            out.append(r)
    out += others(ppl)
    write(out, ppl)
    n = collections.Counter(x for r in out for x in (r["sure"].split() or ["sure"]))
    print(f"{len(out)} rows; {dict(n)}")
    if a.report:
        for r in out:
            if r["sure"]:
                print(r["key"], r["sure"], "|", r["_h"], "|", r["by"], "|", r["to"], "|", r["parties"])
    if a.show:
        import random
        random.seed(a.show)
        for r in random.sample(out, a.show):
            print(r["key"], "|", r["_h"][:150], "\n    ", " ~ ".join(f"{c}={r[c]}" for c in COLS[1:] if r[c]))


MONTHS = {m: i + 1 for i, m in enumerate("January February March April May June July August September October November December".split())}


def day_of(h, hd):
    dl = re.search(r'<p class="dl[^"]*">(.*?)</p>', h, re.S)
    for t in ([text(dl.group(1))] if dl else []) + [hd]:
        m = re.search(r"\b(" + "|".join(MONTHS) + r") (\d{1,2}), (19\d\d)", t)
        if m:
            return f"{m.group(3)}-{MONTHS[m.group(1)]:02d}-{int(m.group(2)):02d}"
    return ""


# ---------------------------------------------------------------- the AAPD and the DDF (STYLE 7, 8)

DE_RANK = (r"(?:(?:Bundes|Staats)?(?:[A-ZÄÖÜ][\w-]*(?:kanzler|minister|präsident|sekretär|direktor|dirigent|rat|rats|botschafter|gesandter?|gesandten|legationsrat|beauftragte[rn]?|bevollmächtigten?|"
           r"konsul|kommissar|general|leutnant|oberst|referent|vertreter|assessor|attaché|inspekteur|vorsitzende[rn]?|präsidenten))(?:e?s|en)?|"
           r"Botschafters?|Gesandte[rn]?|General|Generals|Senators?|Präsident(?:en)?|Königs?|Legationsrats?|Referat|Kanzlers?|Ministers?|Professors?|Dr\.|Prof\.|I\.|II\.|Klasse|z\. ?[bB]\. ?V\.|a\. ?D\.|"
           r"Abgeordnete[rn]?|Grafe?n?|Freiherrn?|Leiters?|Vortragende[rn]|Regierende[rn]|Bürgermeisters?|Stellvertretende[rn]|Abgeordneten?|Militärattaché|Kapitäns?|Oberst|Brigadegenerals?|Erster?|Sonderbotschafters?)")
DE_BODY = re.compile(r"(Botschaft\b|Ständige Vertretung|Gesandtschaft|Generalkonsulat|Vertretung|Beobachter|Auswärtige Amt|Abteilung|Referat|Delegation|Bundesministerium|Handelsvertretung|Bundeskanzleramt|Konsulat|Dienststelle|Botschaften|Vertretungen)")
DE_OFFICE = [(r"^(?:das )?Auswärtige Amt$", "the Foreign Office|Foreign Office|@"),
             (r"^(?:die )?Botschaft in (?P<p>[A-ZÄÖÜ][\w' -]+)$", "the Embassy in {p}|{p}|@"),
             (r"^(?:das )?Generalkonsulat in (?P<p>[A-ZÄÖÜ][\w' -]+)$", "the Consulate General in {p}|{p}|@"),
             (r"^(?:die )?Handelsvertretung in (?P<p>[A-ZÄÖÜ][\w' -]+)$", "the Trade Mission in {p}|{p}|@"),
             (r"^(?:die )?Ständige Vertretung bei der NATO(?: in Paris)?$", "the Permanent Mission to NATO|Mission to NATO|@"),
             (r"^(?:die )?Ständige Vertretung bei (?:der EWG|den Europäischen Gemeinschaften|der EWG und EURATOM)(?: in Brüssel)?$", "the Permanent Mission to the European Communities|Mission to the European Communities|@")]
CITY = {"Moskau": "Moscow", "Brüssel": "Brussels", "Rom": "Rome", "Den Haag": "The Hague", "Kairo": "Cairo", "Tokio": "Tokyo", "Djakarta": "Jakarta", "Wien": "Vienna",
        "Warschau": "Warsaw", "Neu Delhi": "New Delhi", "Athen": "Athens", "Kopenhagen": "Copenhagen", "Lissabon": "Lisbon", "Belgrad": "Belgrade", "Beirut": "Beirut",
        "Algier": "Algiers", "Genf": "Geneva", "Bukarest": "Bucharest", "Prag": "Prague", "Bogotá": "Bogotá", "Mexiko-Stadt": "Mexico City", "Bagdad": "Baghdad", "Daressalam": "Dar es Salaam",
        "Singapur": "Singapore", "Teheran": "Tehran", "Khartum": "Khartoum", "Reykjavik": "Reykjavik", "Damaskus": "Damascus", "Saigon": "Saigon", "Leopoldville": "Léopoldville", "Santiago de Chile": "Santiago",
        "Londres": "London", "Moscou": "Moscow", "Bruxelles": "Brussels", "La Haye": "The Hague", "Le Caire": "Cairo", "Vienne": "Vienna", "Varsovie": "Warsaw", "New Delhi": "New Delhi", "New-Delhi": "New Delhi",
        "Athènes": "Athens", "Copenhague": "Copenhagen", "Lisbonne": "Lisbon", "Alger": "Algiers", "Genève": "Geneva", "Bucarest": "Bucharest", "Prague": "Prague", "Mexico": "Mexico City", "Bagdad ": "Baghdad",
        "Téhéran": "Tehran", "Damas": "Damascus", "Beyrouth": "Beirut", "Pékin": "Peking", "Hanoï": "Hanoi", "Tananarive": "Tananarive", "Addis-Abéba": "Addis Ababa", "Tokyo": "Tokyo", "Sofia": "Sofia", "Berne": "Bern",
        "Djeddah": "Jidda", "Koweït": "Kuwait", "Tel-Aviv": "Tel Aviv", "Rio de Janeiro": "Rio de Janeiro", "La Havane": "Havana", "Buenos-Aires": "Buenos Aires", "Djakarta ": "Jakarta", "Belgrade": "Belgrade", "Léopoldville": "Léopoldville", "Conakry": "Conakry", "Séoul": "Seoul", "Tourane": "Tourane", "Phnom-Penh": "Phnom Penh",
        "Le Cap": "Cape Town", "Havane": "Havana", "Havanna": "Havana", "Hambourg": "Hamburg", "Hong-Kong": "Hong Kong", "Hongkong": "Hong Kong", "Luxemburg": "Luxembourg", "Manille": "Manila",
        "Taipeh": "Taipei", "Neu-Delhi": "New Delhi", "Nicosie": "Nicosia", "Nikosia": "Nicosia", "Mogadischu": "Mogadishu", "Mogadiscio": "Mogadishu", "Saint-Domingue": "Santo Domingo",
        "Addis Abeba": "Addis Ababa", "Addis-Abeba": "Addis Ababa", "Dar es-Salam": "Dar es Salaam", "Élisabethville": "Elisabethville", "Bruxelles-Delfra": "Brussels", "Bruxelles - Delfra": "Brussels",
        "York": "New York", "Repan": "", "Bad-Godesberg": "Bad Godesberg", "Afoscou": "Moscow", "Aloscou": "Moscow", "Taris": "Paris",                   # the text layer's misreadings
        "Mannesmann": "", "EWG-Kommission": "", "Arbeitsgemeinschaft Demokratischer Kreise": ""}         # no places: the writer's house


def city(p):
    p = re.sub(r"^(?:zur Zeit|z\. ?[ZzT]\.|z\.Z\.) ", "", (p or "").strip(" ,."))
    p = re.sub(r"^(?:Réservé|Sans diffusion) ", "", p)
    return CITY.get(p, p)


DE_TITLE = re.compile(r"(?:[Pp]räsident|[Gg]eneralsekretärs?|[Ss]ekretärs?|[Bb]otschafter\w*|[Kk]ommissar|[Bb]erater|[Bb]ewahrer|[Vv]orsitzenden?r?|[Cc]hef|[Mm]inistern?|genten|[Jj]ournalisten?|Hohen|Staatsseke\w+|"
                      r"^D\.|^[zb]\. ?[bBV]\.?.*|^V\.)$|sz\.b")


# Persons these headings spell otherwise than the series, each one man in these volumes: (the name printed) -> the key.
DE_SPELT = {"Bahr": "bahr-egon", "Smirnow": "smirnov-andrei-a", "Zarapkin": "tsarapkin-semen-k", "Chruschtschow": "khrushchev-nikita-s", "Semjonow": "semenov-vladimir-s", "Kossygin": "kosygin-aleksei",
            "Strauß": "strauss-franz-josef", "U Thant": "u-thant", "Pompidou": "pompidou-georges-j-r", "Pearson": "pearson-lester-b", "Erlander": "erlander-tage", "Harlech": "ormsby-gore-david",
            "Lord Harlech": "ormsby-gore-david", "Gordon Walker": "gordon-walker-patrick-c"}


def german(ppl, words, key):
    """A person or an office of a German heading: (token, post, sure?), or (None, "", False)."""
    w = re.sub(r"\s+", " ", words).strip(" ,.;")
    w = re.sub(r"(?<=\w)- (?=[A-ZÄÖÜ])", "-", w)
    w = re.sub(r"\bBen (Natan|Gurion|Salah) Ben$", r"Ben \1", w)
    m = re.search(r"(Außenminister|Botschafter|Vertreter)n? der Drei Mächte", w)
    if m:
        who = {"Außenminister": "foreign ministers", "Botschafter": "ambassadors", "Vertreter": "representatives"}[m[1]]
        return f"the {who} of the Three Powers|Three Powers|@", "", True
    if re.search(r"Oberbefehlshaber der NATO-Streitkräfte", w):
        return "the Supreme Allied Commander, Europe|SACEUR|@", "", True
    if re.search(r"Vorsitzenden der CDU/CSU-Fraktion$", w):
        return "the Chairman of the CDU/CSU Group|CDU/CSU Group Chairman|@", "", True
    w = re.sub(r"(?<=[a-zäöü])(?=v[oa]n )", " ", w)
    w = re.sub(r"^(?:der|dem|den|die|das|des) ", "", w)
    w = re.sub(r"^Staats-Sekretär", "Staatssekretär", w)
    w = re.sub(r"[ií]i(?=[a-zß])", "ü", w)                                         # "Schiitter": the text layer's ü
    w = re.sub(r"(?<=[a-zäöüß]), (?:z\. ?[ZzT]\. )?Bundes(?:ministerium|kanzleramt)\b.*$| \(Entwurf\)$", "", w.replace("ζ", "z").replace("Ζ", "Z"))      # "Hettlage, Bundesministerium der Finanzen"
    w = re.sub(r"^((?:Bundesminister|Staatssekretär|Staatspräsident) (?:(?:von|de) )?[A-ZÄÖÜ]\w+) (?=(?:\S+ ){3})[A-ZÄÖÜ]\w+ (?!Z\.).*$", r"\1", w)      # the abstract's first words
    w = re.sub(r"\bz\. ?[bB]\. ?V\. ", "", w)                                    # "Botschafter z.b. V. Lahr"
    w = re.sub(r"^.*(?:ministerium|Botschaft|Auswärtigen Amt|Kabinett|Außenamt|Präsidenten|VAR|USA|UdSSR|NATO|EWG|Republik|Regierung|Liga|Union|Nationen|Kommission|Gemeinschaften?|Parlaments?|Partei|Staaten|Rates?), (?=(?:von )?[A-Z][a-zäöüß]\w+$)", "", w)        # "Abteilungsleiter im ... Außenministerium, Kohler"
    w = re.sub(r"(?<=\w) in [A-ZÄÖÜ][\w-]+$", "", w) if not DE_BODY.search(w) else w
    if w.endswith("Couve de Murville"):
        return ppl.show("couve-de-murville-maurice", "Couve de Murville"), "", True
    w = re.sub(r" \([A-Z][^)]*\)?$", "", w)
    post = ""
    m = re.match(r"^(.+?), (?:z\. ?[ZzT]\. )?([A-ZÄÖÜ][\w' -]+)$", w)
    if m and not DE_BODY.search(m.group(2)):
        w, post = m.group(1), city(m.group(2)) if len(m.group(2).split()) < 4 and not re.search("ministerium|amt", m.group(2)) else ""
    for rx, to in DE_OFFICE:
        m = re.match(rx, w)
        if m:
            return to.format(p=city(m.groupdict().get("p"))), post, True
    if DE_BODY.search(w) or re.search(r"\bLeiter|ministerium|[Mm]ission", w):
        return None, "", False
    toks = w.split()
    i = 0
    while i < len(toks) and (re.fullmatch(DE_RANK, toks[i]) or toks[i][0].islower() and toks[i] not in ("von", "de", "van", "zu", "del", "di", "la") or re.fullmatch(r"\w+(?:ischen|ische|ischer)", toks[i])):
        i += 1
    rest = toks[i:]
    if not rest or len(rest) > 4 or not re.match(r"[A-ZÄÖÜČŠ]|von|de|van|zu|di|la", rest[0]) or any(not re.match(r"[A-ZÄÖÜÉČŠ]|von$|de$|van$|zu$|der$|di$|la$|du$", x) for x in rest):
        return None, "", False
    if len(rest) > 1 and rest[-1] in ("Van", "Von", "De"):
        rest = rest[:-1]
    if any(x in ("Schröder", "Adenauer", "Erhard", "Brandt") for x in rest[1:]) or "und" in rest:
        rest = rest[:1]
    while len(rest) > 1 and DE_TITLE.search(rest[0]):              # "Staats-Präsident de Gaulle", "Botschafters z.b.V. Böker"
        rest = rest[1:]
    n = " ".join(rest)
    if n == "Schroeder":                     # the ambassador in Dar es Salaam: the minister is "Schröder" here
        return "Schroeder|Schroeder|", post, True
    if n in DE_SPELT:
        return ppl.show(DE_SPELT[n], n), post, True
    given, sur = _split(n)
    if re.match(r"Ben [NGS]", n):
        given, sur = "", n
    k = ppl.find(sur, key, "", False, given) or bare(sur) != sur and ppl.find(bare(sur), key, "", False, given) or ppl.near(sur, key, "aapd", given) or ppl.near(re.sub("^van ", "", bare(sur)), key, "aapd", given)
    return (ppl.show(k, sur) if k else f"{n}|{sur}|"), post, bool(k)


DE_KIND = [("Drahterla", "Telegram"), ("Drahtbericht", "Telegram"), ("Fernschreiben", "Telegram"), ("Runderla", "Circular instruction"), ("Hauserla", "Internal instruction"),
           ("Aufzeichnung", "Memorandum"), ("Vermerk", "Memorandum"), ("Kabinettvorlage", "Cabinet paper"), ("Gespräch", "Record of conversation"), ("Telefongespräch", "Record of telephone conversation"),
           ("Schriftbericht", "Dispatch"), ("Schrifterla", "Instruction")]


def aapd(ppl):
    out = []
    for x in csv.DictReader(open(os.path.join(ROOT, "sources", "printed-docs", "aapd.tsv"), encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE):
        r = dict.fromkeys(COLS, "")
        r["key"], r["date"], r["_h"] = f"aapd-{x['volume'][-4:]}/{x['number']}", x["date"], x["heading"]
        h, doubt = x["heading"], []
        kind = next((k for a, k in DE_KIND if h.startswith(a)), "")
        if x["kind"] == "message" and not kind:
            # a message named by its sender and addressee: a telegram if either is a post, else a letter
            kind = "Telegram" if x["place"] or re.search(r"Botschaft |Vertretung|konsulat", x["to"]) else "Letter"
        if not kind or x["sure"] and "heading" not in x["sure"]:
            continue
        r["kind"] = kind
        if kind.startswith("Record"):
            many = re.match(r"(?:den|die) \w+ (?P<a>[A-ZÄÖÜ][\w -]+?) \([^)]*\)?(?P<more>.*)$", re.sub(r"^.*? mit (?=den |die )", "", h)) if re.search(r" mit den ", h) else None
            if many:                         # "mit den Außenministern Couve de Murville (Frankreich), Lord Home ..."
                a, b = german(ppl, x["from"], r["key"]), german(ppl, many.group("a"), r["key"])
                if a[0] and b[0] and a[0] != b[0]:
                    r["parties"] = f"{a[0]}; {b[0]}; others||+"
                    r["sure"] = "" if a[2] and b[2] else "parties"
                    out.append(r)
                    continue
            a, b = german(ppl, x["from"], r["key"]), german(ppl, re.split(r" in [A-Z]| Schröder und$| [A-Z]\w+ und$", x["to"])[0], r["key"])
            if not a[0] or not b[0]:
                r["sure"] = "parties"
            else:
                r["parties"] = f"{a[0]}; {b[0]}"
                r["sure"] = "" if a[2] and b[2] else "parties"
            out.append(r)
            continue
        if x["from"]:
            tok, post, ok = german(ppl, x["from"], r["key"])
            r["by"], r["post"] = tok or "", post or city(x["place"])
            if not ok:
                doubt.append("by")
        if x["to"]:
            tok, post, ok = german(ppl, x["to"], r["key"])
            r["to"] = tok or ""
            if not ok:
                doubt.append("to")
        if kind == "Telegram" and r["by"].endswith("|@"):
            r["post"] = ""
        if kind != "Telegram":
            r["post"] = ""
        r["sure"] = " ".join(doubt)
        out.append(r)
    return out


FR_KIND = {"telegram": "Telegram", "dispatch": "Dispatch", "letter": "Letter", "note": "Note", "aide-mémoire": "Aide-mémoire", "record": "Record", "minutes": "Minutes"}
FR_OFFICE = {"Direction d'Amérique": "the Americas Department", "Direction politique": "the Political Department", "Direction d'Europe": "the Europe Department", "Direction d'Asie-Océanie": "the Asia and Oceania Department",
             "Direction d'Asie": "the Asia and Oceania Department", "Direction d'Afrique-Levant": "the Africa and Levant Department", "Direction des Affaires économiques et financières": "the Economic and Financial Department",
             "Direction générale politique": "the Political Department", "Service de Coopération économique": "the Economic Cooperation Service", "Service du désarmement": "the Disarmament Service",
             "Sous-direction d'Europe orientale": "the Eastern Europe Section", "Sous-direction d'Europe centrale": "the Central Europe Section", "Direction des Affaires Africaines et Malgaches": "the African and Malagasy Department",
             "Secrétariat Général": "the Secretariat General", "Sous-direction d'Europe Centrale": "the Central Europe Section", "Service du Levant": "the Levant Service", "Service d'Europe Orientale": "the Eastern Europe Service", "Service des Affaires Atomiques": "the Atomic Affairs Service",
             "Direction des Nations Unies et Organisations Internationales": "the United Nations and International Organizations Department", "Direction des Nations Unies": "the United Nations Department",
             "Délégation Permanente de la France auprès des Communautés Européennes": "the Permanent Delegation to the European Communities", "Sous-direction d'Asie-Océanie": "the Asia and Oceania Section",
             "Direction des Affaires Politiques": "the Political Department", "Service des Pactes": "the Pacts Service", "Service des Affaires Générales": "the General Affairs Service",
             "Sous-direction d'Europe Méridionale": "the Southern Europe Section", "Sous-direction d'Europe Occidentale": "the Western Europe Section", "Direction d'Europe Occidentale": "the Western Europe Section",
             "Sous-direction d'Afrique du Nord": "the North Africa Section", "Direction d'Afrique du Nord": "the North Africa Department", "Sous-direction d'Afrique-Levant": "the Africa and Levant Section", "Sous-direction d'Afrique": "the Africa Section",
             "Sous-direction du Maroc": "the Morocco Section", "Sous-direction de Tunisie": "the Tunisia Section", "Sous-direction des Affaires de la Communauté": "the Community Affairs Section",
             "Service d'Europe Centrale": "the Central Europe Service", "Service des Pactes et des Affaires Spatiales": "the Pacts and Space Affairs Service",
             "Direction Afrique-Levant": "the Africa and Levant Department", "Direction Économique et Financière": "the Economic and Financial Department", "Direction des Affaires Économiques": "the Economic Department", "Direction Économique": "the Economic Department",
             "Direction Générale des Affaires Marocaines et Tunisiennes": "the Moroccan and Tunisian Affairs Department", "Direction des Affaires Marocaines et Tunisiennes": "the Moroccan and Tunisian Affairs Department",
             "Direction Générale des Affaires Culturelles et Techniques": "the Cultural and Technical Affairs Department", "Direction des Affaires Culturelles et Techniques": "the Cultural and Technical Affairs Department",
             "Direction des Affaires Administratives et Sociales": "the Administrative and Social Affairs Department", "Direction des Nations Unies et des Organisations Internationales": "the United Nations and International Organizations Department",
             "Ministère d'État chargé des Affaires Algériennes": "the Ministry of State for Algerian Affairs", "Secrétariat d'État aux Affaires Algériennes": "the State Secretariat for Algerian Affairs", "Mission pour les Affaires Algériennes": "the Mission for Algerian Affairs",
             "Secrétariat d'État aux Relations": "the State Secretariat for Relations with the States of the Community", "Secrétariat d'État États aux Relations": "the State Secretariat for Relations with the States of the Community",
             "Secrétariat d'État aux Affaires Étrangères": "the State Secretariat for Foreign Affairs", "Services du Premier Ministre": "the Prime Minister's Office",
             "Jurisconsulte du Département": "the Legal Adviser", "Conseiller Juridique": "the Legal Adviser", "Directeur Politique": "the Political Director", "Directeur des Affaires Économiques et Financières": "the Director of Economic and Financial Affairs",
             "État-Major Général de la Défense Nationale": "the General Staff for National Defense", "Gouvernement français": "the French Government", "Premier Ministre": "the Prime Minister",
             "Délégation Permanente de la France auprès de l'O.T.A.N": "the Permanent Delegation to NATO", "Délégation Permanente de la France auprès de l' O.T.A.N": "the Permanent Delegation to NATO",
             "Représentation Permanente de la France au Conseil de l'O.T.A.N": "the Permanent Representation to the North Atlantic Council", "Mission Permanente de la France auprès de l'Organisation des Nations Unies": "the Permanent Mission to the United Nations",
             "Délégation Française à la Conférence du Désarmement": "the Delegation to the Disarmament Conference",
             "Département": "the Foreign Ministry", "Ministère des Affaires Étrangères": "the Foreign Ministry",
             "Ministre des Affaires Étrangères": "the Foreign Minister"}


def _plain(s):
    """A French office's words without accents, capitals or the text layer's slips ("Aefaires", "Aerique")."""
    import unicodedata
    s = "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).lower().replace("’", "'")
    s = re.sub(r"a[ef]+[ef]?aires", "affaires", s).replace("aerique", "afrique")
    return re.sub(r"[ -]+", " ", re.sub(r"^(?:[lt]a|ea|i,a|le(?= minist)) ", "", s))


FR_PLAIN = sorted(((_plain(a), b) for a, b in FR_OFFICE.items()), key=lambda x: -len(x[0]))


OTHERS = {"costii.hes": "Costilhes|Costilhes|", "costiihes": "Costilhes|Costilhes|", "bénard": "Bénard|Bénard|", "gorse": "Georges Gorse|Gorse|georges-gorse"}


def french(ppl, words, key):
    w = re.sub(r"(?<=\w)- (?=[A-Z])", "-", re.sub(r"\s+", " ", words.replace("’", "'")).strip(" ,.;"))
    m = re.match(r"^l'(Ambassade|Légation|Consulat [Gg]énéral) de France à ([A-ZÉ][\w' -]+?)$", w)
    if m:
        c = city(m.group(2))
        return f"the {'Embassy' if m.group(1) == 'Ambassade' else 'Legation' if m.group(1) == 'Légation' else 'Consulate General'} in {c}|{c}|@", True
    if re.search(r"Représentants [Dd]iplomatiques", w):
        ps = [city(p) for p in re.split(r", | et ", re.sub(r"^.*?(?:à|en) (?=[A-ZÉ])", "", w))]
        ps = [p for p in ps if re.match(r"^[A-ZÉ][\w' -]+$", p) and "Représ" not in p]
        if not ps:
            return "French missions abroad|French missions|@", True
        if len(ps) > 3 or any(re.search(r"-? [A-Z]\w+$", p) and p not in ("New York", "New Delhi", "The Hague", "Phnom Penh", "Tel Aviv", "Mexico City") for p in ps):
            return "French missions abroad|French missions|@", True
        s = ps[0] if len(ps) == 1 else ", ".join(ps[:-1]) + (", and " if len(ps) > 2 else " and ") + ps[-1]
        return f"the missions in {s}|{ps[0]}{' and others' if len(ps) > 1 else ''}|@", True
    p = _plain(w)
    m = re.match(r"^ambassade de france (?:a|au) (\w[\w' -]+)$", p)
    if m:
        c = city(re.sub(r"^.*?\b(?:à|au) ", "", w)) if " à " in w else ""
        if c:
            return f"the Embassy in {c}|{c}|@", True
    for a, b in FR_PLAIN:
        if re.match(re.escape(a) + r"\b", p) or len(a) > 20 and p.replace(" ", "").startswith(a.replace(" ", "")):      # "Économiqueset Financières"
            return f"{b}|{b[4:]}|@", True
    m = re.match(r"^M\. ?(?:([Ll]e) (Roy)|[Dd]'(Harcourt|Aumale))\b", w)
    if m:
        n = "Le Roy" if m[2] else "d’" + m[3]
        return f"{n}|{n}|", False
    m = re.match(r"^(?:M\.|MM\.|Mme|Le [Gg]énéral|Général|le général) ?((?:(?:[Dd]e|[Dd]u|[Dd]e [Ll]a) )?[A-ZÉ][^,(]*?)(?:,|\(|$)", w)
    if not m:
        if re.match(r"^(?:le )?[Gg]énéral de Gaulle", w):
            return ppl.show("de-gaulle-charles", "de Gaulle"), True
        return None, False
    n = re.sub(r"^M\. ", "", m.group(1).strip())
    if re.match(r"(?:[Dd]e|[Dd]u|[Dd]e [Ll]a) [A-ZÉ]\w+(?:-\w+)?$", n):              # "M. de Guiringaud"
        n = n[0].lower() + n[1:]
        b = re.sub(r"^(?:de la|de|du) ", "", n, flags=re.I)
        if b == "Gardier":                   # Garnier is another ambassador
            return ppl.show("roger-robert-du-gardier", "du Gardier"), True
        if b == "Beausse":                   # nor is he Leusse
            return "Jean de Beausse|Beausse|" if re.search("Ph.?n.?h?om", w) else "de Beausse|Beausse|", True
        for x in (n, b, f"{n[0].upper()}{n[1:]}"):
            k = ppl.find(x, key) or ppl.near(x, key, "ddf")
            if k:
                return ppl.show(k, x), True
        return f"{n}|{n}|", False
    if re.search(r"Seydoux de [CG]lausonne", n):
        n = "François Seydoux"
    n = re.sub(r"(?<=[a-z])\.(?=[A-Z][a-z]+$)", "", n) if not re.search(r"[A-Z]\.", n) else n
    if n.lower() in OTHERS:                  # a letter from another man's name, and not him
        return OTHERS[n.lower()], True
    if n == "Souvanna Phouma":
        return ppl.show("souvanna-phouma", "Souvanna Phouma"), True
    given, sur = _split(n)
    if sur.lower().startswith("couve"):
        given, sur = "Maurice", "Couve de Murville"
    if n in ("Couve de Murville", "Maurice Couve de Murville"):
        return ppl.show("couve-de-murville-maurice", "Couve de Murville"), True
    if n.endswith("de Gaulle"):
        return ppl.show("de-gaulle-charles", "de Gaulle"), True
    k = (ppl.find(n, key) if given else None) or ppl.find(sur, key, "", False, given) or ppl.near(sur, key, "ddf", given) or (ppl.near(n, key, "ddf") if given else None)
    if not k and (re.search(r"[a-z][A-Z]|\w\.\w|\d", n) or re.match(r"(?:de|du|la)\b", sur) and given and len(n.split()) == 3):
        sur = n                              # "Lefebvre de Laboulaye"
    return (ppl.show(k, sur) if k else f"{n}|{sur}|"), bool(k)


MOIS = "janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split()


def ddf_heads():
    """The documents' headings as the reading lists have them (notes/ddf-reading): a circular's number, and the day a note bears
    where its title names another (a meeting's)."""
    out = {}
    for f in sorted(glob.glob(os.path.join(ROOT, "notes", "ddf-reading", "196?-?.tsv"))):
        y, t = re.search(r"(196\d)-(\d)\.tsv$", f).groups()
        for x in csv.DictReader(open(f, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE):
            out[f"ddf-{y}/{'I' * int(t)}/{x['number']}"] = x["heading"]
    return out


def ddf_no(no, read):
    """A telegram's own number or numbers, whatever the list's column made of them: "nos 79, 80", "n° 266 à 270", "nos
    2734-2735; 1118-1119" (one text to two posts), "n° 603 0" (a note's mark misread). None where the figures do not run."""
    m = re.search(r"\bT\. ?n(?:os?|°s?|\.)? ?([\d.][\d.,;à –-]*)", read)
    w = (m[1] if m else re.sub(r"^\D+", "", no)).strip(" .,;–-à")
    w = re.sub(r"(?<=\d) [0O]$", "", re.sub(r"(?<=\d)\.(?=\d{3}\b)", "", w))
    out = []
    for part in re.split(r" ?; ?", w):
        n = [int(x) for x in re.findall(r"\d+", part)]
        if not n or re.search(r"\d \d", part):
            return ""
        if len(n) == 1:
            out.append(str(n[0]))
        elif len(n) == 2 and n[0] < n[1] <= n[0] + 60:
            out.append(f"{n[0]}–{n[1]}")
        elif len(n) == 2 and re.search(r"[àa–-]", part) and n[1] < 100 and n[0] // 100 * 100 + n[1] > n[0]:      # "3460-64"
            out.append(f"{n[0]}–{n[0] // 100 * 100 + n[1]}")
        elif len(n) > 2 and all(b == a + 1 for a, b in zip(n, n[1:])):
            out.append(f"{n[0]}–{n[-1]}")
        else:
            return ""
    if len(out) > 3:                                                  # a circular in all but name: no one number is its own
        return ""
    if len(out) == 1:
        return ("nos. " if "–" in out[0] else "no. ") + out[0]
    return "nos. " + (" and ".join(out) if len(out) == 2 else ", ".join(out[:-1]) + ", and " + out[-1])


FR_TALK = re.compile(r"^(?:\d+ )?(?:Comptes? rendus?:? )?(?:(?:de l'|d'une? |des |de la )?)(?:I )?(Entretiens?|Entrevue|Conversations?)(?: (?:en )?t[êe]te[- ]à[- ]t[êe]te| final| secret)*"
                  r"(?: du \d+ \w+ 19\d\d)? (?:entre|de|du) (.+?) (?:et|avec) (?:de |du )?(.+)$", re.I)
ENDS_TALK = re.compile(r",? (?:(?:Le )?(?:samedi|dimanche|lundi|mardi|mercredi|jeudi|vendredi|\d{1,2}(?:er)? ?(?:" + "janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre"
                       + r")|C\. ?R|CR\b|G\.R|À |à |au [Pp]alais|au [Cc]hâteau|au minist|au sujet|dans |tenue?|\(|\^|®|d\)|[Aa]mbassadeur|Ministre|ministre).*| ?[®^(].*)$|[®^(\d].*$")
FR_WHO = r"(?:M\. ?|Monsieur |Mme |MM\. ?|A[LIP4]+\. ?|le (?:général|maréchal|président|chancelier|roi|prince|sénateur|baron|vice-président) (?=\S)|Sir ?|l'ambassadeur (?=[A-Z]))"


def fr_talk(ppl, read, key):
    """The two parties of a talk whose heading names two people, or []: a heading that names an office, a side ("Entretiens
    franco-grecs") or more than two is left to a reader."""
    h = re.sub(r"\s+", " ", read.replace("’", "'")).strip()
    m = FR_TALK.match(h[:260])
    if not m or m[1].lower() == "conversations":
        return []
    toks = []
    for g in m.groups()[1:]:
        g = ENDS_TALK.sub("", g.split(", ")[0]).strip(" ,.")
        if re.search(r"\bet\b|^l'ambassadeur d", g, re.I):
            return []
        if re.match(r"(?:le )?g[ée]n[ée]ra[lI],? de gaulle$", g, re.I):
            toks.append(ppl.show("de-gaulle-charles", "de Gaulle"))
            continue
        n = re.match(FR_WHO + r"(.+)$", g, re.I)
        if not n:
            return []
        n = n[1]
        if n.isupper():
            n = re.sub(r"\b(De|Du|La)\b", lambda x: x[0].lower(), n.title())
        tok, ok = french(ppl, "M. " + n, key)
        if not ok or not tok or tok.endswith("|"):
            return []
        toks.append(tok)
    return toks if toks[0] != toks[1] else []


FR_SIDES = {"Allemand": "German", "Américain": "American", "Argentin": "Argentine", "Autrichien": "Austrian", "Britannique": "British", "Danois": "Danish",
            "Grec": "Greek", "Japonais": "Japanese", "Marocain": "Moroccan", "Mexicain": "Mexican", "Portugais": "Portuguese"}
FR_LEADERS = {"eisenhower": ("eisenhower-dwight-d", "Eisenhower"), "kennedy": ("kennedy-john-f", "Kennedy"), "macmillan": ("macmillan-harold", "Macmillan"),
              "lubke": ("lubke-heinrich", "Lübke")}


def fr_talks(ppl, h, read, year):
    """A number that prints the talks of several days together ("Entretiens franco-allemands de Paris (3-5 juillet 1962)"): (its
    first day, its last, the two parties where it names them, the countries), or None. The DDF date it by the last day alone."""
    mois = "|".join(MOIS)
    for text in (h, read):
        x = re.sub(r"\s+", " ", text.replace("’", "'"))[:230]
        x = re.sub(r"(?<=\b2) (?=1-\d\d)", "", x)                          # "(2 1-23 Janvier 1963)"
        x = re.split(r" I (?=[A-ZÀ-Ü])", x)[0] if " I " in x else x
        if not re.search(r"entretiens|conversations|entretiens annexes", x, re.I):
            continue
        m = re.search(rf"\b(\d+)(?:er)?(?: ({mois}))? ?(?:-|–|et|au|,)(?: ?\d+(?:er)?(?: {mois})?(?:;| et| -|,))* ?(\d+)(?:er)? ({mois})\b", x, re.I)
        m = re.search(rf"\b(\d+)-\d+ ({mois}); .*?-(\d+) ({mois})\b", x, re.I) or m
        if not m:
            continue
        m2 = MOIS.index(m[4].lower()) + 1
        m1 = MOIS.index(m[2].lower()) + 1 if m[2] else m2
        a, b = f"{year}-{m1:02}-{int(m[1]):02}", f"{year}-{m2:02}-{int(m[3]):02}"
        if not a < b:
            continue
        side = next((v for k, v in FR_SIDES.items() if re.search(r"\b[fe]ranco " + _plain(k), _plain(x), re.I)), "")
        who = [ppl.show(*v) for k, v in FR_LEADERS.items() if re.search(r"de gaulle\b.*\b" + k, _plain(x))]
        return a, b, [ppl.show("de-gaulle-charles", "de Gaulle"), who[0]] if len(who) == 1 else [], side
    return None


def ddf(ppl):
    out, heads = [], ddf_heads()
    for x in csv.DictReader(open(os.path.join(ROOT, "sources", "printed-docs", "ddf.tsv"), encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE):
        y, tome = re.match(r"DDF (\d{4}), ?(\w+)", x["volume"]).groups()
        r = dict.fromkeys(COLS, "")
        r["key"], r["date"], r["_h"] = f"ddf-{y}/{tome}/{x['number']}", x["date"], x["heading"]
        kind, h, doubt = FR_KIND.get(x["kind"], ""), x["heading"].replace("’", "'"), []
        if not kind or "kind" in x["sure"]:
            continue
        r["kind"] = kind
        no = re.sub(r"\s+", " ", x["message"])
        m = re.match(r"nos (\d+)(?: à|–|-| ) ?(\d+)$", no) or re.match(r"nos (\d+) et (\d+)$", no)
        if m:
            r["no"] = f"nos. {m.group(1)}–{m.group(2)}" if int(m.group(1)) < int(m.group(2)) else ""       # "168 à 17": misread
        elif (m := re.match(r"nos (\d+) à (\d+) ?[;,] ?(\d+) à (\d+)$", no)):        # one text to two posts
            r["no"] = f"nos. {m[1]}–{m[2]} and {m[3]}–{m[4]}"
        elif re.match(r"nos? ?|n° ?", no):
            v = re.sub(r"^(?:nos|n°s?|no) ?", "", no).strip()
            if re.match(r"^[\w/.-]+$", v) and re.search(r"\d", v) and "nos" not in no:
                r["no"] = f"no. {v}"
        read = heads.get(r["key"], "")
        if kind == "Telegram" and no and not r["no"]:
            r["no"] = ddf_no(no, read)
        if any(not 0 < int(b) - int(a) <= 120 for a, b in re.findall(r"(\d+)–(\d+)", r["no"])):    # "4797 à 5801": misread
            r["no"] = ""
        if kind == "Telegram" and not no and (m := re.search(r"\bT\. circulaire\b(?: n° ?(\d+))?", read)):
            r["kind"], r["no"] = "Circular telegram", f"no. {m[1]}" if m[1] else ""
        if kind == "Note" and (m := re.search(r"\bN\. .{0,40}?Paris, (?:le )?(\d+)(?:er)? (" + "|".join(MOIS) + r") (19[67]\d)\b", read)):
            r["date"] = f"{m[3]}-{MOIS.index(m[2]) + 1:02}-{int(m[1]):02}"
        if kind == "Record":
            m = re.match(r"^(?:Compte Rendu|Entretien)\b.*?(?:de l'|de |du |d'un |d'|)?(?:Compte Rendu )?(?:Entretien|Conversation)s? (?:entre|de|du) (.+?) (?:et|avec) (.+?)(?:, le \d.*| le \d.*|\. .*|$)", h, re.I)
            r["kind"] = "Record of conversation"
            toks = []
            if m:
                for g in m.groups():
                    g = re.sub(r"^(?:le Général|général|le général) ", "le général ", g)
                    tok, ok = french(ppl, g if re.match(r"M\.|le général", g) else "", r["key"])
                    if tok:
                        toks.append(tok)
            if len(toks) != 2 or toks[0] == toks[1]:
                toks = fr_talk(ppl, heads.get(r["key"], ""), r["key"])
            days = fr_talks(ppl, x["heading"], read, y)
            if days:
                r["kind"], r["date"], r["_d"] = "Records of conversations", f"{days[0]}/{days[1]}", x["date"] if days[0] <= x["date"] <= days[1] else days[1]
                toks = toks or days[2]
                if not toks and days[3]:
                    r["title"] = f"Records of Franco-{days[3]} conversations"
                    r["sure"] = ""
                    out.append(r)
                    continue
            if toks:
                r["parties"] = "; ".join(toks)
            else:
                r["sure"] = "parties"
                if not re.search(r"Entretien|Conversation", h, re.I):
                    continue
            out.append(r)
            continue
        if kind == "Minutes":
            continue
        for f, c in (("from", "by"), ("to", "to")):
            if x[f]:
                tok, ok = french(ppl, x[f], r["key"])
                r[c] = tok or ""
                if not ok:
                    doubt.append(c)
        if kind == "Note" and not r["by"]:       # the office in the heading alone
            m = re.match(r"^(?:\d+ )?(?:PROJET DE )?(?:NOTES?|FICHE|COMMUNICATION)(?: D'INFORMATION)? (?:DE |DU )(.+)", re.sub(r"\s+", " ", read).replace("’", "'"))
            tok = french(ppl, m[1], r["key"])[0] if m else None
            if tok and tok.endswith("|@"):
                r["by"], doubt = tok, [d for d in doubt if d != "by"]
        if kind == "Letter" and not r["to"] and re.search(r"\bau g[ée]n[ée]ral de gaulle\b", h, re.I):
            r["to"], doubt = ppl.show("de-gaulle-charles", "de Gaulle"), [d for d in doubt if d != "to"]
        if kind in ("Telegram", "Dispatch") and x["place"] and not r["by"].endswith("|@") and x["place"] != "Paris":
            r["post"] = city(x["place"])
        r["sure"] = " ".join(doubt)
        out.append(r)
    return out


def in_order(out):
    """The dates of a volume, whose documents stand by date: one out of its place, or out of its half-year, was misread in the
    text layer, and is left out ("date" in sure)."""
    import bisect
    vols = collections.defaultdict(list)
    of = lambda r: r.get("_d") or r["date"]          # talks of several days stand by the day the volume gives them
    for r in out:
        vols[r["key"].rpartition("/")[0]].append(r)
    for v, rs in vols.items():
        y, _, tome = v.partition("-")[2].partition("/")
        lo, hi = {"I": (f"{y}-01-01", f"{y}-06-30"), "II": (f"{y}-07-01", f"{y}-12-31")}.get(tome, (f"{y}-01-01", f"{y}-12-31"))
        rs.sort(key=lambda r: int(re.search(r"\d+", r["key"].rpartition("/")[2]).group(0)))
        ok = [r for r in rs if of(r) and lo <= of(r) <= hi]
        ends, at, back = [], [], {}                      # the longest run of days that never goes back
        for i, r in enumerate(ok):
            j = bisect.bisect_right(ends, of(r))
            back[i] = at[j - 1] if j else None
            ends[j:j + 1], at[j:j + 1] = [of(r)], [i]
        keep, i = set(), at[-1] if at else None
        while i is not None:
            keep.add(ok[i]["key"])
            i = back[i]
        for r in rs:
            if r["key"] not in keep and not (r.get("_d") and lo <= r["date"][:10] <= hi):      # a span is the heading's own
                r["date"], r["sure"] = "", (r["sure"] + " date").strip()
    return out


def others(ppl):
    return in_order(aapd(ppl) + ddf(ppl))


NO_PERSON = re.compile(r"\b(?:Augmented|United States|United Kingdom|International Development|Intelligence|All|Certain|Soviet Union|Chancellor|S/P|Secretary|East|Director|Attorney General|"
                       r"Counter-?\s?[Ii]nsurgency|Cooperation|Development|Undersecretary|Vice President|U\.S\.|Israel|Unknown|Assistant|Europe|Africa|Affairs|State|Planning|Security|Chief|Government)\b|^Jr\.")


def clean(r):
    """No token that is not one: an office's words taken for a name, "the" alone."""
    for c in ("by", "to", "parties"):
        out = []
        for tok in filter(None, r[c].split("; ")):
            n, s_, k = tok.split("|")
            n = re.sub(r"^(?:The |M\. |Sr\. )(?=[A-Z]\w+ ?)", "", n) if not k else n
            if not k and NO_PERSON.search(n) or n in ("the", "the file", "") or k == "@" and re.search(r"\bto the\b.*\bto\b|not declassified", n):
                r["sure"] = " ".join(dict.fromkeys(r["sure"].split() + [c]))
                continue
            out.append(f"{n}|{s_}|{k}")
        if c == "parties" and len([x for x in out if not x.endswith(("|+", "|@"))]) > 1:      # the place of the talk
            out = [x for x in out if not re.match(r"the (?:Department of State|White House)\|", x)]
        if c == "parties" and len([x for x in out if not x.endswith("|+")]) < 2:
            out = []
        r[c] = "; ".join(out)
    return r


def write(rows, ppl):
    for r in rows:
        clean(r)
    whose = collections.defaultdict(collections.Counter)         # a surname only one person of these volumes bears
    for r in rows:
        for c in ("by", "to", "parties"):
            r[c] = "; ".join(surnames(tok) for tok in r[c].split("; "))
            for tok in filter(None, r[c].split("; ")):
                n, s_, k = tok.split("|")
                if k not in ("", "@", "+"):
                    whose[s_.replace("- ", "-")][tok] += 1
    for r in rows:
        for c in ("by", "to", "parties"):
            out = []
            for tok in filter(None, r[c].split("; ")):
                n, s_, k = tok.replace("- ", "-").split("|")
                w = whose.get(s_) or {}
                out.append(next(iter(w)) if not k and n == s_ and len(w) == 1 and (ppl.one(s_) or r["key"][0] == "f" and sum(w.values()) >= 60) else f"{n}|{s_}|{k}")
            if len(set(out)) == len(out):
                r[c] = "; ".join(out)
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, quotechar=None, escapechar="\\")
        w.writerow(COLS)
        for r in rows:
            w.writerow([re.sub(r"[\t\n\\]", " ", r[c]) for c in COLS])


if __name__ == "__main__":
    main()
