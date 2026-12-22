"""A card for each work the calendar cites through another work: the second step of the queue item "Works cited second-hand,
carded" (the owner, Dec. 19, 2026, rules/owner-words/2026-12.md), after the count (tools/works/second_hand.py) and before
the links (tools/works/second_hand_links.py). It writes cards in works/ and no entry.

    PYTHONPATH=<jieba> python3 tools/works/second_hand_cards.py            a dry run: the counts, and each card
    ... --write      the cards; notes/works/second-hand-cards.tsv, a row a work and its card; notes/works/second-hand-left.tsv
    --quiet          the counts alone

STYLE
1. In: notes/works/second-hand-works.tsv, a row a work; tools/works/second_hand_checked.yaml, what a reading of every row by
   eye put right or found faulty; notes/works/second-hand-english.tsv, the English of titles (our own translation).
2. Every work with a title is carded, whatever else is lacking (the owner, Dec. 21, 2026: "We can't card works without 'an
   English title'?"). A part no cite gives is left out, never guessed. `check` warns of a missing English or missing
   characters [script-card]; a card with no year is tagged lacks:year, one whose author the cites name by the surname alone
   lacks:given-name. Left without a card, each with its reason: a row with no title, a faulty row, a "?" row, an online post,
   and a work that seems to have a card (the row names it, or `twin` finds it).
3. The form. A book: author or editors, title, year (works.py). With no year the fields cannot be rendered, so the card is
   verbatim, "Watters, *Down to Now*", or its editors stand in `paren` ("(Joanne Grant ed.)"). An article: verbatim, the journal by
   the Bluebook's abbreviations (JOURNALS), its characters where the cites give them, the volume before it and the number and date
   after ("20 Mod. China Stud., no. 1 (2013)"; "Look, Aug. 23, 1966"): the cites give the page cited, not the first page, so no
   first page is on the card. Where they give both, the fields hold them (vol, journal, page). A chapter points to its
   collection's card (`in`); one whose collection has no card, or a card the form cannot take a year or a title from, is
   verbatim, "*in* *Collection* (year)". A thesis in roman (works.py STYLE 8). A yearbook, a card a year, as the calendar cites it:
   "*Congressional Quarterly Almanac*, 1967".
4. A Chinese title: pinyin, characters, English in brackets (L7 [775c]; works.py STYLE 10). Pinyin no cite gives is made from the
   characters (zh_cites.pinyin, which needs jieba and pypinyin); so is an author's named in characters alone. Characters are the
   cites' only: a guess in the English file's note column is never read.
5. Place and publisher go in their fields (works.py STYLE 11); a chapter's are on it where its collection's card gives none.
6. A second run changes nothing. notes/works/second-hand-cards.tsv says which card is whose; a card it names is touched only to
   take an English title that has come since, and only where the card is still as this script wrote it or merely lacks
   `trans`.
"""
import argparse
import collections
import csv
import os
import re
import sys
import tempfile

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(REPO, "tools"))
sys.path.insert(0, HERE)

from bib import works as W  # noqa: E402
import second_hand as S  # noqa: E402

NOTES = os.path.join("notes", "works")
WORK = S.WORK
TAG = "source:second-hand"

# ------------------------------------------------------------------------------------------------- journals

# The Bluebook's abbreviations (T13), as the cards write them; a name not here is given as the cites have it.
JOURNALS = {
    "Air Force Magazine": "Air Force Mag.", "American Heritage": "Am. Heritage",
    "American Journal of Chinese Studies": "Am. J. Chinese Stud.", "American Journal of Sociology": "Am. J. Socio.",
    "Archives of Asian Art": "Archives Asian Art", "Armed Forces and Society": "Armed Forces & Soc'y",
    "Australian Journal of Chinese Affairs": "Austl. J. Chinese Affs.", "China Journal": "China J.", "China Quarterly": "China Q.",
    "Christianity and Crisis": "Christianity & Crisis",
    "Cold War International History Project Bulletin": "Cold War Int'l Hist. Project Bull.",
    "Columbia Journalism Review": "Colum. Journalism Rev.", "Dental Management": "Dental Mgmt.",
    "Diplomatic History": "Diplomatic Hist.", "Eastern Horizon": "E. Horizon", "Far Eastern Affairs": "Far E. Affs.",
    "Foreign Aff.": "Foreign Affs.", "Georgia Historical Quarterly": "Ga. Hist. Q.", "Harper's Magazine": "Harper's Mag.",
    "Harvard Magazine": "Harv. Mag.", "Journal of American History": "J. Am. Hist.",
    "Journal of Cold War Studies": "J. Cold War Stud.", "J. Strategic Stud.": "J. Strategic Stud.",
    "Modern China Studies": "Mod. China Stud.", "National Geographic": "Nat'l Geographic", "National Review": "Nat'l Rev.",
    "Nation's Business": "Nation's Bus.", "New York Review of Books": "N.Y. Rev. Books", "Public Culture": "Pub. Culture",
    "Reader's Digest": "Reader's Dig.", "Ripon Forum": "Ripon F.", "SHAFR Newsletter": "SHAFR Newsl.",
    "Social Security Bulletin": "Soc. Sec. Bull.", "Studies in Intelligence": "Stud. Intel.", "Texas Observer": "Tex. Observer",
    "I. F. Stone's Bi-Weekly": "I.F. Stone's Bi-Weekly", "I. F. Stone's Weekly": "I.F. Stone's Weekly",
}


# Journals whose number after the name is an issue's, counted within the year ("Kommunist 4 (1968)"), not a volume's.
BY_NUMBER = {"Kommunist", "Mirovaia Ekonomika i Mezhdunarodnye Otnosheniia", "Narody Azii i Afriki", "Aziia i Afrika Segodnia",
             "Shijie Zhishi", "Advance Notice"}


def journal(name):
    name = re.sub(r"^The (?=[A-Z])", "", name.strip())
    return JOURNALS.get(name, name)


MONTHS = {"jan": "Jan.", "feb": "Feb.", "mar": "Mar.", "apr": "Apr.", "may": "May", "jun": "June", "jul": "July", "aug": "Aug.",
          "sep": "Sept.", "oct": "Oct.", "nov": "Nov.", "dec": "Dec."}
_MON = r"(?:Jan|Feb|Mar|Apr|May|June?|July?|Aug|Sept?|Oct|Nov|Dec)[a-z]*\.?"
_YR = r"(?:19|20)\d\d(?:[–-]\d\d(?!\d))?"
_DATE = (rf"(?:{_MON}(?:[–/-]{_MON})? \d{{1,2}}, {_YR}|{_MON}(?:[–/-]{_MON})?,? {_YR}|(?:Spring|Summer|Fall|Autumn|Winter),? {_YR}|"
         rf"(?:First|Second|Third|Fourth|\d(?:st|nd|rd|th)) Quarter,? {_YR})")
_NO = r"[Nn]os?\. ?(?P<no{0}>\d+(?:[–-]\d+)?)"
# what follows a journal's name, longest first; `end()` is where a pinpoint begins (second_hand_links.py reads it too)
ISSUE = [re.compile(p, re.I) for p in (
    rf"(?P<vol>\d+)[:.](?P<no>\d+) \((?P<date>{_DATE}|{_YR})\)",
    rf"(?:vol\. ?)?(?P<vol>\d+), {_NO.format('')}(?:,? \((?P<date>{_DATE}|{_YR})\)|, (?P<date2>{_DATE}))",
    rf"{_NO.format('')}(?:,? ?\((?:[^()]*, )?(?P<date>{_DATE}|{_YR})\)|, (?P<date2>{_DATE}))",
    rf"(?P<date>{_YR}),? {_NO.format('')}",
    rf"(?P<date>{_YR})年[,，]?第(?P<no>\d+)期", r"第(?P<no>\d+)期",
    rf"(?P<vol>\d+) \((?P<date>{_DATE}|{_YR})\)",
    rf"\((?P<date>{_DATE}|{_YR})\)", rf"(?P<date>{_DATE})(?!\w)", _NO.format(""), r"vol\. ?(?P<vol>\d+)$")]
PAGED = re.compile(rf"(?P<vol>\d+) (?P<journal>[A-Z][A-Za-z.' &]+?) (?P<page>\d+)(?P<pin>, [\d–, -]+)? \((?P<year>{_YR})\)")


def bluebook_date(d):
    """'April 16, 1968' -> 'Apr. 16, 1968'; 'spring 1963' -> 'Spring 1963'."""
    d = re.sub(_MON, lambda m: MONTHS.get(m.group(0)[:3].lower(), m.group(0)), d or "")
    d = re.sub(r"^([a-z])", lambda m: m.group(1).upper(), d)
    return re.sub(r"(?<=[a-z.]), (?=(?:19|20)\d\d)", " ", d)


def issue_of(text):
    """(volume, number, date, where it ends) of what follows a journal's name."""
    t = text.lstrip()
    lead = len(text) - len(t)
    m = re.match(r"(?:[,.] ?|\(Hong Kong\), |supplement, )+", t)
    if m:
        t, lead = t[m.end():], lead + m.end()
    for rx in ISSUE:
        m = rx.match(t)
        if m:
            g = m.groupdict()
            return g.get("vol") or "", g.get("no") or "", bluebook_date(g.get("date") or g.get("date2")), lead + m.end()
    return "", "", "", 0


def designation(name, vol, no, date):
    """'20 Mod. China Stud., no. 1 (2013)'; 'Look, Aug. 23, 1966'; 'China Q., no. 8, Oct.–Dec. 1961'."""
    out = (vol + " " if vol else "") + name + (f", {'nos.' if re.search('[–-]', no) else 'no.'} {no}" if no else "")
    return out + (f" ({date})" if re.fullmatch(_YR, date) else f", {date}" if date else "")


# ------------------------------------------------------------------------------------------------- the rows

def read_tsv(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE))


def given(row):
    return row["title"] or row["pinyin"] or row["characters"] or row["english"]


def row_key(row):
    """'book | Whitehead | Attack on Terror'; a yearbook's has the year too."""
    k = " | ".join([row["kind"], row["author"], given(row)])
    return k + " | " + row["year"] if re.search(S.YEARBOOK, given(row)) else k


PINYIN = {}                 # words of the script's pinyin put right by eye (second_hand_checked.yaml, `pinyin`)


def pinyin(zh):
    """The pinyin of a title, body or journal in characters: zh_cites.pinyin's, with a year's "nian" and the word after a
    number in lower case, "7·20" kept whole, and no space inside a bracket or before a colon."""
    import zh_cites
    t = zh_cites.pinyin(zh)
    t = re.sub(r"(?<=\d) (Nian|Shijian)\b", lambda m: " " + m.group(1).lower(), t)
    t = re.sub(r"(?<=\d') (Shijian)\b", lambda m: " " + m.group(1).lower(), t)
    for m in re.findall(r"\d+[·•]\d+", zh):
        t = re.sub(r"\b" + re.sub(r"[·•]", r" ?[·•]? ?", m) + r"\b", m, t)
    t = t.replace("〔", "(").replace("〕", ")")
    t = re.sub(r"\s+(?=[:,)])", "", re.sub(r"(?<=\()\s+", "", t))
    t = re.sub(r"(?<=\d) – (?=\d)|(?<=yue) [-–] (?=\d)", "–", t)
    for a, b in PINYIN.items():
        t = t.replace(a, b)
    return t


BODY = re.compile("委|室|館|馆|局|組|组|部|院|會|会|公社|兵團|兵团|省|市")
RANK = re.compile(r"^(?:Maj|Capt|Lt|Col|Gen|Dr|Senator)\.? (?=[A-Z])")


def people(row):
    """(names as a card writes them, whether they are editors): 'Lin Furui 林福瑞'; a name in characters alone takes its
    pinyin."""
    rom = row["author"]
    ed = rom.endswith("(ed.)")
    roms = [RANK.sub("", x.strip()) for x in re.sub(r"\s*\(ed\.\)$", "", rom).split(";") if x.strip()]
    roms = [f"{r}, Jr." if re.search(re.escape(r) + r",? Jr\.", row["as_cited"]) and "Jr." not in r else r for r in roms]
    if roms and re.search(re.escape(roms[-1]) + r",? et al\.", row["as_cited"]):
        roms[-1] += " et al."
    hans = [x.strip() for x in row["author_characters"].split(";") if x.strip()]
    pair = {}
    if len(roms) == len(hans):
        pair = dict(zip(roms, hans))
    else:
        for r in roms:
            h = next((h for h in hans if S.reads_as(r, h)), None)
            if h:
                pair[r] = h
    out = [f"{r} {pair[r]}" if r in pair else r for r in roms]
    if not roms:
        import zh_cites
        out = [f"{pinyin(h) if BODY.search(h) or len(h) > 4 else zh_cites.person(h)} {h}" for h in hans]
    return out, ed


def quotes(t):
    """A title out of its quotation marks: the marks inside it double again, a comma before the closing one dropped
    ("On 'Three-Family Village,'" -> 'On "Three-Family Village"')."""
    t = re.sub(r"(?<![\w’'])'(?=\S)((?:[^']|(?<=\w)'(?=\w))+?)'(?!\w)", lambda m: '"' + m.group(1).rstrip(",") + '"', t.strip())
    return t.strip().rstrip(",")


def subtitle(title, row):
    """The title with the subtitle one of the cites gives ('William Sloane Coffin, Jr.: A Holy Impatience')."""
    m = re.search(re.escape(title) + r"(: [^*()\"《]+?)(?=\*| \(\d{4}\)| 《)", row["as_cited"])
    return title + m.group(1).rstrip(" ,") if m and ":" not in title else title


def titles(row):
    """(title, script)."""
    zh = row["characters"].strip()
    if row["pinyin"] or zh:
        return quotes(subtitle(row["pinyin"], row) if row["pinyin"] else pinyin(zh)), zh
    return quotes(subtitle(row["title"] or row["english"], row)), ""


def collection(row):
    """What follows a chapter's collection in the cite the row shows: its own place, publisher and year, not the piece's
    date."""
    after = re.split(re.escape(row["journal"] or row["journal_characters"] or "\0"), row["as_cited"])
    return after[-1].lstrip("*》 ") if len(after) > 1 else ""


def imprint(row):
    """(place, publisher): the row's, else read from the parenthetical of the cite it shows."""
    place, pub = row["place"], row["publisher"]
    t = row["title"] or row["pinyin"] or row["characters"]
    at = row["as_cited"].find(t) if t else -1
    m = re.match(r"[^()]*\(([^()]*(?:\([^()]*\)[^()]*)*), (?:1[89]|20)\d\d\)", row["as_cited"][at + len(t):]) if at >= 0 else None
    if m and row["kind"] == "book":
        seg = m.group(1)
        if not place and re.match(r"^[A-Z][^:,]+: \S", seg):
            place, seg = seg.split(": ", 1)
        rest = [x.strip() for x in re.split(r": |, ", seg)]
        place = place or next((x for x in rest if x in S.PLACES), "")
        rest = [x for x in rest if x != place and not re.search(r"\b(?:eds?|trans|vol)\b|print|compiled|" + r"\b(?:Jan|Feb|Mar|Apr|May|June|July|Aug|Sept|Oct|Nov|Dec)\b", x)]
        if not pub and len(rest) == 1:
            pub = rest[0]
    return place, pub


# ------------------------------------------------------------------------------------------------- a card

class Maker:
    def __init__(self, cat, checked, english):
        self.cat, self.fix, self.faulty = cat, checked.get("fix") or {}, checked.get("faulty") or {}
        self.eng = {}
        for r in english:
            for k in {(r["title"], r["characters"]), ("", r["characters"])}:
                if r["english"].strip() and (k[0] or k[1]):
                    self.eng.setdefault(k, r["english"].strip())
        self.jchars = {}
        for r in read_tsv(os.path.join(REPO, NOTES, "second-hand-works.tsv")):
            if r["journal"] and r["journal_characters"]:
                self.jchars.setdefault(S.simplify(r["journal_characters"]), (r["journal"], r["journal_characters"]))

    def row(self, raw):
        """The row with what the reading by eye put right."""
        out = dict(raw, school="", paren="", yearbook="")
        out.update(self.fix.get(row_key(raw)) or {})
        return out

    def english(self, raw, row):
        if row["english"]:
            return "" if row["english"] == "-" else row["english"].strip()
        if row["language"] in ("English", "French", "German") and (raw["title"], raw["characters"]) not in self.eng:
            return ""
        return self.eng.get((given(dict(raw, characters="", english="")), raw["characters"])) \
            or raw["characters"] and self.eng.get(("", raw["characters"])) or ""

    def container(self, row, made):
        """The card of the collection a chapter is in: the row's own `in`, or a card or a work just carded with its title."""
        if row["in"]:
            return self.cat.alias.get(row["in"], row["in"])
        rom, zh = S.letters(row["journal"]), S.simplify(row["journal_characters"])
        for cid, c in list(made.items()) + list(self.cat.cards.items()):
            if c.get("in") or c.get("kind") in ("article", "periodical", "film"):
                continue
            f = self.cat.fields(cid) if cid in self.cat.cards else c
            t = str(f.get("title") or "")
            if re.findall(r"\d+", t) != re.findall(r"\d+", row["journal"]) and rom and not zh:
                continue
            if t and (rom and rom in (S.letters(t), S.letters(S.main_title(t))) or zh and S.simplify(str(f.get("script") or "")) == zh):
                return cid
        return None

    def build(self, raw, made, trans=None):
        """The card of a row, without its id."""
        row = self.row(raw)
        names, ed = people(row)
        title, script = titles(row)
        trans = self.english(raw, row) if trans is None else trans
        if trans and S.letters(trans) == S.letters(title):
            trans = ""                                             # the cites give the English alone: it is the title
        kind, year = row["kind"], row["year"] if re.fullmatch(_YR, row["year"]) else ""
        place, pub = imprint(row) if kind != "chapter" else ("", "")
        full = f"*{title}*" + (f" {script}" if script else "") + (f" [{trans}]" if trans else "")
        who = W.join_names(names) + ", " if names else ""
        head = {"author": names} if names and not ed else {}
        parts = {"title": title, **({"script": script} if script else {}), **({"trans": trans} if trans else {})}
        tags = [TAG] + ([] if not names or all(len(re.sub(" et al.$", "", n).split()) > 1 or n.isupper() for n in names) else ["lacks:given-name"])
        c = {}
        if row.get("c"):
            c = {"c": row["c"]}
        elif row["yearbook"]:
            c = {"c": f"*{row['yearbook']}*, {year}", "short": f"*CQ Almanac*, {year}"}
        elif kind == "thesis":
            c = {"kind": "thesis", "c": f"{who}{title}{f' ({year})' if year else ''} ({row['school']})"}
        elif kind == "article":
            c = {"kind": "article", **self.article(row, head, parts, who + full, year)}
        elif kind == "chapter":
            c = {"kind": "chapter", **self.chapter(row, head, parts, who + full, made)}
            year = year or bool(c.get("in"))
            box = made.get(c.get("in")) or self.cat.get(c.get("in")) or {}
            if not box.get("publisher"):           # the collection's, where its own card does not give them
                place, pub, _ = S.printing(collection(row))
        else:
            role = {"editor": names} if ed else {}
            if row["paren"]:
                c = {**head, **parts, "paren": row["paren"], "year": year}
            elif year:
                c = {**head, **role, **parts, "year": year}
            elif ed:
                c = {**head, **parts, "paren": f"{W.join_names(names)} {'eds.' if len(names) > 1 else 'ed.'}"}
            else:
                c = {"c": who + full}
        if place:
            c["place"] = place
        if pub:
            c["publisher"] = pub
        if not (year or re.search(r"\b(?:19|20)\d\d\b", c.get("c", "").rsplit("*", 1)[-1])):
            tags.append("lacks:year")
        c["tags"] = tags
        return W.order(c)

    def article(self, row, head, parts, lead, year):
        m = PAGED.search(row["as_cited"])
        if m and re.fullmatch(r"\d+:\d+", row["issue"]):
            return {**head, **parts, "journal": journal(m.group("journal")), "vol": m.group("vol"), "page": m.group("page"),
                    "year": m.group("year")}
        name, zh = row["journal"], row["journal_characters"]
        if row["in"] and not name:
            name = str((self.cat.fields(row["in"]) or {}).get("title") or "")
        if zh and not name:
            name, zh = self.jchars.get(S.simplify(zh)) or (pinyin(zh), zh)
        vol, no, date, _ = issue_of(row["issue"])
        if name in BY_NUMBER and vol and not no:
            vol, no = "", vol
        if not date and year:
            date = year
        if not name:
            return {"c": lead + (f" ({year})" if year else "")}
        return {"c": f"{lead}, {designation(journal(name) + (' ' + zh if zh else ''), vol, no, date)}"}

    def chapter(self, row, head, parts, lead, made):
        cid = self.container(row, made)
        box = made.get(cid) or self.cat.get(cid) if cid else None
        year = S.printing(collection(row))[2]
        if box and year and not row["in"] and not covers(str(box.get("year") or (self.cat.fields(cid) or box).get("year") or ""), year):
            name = (self.cat.fields(cid) or box) if cid in self.cat.cards else box      # another edition than the card's
            row, box = dict(row, journal=row["journal"] or str(name.get("title") or ""), year=year), None
        if box and not box.get("c") and box.get("title") and (box.get("year") or box.get("paren")):
            return {**head, **parts, "in": cid}
        if box:                                    # a verbatim card: its citation as it stands
            return {"c": f"{lead}, *in* {box['c'] if box.get('c') else W.render(box, cat=self.cat)}", "in": cid}
        name = row["journal"] or (pinyin(row["journal_characters"]) if row["journal_characters"] else "")
        zh = " " + row["journal_characters"] if row["journal_characters"] else ""
        y = f" ({row['year']})" if re.fullmatch(_YR, row["year"]) else ""
        name, tail = (name[:name.index(", vol. ")], name[name.index(", vol. "):]) if ", vol. " in name else (name, "")
        return {"c": f"{lead}, *in* *{name}*{zh}{tail}{y}"}


def fields(card):
    """A card's fields, those of a verbatim one read from its citation."""
    f = dict(W.loose(card["c"]) or W.thesis(card["c"]) or {}) if card.get("c") else {}
    return {**f, **{k: v for k, v in card.items() if k != "c"}}


def covers(years, year):
    """Whether a card's year is a cite's, or a span that holds it ('1986–89' holds 1989); a card with none covers any."""
    m = re.match(r"(\d{4})(?:[–-](\d{2,4}))?$", years)
    if not m:
        return True
    last = m.group(2) or m.group(1)
    return int(m.group(1)) <= int(year[:4]) <= int(m.group(1)[:4 - len(last)] + last)


def new_id(card, taken):
    """The id by the catalogue's rule (works.new_id), with what it cannot know of these cards: a Chinese name's family name is
    its first word, an organization is no surname, a yearbook's id has its year."""
    f = fields(card)
    f["title"] = f.get("title") or W.plain(card["c"])
    who = str((f.get("author") or [""])[0])
    bare = re.sub(r" et al\.$", "", S.CJK_RUN.sub("", who).strip())
    words = bare.split()
    f.pop("author", None)
    if words and not (BODY.search(who) or W.ORG.search(bare) or len(words) > 4):
        first = bool(S.HANC.search(who)) or W.name_parts(bare)[0] or words[0].lower() in W.CN_FAMILY and len(words) in (2, 3) and "." not in bare
        f["author"] = [words[0] if first else bare]
    if card.get("short"):
        f["title"] += " " + re.search(r"\d{4}$", card["c"]).group(0)
    return W.new_id(f, taken)


def twin(cat, card, cards):
    """The card already in the catalogue that seems to be the work: the same main title, letters alone, under an author's or
    editor's name in common, or under none in one of them; not where both have subtitles or numbers and these differ."""
    who, main, zh, sub, nums = sign(fields(card))
    for cid, (w2, m2, z2, s2, n2) in cards.items():
        if not (len(main) > 5 and m2 == main or zh and len(zh) > 3 and z2 == zh):
            continue
        if (not who or not w2 or who & w2) and not (sub and s2 and sub != s2) and (nums == n2 or not (nums and n2)):
            return cid
    return None


def sign(f):
    """(names, main title, characters, subtitle, numbers) of a card's fields, for `twin`."""
    names = [S.CJK_RUN.sub("", str(n)).strip() for n in (f.get("author") or []) + (f.get("editor") or [])]
    t = str(f.get("title") or "")
    who = {W.store.fold(W.surname(n)) for n in names if n} | {W.store.fold(n.split()[0]) for n in names if n}
    return (who, S.letters(S.main_title(t)), S.simplify(str(f.get("script") or "")), S.letters(t.split(": ", 1)[1]) if ": " in t
            else "", re.findall(r"\d+", t))


def index(cat):
    out = {}
    for cid in cat.cards:
        f = cat.fields(cid) or {}
        if f.get("kind") not in ("periodical", "film") and TAG not in W.store.as_list(cat.cards[cid].get("tags")):
            out[cid] = sign(f)
    return out


# ------------------------------------------------------------------------------------------------- the run

LEFT = ("why", "kind", "cites", "language", "author", "title", "characters", "lacks", "card", "as_cited")
MADE = ("card", "kind", "cites", "lacks", "key")


def run(root):
    """(the catalogue with the new cards in it, the ids new or changed, the rows of the two lists)."""
    cat = W.Catalogue(root)
    with open(os.path.join(HERE, "second_hand_checked.yaml"), encoding="utf-8") as fh:
        checked = yaml.safe_load(fh) or {}
    rows = read_tsv(os.path.join(root, NOTES, "second-hand-works.tsv"))
    PINYIN.update(checked.get("pinyin") or {})
    mk = Maker(cat, checked, read_tsv(os.path.join(root, NOTES, "second-hand-english.tsv")))
    done = {r["key"]: r["card"] for r in read_tsv(os.path.join(root, NOTES, "second-hand-cards.tsv"))}
    ours, old = set(done.values()), index(cat)
    left, made, changed, table = [], {}, [], []
    taken = set(cat.cards) | set(cat.alias)

    def leave(row, why, card=""):
        left.append([why, row["kind"], row["cites"], row["language"], (row["author"] + " " + row["author_characters"]).strip(),
                     row["pinyin"] or row["title"] or row["english"], row["characters"], row["lacks"], card or row["card"],
                     row["as_cited"]])
    order = sorted(rows, key=lambda r: r["kind"] == "chapter" and 1 or 0)       # the collections before their chapters
    for raw in order:
        k = row_key(raw)
        if k in mk.faulty:
            why = mk.faulty[k]
            m = re.match(r"has a card: (w\.\S+)(?: \((.*)\))?$", why)
            leave(raw, "seems to have a card" + (": " + m.group(2) if m.group(2) else "") if m else "faulty: " + why,
                  m.group(1) if m else "")
        elif raw["kind"] == "?":
            leave(raw, 'a "?" row')
        elif raw["kind"] not in WORK:
            leave(raw, "an online post, not counted as a work")
        elif raw["card"] and k not in done and raw["card"].rstrip("?") not in ours:
            leave(raw, "seems to have a card")
        elif not given(raw):
            leave(raw, "no title")
        elif k in done and cat.get(done[k]) is not None:
            cid = done[k]
            now, want, bare = cat.get(cid), mk.build(raw, made), mk.build(raw, made, trans="")
            was = {f: v for f, v in now.items() if f != "id" and not f.startswith("_")}
            if was != want and was == bare:
                changed.append(cid)
                cat.cards[now["id"]] = {"id": now["id"], **want}
            elif now.get("title") and want.get("trans") and not now.get("trans"):
                now["trans"] = want["trans"]
                changed.append(cid)
            made[now["id"]] = cat.cards[now["id"]]
            table.append([cid, raw["kind"], raw["cites"], lacking(cat.get(cid), raw), k])
        else:
            card = mk.build(raw, made)
            t = twin(cat, card, old)
            if t:
                leave(raw, "seems to have a card", t)
                continue
            cid = new_id(card, taken)
            taken.add(cid)
            cat.cards[cid] = {"id": cid, **card}
            cat.file_of[cid] = f"{W.letter(cid)}.yaml"
            made[cid] = cat.cards[cid]
            changed.append(cid)
            table.append([cid, raw["kind"], raw["cites"], lacking(card, raw), k])
    cat._fields.clear()
    return cat, changed, sorted(table, key=lambda r: r[0]), left


def lacking(card, row):
    """What the card would still take: the year, the English, the pinyin, the characters, the author, a given name."""
    out = [t.split(":")[1].replace("-", " ") for t in card.get("tags") or [] if t.startswith("lacks:")]
    if row["language"] == "Chinese":
        text = card.get("c") or card.get("script") or ""
        out += [] if S.HANC.search(text.split(", *in* ")[0].split("*")[-1] if card.get("c") else text) or \
            card.get("c") and S.HANC.search(card["c"].split("*")[2] if card["c"].count("*") > 1 else "") else ["characters"]
    if row["language"] in ("Chinese", "Vietnamese", "Russian") and not card.get("trans") and "[" not in (card.get("c") or ""):
        known = row["language"] != "Chinese" or S.is_pinyin(str(fields(card).get("title") or ""))
        out.append("English" if known else "pinyin")                    # the cites give the title in English alone
    if not (card.get("author") or card.get("editor") or row["author"] or row["author_characters"]) and row["kind"] != "book":
        out.append("author")
    return ", ".join(out)


def write(cat, changed):
    """The new and changed cards into their letters' files, each at its place in the order of ids; no other line of a file is
    touched (Catalogue.save would write every card of it anew)."""
    for fn in sorted({cat.file_of[c] for c in changed}):
        path = os.path.join(cat.dir, fn)
        with open(path, encoding="utf-8") as fh:
            head, *blocks = re.split(r"^(?=  - id: )", fh.read(), flags=re.M)
        name = [re.match(r"  - id: (\S+)", b).group(1) for b in blocks]
        for cid in sorted(c for c in changed if cat.file_of[c] == fn):
            with tempfile.TemporaryDirectory() as d:
                W.store.dump_yaml({"cards": [W.order(cat.cards[cid])]}, os.path.join(d, "c.yaml"))
                with open(os.path.join(d, "c.yaml"), encoding="utf-8") as fh:
                    text = "  - id: " + fh.read().split("  - id: ", 1)[1]
            if cid in name:
                blocks[name.index(cid)] = text
                continue
            at = next((i for i, n in enumerate(name) if n > cid), len(name))
            if at == len(name) and blocks and not blocks[-1].endswith("\n"):
                blocks[-1] += "\n"
            name.insert(at, cid)
            blocks.insert(at, text)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(head + "".join(blocks))


def tsv(head, rows):
    return "\n".join("\t".join(re.sub(r"[\t\n]+", " ", str(x)) for x in r) for r in [head] + rows) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--root", default=REPO)
    a = ap.parse_args(argv)
    cat, changed, table, left = run(a.root)
    if not a.quiet:
        for cid in changed:
            print(f"{cid}\n    {W.plain(cat.render(cid))}")
    print(f"{len(table)} works carded, {len(changed)} cards new or changed; {len(left)} rows left:",
          dict(collections.Counter(re.sub(r":.*", "", r[0]) for r in left)))
    print("the cards would still take:", dict(collections.Counter(x for r in table for x in r[3].split(", ") if x)))
    if a.write:
        write(cat, changed)
        for name, head, rows in (("second-hand-cards.tsv", MADE, table), ("second-hand-left.tsv", LEFT, left)):
            with open(os.path.join(a.root, NOTES, name), "w", encoding="utf-8") as fh:
                fh.write(tsv(list(head), rows))


if __name__ == "__main__":
    main()
