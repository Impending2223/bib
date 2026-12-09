"""The italic phrases with characters and no name dot in the calendar's lines, sorted by script into titles and names
(queue item 4; the owner, Nov. 29, 2026: "The place, time-of-day, transliterated names, and the like should be done by
script"; "Do everything by script that can be done by script. Then do the rest by hand."; owner-rulings 92, 93). A
title stays in italics (*Hongqi* 红旗); a transliterated name goes to roman, quoted, its characters after it ("Aijian"
艾坚), as the dotted ones are shown (tools/bib/cjk.py, STYLE 2a, 2b; owner-rulings 77). The evidence is the tree's own;
nothing is read from a page or from memory.

    python3 -I tools/cjk/italic_names.py             the counts; the patch and the hand list written
    python3 -I tools/cjk/italic_names.py --dry       the counts alone
    --list                                           every phrase, its verdict and its evidence, tab-separated
    --patch P --hand T                               other paths (relative to the tree)

Writes inbox/2026-12-08-cjk-names-script.yaml (an `edit` an entry, `base:` its rev, `kind: reword`) and
notes/cjk/names-hand-2026-12-08.tsv (the phrases the evidence does not settle, for a reader by hand). Merges nothing.

STYLE
1. The phrase. In an entry's `c`: an italic phrase (`*...*`, its possessive aside), a space, and a run of characters
   (cjk.CJK_RUN), or the run in parentheses ("*Yuejin* (跃进号; ..."). Not a phrase: a run holding the name dot (·;
   cjk.py, STYLE 2b shows those in roman already); a run after a closing quotation mark ('*Qianxian*" 《批判...》':
   the characters gloss the quoted article, not the italic words); characters inside the italics ("*Selected Works
   of Mao Zedong 毛泽东*": they gloss a name in the title).
2. Kept in italics by its form alone, before any evidence is weighed:
   - `marks`: the run opens with a book's marks, 《》 or 〈〉 ("*Hongqi* 《红旗》"): a title.
   - `term`: the words begin in lower case (*ci* 词, *weiqi* 围棋, *longju* 陇剧): a foreign word for a kind of thing,
     which the house style keeps in italics; a name is capitalized.
   - `ship`: the run ends in 号 or 號 (*Yuejin* 跃进号), or a word for a vessel or for going aboard (SHIP_WORDS)
     stands within the four words before the phrase ("boards the *Jiangping* 江平"; not "board", which is an
     editorial board as often): a ship's name, which the house style keeps in italics, neither a person nor a place.
   - `paper`: the phrase names itself a newspaper or a bulletin: its run ends in 报 or 報 (*Yunnan ribao* 云南日报,
     *Tiyu bao* 体育报, *Qingkuang jianbao* 情况简报), or, from Dec. 8, 2026, in the word for a periodical's kind
     (周刊, 月刊, 杂志, 通讯, 评论, 新闻: *Progress* 进步周刊, *Yangzijiang pinglun* 揚子江評論, *Pyongyang Sinmun*
     平壤新闻), or its last word is a word for a newspaper in another tongue (PAPER_WORDS: *Shimbun*, *Sinmun*,
     *gazeta*, *Daily*): a title. Not Pinyin's *bao* alone, which is 保 and 宝 as well as
     报 ("Zhanbao" 占保, a man). A person's or a place's name does not end in 报; a newspaper's office or company
     (人民日报社, 日本电波新闻社) goes by the paper's name, in italics, as the italic-names pass of Nov. 28 kept it.
3. The line's own evidence (local), read first:
   - for a title, `work noun`: a noun or verb for a work (WORK_NOUNS) among the two words just before the phrase or
     the word just after its run ("the paper *Kuaibao* 快报", "the *Hongqi* 红旗 editorial", "prints *Tiyu bao*"), or
     an issue after the run (", no. 1", " of Jan. 5", a year). Not a noun before "by": "an article by *Shanxia
     Longsan* 山下龙三" names the work's maker. The words set off by a comma after the run (up to the next comma,
     stop or semicolon; not after "of", "for" and the like) holding a work noun count the same ("*Eryue* 二月, the
     film").
   - for a name, `name tag`: the entry carries `name:<key>` for a person whose name the words fold to (store.fold),
     whose key they are, or whose characters are the run. `role`: the words set off after the run hold a word for a
     person's office or kin and no work noun (ROLE_WORDS: "*Aijian* 艾坚, the Soviet chargé", "*Huhong* 胡洪,
     governor of Siem Reap"). `met`: a verb of meeting stands just before the phrase (MEET_WORDS, cjk.FUNC's verbs
     of meeting and their kind: "receives *Deliben* 德里本"), or a word for an office (ROLE_WORDS, "member"), or "led
     by", "headed by" ("its deputy leader *Kudexi* 库德西", "the troupe led by *Suma'eryue* 苏玛尔约"); from Dec. 8,
     2026, a person's title just before it (HONORIFICS: "Dr. *Baqijin* 巴齐金"), or a word for an office set off by a
     comma just before it ("and commercial counselor, *Weihaxi* 韦哈西"): a person. WORK_NOUNS took the words for
     a periodical's kind the same day (weekly, monthly, quarterly, review, gazette: "the weekly *Yugantar*").
4. The tree's evidence (wide), read where the line gives none or both:
   - for a title, `card`: the run is a card's `script` or its main title (before "：" or ":"); or the words, folded,
     are a card's title, its main title, or an article card's `journal` (works.Catalogue); the run's first word
     too, where the same title follows it in its marks ("蒋介石言论集 《蒋介石言论集》"). `book marks elsewhere`:
     the run (or that first word) stands inside 《》 or 〈〉 somewhere in the tree (any list's entry, any of its text
     fields; a card's `script`, `title`, `n` or `c`). `cited`: a calendar note cites the italic words as a work
     ("*Renmin ribao*, Jan. 5, 1966", "*Hongqi*, no. 3", a volume, a year, an issue after them). `roman title
     elsewhere`: another line gives the words in roman with the run, as a work (a work noun or an issue beside them:
     "the General Office's Qingkuang jianbao 情况简报 no. 173").
   - for a name, `person`: the run is a person's characters as the Names lines find them (cjk._name_chars: the name
     entries' subject lines and the register, sources/people.yaml), or the words, folded, are a register person's
     name (where his characters, if recorded, are the run). `place`: the words, folded, are a gazetteer place's name
     (sources/places.yaml, its leading "the" aside), or the run is a place's characters in the map of China's
     gazetteer (sources/china/places.json, counties.json; the unit's word, 市 县 省 区 and the like, aside). `roman
     elsewhere`: another calendar line gives the same run after the same words, folded, in roman and not as a work
     (cjk.split's pairs, a possessive before the words aside; a quoted reading, '"Aijian" 艾坚', where it has the
     reading's form, cjk.READING or READING_DOT): the calendar names it elsewhere as a person, a place or a body.
5. The sort, in order. Kept by its form (2): a title (marks, paper) or kept in italics (term, ship). Local evidence
   for a title and none local for a name: a title (a work noun beside the phrase outweighs the tree: a film named
   for a man). Local evidence for a name and none for a title, local or wide: a name. Otherwise all the evidence
   together: a title's and no name's, a title; a name's and no title's, a name. Where there is none at all: the same
   words, folded, sorted by their own evidence in other lines, and every such line the same way (a title, a ship or
   a name), sort it so (`same words`). The rest, unsettled (evidence both ways, or none): the hand list.
6. The change, for a name: the italic marks go. A person of the People's Republic (the register's `polity: prc`)
   takes plain roman before his characters ("Li Weibin 李维斌"); a place, plain roman ("Xiyang 昔阳"); a body, the
   form the calendar gives it elsewhere (quoted where every roman form found is quoted, else plain); every other
   person, a person found by his office or by a verb of meeting among them (his polity is not known), the quoted
   reading ('"Aijian" 艾坚'; owner-rulings 77: a person outside the People's Republic is not written in Pinyin as
   his own name; of the 182 names of Nov. 28, 179 were so). A later bare mention of the same words in italics in the
   same line, with no characters after it, goes to plain roman, as the italic-names pass of Nov. 28 did ("Mingzi,
   six weeks in China"). Nothing else in the line changes; the cut marks stay after their words (cuts.py, STYLE 1,
   6).
7. The op: `edit: {id, base, kind: reword, set: {c}}`, one an entry, `base` the entry's rev (store.rev), `c` its
   stored form with its cut marks (cuts.insert). Only the marks around a name change, so no number, date or tagged
   name changes (cuts.py, STYLE 11: R22).
8. The hand list: tab-separated, a row a phrase: the entry, the phrase, its characters, the evidence ("title: ... |
   name: ...", each kind with what it found; "none").
"""
import argparse
import collections
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))

from bib import cjk, cuts, store  # noqa: E402

# the second run, Dec. 8, 2026 (the first, Nov. 29: notes/cjk/names-script-2026-11-29.md, no edits)
PATCH = "inbox/2026-12-08-cjk-names-script.yaml"
HAND = "notes/cjk/names-hand-2026-12-08.tsv"

# STYLE 1: the italic phrase, its possessive, a space, the run (or the run in parentheses)
PHRASE = re.compile(rf"\*(?P<words>[^*\n]+)\*(?P<poss>['’]s)? (?P<open>\()?(?P<run>{cjk.CJK_RUN})")
HAN = re.compile(f"[{cjk.CH}]")
MARKS = "《〈"

# STYLE 2
SHIP_WORDS = {"ship", "ships", "liner", "steamer", "freighter", "vessel", "tanker", "boat", "cruiser", "destroyer",
              "frigate", "icebreaker", "aboard", "boards", "boarded", "sails", "sailed"}
# STYLE 2: a newspaper by its own name
# Dec. 8, 2026: a periodical by the word for its kind (周刊 weekly, 月刊 monthly, 杂志 magazine, 通讯 newsletter, 评论 review,
# 新闻 news) ends no person's or place's name either
PAPER_RUN = re.compile(r"(?:[报報]|周刊|週刊|月刊|杂志|雜誌|通讯|通訊|评论|評論|新闻|新聞)$")
PAPER_WORDS = {"shimbun", "shinbun", "sinmun", "gazeta", "daily"}     # not Pinyin's bao: 报, but 保 and 宝 too ("Zhanbao" 占保)

# STYLE 3
WORK_NOUNS = {"paper", "papers", "newspaper", "daily", "journal", "magazine", "periodical", "bulletin", "editorial",
              "editorials", "article", "articles", "commentary", "column", "issue", "issues", "film", "films", "opera",
              "operas", "play", "plays", "drama", "book", "books", "novel", "poem", "poems", "essay", "essays", "song",
              "ballet", "volume", "volumes", "tabloid", "supplement", "edition", "masthead", "mastheads",
              "compilation", "piece", "pieces", "front-page", "headline", "reprints", "reprint", "publishes",
              "published", "prints", "printed", "carries", "carried",
              "weekly", "weeklies", "monthly", "quarterly", "review", "gazette"}      # the last line Dec. 8, 2026
# STYLE 3: a person's office or kin, in the words set off after the run; a verb of meeting just before the phrase
ROLE_WORDS = {"ambassador", "ambassadors", "charge", "chargé", "counsellor", "counselor", "attaché", "attache",
              "consul", "consul-general", "minister", "vice-minister", "secretary", "secretary-general", "chairman",
              "vice-chairman", "chairwoman", "president", "vice-president", "premier", "governor", "mayor", "general",
              "colonel", "admiral", "commander", "envoy", "delegate", "head", "deputy", "director", "director-general",
              "leader", "professor", "writer", "poet", "painter", "artist", "journalist", "correspondent", "wife",
              "husband", "son", "daughter", "widow", "king", "queen", "prince", "princess", "senator", "deputies"}
MEET_WORDS = {"receives", "received", "meets", "met", "greets", "welcomes", "thanks", "congratulates", "invites",
              "accompanies", "cables", "telegraphs", "farewells", "hosts", "entertains", "banquets", "fetes", "awaits"}
# STYLE 3 (Dec. 8, 2026): a person's title just before the phrase ("Dr. *Baqijin* 巴齐金")
HONORIFICS = {"Dr", "Mr", "Mrs", "Ms", "Mme", "Mlle", "Prof", "Gen", "Col", "Lt", "Maj", "Capt", "Adm", "Sgt", "Rev",
              "Sen", "Gov", "Rep", "Amb"}
MONTH = r"(?:Jan|Feb|Mar|Apr|May|June|July|Aug|Sept|Oct|Nov|Dec)\.?"
ISSUE = re.compile(rf"^,? (?:no\.|nos\.|vol\.|issue|of {MONTH} \d|{MONTH} \d|\d{{4}}\b)")
CITED = re.compile(rf"\*(?P<w>[^*\n]+)\*,? (?:{MONTH} \d|no\. ?\d|nos\. ?\d|vol\. ?\w|issue|\(?\d{{4}}\b)")
UNIT_WORD = re.compile(r"(?:特别市|自治州|自治县|自治区|地区|市|县|縣|省|区|區|镇|鎮)$")


def fold(text):
    return store.fold(text or "")


# ---------------------------------------------------------------- the phrases (STYLE 1)

class Phrase:
    __slots__ = ("id", "start", "end", "words", "run", "poss", "line")

    def __init__(self, eid, line, start, words, run, poss=""):
        self.id, self.line, self.start = eid, line, start
        self.end = start + len(words) + 2            # the italics, their marks with them
        self.words, self.run, self.poss = words, run, poss

    def __repr__(self):
        return f"Phrase({self.id}, *{self.words}* {self.run})"


def phrases(eid, line):
    """The phrases of one line (STYLE 1)."""
    out = []
    for m in PHRASE.finditer(line or ""):
        if "·" in m.group("run") or HAN.search(m.group("words")):
            continue
        out.append(Phrase(eid, line, m.start(), m.group("words"), m.group("run"), m.group("poss") or ""))
    return out


def runs(run):
    """The forms of a run a card or a book's marks are looked up by: the run, and its first word where a second
    follows (the same title again in its marks: "蒋介石言论集 《蒋介石言论集》"), its marks aside."""
    words = [w.strip("《》〈〉") for w in run.split(" ")]
    return list(dict.fromkeys([run] + [w for w in words[:1] if w and len(words) > 1]))


def work_noun(line, start, end, run):
    """A word for a work among the two words just before `start` or the word just after the run that follows `end`,
    or an issue after the run (STYLE 3); None."""
    before = re.findall(r"[A-Za-z-]+", line[max(0, start - 40):start])[-2:]
    if not before or before[-1].lower() != "by":     # "an article by *Shanxia Longsan* 山下龙三": the work's maker
        for w in reversed(before):
            if w.lower() in WORK_NOUNS:
                return w
    at = line.find(run, end)
    after = line[at + len(run):at + len(run) + 40] if at >= 0 else ""
    m = ISSUE.match(after)
    if m:
        return m.group(0).strip(", ")
    nxt = re.match(r"^(?:['’]s)? ([A-Za-z-]+)", after)
    if nxt and nxt.group(1).lower() in WORK_NOUNS:
        return nxt.group(1)
    return None


def apposition(p):
    """('title', word) or ('name', word): what the words set off by a comma after the run say the phrase is (STYLE
    3): a work noun among them ("*Eryue* 二月, the film"), else a word for a person's office or kin ("*Aijian* 艾坚,
    the Soviet chargé"); None. Only the words up to the next comma, stop or semicolon, and none after "of" and the
    like ("the organ of the ambassador": the ambassador is not the phrase)."""
    at = p.line.find(p.run, p.end)
    m = re.match(r"^(?:['’]s)?, ([^,.;:()]{1,80})", p.line[at + len(p.run):]) if at >= 0 else None
    if not m:
        return None
    words = re.findall(r"[^\W\d_]+(?:-[^\W\d_]+)*", re.split(r"\b(?:of|for|to|from|at|in|on|with)\b", m.group(1))[0])
    for w in words:
        if w.lower() in WORK_NOUNS:
            return ("title", w)
    for w in words:
        if w.lower() in ROLE_WORDS:
            return ("name", w)
    return None


def meeting(p):
    """A verb of meeting just before the phrase ("receives *Aijian* 艾坚"), its object a person (cjk.FUNC's verbs of
    meeting); or a word for his office just before it ("its deputy leader *Kudexi* 库德西", "its member *Wu Lun
    Ang*"), or "led by", "headed by"; or a person's title, "Dr. ", or an office and a comma, "counselor, " (STYLE 3)."""
    before = p.line[max(0, p.start - 40):p.start]
    h = re.search(r"\b([A-Z][a-z]{1,3})\. $", before)
    if h and h.group(1) in HONORIFICS:                 # "Dr. *Baqijin*" (Dec. 8, 2026)
        return h.group(0).strip()
    c = re.search(r"([^\W\d_]+(?:-[^\W\d_]+)*), $", before)
    if c and c.group(1).lower() in ROLE_WORDS:          # "and commercial counselor, *Weihaxi*" (Dec. 8, 2026)
        return c.group(1)
    m = re.search(r"(?:(\w+) )?([^\W\d_]+(?:-[^\W\d_]+)*) $", before)
    if not m:
        return None
    w, prev = m.group(2).lower(), (m.group(1) or "").lower()
    if w in MEET_WORDS or w in ROLE_WORDS or w in ("member", "members") or w == "by" and prev in ("led", "headed"):
        return f"{m.group(1)} {m.group(2)}" if w == "by" else m.group(2)
    return None


def ship(p):
    if p.run[-1] in "号號":
        return f"the run ends in {p.run[-1]}"
    for w in re.findall(r"[A-Za-z-]+", p.line[max(0, p.start - 60):p.start])[-4:]:
        if w.lower() in SHIP_WORDS:
            return f"'{w}' before it"
    return None


# ---------------------------------------------------------------- the evidence (STYLE 3, 4)

class Tree:
    """The tables the wide evidence is read from: built from the series (from_series), or by a test."""

    def __init__(self):
        self.card_script = {}        # characters: card id
        self.card_title = {}         # folded title, main title, journal: card id
        self.book = set()            # what the tree prints inside 《》 or 〈〉
        self.cited = {}              # folded italic words: the note's words citing them as a work
        self.roman = collections.defaultdict(set)         # (run, folded words): {roman label} not as a work
        self.roman_title = collections.defaultdict(set)   # (run, folded words): {roman label} as a work
        self.person_chars = collections.defaultdict(set)  # characters: {person key}
        self.person_name = collections.defaultdict(set)   # folded name: {person key}
        self.person = {}             # key: {name, chars, polity}
        self.place_name = {}         # folded name: place key
        self.place_chars = {}        # characters, the unit's word aside: place key

    # building
    def add_book(self, text):
        for m in re.finditer(r"《([^》\n]+)》|〈([^〉\n]+)〉", text or ""):
            self.book.add((m.group(1) or m.group(2)).strip())

    def add_line(self, line):
        """A calendar line's roman words and their runs (STYLE 4: roman elsewhere, roman title elsewhere)."""
        if not line or not cjk.HAS.search(line):
            return
        pos = 0
        for lab, run in cjk.split(line)[1]:
            if not lab or lab[0] in "*\"“'‘" or HAN.search(lab):
                continue
            words = re.sub(r"^.*['’]s ", "", lab)        # "the General Office's Qingkuang jianbao": its words
            at = line.find(f"{lab} {run}", pos)
            if at < 0:
                continue
            pos = at
            key = (run, fold(words))
            noun = work_noun(line, at, at + len(lab), run)
            (self.roman_title if noun else self.roman)[key].add(lab)
        for m in re.finditer(rf"([\"“][^\"“”\n]{{1,60}}[\"”]) ({cjk.CJK_RUN})", line):
            if cjk.READING.match(m.group(1)) or cjk.READING_DOT.match(m.group(1)):
                self.roman[(m.group(2), fold(m.group(1)))].add(m.group(1))

    def add_note(self, note):
        for m in CITED.finditer(note or ""):
            if not HAN.search(m.group("w")):
                self.cited.setdefault(fold(m.group("w")), m.group(0))

    @classmethod
    def from_series(cls, series, root=None):
        root = root or series.root
        t = cls()
        for cid, c in series.works.cards.items():
            sc = str(c.get("script") or "")
            if sc:
                t.card_script.setdefault(sc, cid)
                t.card_script.setdefault(re.split(r"[：:]", sc)[0].strip(), cid)
            ti = str(c.get("title") or "")
            if ti:
                t.card_title.setdefault(fold(ti), cid)
                t.card_title.setdefault(fold(ti.split(": ")[0]), cid)
            if c.get("journal"):
                t.card_title.setdefault(fold(str(c["journal"])), cid)
            for k in ("script", "title", "n", "c"):
                t.add_book(str(c.get(k) or ""))
        for lst in series.lists.values():
            for _, e in lst.entries():
                for v in e.values():
                    if isinstance(v, str):
                        t.add_book(v)
                if lst.kind == "calendar":
                    t.add_line(e.get("c") if isinstance(e.get("c"), str) else "")
                    t.add_note(e.get("n") if isinstance(e.get("n"), str) else "")
        from bib import lives
        for k, r in lives.register().items():
            if isinstance(r, dict):
                t.person[k] = {"name": r.get("name"), "chars": r.get("chars"), "polity": r.get("polity")}
                if r.get("name"):
                    t.person_name[fold(str(r["name"]))].add(k)
        for k, ch in cjk._name_chars(series).items():
            t.person_chars[ch].add(k)
            r = t.person.setdefault(k, {"name": None, "chars": None, "polity": None})
            r["chars"] = r.get("chars") or ch
        for p in store.load_yaml(os.path.join(root, "sources", "places.yaml")) or []:
            for nm in [p.get("name")] + list(p.get("names") or []):
                if nm:
                    t.place_name.setdefault(fold(re.sub(r"^the ", "", str(nm))), p["key"])
        for fn, key, rows in (("places.json", "key", "places"), ("counties.json", "id", "counties")):
            fp = os.path.join(root, "sources", "china", fn)
            if os.path.exists(fp):
                for r in json.load(open(fp, encoding="utf-8")).get(rows) or []:
                    if r.get("zh"):
                        t.place_chars.setdefault(UNIT_WORD.sub("", r["zh"]) or r["zh"], r[key])
        return t

    # reading
    def person_tag(self, p, tags):
        """[(kind, text, key)]: the entry's name: tags for the person the phrase is (STYLE 3)."""
        out, fw = [], fold(p.words)
        for tg in tags or ():
            tg = str(tg)
            if not tg.startswith("name:"):
                continue
            k = tg[5:]
            r = self.person.get(k) or {}
            if fold(re.sub(r"-\d+$", "", k).replace("-", " ")) == fw or fold(str(r.get("name") or "")) == fw \
                    or (r.get("chars") and r["chars"] == p.run):
                out.append(("name tag", f"name tag name:{k}", k))
        return out

    def title_wide(self, p):
        ev, fw = [], fold(p.words)
        forms = runs(p.run)
        sc = next((x for x in forms if x in self.card_script), None)
        if sc:
            ev.append(f"card {self.card_script[sc]} (its characters)")
        if fw in self.card_title:
            ev.append(f"card {self.card_title[fw]} (its title)")
        bk = next((x for x in forms if x in self.book), None)
        if bk:
            ev.append(f"book marks elsewhere 《{bk}》")
        if fw in self.cited:
            ev.append(f"cited '{self.cited[fw]}'")
        for lab in sorted(self.roman_title.get((p.run, fw), ())):
            ev.append(f"roman title elsewhere '{lab} {p.run}'")
        return ev

    def name_wide(self, p):
        ev, fw = [], fold(p.words)
        for k in sorted(self.person_chars.get(p.run, ())):
            ev.append(("person", f"person {k} (his characters)", k))
        for k in sorted(self.person_name.get(fw, ())):
            ch = self.person[k].get("chars")
            if (not ch or ch == p.run) and k not in self.person_chars.get(p.run, ()):
                ev.append(("person", f"person {k} (his name)", k))
        if fw in self.place_name:
            ev.append(("place", f"place {self.place_name[fw]} (its name)", self.place_name[fw]))
        bare = UNIT_WORD.sub("", p.run) or p.run
        k = self.place_chars.get(p.run) or self.place_chars.get(bare)
        if k:
            ev.append(("place", f"place {k} (its characters)", k))
        for lab in sorted(self.roman.get((p.run, fw), ())):
            ev.append(("roman elsewhere", f"roman elsewhere '{lab} {p.run}'", lab))
        return ev


# ---------------------------------------------------------------- the sort (STYLE 5)

class Verdict:
    __slots__ = ("kind", "why", "title", "name", "form")

    def __init__(self, kind, why="", title=(), name=(), form=None):
        self.kind, self.why, self.title, self.name, self.form = kind, why, list(title), list(name), form

    def evidence(self):
        t = "; ".join(self.title)
        n = "; ".join(x[1] for x in self.name)
        return " | ".join(([f"title: {t}"] if t else []) + ([f"name: {n}"] if n else [])) or "none"


def judge(p, tags, tree):
    """The phrase's verdict from its form, its line and the tree (STYLE 2-5), the `same words` step aside."""
    if p.run[0] in MARKS:
        return Verdict("title", "marks", ["the run in book marks"])
    if p.words[:1].islower():
        return Verdict("term", "lower case")
    last = fold(p.words).split()[-1:]
    if PAPER_RUN.search(p.run) or last and last[0] in PAPER_WORDS:
        return Verdict("title", "paper", [f"a newspaper by its name ({p.words} {p.run})"])
    s = ship(p)
    if s:
        return Verdict("ship", "ship", [s])
    noun = work_noun(p.line, p.start, p.end, p.run)
    lt = [f"work noun '{noun}'"] if noun else []
    ln = tree.person_tag(p, tags)
    ap = apposition(p)
    if ap and ap[0] == "title" and not lt:
        lt.append(f"work noun '{ap[1]}' after it")
    elif ap and ap[0] == "name":
        ln.append(("role", f"role '{ap[1]}' after it", None))
    mv = meeting(p)
    if mv:
        ln.append(("met", f"'{mv}' before it", None))
    wt, wn = tree.title_wide(p), tree.name_wide(p)
    if lt and not ln:
        return Verdict("title", "work noun", lt + wt, wn)
    if ln and not lt and not wt:
        return Verdict("name", ln[0][0], [], ln + wn, form(ln + wn, tree))
    t, n = lt + wt, ln + wn
    if t and not n:
        return Verdict("title", t[0].split(" ")[0], t, n)
    if n and not t:
        return Verdict("name", n[0][0], t, n, form(n, tree))
    return Verdict("unsettled", "both" if t else "none", t, n)


def form(name_ev, tree):
    """'plain' or 'quoted' (STYLE 6)."""
    for kind, _, key in name_ev:
        if kind in ("person", "name tag"):
            return "plain" if (tree.person.get(key) or {}).get("polity") == "prc" else "quoted"
    if any(kind in ("role", "met", "same words") for kind, _, _ in name_ev):
        return "quoted"
    if any(kind == "place" for kind, _, _ in name_ev):
        return "plain"
    labs = [key for kind, _, key in name_ev if kind == "roman elsewhere"]
    return "quoted" if labs and all(x[:1] in "\"“" for x in labs) else "plain"


def same_words(rows):
    """STYLE 5, the last step: a phrase with no evidence takes the sort of its words' other lines, where all agree."""
    by = collections.defaultdict(list)
    for e, p, v in rows:
        if v.kind in ("title", "ship", "name") and v.why not in ("marks", "paper", "same words"):
            by[fold(p.words)].append((e["id"], v))
    out = []
    for e, p, v in rows:
        got = by.get(fold(p.words), [])
        kinds = {x.kind for _, x in got}
        if v.kind == "unsettled" and v.why == "none" and len(kinds) == 1:
            k = kinds.pop()
            eid, model = got[0]
            ev = [f"same words a {k} in {eid}"]
            if k == "name":
                v = Verdict("name", "same words", [], [("same words", ev[0], None)] + model.name, model.form)
            else:
                v = Verdict(k, "same words", ev)
        out.append((e, p, v))
    return out


# ---------------------------------------------------------------- the change (STYLE 6, 7)

def changes(line, names):
    """[(start, end, new)]: each name's italics, and the later bare mentions of its words in italics."""
    out = []
    for p, f in names:
        out.append((p.start, p.end, f'"{p.words}"' if f == "quoted" else p.words))
        for m in re.finditer(r"\*" + re.escape(p.words) + r"\*", line):
            if m.start() > p.start and not HAN.search(line[m.end():m.end() + 4]):
                out.append((m.start(), m.end(), p.words))
    merged = []
    for c in sorted(set(out)):
        if not merged or c[0] >= merged[-1][1]:
            merged.append(c)
    return merged


def apply(line, marks, chs):
    """The line and its cut marks ([[place, number]]) with the changes made: each mark shifted by the changes before
    it, so it stays after its words."""
    out, last = [], 0
    for s, e, new in chs:
        out.append(line[last:s] + new)
        last = e
    out.append(line[last:])
    moved = [[place + sum(len(new) - (e - s) for s, e, new in chs if e <= place), num] for place, num in marks or []]
    return "".join(out), moved


def edits(rows):
    """The patch's ops (STYLE 7), one an entry, in the calendar's order."""
    by = collections.OrderedDict()
    for e, p, v in rows:
        if v.kind == "name":
            by.setdefault(e["id"], (e, []))[1].append((p, v.form))
    ops = []
    for eid, (e, names) in by.items():
        line, marks = apply(e["c"], e.get("cuts"), changes(e["c"], names))
        ops.append({"edit": {"id": eid, "base": store.rev(e), "kind": "reword",
                             "set": {"c": cuts.insert(line, marks) if marks else line}}})
    return ops


# ---------------------------------------------------------------- the run

def sort_all(series, tree=None):
    """[(entry, phrase, verdict)] over the calendar, in its order."""
    tree = tree or Tree.from_series(series)
    rows = []
    for _, e in series.lists["cal"].entries():
        c = e.get("c")
        if isinstance(c, str):
            for p in phrases(e["id"], c):
                rows.append((e, p, judge(p, e.get("tags") or [], tree)))
    return same_words(rows)


HEAD = ["The italic phrases with characters in the calendar's lines, sorted into titles and names by script (queue",
        "item 4; owner-rulings 92, 93): tools/cjk/italic_names.py, its STYLE. The phrases it left unsettled:",
        "notes/cjk/names-hand-2026-12-08.tsv; the counts: notes/proposals/script-jobs-4-6.md."]
BY = "the script tools/cjk/italic_names.py (owner-rulings 92, 93), Dec. 8, 2026"


def render_patch(ops, name=None):
    name = name or os.path.splitext(os.path.basename(PATCH))[0]
    head = "".join("# " + h + "\n" for h in HEAD)
    if not ops:
        return head + f"patch: {name}\nby: {BY}\nops: []\n"
    return head + store._emit({"patch": name, "by": BY, "ops": ops}, 0) + "\n"


def render_hand(rows):
    out = ["id\tphrase\tcharacters\tevidence"]
    for e, p, v in rows:
        if v.kind == "unsettled":
            out.append("\t".join([e["id"], f"*{p.words}*", p.run, v.evidence()]))
    return "\n".join(out) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--patch", default=PATCH)
    ap.add_argument("--hand", default=HAND)
    a = ap.parse_args(argv)
    series = store.Series()
    rows = sort_all(series)
    kinds = collections.Counter(v.kind for _, _, v in rows)
    print(f"phrases {len(rows)}: " + ", ".join(f"{k} {n}" for k, n in kinds.most_common()))
    for (k, w), n in sorted(collections.Counter((v.kind, v.why) for _, _, v in rows).items()):
        print(f"  {k:10} {w:24} {n}")
    if a.list:
        for e, p, v in rows:
            print("\t".join([v.kind, e["id"], f"*{p.words}*", p.run, v.why, v.evidence()]))
    if a.dry:
        return rows
    ops = edits(rows)
    with open(os.path.join(series.root, a.patch), "w", encoding="utf-8") as f:
        f.write(render_patch(ops, os.path.splitext(os.path.basename(a.patch))[0]))
    hand = os.path.join(series.root, a.hand)
    os.makedirs(os.path.dirname(hand), exist_ok=True)
    with open(hand, "w", encoding="utf-8") as f:
        f.write(render_hand(rows))
    print(f"edits {len(ops)}")
    return rows


if __name__ == "__main__":
    main()
