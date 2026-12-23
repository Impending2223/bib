"""The calendar lines that name a historian, a reference book or a news digest as the source of a fact, which C27
[10a1] no longer allows: the list a second job mends from. It reads; it changes nothing in lists/.

    python3 tools/names/historians_in_lines.py            writes notes/leftovers/historians-in-lines.tsv

One row a calendar line (`c`), tab-separated, under a header: id, file, writer, work, words, sure. Where a line has
more than one finding they are joined with "; " (writer, work, in step) and " | " (words), and the row is `sure` if any
of them is.

STYLE
 1. Writers judged: the authors of the works the entry cites (its note, its line and its `src` rows), found in the
    line's units by patch-check's own tests (patchcheck._own_names, _named: [names-source], STYLE 21 there). Gloss
    and note are not read; nor words inside quotation marks. A writer is listed only where the sentence gives him as
    its source ("By X,", "X has", "X's account", "X:"): a name alone is nearly always someone in the scene.
 2. Not listed: a writer's first-hand account (a memoir, diary, letters, collected works: by the card's title, by
    FIRSTHAND_CARDS, or a work listed under its author's own name); an article of the time; a sentence that tells a
    book's publication or review.
 3. A participant (a person PARTICIPANT or more calendar entries tag, or one the entry tags) is listed only for a work
    that is not first-hand, only as "By X", "according to X", "X's account" or "(X", and as `unsure`.
 4. Anyone else: `sure`; `unsure` where the book came out within a year of the event (a journalist's book of the
    time). Where the surname alone is one that tagged persons also bear, only "By X", "X's account" and the like count.
 5. Reference books and digests (REFERENCE) are looked for by name in every line. Keesing's and a yearbook are listed
    wherever the line names them; the others only where cited as the source.
 6. `ok:names-source` silences an entry, as it does patch-check.
"""
import collections
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))

from bib import claims, lives, markup, patchcheck, store, works  # noqa: E402

OUT = os.path.join(ROOT, "notes", "leftovers", "historians-in-lines.tsv")
PARTICIPANT = 5

FIRSTHAND = re.compile(
    r"(?i:\b(?:memoirs?|diar(?:y|ies)|journals?|memories|recollections?|recollects|autobiograph\w*|letters|my|"
    r"reflections|witness|huiyi\w*|riji|zishu|koushu|wenji|xuanji|wengao|wenxuan|wenxian|jianghua|selected (?:works|"
    r"writings|papers)|papers of|speeches|oral history|testimony|erinnerungen|mémoires|hồi ký|toàn tập|tuyển tập|"
    r"our years|years with|i remember|as i saw)\b)|(?<!War )(?<!Vol\. )\bI\b(?= [a-z])|回忆|日记|自述|文集|选集|文稿")

# first-hand accounts whose titles do not say so, by card
FIRSTHAND_CARDS = frozenset("w." + x for x in """
    zhisui-private-life-of-chairman white-suite-3505 brezhnev-rabochie-i-dnevnikovye eisenhower-white-house-years
    macmillan-pointing-the-way-1959 li-wang-li-fansi-lu li-lishi-jiang-xuangao-wo moyers-flashbacks
    califano-presidential-nation mccarthy-up-til-now salinger-je-suis-un-americain hunt-give-us-this-day
    zaidao-haojie-zhongde-yi-mu cousins-improbable-triumvirate shadegg-what-happened-to-goldwater
    tuomioja-letter-to-dag-hammarskjold mccarthy-private-faces-public-places
    bahr-zu-meiner-zeit heng-son-of-the-revolution bam-opening-the-trail fokkema-report-from-peking
    dickerson-among-those-present ashmore-mission-to-hanoi seale-seize-the-time semichastny-bespokoynoye-serdtse
    jingxian-shinian-yimeng fengyu-rensheng-lu ling-qing-cong-yanan-dao-lianheguo bingzhang-cong-beida-dao-hafo
    jiang-benlian-gei-gongheguo-lingdaoren shevchenko-breaking-with-moscow li-xuefeng-recalling-the-first-fifty-days
    yao-yilin-baixi-tan yibo-ruogan-zhongda-juece-yu-1991-93 xiong-mao-zedong-zhuxi-dui
    estabrook-journalists-and-policymakers""".split())
# histories by a writer whose name is also a participant's (Howard Jones the historian, not the ambassador)
HISTORIES = frozenset({"w.jones-bay-of-pigs"})

HISTORIANS = ("II.L",)          # Viet.'s works by historian: under the author's name, and no first-hand account
# (what to call it, its card, what the line writes, listed wherever named)
REFERENCE = [
    ("Keesing's", "w.keesings-contemporary-archives", r"\bKeesing(?:['’]s)?(?: \*?Contemporary Archives\*?)?", True),
    ("Yearbook", "", r"\b(?:U\.?N\.? |United Nations |Statesman['’]s )?(?:Year-?[Bb]ook)\b\*?", True),
    ("Facts on File", "", r"\bFacts on File\b\*?", True),
    ("CQ", "", r"\b(?:CQ|Congressional Quarterly)(?: Almanac)?\b\*?", False),
    ("encyclopedia", "", r"\b(?:Encyclop(?:a?e|æ)dia|Who['’]s Who|Biographical Dictionary|Political Handbook)\b\*?",
     False),
]

_WORDS = (r"account|accounts|version|count|counts|figures?|telling|reading|reckoning|phrase|words?|view|judge?ment|"
          r"history|biography|study|reconstruction|chronology|narrative|record|estimate|tally|dating|date|list|"
          r"summary|description|report|book|notes?|transcription|accounting|sketch")
_VERBS = (r"writes?|wrote|has|have|gives?|says|dates?|puts?|calls?|finds?|records?|reports?|notes?|holds?|counts?|"
          r"concludes?|argues?|reads?|judges?|describes?|places?|quotes?|suggests?|doubts?|adds?|terms?|names?|"
          r"estimates?|offers?|reconstructs?|maintains?|contends?|observes?|relates?|recounts?|recalls?|states?|"
          r"believes?|thinks?|shows?|makes?|takes?|sets?|numbers?|lists?|paraphrases?|summarizes?|traces?|treats?|"
          r"questions?|credits?|attributes?|prints?|cites?|sums? up|summari[sz]es?|supposes?|draws")
_AND = r"(?:(?:,| and) [A-Z][\w’'-]+){0,2}(?:['’]s?(?![\w]))?"
_WITH = r"(?:[A-Z][\w-]+(?:['’]s)?(?:,| and) ){0,2}"          # the names before his: "By Teiwes and Sun"
AFTER_VERB = re.compile(rf"^(?:(?:,| and) [A-Z][\w’'-]+){{0,2}}(?:, who)?(?: \([^)]*\))?(?: (?:also|later|himself|herself|alone|"
                        rf"instead|however|, by contrast,))? (?:{_VERBS})\b")
AFTER_NOUN = re.compile(rf"^(?:(?:['’]s)?(?:,| and) [A-Z][\w’'-]+){{0,2}}['’]s?(?: (?:own|later|fuller|\*[^*]+\*))? (?:{_WORDS})\b")
AFTER_END = re.compile(rf"^{_AND}(?: \(\d{{4}}[^)]*\))?(?: \*[^*]+\*)?\s*(?:[,.;:)?!]|$)")
BEFORE_BY = re.compile(r"(?:(?:^|[,;:.(—][\"”]?\s*)(?:[Bb]y|[Pp]er)|(?:^|[;:.(]\s*)(?:In|On|To|For|As|From)|"
                       r"(?:^|[,;(]\s*)(?:as|so|in|after))\s+(?:the )?" + _WITH + "$")
BEFORE_SAYS = re.compile(r"(?:\b[Aa]ccording to|,\s*(?:writes|says|notes|concludes|argues))\s+(?:the )?$")
BEFORE_ANY = re.compile(rf"\b(?:[Bb]y|[Ii]n|[Oo]n)\s+(?:the )?$")
# a participant is cited as a source only in these forms: "Schlesinger says" is what he does
BEFORE_BY_P = re.compile(r"(?:\b[Aa]ccording to|(?:^|[,;:.(—][\"”]?\s*)(?:[Bb]y|[Pp]er))\s+" + _WITH + "$")
BEFORE_BY_START = re.compile(r"(?:^|[;:.(]\s*)[Bb]y\s+" + _WITH + "$")           # "by Granieri they endorse"
OPENS = re.compile(r"(?:^|\()\s*" + _WITH + "$")                                  # "Herring: all day"
NAMESAKE_VERB = re.compile(r"^ (?:writes|notes|concludes|argues|dates)\b")
AS_BEFORE = re.compile(r"\bas\s+$")                                              # "as Chang gives the estimate"
NAMESAKE = 5
_TELLS = r"account|accounts|count|figures?|telling|reading|reckoning|version|transcription"
CHARACTERS = re.compile(r" ?[\u3000-\u9fff]+")
PUBLISHED = re.compile(r"\b(?:publish(?:es|ed)|publication|appears|reviews|reviewed|brings out|is issued|goes on sale)\b")


def cited(unit, start, end, verbs=True):
    """Does the sentence give the name at unit[start:end] as its source?"""
    pre, post = unit[:start], unit[end:]
    if (verbs and AFTER_VERB.match(post)) or AFTER_NOUN.match(post) or BEFORE_SAYS.search(pre):
        return True
    if BEFORE_BY_START.search(pre) or (post.startswith(":") and OPENS.search(pre)):
        return True
    if re.search(r"(?:^|\s)by\s+$", pre) and re.match(r"^\s*[.;]?\s*$", post):     # "May 22 by Whalen."
        return True
    if re.search(r"(?:,[\"”]?\s*|\sand )by\s+$", pre) and re.match(r"^ [a-z]", post):       # ", by Dommen less bound"
        return True
    if BEFORE_BY.search(pre) and AFTER_END.match(post):
        return True
    if BEFORE_ANY.search(pre) and re.match(rf"^{_AND} (?:{_WORDS})\b", post):
        return True
    return pre.endswith("(") and bool(re.match(r"^(?:\)|,? \d|['’]s )", post))


def cited_participant(unit, start, end):
    """The stricter test for a participant: "By X,", "according to X", "X's account", "(X".  """
    pre, post = unit[:start], unit[end:]
    if BEFORE_BY_P.search(pre) and AFTER_END.match(post):
        return True
    if BEFORE_ANY.search(pre) and re.match(rf"^{_AND} (?:{_TELLS})\b", post):
        return True
    return pre.endswith("(") and bool(re.match(r"^(?:\)|, \d)", post))


def quoted(unit, pos):
    """Is the position inside quotation marks?"""
    head = unit[:pos]
    return head.count('"') % 2 == 1 or head.count("“") > head.count("”")


def places(unit, spec):
    """Where the unit names the author, as patchcheck._named counts it."""
    whole, sur, _ = spec
    out = [m.span() for m in whole.finditer(unit)]
    if sur:
        for m in re.finditer(rf"(?<![\w’'-]){re.escape(sur)}(?![\w-])", unit):
            if any(a <= m.start() < b for a, b in out):
                continue
            if patchcheck._named(unit[:m.end() + 2], spec) > patchcheck._named(unit[:m.start()], spec):
                out.append(m.span())
    return sorted(out)


def judge(unit, spans, firsthand, participant, tagged, of_the_time, namesake=False):
    """'sure', 'unsure' or None (not listed) for a writer the unit names at spans (STYLE 2-4)."""
    spans = [s for s in spans if not quoted(unit, s[0])]
    if not spans or firsthand or (PUBLISHED.search(unit) and "*" in unit):
        return None
    if participant or tagged:
        return "unsure" if any(cited_participant(unit, a, b) for a, b in spans) else None
    if namesake:
        source = any(cited(unit, a, b, verbs=False) or NAMESAKE_VERB.match(unit[b:])
                     or (AS_BEFORE.search(unit[:a]) and AFTER_VERB.match(unit[b:])) for a, b in spans)
    else:
        source = any(cited(unit, a, b) for a, b in spans)
    if not source:
        return None
    return "unsure" if of_the_time else "sure"


def reference(unit):
    """[(name, card, 'sure'|'unsure')] of the reference books and digests the unit gives as a source (STYLE 5)."""
    out = []
    for name, card, pattern, always in REFERENCE:
        for m in re.finditer(pattern, unit):
            if quoted(unit, m.start()) or PUBLISHED.search(unit):
                continue
            if always or cited(unit, m.start(), m.end()):
                out.append((name, card, "sure"))
                break
    return out


def cards_cited(e):
    found = re.findall(r"\[\[(w\.[^\]|]+)", (e.get("n") or "") + (e.get("c") or ""))
    for r in (e.get("src") or {}).get("rows") or []:
        m = re.match(r"(?:via )?(w\.[^ :]+)", r)
        if m:
            found.append(m.group(1))
    return list(dict.fromkeys(found))


def own_names(series):
    """[(author, what _named looks for, the words a tag holds)] of each card, kept; authors only."""
    memo = {}

    def get(cid):
        if cid not in memo:
            memo[cid] = [x for x in patchcheck._own_names(series, cid) if x[2] is not None]
        return memo[cid]
    return get


def tag_counts(entries):
    n = collections.Counter()
    for _, e in entries:
        n.update(str(t)[5:] for t in store.as_list(e.get("tags")) if str(t).startswith("name:"))
    return n


def is_participant(spec, what, counts):
    """Do PARTICIPANT or more entries tag him? His key begins with his surname and first name."""
    whole, sur, first = spec
    if sur:
        key = lives.key_of(f"{sur}, {first}")       # as the tags are written: salinger-pierre
    else:
        key = lives.key_of(what)
    return sum(v for k, v in counts.items() if k == key or k.startswith(key + "-")) >= PARTICIPANT


def own_listings(series):
    """The cards some list enters under a subject line: {card: the folded subjects}."""
    out = collections.defaultdict(list)
    for lst in series.lists.values():
        if lst.kind == "calendar":
            continue
        for sec, e in lst.entries():
            if e.get("s") and str(sec.code) not in HISTORIANS:
                for w in store.as_list(e.get("work")):
                    out[w].append(store.fold(str(e["s"])))
    return out


def first_hand(f, cid, sur, subjects):
    if cid in FIRSTHAND_CARDS:
        return True
    text = " ".join(str(f.get(k) or "") for k in ("title", "trans", "script", "c"))
    if FIRSTHAND.search(text.replace("*", "")):
        return True
    s = store.fold(sur)
    return any(x == s or x.startswith(s + " ") for x in subjects.get(cid, ()))


def year(v):
    m = re.match(r"\d{4}", str(v or ""))
    return int(m.group()) if m else None


def find(series):
    entries = list(claims.calendar(series))
    counts, subjects, names = tag_counts(entries), own_listings(series), own_names(series)
    who = {}                                             # (card, author) -> (first-hand, participant)
    surnames = collections.Counter()                     # entries that tag anyone of the surname (a namesake)
    for key, v in counts.items():
        surnames[key.split("-")[0]] += v
    rows = []
    for sec, e in entries:
        c = e.get("c")
        tags = [str(t) for t in store.as_list(e.get("tags"))]
        if not isinstance(c, str) or "ok:names-source" in tags:
            continue
        held = [set(store.fold(t[5:]).split("-")) for t in tags if t.startswith("name:")]
        units = [markup.LINK_RE.sub(lambda m: m.group(1), u) for u in claims.units(c)]
        line = " ".join(units)
        found = []                                       # (writer, card, unit, mark)
        for u in units:
            found += [(name, card, u, mark) for name, card, mark in reference(u)]
        for cid in cards_cited(e):
            for what, spec, words in names(cid):
                if not spec[0].search(line) and not (spec[1] and spec[1] in line):
                    continue
                f = series.works.fields(cid) or {}
                if (cid, what) not in who:
                    who[cid, what] = (first_hand(f, cid, what, subjects),
                                      cid not in HISTORIES and is_participant(spec, what, counts))
                hand, part = who[cid, what]
                then, made = year(e.get("date")), year(f.get("year"))
                near = bool(then and made and abs(made - then) <= 1)
                if near and f.get("kind") in ("article", "periodical"):
                    continue
                other = bool(spec[1]) and surnames[store.fold(what)] >= NAMESAKE and not spec[0].search(line)
                for i, u in enumerate(units):
                    plain = CHARACTERS.sub("", u)          # "Li Xin's 李新 account"
                    mark = judge(plain, places(plain, spec), hand, part, any(words <= t for t in held), near, other)
                    if mark:
                        said = f"{units[i - 1]} {u}" if i and len(u.split()) < 6 else u
                        found.append((what, cid, said, mark))
        if found:
            rows.append(row(e["id"], f"lists/cal/{sec.file}", found))
    return rows


def row(eid, path, found):
    """One row for a line: a writer once a sentence, on the first of his works (a `sure` one first)."""
    best = {}
    for what, cid, unit, mark in sorted(found, key=lambda x: x[3] != "sure"):
        best.setdefault((what, unit), (what, cid, unit, mark))
    got = sorted(best.values(), key=lambda x: (x[2], x[0]))
    pairs = list(dict.fromkeys((w, c) for w, c, _, _ in got))
    clean = lambda s: " ".join(s.split())
    return (eid, path, "; ".join(w for w, _ in pairs), "; ".join(c or "-" for _, c in pairs),
            clean(" | ".join(dict.fromkeys(u for _, _, u, _ in got))),
            "sure" if any(m == "sure" for *_, m in got) else "unsure")


def main():
    rows = find(store.Series())
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("id\tfile\twriter\twork\twords\tsure\n")
        f.writelines("\t".join(r) + "\n" for r in rows)
    n = collections.Counter(r[5] for r in rows)
    print(f"{len(rows)} lines ({n['sure']} sure, {n['unsure']} unsure) -> {os.path.relpath(OUT, ROOT)}")


if __name__ == "__main__":
    main()
