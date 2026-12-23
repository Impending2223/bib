"""A person named in a calendar entry's `c` without his `name:` tag (the owner, Nov. 21, 2026: "Please do build the
missing name tag check and run the sweep."). patchcheck STYLE 13 holds that every tag names a person; this holds the
reverse: a person the series holds (a name entry, lives.everyone) whom `c` names is tagged.

    ./bib check                 [name-untagged] warnings, on the whole calendar
    ./bib patch-check PATCH     the same, on the entries the patch adds or edits (patchcheck STYLE 14)

Two checks under one rule: a person the series holds named by a full form (STYLE 1-5); and, wider (the owner, Dec.
21, 2026, on "Admiral Barjot" and "Schlesinger's journal" of Jan. 23, 1960: "our general problem of under-naming"),
a person named by a title and a surname whether or not the series holds him, and a surname alone that fits one
person the entry's thread tags (STYLE 6-9).

STYLE
 1. Named means one of a person's forms, whole: the name as his name entry writes it, in running order ('Dean Rusk'
    for 'Rusk, Dean'; 'Harry F. Byrd, Jr.' or 'Harry F. Byrd Jr.'; a name in its own order whole, 'Mao Zedong',
    'U Thant'), with or without its diacritics ('Ho Chi Minh', 'Hồ Chí Minh'), or a running form sources/name-forms.yaml
    lists for him ('Chairman Mao', 'Madame Nhu', 'Chou En-lai'). Never a bare surname (STYLE 6-8 find those); never a list's inverted form
    ('Diem, Ngo Dinh'); never a form that fits two persons: the same form of two, or a form another person's name
    could be written by as a 'Names:' token (build.Linker._token_fits: 'John Kennedy' fits John F. and a FRUS John).
 2. Not a person named: the form inside a longer name ('Harry F. Byrd' before 'Jr.'; an initial or a given name
    before it, 'Robert Lee' in 'and Henry Robert Lee'; a capitalized word after it, 'the John F. Kennedy Center');
    a place, a ship, a work or an organ named for him ('the Ho Chi Minh Trail', 'Hồ Chí Minh City', 'Mao Zedong
    Thought', 'the thought of Mao Zedong', 'Chairman Mao's works', 'the Chiang Kai-shek clique', 'the Brien McMahon
    lecture': NAMED_FOR, CANON, THOUGHT_OF; an article before it, 'the C. Turner Joy', 'a John F. Kennedy stamp';
    the USS *John F. Kennedy*: SHIP); his wife ('Mrs. John F. Kennedy'); the form in an italic title or a link's
    address; a form that is also a place's name (PLACE_FORMS, check.VIET_PLACES: Quảng Đức province, not the monk);
    a name followed by characters that are another man's (other_chars: 'its drafter Chen Yi 陳逸', not the marshal,
    陈毅 or 陳毅, whom the calendar writes so where it tags him: the given name's characters decide, the surname's
    being shared).
 3. Tagged means a `name:` tag of his key (lives.key_of), or of a FRUS form joined in his entry (lives frus-alias).
 4. Only calendar entries, not the threads' statements (cal.thread.*). The tag `ok:name-untagged` silences an entry.
 5. One pass: the forms indexed by their first word, the text folded letter for letter (fold_keep: the marks off, the
    case kept, the length kept, so a hit's span is the text's own); each capitalized word looked up, the longest form
    first. The table is built once a series (lives' cache) from lives.everyone, which check already builds.
 6. A title and a name (wide_hits, kind 'title'): a word of TITLE_WORDS (the words the calendar writes before the
    surname of a person the entry tags, mid-sentence, that it also writes in lower case or that are abbreviations:
    tools/names/title_words.py counts them), or an office with its department ('Secretary of State'); then the name,
    up to four capitalized words, initials and particles, a possessive ending it ('Admiral Barjot', 'Marshal Chen
    Yi', 'Mrs. de Valera', 'Dr. James Cain'). Found whether or not the person has a name entry. Covered, and no
    finding, where a word of the name is a word of a form of a person the entry tags, or of its 'Names:' line.
 7. Not a person named by a title, besides STYLE 2's (an italic title or a link; a ship or an article before it; a
    work, place or organ named for him: NAMED_FOR, CANON, and a place's noun after, PLACE_AFTER: 'Prince Edward
    County'): a title before another ('Air Vice Marshal Ky': the last opens the name); a full form STYLE 1 finds; a
    body, a firm, a day or a month after the title, or a word in capitals (NOT_A_NAME: 'the General Assembly',
    'General HQ'); a firm's or a contest's name (THINGS: 'General Mills', 'Miss Black America'); a word the calendar writes in lower case that is no person's surname; a place
    of the gazetteer.
 8. A surname alone (kind 'surname'): a word of `c`, possessive included ('Schlesinger's journal'), that is the
    surname of exactly one person among those the entry's own thread tags anywhere in the calendar, and whom the
    entry does not tag; not where a person the entry tags has the word in a form of his name. The surname: a list
    name's part before its comma; of a name in its own order, its first word (not a given name of the series':
    'Jan Badenhorst') and its last (not a place's word: 'Dong' of Phạm Văn Đồng, Đồng Hới); never a title, a word
    in capitals ('Paul VI') or a word opening lower-case. Not a person named, besides STYLE 2's: a surname two
    persons of the thread share; a place; a nationality (lives.NATIONS: 'in French'); a maker's name for his work,
    where the note cites a card that opens with it ([[w.gallup-poll]]) and `c` writes it without 's, or where the
    calendar writes it as a poll's ('the Gallup Poll', 'a Harris poll': 'Harris in Oregon'); a capitalized word
    before it past a bracket or a dash ('(Mười Đồng)'), or at a sentence's head unless one that opens sentences
    (FUNCTION: 'Census Day', not 'After Rusk'); a common word at a sentence's head.
 9. Each name once an entry; `ok:name-untagged` silences all. The message names the tag where one person fits:
    for a title, the one person the thread tags whose name holds its words (never after a woman's title,
    WIFE_TITLES: 'Mrs. Percy' is not Senator Percy); else it says to tag the person, a register row first where the
    series has no name entry for him (sources/people.yaml; notes/guide/names.md). Measured Dec. 21, 2026 on the
    whole calendar (83,376 entries): 1,251 by a title, 2,345 by a surname alone. Of 40 of each read at random, 38
    and 38 were a person named and left untagged (the titles' two others a firm and a contest, since left out; of
    the surnames' 38, two offer another man of the name than the one meant: 'White', 'Robinson').
"""
import re
import unicodedata

from . import store

RULE = "name-untagged"
NAMED_FOR = re.compile(r"\s+(?:[Tt]rail|[Cc]ity|[Tt]hought|[Mm]ausoleum|[Mm]emorial|[Pp]rize|[Dd]octrine|[Ss]chool|"
                       r"[Uu]niversity|[Rr]oad|[Ss]treet|[Aa]venue|[Bb]oulevard|[Ss]quare|[Pp]ort|[Aa]irport|"
                       r"[Ff]oundation|[Ll]ibrary|[Cc]enter|[Cc]entre|[Pp]lan|[Ll]ine|[Cc]ampaign|[Yy]outh|"
                       r"[Ii]nstitute|[Aa]cademy|[Bb]rigade|[Rr]egiment|[Dd]ivision|[Pp]ath|[Hh]ighway|"
                       r"[Ww]orks|[Ff]ield|[Bb]ridge|[Hh]all|[Ss]tadium|[Ss]paceport|[Pp]roject|[Ll]ectures?|"
                       r"[Ss]tamps?|[Pp]ostage|[Hh]alf-dollar|[Aa]ward|[Mm]edal|[Ff]und|[Ff]ellowships?|[Cc]hair|"
                       r"[Cc]lique|[Gg]roup|[Rr]emnants|[Rr]egime|[Gg]overnment|[Ss]pies|[Aa]ircraft|[Tt]roops|"
                       r"[Aa]rmy|[Gg]ang|[Bb]andits|[Aa]gents|[Ee]lements|[Ff]action|[Cc]hronology|[Nn]ianpu)\b")
# his canon, not his act: 'Mao Zedong's military thought', 'Chairman Mao's works'
CANON = re.compile(r"(?:\s*[\u2e80-\u9fff\uf900-\ufaff]+)?'s?\s+(?:[a-z]+\s+)?(?:[Tt]rail|[Cc]ity|[Tt]hought|[Ww]orks|"
                   r"[Ww]ritings|[Pp]oems|[Qq]uotations|[Tt]eachings|[Tt]heory|[Bb]ooks)\b")
# a form that is also a place's name: never a person's (Quảng Đức province; Vĩnh Lộc, Tân Bình; Hoằng Hóa district)
PLACE_FORMS = {"quang duc", "vinh loc", "hoang hoa"}
_CJK = "[\u2e80-\u9fff\uf900-\ufaff]"
THOUGHT_OF = re.compile(r"(?:[Tt]hought|[Ww]orks|[Ss]elected [Ww]orks|[Qq]uotations|[Pp]oems|[Ww]ritings|[Cc]ity|[Tt]rail) "
                        r"(?:of |from )(?:"
                        r"(?:Chairman|President|Comrade) )?$")
SHIP = re.compile(r"(?:U\.S\.S\.|USS|S\.S\.|SS|HMS|H\.M\.S\.|carrier|ship|cruiser|destroyer|submarine) $")
SUFFIX_AFTER = re.compile(r",?\s+(?:Jr\.?|Sr\.?|II|III|IV)(?![\w])")
# words that may stand before a name without making it part of a longer one: titles, offices, honorifics
TITLES = set("""President Premier Chairman Prime Minister Secretary General Gen Senator Sen Governor Gov Ambassador
Prince Princess King Queen Madame Mme Mrs Mr Ms Miss Dr Rep Representative Justice Judge Marshal Admiral Adm Vice
Foreign Defense Party Comrade Archbishop Cardinal Pope Father Reverend Rev Bishop Lieutenant Lt Colonel Col Captain
Capt Major Maj Sergeant Sgt Chief Deputy Mayor Attorney Speaker Leader Commander Field Air Marshal Brother Counselor
Chancellor Emperor Shah Sheikh Sultan Emir Generalissimo Delegate Envoy Minister Monsignor Sister
Thich Venerable Senior Junior Acting Former Late Then Presidential Majority Minority Whip Chairwoman Member Members
Secretary-General Under Assistant Associate Undersecretary Director Administrator Commissioner Treasurer Consul Officer
Professor Prof Editor Publisher Author Columnist Correspondent Reporter Agent Inspector Detective Private Corporal
Ensign Seaman Pilot Astronaut Cosmonaut Lord Lady Sir Dame Baron Count Duke Marquess Earl Viscount Grand Crown
Presidents Premiers Chairmen Ministers Generals Senators Governors Ambassadors Kings Commodore Brigadier
Vice-President Secretary-General Vice-Premier Vice-Chairman""".split())


class Index(dict):
    """{first word: [(form, key), ...]}, with `words`: every word of every person's name, folded (a name's word at a
    sentence's head before a form makes it a longer name: STYLE 2)."""
    words = frozenset()


_FOLD = {"Đ": "D", "đ": "d", "’": "'", "‘": "'", "ʼ": "'", "Ø": "O", "ø": "o", "Ł": "L", "ł": "l", "ı": "i"}


class _FoldTable(dict):
    """str.translate's table for fold_keep, filled as letters are met."""
    def __missing__(self, o):
        ch = chr(o)
        f = _FOLD.get(ch)
        if f is None:
            d = unicodedata.normalize("NFD", ch)
            f = d[0] if d and o > 127 else ch
        self[o] = f
        return f


_FOLD_TABLE = _FoldTable()


def fold_keep(text):
    """The text with its marks off, letter for letter: the case and the length kept ('Hồ Chí Minh' -> 'Ho Chi Minh')."""
    return text if text.isascii() else text.translate(_FOLD_TABLE)


def VIET_PLACES():
    from .check import VIET_PLACES as v
    return v


def running_forms(name):
    """A name entry's own name in running order (STYLE 1): 'Rusk, Dean' -> ['Dean Rusk']; 'Byrd, Harry F., Jr.' ->
    ['Harry F. Byrd, Jr.', 'Harry F. Byrd Jr.']; 'Mao Zedong' -> its forms (lives.name_forms), the inverted ones
    left out. A surname alone gives none."""
    from . import lives
    if lives.natural(name):
        return [f for f in lives.name_forms(name) if "," not in f and f.strip()]
    bare = re.sub(r"\s*\([^)]*\)", "", name)
    parts = [x.strip() for x in bare.split(",")]
    sur, given, suf = parts[0], (parts[1] if len(parts) > 1 else ""), (parts[2] if len(parts) > 2 else "")
    if not given or not sur:
        return []
    if suf:
        return [f"{given} {sur}, {suf}", f"{given} {sur} {suf}"]
    return [f"{given} {sur}"]


def table(series):
    """{first word (folded, case kept): [(form folded, key), ...] longest first}, and {key: name}: every form that
    names one person (STYLE 1). Built once a series (lives' cache)."""
    from . import lives
    return lives.cached("name-untagged", lambda: _table(series))


def _table(series):
    from . import lives
    from .build import Linker
    ev = lives.everyone(series)
    owners, names = {}, {}
    byword = {}                          # a folded word of a name -> the persons whose names hold it
    for p in ev:
        k = lives.key_of(p["name"])
        names[k] = p["name"]
        for f in running_forms(p["name"]):
            owners.setdefault(fold_keep(f), set()).add(k)
        for n in p["names"] | {p["name"]}:
            head = n.split(",")[0] if "," in n else n
            for w in store.fold(re.sub(r"\s*\([^)]*\)", "", head)).split():
                byword.setdefault(w, set()).add(k)
    allnames = {lives.key_of(p["name"]): p["names"] | {p["name"]} for p in ev}
    by_fold = {}                         # the same form, case and stops aside, of two persons
    for f, ks in owners.items():
        by_fold.setdefault(store.fold(f), set()).update(ks)
    index = Index()
    index.words = frozenset(w for ns in allnames.values() for n in ns
                            for w in store.fold(re.sub(r"\s*\([^)]*\)", "", n)).split())
    places = set(PLACE_FORMS) | {store.fold(x) for x in VIET_PLACES()}
    for f, ks in owners.items():
        ks = by_fold[store.fold(f)]
        if len(ks) != 1 or store.fold(f) in places:
            continue
        k, = ks
        words = store.fold(f).split()
        if not words:
            continue
        others = set().union(*(byword.get(w, set()) for w in words)) - {k}
        if any(Linker._token_fits(f, n) for o in others for n in allnames[o]):
            continue
        first = re.match(r"[A-Z][A-Za-z]*", f)
        if first:                        # a form opening lower-case ('al-...') is not looked for
            index.setdefault(first.group(0), []).append((f, k))
    for v in index.values():
        v.sort(key=lambda x: -len(x[0]))
    return index, names


_PROT = re.compile(r"\*[^*]+\*|\]\([^)]*\)|https?://\S+")
_WORD = re.compile(r"(?<![\w'.-])[A-Z][A-Za-z]*")     # a capitalized word's letters: the index's key


def hits(text, index, why=None):
    """[(start, end, key)]: each form of a person `text` names (STYLE 1, 2), the longest at each place, left to right.
    `why`, a list, takes (start, end, key, reason) for each form found and set aside (for review)."""
    if not text:
        return []
    t = fold_keep(text)
    prot = [m.span() for m in _PROT.finditer(t)]
    out, pos = [], 0
    for m in _WORD.finditer(t):
        a = m.start()
        if a < pos:
            continue
        cands = index.get(m.group(0))
        if not cands:
            continue
        for f, k in cands:
            b = a + len(f)
            if not t.startswith(f, a):
                continue
            nxt = t[b:b + 1]
            if nxt and (nxt.isalnum() or nxt == "-" or nxt == "'" and t[b + 1:b + 2].isalpha() and t[b + 1:b + 2] != "s"):
                continue
            reason = _aside(t, a, b, f, prot, getattr(index, "words", ()))
            if reason:
                if why is not None:
                    why.append((a, b, k, reason))
                break
            out.append((a, b, k))
            pos = b
            break
    return out


def _aside(t, a, b, f, prot, words=()):
    """Why the form at t[a:b] names no person here (STYLE 2), or None."""
    if any(x <= a < y for x, y in prot):
        return "title or link"
    rest = t[b:b + 40]
    if not re.search(r",?\s+(?:Jr|Sr|II|III|IV)\.?$", f) and SUFFIX_AFTER.match(rest):
        return "suffix after"
    if NAMED_FOR.match(rest) or CANON.match(rest):
        return "named for"
    if re.match(r"\s+[A-Z]", rest):
        return "capital after"
    before = t[max(0, a - 40):a]
    if SHIP.search(before):
        return "ship"
    if re.search(r"(?<![\w])(?:the|a|an) $", before):
        return "named for"                    # the Chiang Kai-shek clique, the C. Turner Joy, a John F. Kennedy stamp
    if re.search(r"(?<![\w])(?:Mrs\.?|Mme\.?) $", before) and not re.search(r"(?:Madame|Mrs|Mme)\b", f):
        return "his wife"                     # Mrs. John F. Kennedy
    if THOUGHT_OF.search(before):
        return "named for"
    pm = re.search(r"(\S+) $", before)
    if pm:
        pw = pm.group(1)
        if re.fullmatch(r"[A-Z]\.", pw):
            return "initial before"
        if pw[:1].isupper() and pw[-1:].isalpha() and not re.search(r"'s?$", pw) and \
                pw.split("-")[-1].rstrip(".") not in TITLES:
            head = t[:a - len(pw) - 1].rstrip()
            initial = not head or head[-1] in ".!?:;\"(\u2014"
            if not initial or store.fold(pw) in words:
                return "capital before"      # mid-sentence, or a name's word at a sentence's head: a longer name
    return None


def tagged(e, alias):
    """The keys the entry's `name:` tags give, each FRUS form joined in another's entry taken as his (STYLE 3)."""
    ks = set()
    for tg in e.get("tags") or []:
        tg = str(tg)
        if tg.startswith("name:"):
            ks.add(tg[5:])
            ks.add(alias.get(tg[5:], tg[5:]))
    return ks


def _run_after(text, b):
    """The characters written right after a name ('Chen Yi 陈毅'), or ''."""
    m = re.match(rf" ({_CJK}+)", text[b:b + 12])
    return m.group(1) if m else ""


def entry_hits(e, index, alias):
    """[(key, the words of `c` that name him, the characters after them, tagged)] for each form `c` holds."""
    have = tagged(e, alias)
    out = []
    for c in store.as_list(e.get("c")):
        if isinstance(c, str):
            for a, b, k in hits(c, index):
                out.append((k, c[a:b], _run_after(c, b), k in have or alias.get(k, k) in have))
    return out


def other_chars(run, known):
    """Whether the characters after a name are another man's (STYLE 2): his own, as the calendar writes them where it
    tags him, share none of their given name's with these, the surname aside ('its drafter Chen Yi 陳逸', not the
    marshal, 陈毅 or 陳毅, whose 陳 the drafter shares; but 陳毅 is he)."""
    if not (run and known):
        return False
    given = lambda c: set(c[1:]) if len(c) > 1 else set(c)
    return not any(run == c or given(run) & given(c) for c in known)


def chars_of(series):
    """{key: the characters the calendar writes after his name where it tags him}: one pass, kept (lives' cache)."""
    from . import lives

    def make():
        index, _ = table(series)
        alias = lives._CACHE.get("frus-alias", {})
        out = {}
        for e in calendar_entries(series):
            for k, _, run, ok in entry_hits(e, index, alias):
                if ok and run:
                    out.setdefault(k, set()).add(run)
        return out
    return lives.cached("name-untagged-chars", make)


def calendar_entries(series):
    for lst in series.lists.values():
        if lst.kind == "calendar":
            for _, e in lst.entries():
                if not str(e.get("id", "")).startswith(f"{lst.key}.thread."):
                    yield e


def entry_findings(e, index, alias, chars=None, found=None):
    """[(key, the words of `c` that name him)] for each person `c` names whom the entry does not tag (STYLE 1-4),
    each person once. `chars`: chars_of, called only where characters follow a name; `found`: entry_hits, if known."""
    if str(e.get("id", "")).startswith("cal.thread.") or "ok:" + RULE in (e.get("tags") or []):
        return []
    out, seen = [], set()
    for k, words, run, ok in (entry_hits(e, index, alias) if found is None else found):
        if ok or k in seen:
            continue
        if run and chars is not None and other_chars(run, chars().get(k)):
            continue
        seen.add(k)
        out.append((k, words))
    return out


def message(k, words, names):
    return (f"c names {words!r}, {names.get(k, k)}, without the tag name:{k}: add it, and the name to 'Names:' "
            f"(the names op), or tag ok:{RULE}")


def findings(series, entries=None):
    """[(id, key, words)] for the calendar entries given (all, by default) whose `c` names a person they do not tag.
    The whole calendar in one pass: the characters each tagged person is written with learned on the way."""
    from . import lives
    index, names = table(series)
    alias = lives._CACHE.get("frus-alias", {})
    if entries is None:
        rows = [(e, entry_hits(e, index, alias)) for e in calendar_entries(series)]
        if "name-untagged-chars" not in lives._CACHE:
            known = {}
            for _, hs in rows:
                for k, _, run, ok in hs:
                    if ok and run:
                        known.setdefault(k, set()).add(run)
            lives._CACHE["name-untagged-chars"] = known
    else:
        rows = [(e, None) for e in entries]
    out = []
    for e, hs in rows:
        for k, words in entry_findings(e, index, alias, lambda: chars_of(series), hs):
            out.append((e["id"], k, words))
    return out


def problems(series):
    """(id, message) for every calendar entry whose `c` names a person it does not tag ([name-untagged])."""
    yield from messages(series, [part(series, calendar_entries(series))])
    for eid, _, msg in wide_findings(series):
        yield eid, msg


def part(series, entries):
    """What the calendar entries given hold for this check, each read by itself (sheets.py keeps it a file at a time):
    `chars`, the characters written after a tagged person's name; `open`, (id, entry_hits' untagged forms); `words`,
    `polls`, `tags`, for the wider check's table (wide_words)."""
    from . import lives
    entries = list(entries)
    index, _ = table(series)
    alias = lives._CACHE.get("frus-alias", {})
    chars, open_ = [], []
    for e in entries:
        hs = entry_hits(e, index, alias)
        chars += [(k, run) for k, _, run, ok in hs if ok and run]
        mine = [h for h in hs if not h[3]]
        if mine and "ok:" + RULE not in (e.get("tags") or []):
            open_.append((e["id"], mine))
    lower, polls, tags = wide_words(entries, alias)
    return {"chars": chars, "open": open_, "words": lower, "polls": polls, "tags": tags}


def messages(series, parts):
    """The full forms' findings (STYLE 1-4), from the parts in the calendar's order."""
    index, names = table(series)
    known = {}
    for p in parts:
        for k, run in p["chars"]:
            known.setdefault(k, set()).add(run)
    for p in parts:
        for eid, found in p["open"]:
            for k, words in entry_findings({"id": eid}, index, {}, lambda: known, found):
                yield eid, message(k, words, names)



# ---------------------------------------------------------------- the wider check (STYLE 6-9)
# The owner, Dec. 21, 2026, on Barjot and Ortoli ("Admiral Barjot", no name entry) and Schlesinger ("Schlesinger's
# journal", a bare surname) of Jan. 23, 1960: "our general problem of under-naming".

# The words the calendar writes as a title: before the surname of a person the entry tags, mid-sentence, and also in
# lower case ('the governor') or as an abbreviation ('Gen.'). Counted over the calendar by tools/names/title_words.py
# (Dec. 21, 2026) and kept here, the given names, places and particles among its words left out (STYLE 6).
TITLE_WORDS = set("""Mrs. Mr. Dr. Gen. Gov. Col. Rep. Sen. Maj. Capt. Rev. Prof. Gens. Lt. Adm. Sgt. Mme. Msgr.
President Minister Ambassador Governor Chairman General Prince Princess Senator King Queen Mayor Secretary Comrade
Premier Marshal Judge Representative Admiral Senators Colonel Justice Brigadier Sheriff Speaker Cardinal Generals
Emperor Chancellor Governors Captain Commander Ministers Ambassadors Congressman Congresswoman Deputy Major Sir Mayors
Pastor Premiers Councilman Superintendent Father Director Counselor Consul Lieutenant Sister Comrades Lord Lady
Madame Miss Archbishop Pope Bishop Reverend Monsignor Shah Sheikh Sultan Emir Dame Baron Count Duke Earl Commodore
Ensign Sergeant Corporal Professor Chairwoman Generalissimo Vice-Premier Vice-Chairman Vice-President
Secretary-General Undersecretary Commissioner Envoy Prefect Commandant Rabbi Senora Senor Mesdames Messrs.
Secretaries Chiefs""".split())
# 'Secretary of State Rusk': an office with its department is a title whole
OF_OFFICE = (r"(?:Secretary|Secretaries|Minister|Ministers) of (?:the )?"
             r"(?:State|Defense|Commerce|Treasury|Labor|Agriculture|Interior|Army|Navy|Air Force|Justice|Finance)")
_TITLE = re.compile(r"(?<![\w'.-])(?:" + OF_OFFICE + "|" +
                    "|".join(sorted((re.escape(t) for t in TITLE_WORDS), key=len, reverse=True)) + r")(?![\w'-]) ")
_PARTICLE = r"(?:de|du|da|dos|van|von|der|den|la|le|di|del|bin|ibn|al-)"
_NAMEW = r"(?:[A-Z]\.|[A-Z][A-Za-z'-]*)"
_RUN = re.compile(rf"(?:{_PARTICLE} )?{_NAMEW}(?: (?:{_PARTICLE} )?{_NAMEW}){{0,3}}")
# a word after a title that makes it no person's: a body, a firm, a day, a word that opens a sentence or phrase
NOT_A_NAME = set("""Motors Electric Dynamics Accounting Services Assembly Staff Staffs Headquarters Council Court Courts
Office Conference Committee Command Hospital Monday Tuesday Wednesday Thursday Friday Saturday Sunday January February
March April May June July August September October November December Jan Feb Mar Apr Jun Jul Aug Sep Sept
Oct Nov Dec Mrs Mr The A An And Of In On At For To By With From As His Her Their Its This That""".split())
# a title and a name that are a firm's or a contest's ('General Mills', 'Miss Black America')
THINGS = re.compile(r"General (?:Mills|Foods|Motors|Electric|Dynamics|Tire|Telephone)|Miss (?:Black )?(?:America|"
                    r"Universe|World)|Lord (?:Privy|Chancellor)|King (?:Ranch|Features|Kong)")
# a title for a woman: her husband's surname follows it, so no man the thread tags is offered ('Mrs. Percy')
WIFE_TITLES = {"Mrs.", "Mme.", "Madame", "Lady", "Miss", "Mesdames", "Senora"}
PLACE_AFTER = re.compile(r"\s+(?:[Cc]ounty|[Ii]sland|[Pp]rovince|[Pp]ark|[Hh]otel|[Bb]ay|[Ss]ound|[Rr]iver|[Ll]ake|"
                         r"[Mm]ountains?|[Ff]ort|[Hh]ouse|[Pp]alace|[Mm]ansion|[Cc]olleges?|[Hh]ospital|"
                         r"[Cc]hurch|[Cc]athedral|[Cc]hapel|[Ss]hrine|[Tt]emple|[Hh]arbor|[Cc]anal|[Dd]am)\b")
_HEAD = ".!?:;\"(\u2014"
# a pollster's name is his poll's ('Gallup, late August: ...', 'Harris in Oregon'): the names the calendar writes
# before 'Poll' or 'Survey', or after an article before 'poll' or 'survey' ('the Gallup Poll', 'a Harris poll'; STYLE 8)
_POLL = re.compile(r"(?:(?<![\w'-])(?:[Tt]he|[Aa]n?) ([A-Z][a-z]+) (?:[Pp]oll|[Ss]urvey)|(?<![\w'-])([A-Z][a-z]+) (?:Poll|Survey))s?\b")


class Wide:
    """What the wider check reads, built once a series (STYLE 6-9). `index`, the full forms' (table); `lower`, the
    words the calendar's `c` writes in lower case; `surwords`, every word of a person's surname; `places`, the
    gazetteer's names, folded; `words` {key: the folded words of all his forms}; `thread` {thread: {first word:
    [(surname form, keys)]}}, the surnames of the persons each thread's entries tag; `names` {key: name};
    `longer`, the words of every person's name and every place's: one before a surname at a sentence's head makes
    a longer name ('Biên Hòa.')."""
    def __init__(self, index=None, lower=(), surwords=(), places=(), words=None, thread=None, names=None,
                 longer=()):
        self.index = index if index is not None else Index()
        self.lower, self.surwords, self.places = set(lower), set(surwords), set(places)
        self.words, self.thread, self.names = words or {}, thread or {}, names or {}
        self.longer = frozenset(longer) | getattr(self.index, "words", frozenset())


def surname_forms(name, givens=()):
    """The forms of a person's surname a line may write alone (STYLE 8), folded, the case kept: 'Schlesinger, Arthur
    M., Jr.' -> ['Schlesinger']; a name in its own order its first word and its last ('Ngô Đình Diệm' -> ['Ngo',
    'Diem']), the first not where it is a given name of the series' persons (`givens`, folded: 'Jan Badenhorst' ->
    ['Badenhorst']); never a word of one letter or one opening lower-case ('de Gaulle, Charles' -> [])."""
    from . import lives
    bare = re.sub(r"\s*\([^)]*\)", "", name).strip()
    if not bare:
        return []
    if lives.natural(name) or "," not in bare:
        w = fold_keep(bare).split()
        out = ([w[0]] if len(w) == 1 or store.fold(w[0]) not in givens else []) + ([w[-1]] if len(w) > 1 else [])
    else:
        out = [fold_keep(bare.split(",")[0].strip())]
    return [f for f in dict.fromkeys(out) if len(f) > 1 and f[:1].isupper() and not f.isupper() and f not in TITLE_WORDS]


def wide_table(series, read=None):
    """Wide for the series (lives' cache): the people from lives.everyone, the calendar read once (`read`: what
    wide_words gives for it, where the caller has it)."""
    from . import lives
    return lives.cached("name-untagged-wide", lambda: _wide_table(series, read))


def _wide_table(series, read=None):
    from . import lives, places
    index, names = table(series)
    ev = lives.everyone(series)
    alias = lives._CACHE.get("frus-alias", {})
    words, sur, surwords = {}, {}, set()
    givens = {w for p in ev if "," in p["name"] for w in lives.gtoks(lives.split_name(p["name"])[1]) if len(w) > 1}
    for p in ev:
        k = lives.key_of(p["name"])
        ws = set()
        for n in p["names"] | {p["name"]}:
            ws |= set(store.fold(re.sub(r"\s*\([^)]*\)", "", n)).replace(",", " ").split())
        words[k] = ws
        sur[k] = surname_forms(p["name"], givens)
        if "," in p["name"]:
            surwords |= set(store.fold(re.sub(r"\s*\([^)]*\)", "", p.get("sur") or "")).split())
    rows, _ = places._load()
    pl = place_names(rows)
    plw = {w for n in pl for w in n.split()}
    for p in ev:                         # a word of a name in its own order that is a place's word: no surname
        if "," not in p["name"] and len(p["name"].split()) > 1:   # alone ('Dong' of Pham Van Dong; Dong Hoi)
            k = lives.key_of(p["name"])
            sur[k] = [f for f in sur[k] if store.fold(f) not in plw]
    longer = plw | {w for ws in words.values() for w in ws}
    return build_wide(calendar_entries(series), alias, index, words, sur, surwords, names, pl, longer, read)


def place_names(rows):
    """The gazetteer's names, folded, without a State or an article ('Anniston, Ala.' -> 'anniston'); a name whose
    second word opens lower-case by its first word too ('Rio de Janeiro' -> 'rio')."""
    out = set()
    for r in rows:
        if r.get("name"):
            n = re.sub(r"^the ", "", r["name"].split(",")[0])
            out.add(store.fold(n))
            w = n.split()
            if len(w) > 2 and w[1][:1].islower():
                out.add(store.fold(w[0]))
    return out


def wide_words(entries, alias):
    """What the wider check's table reads of the calendar's entries: (the words `c` writes in lower case, the
    pollsters' names, {thread: the persons its entries tag})."""
    lower, polls, tags = set(), set(), {}
    for e in entries:
        for c in store.as_list(e.get("c")):
            if isinstance(c, str):
                lower.update(re.findall(r"(?<![\w'-])[a-z]+(?![\w'-])", fold_keep(c)))
                polls.update(x for m in _POLL.findall(fold_keep(c)) for x in m if x)
        th = e.get("thread")
        if not th:
            continue
        tags.setdefault(th, set()).update(alias.get(k, k) for k in tagged(e, alias))
    return lower, polls, tags


def build_wide(entries, alias, index, words, sur, surwords, names, places, longer=(), read=None):
    """Wide from the calendar's entries (or `read`, what wide_words gives for them) and the persons' words and
    surnames."""
    lower, polls, tags = read or wide_words(entries, alias)
    thread = {}
    for th, ks in tags.items():
        forms = thread.setdefault(th, {})
        for k in ks:
            for f in sur.get(k, ()):
                forms.setdefault(f, set()).add(k)
    byfirst = {}
    for th, forms in thread.items():
        d = byfirst[th] = {}
        for f, ks in forms.items():
            d.setdefault(f.split()[0], []).append((f, ks))
        for v in d.values():
            v.sort(key=lambda x: -len(x[0]))
    W = Wide(index, lower, surwords, places, words, byfirst, names, longer)
    W.polls = polls
    return W


def _names_words(e):
    """The folded words of the entry's 'Names:' line."""
    out = set()
    for n in store.as_list(e.get("n")):
        if isinstance(n, str):
            m = re.search(r"Names: (.*)$", n, re.S)
            if m:
                out |= set(store.fold(m.group(1)).replace(",", " ").replace(";", " ").split())
    return out


def _cited_makers(e):
    """The first word of each work card the entry's note cites ('[[w.gallup-poll]]' -> 'gallup'): a poll or a
    paper written by its maker's name alone ('Gallup, June 21-26: ...') is the work, not the man (STYLE 8)."""
    out = set()
    for n in store.as_list(e.get("n")):
        if isinstance(n, str):
            out |= set(re.findall(r"\[\[w\.([a-z]+)-", n))
    return out


def wide_hits(e, W, alias, why=None):
    """[(kind, the words of `c`, what it names, key or None)] for a calendar entry (STYLE 6-9): 'title', a title and
    a name no tag and no 'Names:' token covers a word of (the key where one person the thread tags fits it);
    'surname', a surname alone that fits one person the entry's thread tags, whom the entry does not tag. Each name
    once. `why`, a list, takes (kind, words, reason) for each set aside (for review)."""
    if str(e.get("id", "")).startswith("cal.thread.") or "ok:" + RULE in (e.get("tags") or []):
        return []
    have = tagged(e, alias)
    have |= {alias.get(k, k) for k in have}
    tw = set().union(*(W.words.get(k, set()) for k in have)) if have else set()
    cov = tw | _names_words(e)
    forms = W.thread.get(e.get("thread"), {})
    makers = _cited_makers(e)
    out, seen = [], set()
    for c in store.as_list(e.get("c")):
        if not isinstance(c, str):
            continue
        t = fold_keep(c)
        prot = [m.span() for m in _PROT.finditer(t)]
        busy = [(a, b) for a, b, _ in hits(c, W.index)]
        for m in _TITLE.finditer(t):
            got = _title_hit(t, m, W, cov, prot, busy)
            if not got:
                continue
            a, b, names, reason = got
            if reason != "a title":          # the next title, inside this run, opens the name
                busy.append((a, b))
            if reason:
                if why is not None:
                    why.append(("title", c[a:b], reason))
                continue
            run = " ".join(w for w in t[m.end():b].split() if not re.fullmatch(r"[A-Z]\.", w))
            if ("title", run) in seen:
                continue
            seen.add(("title", run))
            fw = {store.fold(w) for w in names}
            fits = {k for v in forms.values() for _, ks in v for k in ks if fw <= W.words.get(k, set())}
            if m.group(0).strip() in WIFE_TITLES:
                fits = set()
            out.append(("title", c[a:b], run, fits.pop() if len(fits) == 1 else None))
        for m in _WORD.finditer(t):
            a = m.start()
            if any(x <= a < y for x, y in busy):
                continue
            got = _surname_hit(t, a, forms, W, tw, have, prot, makers)
            if not got:
                continue
            b, f, k, reason = got
            if reason:
                if why is not None:
                    why.append(("surname", c[a:b], reason))
                continue
            if ("surname", k) in seen:
                continue
            seen.add(("surname", k))
            out.append(("surname", c[a:b], f, k))
    return out


def _title_hit(t, m, W, cov, prot, busy):
    """(start, end, the name's words, the reason it names no person here or None) for a title at m and the name
    after it (STYLE 6, 7), or None where no name follows."""
    a, b = m.start(), m.end()
    r = _RUN.match(t, b)
    if not r:
        return None
    ws = r.group(0).split()
    for i, w in enumerate(ws):           # a possessive ends the name ('Mr. Khrushchev's Downfall')
        if re.search(r"'s?$", w):
            ws = ws[:i + 1]
            break
    while ws and re.fullmatch(r"[A-Z]\.|" + _PARTICLE, ws[-1]):
        ws.pop()                         # an initial at a stop ('... of the U.S.'), a particle alone
    if not ws:
        return None
    ws[-1] = re.sub(r"'s?$", "", ws[-1])
    end = b + len(" ".join(ws))
    names = [w for w in ws if not re.fullmatch(r"[A-Z]\.|" + _PARTICLE, w)]
    reason = None
    if any(w in TITLE_WORDS or w + "." in TITLE_WORDS for w in names):
        reason = "a title"               # a chain of titles ('Air Vice Marshal Ky'): the last one opens the name
    elif any(x <= a < y for x, y in prot):
        reason = "title or link"
    elif THINGS.match(t, a):
        reason = "not a name"
    elif any(x <= b < y or x < end <= y for x, y in busy):
        reason = "a full form"
    elif any(w in NOT_A_NAME or w.isupper() and len(w) > 1 for w in names) or \
            PLACE_AFTER.match(" " + " ".join(names[1:])):
        reason = "not a name"
    elif store.fold(names[0]) in W.lower and store.fold(names[0]) not in W.surwords:
        reason = "a word"
    elif store.fold(" ".join(ws)) in W.places or store.fold(names[0]) in W.places:
        reason = "a place"
    elif NAMED_FOR.match(t[end:end + 40]) or CANON.match(t[end:end + 40]) or PLACE_AFTER.match(t[end:end + 40]):
        reason = "named for"
    elif SHIP.search(t[max(0, a - 40):a]) or re.search(r"(?<![\w])(?:the|a|an) $", t[max(0, a - 6):a]):
        reason = "named for"
    elif any(store.fold(w) in cov for w in names):
        reason = "covered"
    return a, end, names, reason


def _surname_hit(t, a, forms, W, tw, have, prot, makers=()):
    """(end, the form, key, the reason it names no person here or None) for a surname alone at t[a:] that the
    persons the thread tags have (STYLE 8), or None."""
    for f, ks in forms.get(t[a:].split(" ", 1)[0].split("'")[0].rstrip(".,;:)"), ()):
        b = a + len(f)
        if not t.startswith(f, a):
            continue
        nxt = t[b:b + 1]
        if nxt and (nxt.isalnum() or nxt == "-" or nxt == "'" and t[b + 1:b + 2].isalpha() and t[b + 1:b + 2] != "s"):
            continue
        ks = set(ks)
        if ks & have or store.fold(f) in tw:
            return None                  # a person the entry tags has the name
        if len(ks) != 1:
            return b, f, None, "two persons"
        k, = ks
        if any(x <= a < y for x, y in prot):
            return b, f, k, "title or link"
        if store.fold(f) in W.places:
            return b, f, k, "a place"
        if store.fold(f) in NATIONS() or f in NOT_A_NAME:
            return b, f, k, "a word"
        if store.fold(f) in makers and t[b:b + 1] != "'" or f in getattr(W, "polls", ()):
            return b, f, k, "a work"
        reason = _aside(t, a, b, f, prot, W.longer) or _longer_before(t, a)
        if reason:
            return b, f, k, reason
        head = t[:a].rstrip()
        if (not head or head[-1] in _HEAD) and store.fold(f) in W.lower:
            return b, f, k, "a word at a sentence's head"
        return b, f, k, None
    return None


def NATIONS():
    from .lives import NATIONS as n
    return n


# words that open a sentence before a surname without making a longer name ('After Rusk's talk')
FUNCTION = set("""The A An And But Or Nor For So Yet By At In On Of To From With Without After Before Since Until When
While As If Though Although Because Then Now Later Earlier Also Again Only Even Both Either Neither Not No Here There
Meanwhile Next First Second Third Last Thus Still Once Over Under Through Between Among Against About Around Behind
Beside Besides Beyond During Except Inside Into Near Outside Per Toward Towards Upon Within Via Across Along Despite
Following Unlike Like According Asked Says Said Did Does Do Has Had Have Is Was Were Are Will Would Could Should May
Might Must He She It They We I You His Her Its Their Our My Your This That These Those What Which Who Whom Whose
Where Why How All Some Any Each Every Many Most Much More Few Several Such Other Another Same Dear Mr Mrs""".split())


def _longer_before(t, a):
    """'capital before' for a surname alone (STYLE 8), past the punctuation the full forms' check stops at: a
    capitalized word before it, after a bracket, a quotation mark or a dash ('(Mười Đồng)', 'Saigon–Gia Định'), or
    at a sentence's head ('Census Day'), makes a longer name; a title, a possessive, or a word that opens a sentence
    ('After', 'By') does not."""
    m = re.search(r"(\S+) $", t[max(0, a - 40):a])
    if not m:
        return None
    pw = re.split(r"[-\u2013\u2014/]", m.group(1).lstrip("([\"'\u201c\u2018"))[-1]
    if not pw[:1].isupper() or not pw[-1:].isalpha() or re.search(r"'s?$", pw) or pw in TITLE_WORDS \
            or pw + "." in TITLE_WORDS or pw in FUNCTION:
        return None
    return "capital before"


def wide_message(kind, words, what, k, names, thread=None):
    if kind == "title":
        if k:
            return (f"c names {words!r} by a title, and no `name:` tag or 'Names:' name covers {what!r}: of the "
                    f"persons the thread tags, {names.get(k, k)} fits; tag name:{k} and add the name to 'Names:' "
                    f"(the names op), or tag ok:{RULE}")
        return (f"c names {words!r} by a title, and no `name:` tag or 'Names:' name covers {what!r}: tag the "
                f"person and add the name to 'Names:' (the names op); where the series has no name entry for him, "
                f"add a register row first (sources/people.yaml, notes/guide/names.md); or tag ok:{RULE}")
    return (f"c names {words!r}, a surname alone, which of the persons the thread {thread or ''} tags only "
            f"{names.get(k, k)} has; the entry does not tag him: add name:{k} and the name to 'Names:' "
            f"(the names op), or tag ok:{RULE}")


def wide_findings(series, entries=None):
    """[(id, what, message)] for the calendar entries given (all, by default): STYLE 6-9. `what`, the name the
    finding is on ('title:Barjot', 'surname:<key>'): patch-check's key for a finding the entry had before."""
    from . import lives
    W = wide_table(series)
    alias = lives._CACHE.get("frus-alias", {})
    out = []
    for e in (calendar_entries(series) if entries is None else entries):
        for kind, words, what, k in wide_hits(e, W, alias):
            tag = f"title:{what}" if kind == "title" else f"surname:{k}"
            out.append((e["id"], tag, wide_message(kind, words, what, k, W.names, e.get("thread"))))
    return out
