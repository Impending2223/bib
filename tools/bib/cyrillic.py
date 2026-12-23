"""Cyrillic in Latin letters: the one romanizer of the series (rules/languages.md, L9 to L11; the owner, Dec. 20, 2026,
rules/owner-words/2026-12.md, "Russian romanization"), and check's two rules that rest on it. Whatever romanizes
Cyrillic imports this module; nothing keeps a table of its own. The tree is brought to these forms by
tools/names/russian.py.

    romanize("Холодная война")          'Kholodnaya voina'
    romanize("Живков", "bg")            'Zhivkov'
    settled("Горький")                  'Gorky' (L11: the kept list first, then the table)

STYLE
1. Russian (L9): ALA-LC Romanization Tables, Russian (2012), with the rule's departures, and no others: no tie-bars or
   marks (ц ts, э e); я ya, ю yu; е ye at the start of a word, after a vowel and after ь or ъ, else e; ё as е would be;
   й i; a word's final -ий or -ый -y (Podgorny, Istorichesky); ь ', ъ nothing. By the letter of it -ые is -yye
   (dnevnikovyye) and -ее -eye. A hyphen parts words (sovetsko-kitaisky). ѣ is read as е, і as и, ѳ as f, ѵ as i.
2. The other languages (L10): Bulgarian (2013), Serbian (2013), Macedonian (2021) and Mongolian (the table of
   non-Slavic languages, which adds ө ȯ and ү u̇ to the basic letters), each by its own ALA-LC table, the tie-bars off
   and the other marks kept: й ĭ, э ė, ъ ŭ (Bulgarian; ʺ at a word's end), ь ʹ. A language with no table here raises:
   add its table, from the Library of Congress's page, when the series first holds a word of it. A name or place of a
   Soviet republic is romanized from its Russian form, as Russian (L11).
3. Capitals: a letter that takes several is written with the first alone capital (Shcherbakov, TsK, SShA), all of them
   in a word all in capitals of four letters or more that holds a vowel (YUNESKO). A Roman numeral typed in Cyrillic
   letters (ХХ) is one in Latin (XX). « » become " ". Everything not Cyrillic stays as it stands.
4. Titles (`retitle`): a title already in Latin letters is written again word by word from its Cyrillic: each Cyrillic
   word finds, in order, the Latin word that is its romanization in some system (`skeleton`: marks, apostrophes, y and
   i, a doubled i and ie/e aside), which takes L9's letters and keeps its own capital. The title's punctuation and any
   word the Cyrillic lacks ("tom 2") stay. Where one Cyrillic word finds none, nothing is changed and a reader settles
   it. The kept list touches a title only where it has the whole of it (Izvestia, Ogonyok), never a word inside one
   (L9: "A title printed in Cyrillic is romanized so").
5. sources/cyrillic-names.tsv (`names`): each name, place, organ or title of a source in Cyrillic that the tree writes,
   in the spelling the tree has or had, with its Cyrillic. The Cyrillic is what is kept; the settled form is worked out.
6. The settled form (`settled`), by L11: the kept list (sources/romanized-names-kept.tsv) for the whole of it, then for
   each word, then the table. A name with a comma ("Гагарин, Юрий") is looked up in its own order too. A form that is
   itself on the kept list never changes; every other spelling of its Cyrillic goes to it (Belorussia to Byelorussia,
   Tschaikovsky to Tchaikovsky: the owner, Dec. 22, 2026). The marks are precomposed (NFC) where Unicode has the letter: ė, ȯ,
   ĭ; u̇ has none and is u with the dot after it.
7. `ask`: a form that looks as if it should be kept waits for the owner; `reader`: a name waits for a reader, no source
   having been found that prints its Cyrillic. Neither is changed or warned of, until a row of the kept list has its
   Cyrillic (then every spelling of it goes to the kept form) or the word is cleared.
8. The old forms still find a person (`variants`): a name's surname in every spelling the file has for its Cyrillic,
   used by the name entries (lives.everyone) and `./bib find`. `key`: the key an entry keeps, since a key never changes.
9. Where a form is changed or warned of (`spans`): never in a quotation, in italics, in a link or in the id of [[ ]]
   (the words after its | are the series' own); nor, outside a calendar line, in a cite of a work printed in Latin
   letters, whose author keeps the printed form (`AUTHOR`: a name before a title, or before "ed.", "trans." or "comps."
   in a parenthesis; a name in the list after "Names:" is none); nor in a "To check" sentence with "(cited by ...)", which gives a document as the citing book
   prints it; nor in the parenthesis of "as the paper spells them (...)"; nor in a paragraph whose quotation marks do not pair, which a reader sees; nor inside a longer form of
   the file that stays (Sükhbaatar Square). A title is changed only where it is the whole of an italic run.
10. check: [script-card] a card whose title in Latin letters is not its Cyrillic by the table; [cyrillic-form] a form in
   the calendar that is not the settled one, a line a form with its first entries. Both come from exact forms in the
   file, not from the look of a word, so that a name the file has not is never called wrong.
"""
import os
import re
import unicodedata
from functools import lru_cache

from . import store

KEPT = os.path.join("sources", "romanized-names-kept.tsv")
NAMES = os.path.join("sources", "cyrillic-names.tsv")
CYR = "\u0400-\u052f"
HAS = re.compile(f"[{CYR}]")
WORD = re.compile(f"[{CYR}]+")
VOWELS = set("аеёиоуыэюяіѣѵ")
SIGNS = set("ьъ")

_BASIC = dict(zip("абвгдежзийклмнопрстуфхцчшщъыьэюя",
                  "a b v g d e zh z i ĭ k l m n o p r s t u f kh ts ch sh shch ʺ y ʹ ė iu ia".split()), ё="ë")
TABLES = {
    "ru": dict(_BASIC, й="i", ъ="", ь="'", э="e", ю="yu", я="ya", і="i", ѳ="f", ѵ="i"),
    "bg": {**{k: v for k, v in _BASIC.items() if k not in "ёыэ"}, "щ": "sht", "ъ": "ŭ"},
    "mn": dict(_BASIC, ө="ȯ", ү="u̇"),
    "sr": dict(zip("абвгдђежзијклљмнњопрстћуфхцчџш",
                   "a b v g d đ e ž z i j k l lj m n nj o p r s t ć u f h c č dž š".split())),
    "mk": dict(zip("абвгдѓежзѕијкќлљмнњопрстуфхцчџш",
                   "a b v g d ǵ e ž z dz i j k ḱ l lj m n nj o p r s t u f h c č dž š".split())),
}


def _letters(w, lang):
    """[(the Cyrillic letters, their Latin)] of one word."""
    table, low, out, i = TABLES[lang], w.lower(), [], 0
    while i < len(low):
        ch = low[i]
        if lang == "ru" and i and i == len(low) - 2 and low[i:] in ("ий", "ый"):
            out.append((w[i:], "y"))
            break
        if lang == "ru" and ch in "еёѣ":
            t = "ye" if not i or low[i - 1] in VOWELS or low[i - 1] in SIGNS else "e"
        elif lang == "bg" and ch == "ъ" and i == len(low) - 1:
            t = "ʺ"
        elif ch in table:
            t = table[ch]
        else:
            raise ValueError(f"{ch!r} in {w!r}: no letter of the table {lang!r} (tools/bib/cyrillic.py, STYLE 2)")
        out.append((w[i], t))
        i += 1
    return out


def _word(w, lang):
    if re.fullmatch("[ХІ]{2,}", w):                      # a Roman numeral (STYLE 3)
        return w.replace("Х", "X").replace("І", "I")
    caps = w.isupper() and len(w) >= 4 and any(c in VOWELS for c in w.lower())
    out = ""
    for src, t in _letters(w, lang):
        out += t.upper() if caps else t[:1].upper() + t[1:] if src[:1].isupper() else t
    return out


def romanize(text, lang="ru"):
    """The text with its Cyrillic in Latin letters (STYLE 1 to 3)."""
    if lang not in TABLES:
        raise ValueError(f"no table for {lang!r} (tools/bib/cyrillic.py, STYLE 2)")
    text = unicodedata.normalize("NFC", text)
    text = re.sub("[«»]", '"', text) if HAS.search(text) else text
    return unicodedata.normalize("NFC", WORD.sub(lambda m: _word(m.group(0), lang), text))


# ---------------------------------------------------------------- the two files
def _tsv(path):
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        lines = [ln.rstrip("\n") for ln in f if ln.strip() and not ln.startswith("#")]
    head = lines[0].split("\t") if lines else []
    return [dict(zip(head, ln.split("\t") + [""] * len(head))) for ln in lines[1:]]


@lru_cache(maxsize=4)
def _read(path, stamp):
    return _tsv(path)


def _rows(rel):
    p = os.path.join(store.ROOT, rel)
    return _read(p, os.stat(p).st_mtime_ns if os.path.exists(p) else None)


def kept():
    """{the Cyrillic: the form kept, the first where the list has two} (sources/romanized-names-kept.tsv)."""
    return {r["cyrillic"]: r["form"] for r in reversed(_rows(KEPT))}


def kept_forms():
    """Every form of the kept list."""
    return {r["form"] for r in _rows(KEPT)}


def names():
    """The rows of sources/cyrillic-names.tsv (STYLE 5)."""
    return _rows(NAMES)


def _swap(name):
    m = re.fullmatch(r"([^,]+), ([^,]+)", name)
    return f"{m.group(2)} {m.group(1)}" if m else ""


def settled(cyr, lang="ru", kind="person"):
    """The form the series writes for a name in Cyrillic (STYLE 6)."""
    k = kept()
    if cyr in k:
        return k[cyr]
    if kind == "title":
        return romanize(cyr, lang)
    own = k.get(_swap(cyr))
    if own and " " in own:
        given, sur = own.rsplit(" ", 1)
        return f"{sur}, {given}"
    return romanize(WORD.sub(lambda m: k.get(m.group(0), m.group(0)), cyr), lang)


def waiting(row):
    """Whether the row is the owner's or a reader's to settle still (STYLE 7)."""
    return row["state"] in ("ask", "reader") and row["cyrillic"] not in kept() and _swap(row["cyrillic"]) not in kept()


def _stamp():
    return tuple(os.stat(p).st_mtime_ns if os.path.exists(p) else 0
                 for p in (os.path.join(store.ROOT, KEPT), os.path.join(store.ROOT, NAMES)))


def changes():
    """{(form, kind): the settled form} for each row whose form is not it, the owner's rows aside."""
    return _changes(_stamp())


@lru_cache(maxsize=2)
def _changes(_st):
    out, stay = {}, kept_forms()
    for r in names():
        new = settled(r["cyrillic"], r["lang"], r["kind"])
        if new != r["form"] and r["form"] not in stay and not waiting(r):
            out[(r["form"], r["kind"])] = new
    return out


def own_words():
    """The words of the names as the series writes them: the kept forms, and those the tables settle."""
    new = [f for (_, kind), f in changes().items() if kind != "title"]
    return {w for f in [*kept_forms(), *new] for w in f.replace(",", " ").split() if len(w) > 2}


def keys():
    """{the settled form: the key its person's entry keeps} (STYLE 8), where the form is a change."""
    return {settled(r["cyrillic"], r["lang"], r["kind"]): r["key"] for r in names() if r["key"] and not waiting(r)}


@lru_cache(maxsize=2)
def _spellings(_st):
    by = {}
    for r in names():
        if r["kind"] == "person" and " " not in r["form"]:
            by.setdefault(r["cyrillic"], set()).update({r["form"], settled(r["cyrillic"], r["lang"], r["kind"])})
    return {f: fs - {f} for fs in by.values() for f in fs if len(fs) > 1}


def variants(name):
    """The name with its surname in each other spelling the file has for it (STYLE 8)."""
    sp = _spellings(_stamp())
    sur, rest = (name.split(",", 1) + [""])[:2] if "," in name else (name.rsplit(" ", 1)[-1], None)
    others = sp.get(sur) or sp.get(sur.replace("’", "'")) or ()
    return [f"{o},{rest}" if rest is not None else name[:len(name) - len(sur)] + o for o in sorted(others)]


def folded():
    """{a spelling of a surname, folded: every spelling of it, folded} (STYLE 8)."""
    return _folded(_stamp())


@lru_cache(maxsize=2)
def _folded(st):
    out = {}
    for f, others in _spellings(st).items():
        fs = {store.fold(x) for x in others | {f}}
        if len(fs) > 1:
            out[store.fold(f)] = fs
    return out


# ---------------------------------------------------------------- titles (STYLE 4)
LATIN = re.compile(r"[^\W\d_]+(?:['’ʹʺ][^\W\d_]+)*['’ʹʺ]?")
PAIR = re.compile(r"\*(?P<lat>[^*\n]+)\*(?P<mid>\s+)(?P<cyr>[" + CYR + r"«](?:[^*\n()\[\]]*[" + CYR + r"»])?)")


def skeleton(w):
    """The word as every system of romanization has it: 'Istoriia', 'Istoriya' -> 'istoria'."""
    s = "".join(c for c in unicodedata.normalize("NFD", w.lower()) if not unicodedata.combining(c))
    s = re.sub(r"['’ʹʺ]", "", s).replace("y", "i").replace("j", "i")
    return re.sub("i+", "i", re.sub("i+e", "e", s))


def retitle(latin, cyr, lang="ru"):
    """The title `latin` in L9's letters, from its Cyrillic; None where a word of the Cyrillic finds none in it."""
    words = [w for w in (_word(m.group(0), lang) for m in WORD.finditer(unicodedata.normalize("NFC", cyr)))]
    spots, out, last = LATIN.finditer(latin), [], 0
    for w in words:
        for m in spots:
            if skeleton(m.group(0)) == skeleton(w):
                break
        else:
            return None
        new = (w[0].upper() if m.group(0)[0].isupper() else w[0].lower() if not WORDCAP.match(w) else w[0]) + w[1:]
        if new.replace("'", "’") == m.group(0):          # the same letters, the apostrophe curled
            new = m.group(0)
        out += [latin[last:m.start()], new]
        last = m.end()
    return "".join(out) + latin[last:]


WORDCAP = re.compile(r"[A-Z]\w*[A-Z]")                   # SSSR, TsK: its capitals its own


def in_text(text, lang="ru"):
    """[(start, end, the title now, the title by the table or None)] for each '*Latin title* Cyrillic title' in text."""
    if not HAS.search(text or ""):
        return []
    return [(m.start("lat"), m.end("lat"), m.group("lat"), retitle(m.group("lat"), m.group("cyr"), lang))
            for m in PAIR.finditer(text)]


def card_titles(card):
    """[(field, the title now, the title by the table or None)] of a card that carries its Cyrillic."""
    out = []
    if card.get("title") and HAS.search(str(card.get("script") or "")):
        t = str(card["title"])
        out.append(("title", t, kept().get(str(card["script"])) or retitle(t, str(card["script"]))))
    if HAS.search(str(card.get("c") or "")):
        out += [("c", now, new) for _, _, now, new in in_text(str(card["c"]))]
    return out


def card_problems(series):
    """check [script-card]: [(card id, message)] for a title that is not its Cyrillic by L9."""
    for cid, card in series.works.cards.items():
        for _, now, new in card_titles(card):
            if new is None:
                yield cid, f"the title {now!r} does not answer to its Cyrillic word for word: a reader's (L9)"
            elif new != now:
                yield cid, f"the title {now!r} is {new!r} by the table (L9; python3 -I tools/names/russian.py)"


# ---------------------------------------------------------------- the names in a text (STYLE 9)
MASK = re.compile(r'"[^"\n]*"|“[^”\n]*”|\[\[[^\]\n|]*(?:\]\]|\|)|\[[^\]\n]*\]\([^)\n]*\)|\*[^*\n]+\*|https?://\S+')
CITED = re.compile(r"To check: (?:(?!Names: |Made public: |Check: ).)*?\(cited by [^\n]*?(?=Names: |Made public: |Check: |\n|$)")
SPELT = re.compile(r"as (?:the|he|she|it)\b[\w ]* (?:spells|prints) (?:it|them) \([^()\n]*\)")
AUTHOR = re.compile(r"(?:(?: and|,)(?: [A-ZÀ-Ž][\w.'’-]*){1,4}){0,2}, (?:[\"“*]|\[[*\"“])"
                    r"|[^()\n]{0,40} (?:eds?\.|trans\.|comps?\.)[,)]")
ITALIC = re.compile(r"\*([^*\n]+)\*")


@lru_cache(maxsize=2)
def _sought(_st):
    """(the names' pattern, {name: settled}, {title: settled})."""
    plain = {f: n for (f, k), n in changes().items() if k != "title"}
    titles = {f: n for (f, k), n in changes().items() if k == "title"}
    stay = {r["form"] for r in names() if " " in r["form"] and r["kind"] != "title" and r["form"] not in plain
            and any(re.search(rf"\b{re.escape(f)}\b", r["form"]) for f in plain)}
    alt = "|".join(re.escape(f) for f in sorted([*plain, *stay], key=lambda f: (-len(f), f)))
    return re.compile(r"(?<![\w'’-])(?:" + alt + r")(?=s?(?![\w-]))(?!['’](?!s\b))") if plain else None, plain, titles


def spans(text, prose=True, line=False):
    """([(start, end, new form)], [(start, end, why it is left)]) of the forms in `text` to be changed (STYLE 9).
    prose: names as well as titles; line: a calendar line, which cites nothing (a name before a quotation speaks)."""
    out, left = [], []
    rx, plain, titles = _sought(_stamp())
    for m in ITALIC.finditer(text) if any(f in text for f in titles) else ():
        if m.group(1) in titles and not _quoted(text, m.start()):
            out.append((m.start(1), m.end(1), titles[m.group(1)]))
    hits = list(rx.finditer(text)) if rx and prose and any(f in text for f in plain) else []   # (`in` first: for speed)
    if not hits:
        return out, left
    masks = [(m.start(), m.end(), "quotation, title or link") for m in MASK.finditer(text)]
    masks += [(m.start(), m.end(), "a document as the citing book prints it") for m in CITED.finditer(text)]
    masks += [(m.start(), m.end(), "a name as the paper spells it") for m in SPELT.finditer(text)]
    for m in hits:
        if m.group(0) not in plain or any(s <= m.start() < t for s, t, _ in out if text[s - 1:s] == "*"):
            continue                                     # a longer form that stays; a title changed already
        a = text.rfind("\n", 0, m.start()) + 1
        b = text.find("\n", m.end())
        why = next((w for s, t, w in masks if s <= m.start() < t), "")
        if not why and text[a:b if b >= 0 else None].count('"') % 2:
            why = "the paragraph's quotation marks do not pair"
        listed = text.rfind("Names: ", a, m.start())     # a name in the list "Names:" is no author
        if not why and not line and (listed < 0 or "Check: " in text[listed:m.start()]) and AUTHOR.match(text, m.end()):
            why = "an author or editor as printed"
        (left if why else out).append((m.start(), m.end(), why or plain[m.group(0)]))
    return sorted(out), left


def _quoted(text, at):
    a = text.rfind("\n", 0, at) + 1
    return text.count('"', a, at) % 2 == 1


def write_in(text, prose=True, line=False):
    """The text with every form of STYLE 9 in its settled form."""
    for a, b, new in reversed(spans(text, prose, line)[0]):
        text = text[:a] + new + text[b:]
    return text


def line_problems(series):
    """check [cyrillic-form]: one message a form, with its count and its first entries (STYLE 10)."""
    return line_messages(line_part(e for _, e in series.lists["cal"].entries()))


def line_part(entries):
    """[(the form written, the settled form, id)] in the calendar entries given, each by itself (sheets.py)."""
    out = []
    for e in entries:
        for f in ("c", "n"):
            t = e.get(f)
            if isinstance(t, str):
                out += [(t[a:b], new, e["id"]) for a, b, new in spans(t, line=f == "c")[0]]
    return out


def line_messages(rows):
    """line_problems, from line_part's rows for the whole calendar."""
    found = {}
    for old, new, eid in rows:
        found.setdefault((old, new), []).append(eid)
    for (old, new), ids in sorted(found.items()):
        some = list(dict.fromkeys(ids))
        yield some[0], (f"writes {old!r} for {new!r} (L9 to L11; sources/cyrillic-names.tsv), {len(ids)} times in "
                        f"{len(some)} entries ({', '.join(some[:3])}): python3 -I tools/names/russian.py")
