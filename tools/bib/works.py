"""The works catalogue: one card a work, every list entry and citation pointing to it.

    works/<letter>.yaml     the cards, grouped by the first letter of the card's id after "w." (works/b.yaml)

Everything outside this module asks it, and nothing else reads the cards (see "the interface" below). A card:

    - id: w.beschloss-crisis-years           # permanent; never renamed or reused
      author: [Michael R. Beschloss]          # running order, as printed
      title: 'The Crisis Years: Kennedy and Khrushchev, 1960–1963'
      year: '1991'
      n: Interviews with nearly everyone.     # the card note: true of the work wherever it is listed
      tags: [topic:berlin]

A card is structured (fields; the citation is rendered from them, `render`) or verbatim (`c`, the citation as written,
where the fields cannot yet render it exactly); either way `fields` gives author, title and year for sorting,
short forms and queries. Fields of a structured card:

    author, editor, translator, director   lists of names in running order
    title                                   the italic title, subtitle and all
    year                                    as printed ('1991', '1962–66')
    paren                                   the parenthetical when it is more than roles and a year ('2d ed. 1999')
    journal, vol, page, link                an article: '45 Diplomatic Hist. 330', linked to `link`
    online                                  a link printed after the citation: '([online](…))'
    in                                      the card this one is part of (a chapter in a volume, a volume in a set);
                                            its fields fill what this card lacks
    kind                                    book, article, chapter, volume, set, film, thesis (where not plain)
    files_under                             the writer whose texts a compilation collects, its heading on the A–Z
                                            page ('Wolf Ladejinsky' for his Selected Papers, Walinsky ed.)
    also_under                              names the work is also entered under on the A–Z page beyond those its
                                            fields give (a pseudonym's writer)
    place, publisher                        where it was published and by whom, kept and not shown (STYLE 11)

STYLE:
 1. A list entry points to its card (`work: w.…`, or a list for several) and keeps its own note (the listing note);
    the card's note (the card note) is shown first, then the listing note. A listing may replace the card note
    (`card_note: replace`) or leave it out (`card_note: omit`).
 2. Under a person's subject line (a memoir, a biography section) the author named by the subject line is not
    repeated: the citation starts at the title, as the lists have always printed it (`byline` keeps it). A listing of
    several works by one author names the author at the first only (`ditto: true`).
 3. Editions, translations and chapters are cards of their own; a chapter or a volume points to its container
    (`in`), and takes from it what it lacks. A multi-volume work's short form is Bluebook's: "Logevall, Title,
    2 CHVW 123".
 4. Tags pass down: a card answers a tag query for its own tags and those of every card it is `in`.
 5. No publisher: a book's parenthetical gives its editors, edition and year, as Bluebook's does ("(2d ed. 1999)"), not
    its press ("University of North Carolina Press, 2007" is "2007"). Excepted: a work published before 1900 keeps its
    place of publication (the city) and its publisher ("Venice, Vitale Mascardi 1665"); a publisher's edition named as
    such ("Random House ed. 1966"); a film's or a program's network. `check` warns on a press in `paren` [publisher].
 6. A count of volumes stands after the title, before the parenthetical: "*Reporting Vietnam*, 2 vols. (1998)". A card
    writes it at the head of `paren` ("2 vols., 1998"), and `render` puts it outside (`paren`).
 7. Periodicals by the Bluebook's abbreviations (T13 and T6), the 21st edition's where the Indigo Book (T12–T13)
    differs: "Int'l Sec." for *International Security* (the Bluebook abbreviates both "Security" and "Securities"
    "Sec."; the Indigo Book does not). The States by the Indigo Book's T12.1, which agrees with the Bluebook ("N.D.").
 8. A dissertation or thesis, like any unpublished work, prints its title in roman (Bluebook R17): "James H. Embrey,
    Reorienting Pacification: ... (1997) (Ph.D. dissertation, University of Kentucky)". Its card is verbatim, with no
    italics, `kind: thesis`; `thesis` reads its author, title and year.
 9. A numbered volume of a series whose volumes are cited apart (the Joint Chiefs' *National Policy* histories) takes
    `volume:` in Roman, printed after the title, in the full citation and the short form alike: "Walter S. Poole, *The
    Joint Chiefs of Staff and National Policy, 1961–1964*, VIII (2011)"; "Poole, *Joint Chiefs of Staff and National
    Policy*, VIII, 241" (the owner, Nov. 13, 2026: "rather than having ', Vol. 8' hard-coded in"). A set cited by one
    card, its volume in the pinpoint ("[[w.prezidium-tsk-kpss-1954]], I, 556"), prints the volume the same way at its
    first, full citation: "*Title*, I, 556 (2003–08)", not Bluebook's "1 *Title* 556".
10. A Chinese, Japanese or Korean title (the owner, Nov. 13, 2026: "Cards should carry, first, the standard
    Romanization, including macrons and in accented Pinyin where appropriate, second, the CJK, and third, a
    translation of the title, in square brackets"): `title` the romanization, `script` the title in its own script,
    `trans` the English translation: "Satō Eisaku, *Satō Eisaku nikki* 佐藤榮作日記 [The diary of Satō Eisaku]
    (1997–99)". An author or editor likewise, romanized then in script ("Satō Eisaku 佐藤榮作"); the short form is the
    romanization alone. The owner's rulings of the same night: Hanyu Pinyin without tone marks, in titles and names
    alike ("drop the tone marks everywhere, including in long titles"), its words divided by the PRC standard (GB/T
    16159: "Mao Zedong nianpu", not "Mao Zedong nian pu"); modified Hepburn keeps its macrons; a chronology (nianpu)
    is its compilers', not its subject's ("Mao isn't the author of his own nianpu"), so the compilers are its
    editors and its short form the title alone.
    The `script` is taken from a source that prints the characters (the book, a catalogue record, a work citing it in
    characters), never made up from a romanization (the owner, Nov. 19, 2026, of works cited in Roman form only:
    "Can we do so safely?"); a card without such a source has no `script` yet. A chapter's likewise, before its *in*.
11. `place` and `publisher` are kept on the card and shown on no page (the owner, Dec. 19, 2026: "It would be good to
    keep them somewhere, even if we don't display them"), as the cites give them ("Zhengzhou", "Henan renmin
    chubanshe"). One exception, STYLE 5's: a work published before 1900 with no `paren` prints them ("(Venice, Vitale
    Mascardi 1665)"). A reprint by another publisher prints what its `paren` says, as before.
12. A citation in the long form links the author and the whole title: the romanization, the characters and the English
    in brackets (`linked_head`; the owner, Dec. 19, 2026: "I thought we linked all three elements of CJK titles in long
    citations").
13. "Made public: [[w.x]] (1991; marking not seen)": where the card prints in full, its year stands already in its own
    parenthetical, and the note's is not said again: "(Hu Sheng ed., 1991) (marking not seen)" (`once`; the owner, Dec. 19,
    2026). A year that differs from the card's is kept.
"""
import os
import re

from . import markup, store
from .markup import plain

WORKS = os.path.join(store.ROOT, "works")

# ---------------------------------------------------------------- parsing a citation as the lists write it

NAME = r"[A-ZÀ-ɏḀ-ỿ][\wÀ-ɏḀ-ỿ.'’\-]*"
PERSON = re.compile(rf"^(?:{NAME}|de|van|von|der|du|da|di|la|le|al-[\w\-]+|[A-Z]\.)(?:,?\s+(?:{NAME}|de|van|von|der|du|"
                    rf"da|di|la|le|y|bin|ibn|al-[\w\-]+|[A-Z]\.(?:[A-Z]\.)*|Jr\.|Sr\.|II|III|IV))*$")
YEAR = r"\d{4}(?:[–-]\d{2,4})?"
ROLE = {"ed.": "editor", "eds.": "editor", "trans.": "translator", "dir.": "director"}


def is_person(s):
    return bool(PERSON.match(s)) and 1 <= len(s.split()) <= 7


SUFFIX = ("Jr.", "Sr.", "II", "III", "IV")


def split_names(s):
    """'A, B & C' -> [A, B, C]; 'A & B' -> [A, B]; 'Rod Andrew, Jr.' is one name."""
    parts = []
    for p in s.split(", "):
        head, _, rest = p.partition(" & ")
        if parts and head in SUFFIX:
            parts[-1] += ", " + head
            if rest:
                parts.append(rest)
            continue
        parts.append(p)
    last = parts.pop()
    if not re.search(r", (?:Jr\.|Sr\.|II|III|IV) & ", last) and " & " in last:
        return parts + last.split(" & ")
    return parts + [last]


def join_names(ns):
    if len(ns) == 1:
        return ns[0]
    if len(ns) == 2:
        return f"{ns[0]} & {ns[1]}"
    return ", ".join(ns[:-1]) + " & " + ns[-1]


def parse_paren(p):
    """'Melvin Small ed., 2011' -> {editor: [...], year}; '1991' -> {year}; else {paren, year}."""
    m = re.match(rf"^(?:(?P<names>[^()]+?) (?P<role>eds?\.|trans\.|dir\.), )?(?P<year>{YEAR})$", p)
    if m:
        out = {"year": m.group("year")}
        if m.group("names"):
            ns = split_names(m.group("names"))
            if not all(is_person(n) for n in ns):
                return {"paren": p, "year": m.group("year")}
            out[ROLE[m.group("role")]] = ns
            if m.group("role") == "eds." and len(ns) == 1 or m.group("role") == "ed." and len(ns) > 1:
                return {"paren": p, "year": m.group("year")}
        return out
    y = re.findall(YEAR, p)
    return {"paren": p, **({"year": y[-1]} if y else {})}


ONLINE = re.compile(r" \(\[online\]\((?P<url>[^)\s]+)\)\)$")


def parse(c, subject=None):
    """A citation as written -> a card's fields, or None where it is not a work this catalogue holds yet (a case,
    a law, a hearing, a speech, a web resource: primary documents come later). `subject` is the listing's subject
    line where the listing sits under a person (a memoir): the citation then starts at the title, and the author is
    the subject."""
    if not c or "*" not in c:
        return None
    t = plain(c)
    if re.search(r"\bv\. ", t) and re.search(r"\d+ (?:U\.S\.|F\.|S\. Ct\.|Cal\.|N\.Y\.|So\.|A\.|P\.|N\.E\.|N\.W\.|S\.E\.|S\.W\.)", c):
        return None
    if re.search(r"Stat\.|Exec\. Order|Fed\. Reg\.|Proclamation|Pub\. L\.|Hearings? Before|Cong\. Rec\.|"
                 r"H\.R\. Rep|S\. Rep|H\.R\. Doc|S\. Doc|Cong\.(?:,| \()", c):
        return None
    f = {}
    body = c
    m = ONLINE.search(body)
    if m:
        f["online"] = m.group("url")
        body = body[:m.start()]
    # the parenthetical at the end: the year and its company
    m = re.search(r" \(([^()]*(?:\([^()]*\)[^()]*)*)\)$", body)
    if not m:
        return None
    pa = parse_paren(m.group(1))
    if "year" not in pa:
        return None
    head = body[:m.start()]
    # an article: '*Title*, [45 J. 330](url)' or '*Title*, 45 J. 330'
    art = re.search(r"\*, (?:\[(?P<cite>\d+ [^\]]+? \d+)\]\((?P<link>[^)\s]+)\)|(?P<cite2>\d+ [A-Z][^*]*? \d+))$", head)
    if art:
        cite = art.group("cite") or art.group("cite2")
        cm = re.match(r"^(\d+) (.+) (\d+)$", cite)
        f.update(vol=cm.group(1), journal=cm.group(2), page=cm.group(3), kind="article")
        if art.group("link"):
            f["link"] = art.group("link")
        head = head[:art.start() + 1]
    m = re.match(r"^(?:(?P<auth>[^*]+?), )?\*(?P<title>[^*]+)\*$", head)
    if not m:
        return None
    if m.group("auth"):
        ns = split_names(m.group("auth"))
        if not all(is_person(n) for n in ns):
            return None
        f["author"] = ns
    elif subject and not pa.get("editor") and not f.get("journal"):
        f["author"] = [subject_name(subject)]
        f["_subject"] = True          # the listing prints no author: the subject line gives it
    f["title"] = m.group("title")
    f.update(pa)
    if f.get("director"):
        f["kind"] = "film"
    return f


def subject_name(s):
    """'Schlesinger, Arthur M., Jr.' -> 'Arthur M. Schlesinger Jr.'; 'Mao Zedong' as written."""
    s = plain(s).split(";")[0].strip()
    s = re.sub(r"\s*\([^)]*\)", "", s)
    if "," not in s:
        return s
    parts = [p.strip() for p in s.split(",")]
    sur, given, rest = parts[0], parts[1] if len(parts) > 1 else "", parts[2:]
    return " ".join(x for x in [given, sur] + rest if x)


# ---------------------------------------------------------------- rendering a card

# Bluebook's typefaces for law reviews (render(..., caps=True); the A–Z bibliography): a book's author and title, and
# a film's or an edited collection's title, in large and small caps; an article's or a chapter's author in roman, its
# title in italics, the journal or the collection it is in in large and small caps; an unpublished work (a thesis, a
# manuscript) as a paper. The caps are marked SC ... SC_END in the markup; the page turns them into its own element.
SC, SC_END = "\ue000", "\ue001"
PAPER = re.compile(r"dissertation|thesis|unpublished|manuscript|Ph\.D\.|M\.A\.", re.I)


def sc(t):
    return SC + t + SC_END


def caps_verbatim(c):
    """A verbatim citation in Bluebook's typefaces, read as well as its form allows: 'Author, *Title* ...' a book unless
    what follows the title is a journal or magazine, an *in*, or a paper's parenthetical."""
    if re.search(r"\*in\*|\*reprinted in\*|\*revised in\*", c):
        return re.sub(r"(\*(?:in|reprinted in|revised in)\* (?:\d+ )?)\*([^*]+)\*", lambda m: m.group(1) + sc(m.group(2)), c)
    m = re.match(r"^(?:(?P<a>[^*]+?), )?\*(?P<t>[^*]+)\*(?P<rest>.*)$", c)
    if not m or PAPER.search(m.group("rest")):
        return c
    rest = m.group("rest")
    if re.match(r"^[^,(*]*,\s*\[?\d+ (?!vols?\.)\[?[A-Z]|^, \[?[A-Z][\w.&' ]+\.?\]?(?:\([^)]*\))?,? (?:[A-Z][a-z]{2,4}\.? )?(?:\d|\[\d)", rest):
        # an article: the journal or magazine in caps ('45 Diplomatic Hist. 330', 'Foreign Affs., Oct. 1967')
        j = re.match(r"^([^,(*]*,\s*\[?\d+ \[?)([A-Z][^\[\]()\d]*?)(?=\]\(| \d)", rest) or \
            re.match(r"^(, \[?)([A-Z][\w.&' ]+\.)(?=\]?,)", rest)
        if j:
            rest = j.group(1) + sc(j.group(2)) + rest[j.end():]
        return (m.group("a") + ", " if m.group("a") else "") + f"*{m.group('t')}*" + rest
    return (sc(m.group("a")) + ", " if m.group("a") else "") + sc(m.group("t")) + rest


VOLS = re.compile(r"^(\d+ vols\.),?\s*")


def paren(p):
    """The parenthetical; a count of volumes stands before it, Bluebook's way: '*Title*, 2 vols. (1998)'."""
    m = VOLS.match(p)
    if m:
        return f", {m.group(1)}" + (f" ({p[m.end():]})" if p[m.end():] else "")
    return f" ({p})"


def imprint(f):
    """'Venice, Vitale Mascardi ' before the year of a work published before 1900, else '' (STYLE 11)."""
    y = re.match(r"\d{4}", str(f.get("year") or ""))
    who = ", ".join(str(f[k]) for k in ("place", "publisher") if f.get(k))
    return who + " " if who and y and int(y.group(0)) < 1900 else ""


def render(f, omit_author=False, cat=None, caps=False):
    """The full citation, as the lists print it. A card `in` another (a chapter in a volume) needs the catalogue
    (`cat`) to find it. caps: in Bluebook's typefaces (above)."""
    if f.get("in") and not f.get("c"):
        return render_part(f, omit_author, cat, caps)
    if f.get("c"):              # verbatim; one printed from the title on carries its author as a field
        c = f["c"]
        if f.get("author") and c.lstrip().startswith("*") and not omit_author:
            c = join_names(f["author"]) + ", " + c
        return caps_verbatim(c) if caps else c
    book = caps and not f.get("journal") and not PAPER.search(f.get("paren") or "") and f.get("kind") not in ("thesis", "article")
    out = ""
    if f.get("author") and not omit_author:
        out = (sc(join_names(f["author"])) if book else join_names(f["author"])) + ", "
    out += sc(f["title"]) if book else f"*{f['title']}*"
    if f.get("script"):                                # a CJK title in its own script, then its gloss (STYLE 10)
        out += f" {f['script']}"
    if f.get("trans"):
        out += f" [{f['trans']}]"
    if f.get("volume") and not f.get("journal"):       # a numbered volume of a series, in Roman (STYLE 9)
        out += f", {f['volume']}"
    if f.get("journal"):
        cite = f"{f['vol']} {sc(f['journal']) if caps else f['journal']} {f['page']}"
        out += ", " + (f"[{cite}]({f['link']})" if f.get("link") else cite)
    if f.get("paren"):
        out += paren(f["paren"])
    else:
        roles = [f"{join_names(f[r])} {lab}" for r, lab in (("editor", "eds." if len(f.get("editor") or []) > 1 else "ed."),
                                                           ("translator", "trans."), ("director", "dir."))
                 if f.get(r)]
        out += " (" + ", ".join(roles + [imprint(f) + str(f["year"])]) + ")"
    if f.get("online"):
        out += f" ([online]({f['online']}))"
    return out


def render_part(f, omit_author, cat, caps=False):
    """A chapter in its volume, Bluebook's way: 'Author, *Chapter*, *in* *Volume* 127 (Editor ed., 2006)'; ', at 223'
    where the volume's title ends in a number; in a volume of a set, the set's title after the volume's number
    ('*in* 2 *The Cambridge History of the Vietnam War* 123'). The volume's parenthetical and link close it."""
    vol = cat.get(f["in"]) if cat else None
    if vol is None:
        return f"{join_names(f['author'])}, *{f['title']}*" if f.get("author") else f"*{f['title']}*"
    ital = (lambda t: sc(t)) if caps else (lambda t: f"*{t}*")
    out = "" if omit_author or not f.get("author") else join_names(f["author"]) + ", "
    out += f"*{f['title']}*" + (f" {f['script']}" if f.get("script") else "") + (f" [{f['trans']}]" if f.get("trans") else "")
    out += ", *in* "
    vt = vol.get("title")
    if vol.get("in") and vol.get("vol"):                 # a volume of a set
        st = cat.get(vol["in"]) or {}
        out += f"{vol['vol']} {ital(st.get('title', ''))}"
        vt = st.get("title", "")
    else:
        out += ital(vt)
    if f.get("page"):
        out += (", at " if re.search(r"\d$", vt or "") else " ") + str(f["page"])
    shell = {k: v for k, v in vol.items() if k in ("editor", "translator", "paren", "year")}
    if "year" not in shell and vol.get("in"):
        shell.setdefault("year", (cat.get(vol["in"]) or {}).get("year"))
    roles = [f"{join_names(shell[r])} {lab}" for r, lab in (("editor", "eds." if len(shell.get("editor") or []) > 1 else "ed."),
                                                           ("translator", "trans.")) if shell.get(r)]
    out += paren(shell["paren"]) if shell.get("paren") else " (" + ", ".join(roles + [str(shell.get("year") or "")]) + ")"
    if vol.get("online"):
        out += f" ([online]({vol['online']}))"
    return out


def surname(name):
    words = [w for w in name.replace(".", ". ").split() if w not in ("Jr.", "Sr.", "II", "III", "IV")]
    return words[-1] if words else name


def short_title(title):
    return re.split(r"(?<=[\w\"”’')])[:?!]\s|\s—", title)[0]


PRIMARY = re.compile(r"\d Stat\.|Exec\. Order|Fed\. Reg\.|Proclamation|Pub\. L\.|Hearings? Before|Cong\. Rec\.|"
                     r"H\.R\. Rep|S\. Rep|H\.R\. Doc|S\. Doc|Cong\.(?:,| \()|U\.S\. Const")


def loose(c, subject=None):
    """For a citation `parse` cannot render: the fields a verbatim card is sorted, shortened and found by (the first
    italic title, the author before it, the last year), or None where it is no work (a case, a law, a hearing, a
    cross-reference: 'See II.B.')."""
    if not c or "*" not in c:
        return None
    t = plain(c)
    if re.search(r"\bv\. ", t) and re.search(r"\d+ (?:U\.S\.|F\.|S\. Ct\.|Cal\.|N\.Y\.|So\.|A\.|P\.)", c) or PRIMARY.search(c):
        return None
    if re.match(r"^(?:See|Cf\.|\*See)\b", c) or re.search(r"\*(?:ante|infra|supra|id)\.?\*", c):
        return None
    m = re.match(r"^(?:(?P<auth>[^*]+?), )?\*(?P<title>[^*]+)\*", c)
    if not m:
        return None
    f = {"c": c, "title": m.group("title")}
    if m.group("auth"):
        f["author"] = [re.sub(r"\s+with\s+.*$", "", a) for a in split_names(m.group("auth"))]
    elif subject:
        f["author"] = [subject_name(subject)]
        f["_subject"] = True
    y = re.findall(r"\b(1[5-9]\d\d|20\d\d)\b", plain(c))
    if y:
        f["year"] = y[-1]
    return f


def thesis(c):
    """A dissertation or thesis, its title in roman as Bluebook prints an unpublished work ('James H. Embrey,
    Reorienting Pacification: ... (1997) (Ph.D. dissertation, University of Kentucky)'): its author, title and year."""
    m = re.match(r"^(?P<auth>[^,]+(?:, (?:Jr|Sr)\.)?), (?P<title>.+?)(?: \((?P<year>\d{4})\))? "
                 r"\((?:Ph\.D\. dissertation|M\.A\. thesis|dissertation, )", c)
    if not m:
        return None
    return {"c": c, "author": [m.group("auth")], "title": m.group("title"),
            **({"year": m.group("year")} if m.group("year") else {})}


def fields_of(c, subject=None):
    """A citation as written -> a card's fields: structured where `render` gives the citation back exactly,
    verbatim (`c`) otherwise; None where it is no work the catalogue holds."""
    f = parse(c, subject)
    if f is not None and render(f, omit_author=bool(f.get("_subject"))) == c:
        return f
    return loose(c, subject)


def bucket(f):
    """Where to look for another printing of the same work: the first author's surname and the main title."""
    who = store.fold(surname(f["author"][0])) if f.get("author") else ""
    return who, re.sub(r"^(the|a|an) ", "", store.fold(short_title(f["title"])))


# ---------------------------------------------------------------- the inventory (Phase 0: read-only)

def listings(series, refs):
    """Every work a list entry cites: [(list, section, entry, citation, fields)], the calendar aside."""
    out = []
    for lst in series.lists.values():
        if lst.kind == "calendar":
            continue
        for sec, e in lst.entries():
            subj = e.get("s") if refs.is_person(lst, sec, e) else None
            for c in store.as_list(e.get("c")):
                f = fields_of(c, subj)
                if f is not None:
                    out.append((lst, sec, e, c, f))
    return out


def inventory(series):
    """A report of what the catalogue would hold, written for the owner (notes/works-inventory.md)."""
    import collections
    from .build import Linker
    from .markup import italics
    linker = Linker(series)
    refs = linker.refs
    L = listings(series, refs)
    total_lines = sum(len(store.as_list(e.get("c"))) for l in series.lists.values() if l.kind != "calendar"
                      for _, e in l.entries())
    cards = collections.OrderedDict()            # the full citation, author written -> listings
    for x in L:
        f = x[4]
        full = render({k: v for k, v in f.items() if k != "_subject"}) if not f.get("c") else \
            (join_names(f["author"]) + ", " + f["c"] if f.get("_subject") else f["c"])
        cards.setdefault(full, []).append(x)
    structured = sum(1 for v in cards.values() if not v[0][4].get("c"))
    multi = {k: v for k, v in cards.items() if len({(l.key, s.code) for l, s, *_ in v}) > 1}
    buckets = collections.defaultdict(list)
    for full, v in cards.items():
        buckets[bucket(v[0][4])].append(full)
    variants, editions = [], []
    for b, fulls in buckets.items():
        if len(fulls) < 2 or not b[1]:
            continue
        years = {cards[f][0][4].get("year") for f in fulls}
        (variants if len(years) < len(fulls) else editions).append(fulls)
    # notes
    same_note = diff_note = 0
    diffs = []
    for full, v in multi.items():
        notes = {plain(e.get("n") or "") for _, _, e, _, _ in v if len(store.as_list(e.get("c"))) == 1}
        notes.discard("")
        if len(notes) <= 1:
            same_note += 1
        else:
            diff_note += 1
            diffs.append((full, v))
    single_noted = sum(1 for v in cards.values() if len(v) == 1 and v[0][2].get("n") and len(store.as_list(v[0][2].get("c"))) == 1)
    several = sum(1 for l in series.lists.values() if l.kind != "calendar" for _, e in l.entries()
                  if len(store.as_list(e.get("c"))) > 1)
    # the calendar's citations
    cal = series.lists.get("cal")
    linked = unlinked_ref = full_only = other = shared = 0
    unl = []
    for _, e in cal.entries():
        n = e.get("n") or ""
        for m in re.finditer(r"\*([^*]+)\*", n):
            tail = n[m.end():m.end() + 200]
            ref = None
            for a, b2, key, code in refs.scan(tail, "cal"):
                ref = (a, key, code)
                break
            if re.match(r"\s*\((?:[^()]*\b(1[5-9]\d\d|20\d\d))\)", tail):
                full_only += 1
            elif ref and code_ok(ref, tail):
                x = linker.find_title(m.group(1), ref[1], ref[2])
                if x:
                    linked += 1
                else:
                    unlinked_ref += 1
                    unl.append((e["id"], m.group(1), tail[:ref[0] + 20]))
            elif ref and not re.search(r"[a-z)]\.\s+[A-Z]", tail[:ref[0]]):
                shared += 1                  # one of several titles before a single list and section
            else:
                other += 1
    w = []
    add = w.append
    add("# The works catalogue: inventory (Phase 0)")
    add("")
    add("Read-only: what the catalogue would hold if built from the lists as they stand. Written by `./bib works "
        "inventory`; nothing in the series changed. See `tools/bib/works.py`.")
    add("")
    add("## Citation lines in the lists (the calendar aside)")
    add("")
    add(f"- {total_lines} citation lines; {len(L)} are works the catalogue would hold; the rest are primary documents "
        "(cases, laws, orders, hearings, speeches), web resources, archives and cross-references, which wait.")
    add(f"- {len(cards)} cards: {structured} structured (rendered from fields, exactly as printed now), "
        f"{len(cards) - structured} verbatim (the citation kept as written; fields read from it for sorting and search).")
    add(f"- {len(multi)} cards listed in more than one place; {several} list entries cite several works at once.")
    add("")
    add("## Notes")
    add("")
    add(f"- Cards listed once, with a note: {single_noted}. The note becomes the card note (your default).")
    add(f"- Cards listed more than once: {same_note} with one note or none (it becomes the card note); "
        f"{diff_note} with differing notes (kept as listing notes, below).")
    add(f"- Entries citing several works keep their note as a listing note ({several}).")
    add("")
    add("## Probably one work, written differently")
    add("")
    add("Same author and main title, same year, different text. Phase 1 keeps them as separate cards (so no page "
        "changes); each group wants one form, and then they become one card.")
    add("")
    for g in sorted(variants, key=lambda g: g[0]):
        add("- " + "\n  - ".join([""] + [f"{f}  ({', '.join(sorted({l.abbr + ' ' + s.code for l, s, *_ in cards[f]}))})" for f in g]).lstrip("\n  - ").replace("\n  - ", "\n  - ", 1))
        add("")
    add("## Editions and printings of one work")
    add("")
    add("Same author and main title, different years: separate cards, as editions are. Listed so a translation or "
        "edition can point to its original (`translates:`, `edition_of:`) where wanted.")
    add("")
    for g in sorted(editions, key=lambda g: g[0]):
        add("- " + " · ".join(f"{f}  ({', '.join(sorted({l.abbr + ' ' + s.code for l, s, *_ in cards[f]}))})" for f in g))
    add("")
    add("## Listed in several places with differing notes")
    add("")
    for full, v in diffs:
        add(f"- {full}")
        for l, s, e, _, _ in v:
            if e.get("n"):
                add(f"  - {l.abbr} {s.code}: {plain(e['n'])}")
    add("")
    add("## The calendar's citations of works")
    add("")
    add(f"- Short titles followed by a list and section, matched to a list entry now: {linked}.")
    add(f"- Short titles followed by a list and section, not matched (the title or section does not answer): {unlinked_ref}.")
    add(f"- Full citations (a work found only in the calendar, cited in full): {full_only}. These become cards too.")
    add(f"- Short titles in a run sharing one list and section after the last (\"Ball, *Politics and Force Levels*; "
        f"Kaplan, *Wizards of Armageddon* (K–J Adm. II.D)\"): {shared}. Only the last title of such a run is linked now.")
    add(f"- Other italics (a newspaper, a ship, a word, a title with no reference): {other}.")
    add("")
    for eid, t, tail in unl:
        add(f"- {eid}: *{t}* {tail.strip()}")
    add("")
    add("## Suspected errors in the data")
    add("")
    add("Citations the parser reads one way and prints another: usually a misplaced italic or comma.")
    add("")
    for l, sec, e, c, f in L:
        g = parse(c, e.get("s") if refs.is_person(l, sec, e) else None)
        if g is not None and render(g, omit_author=bool(g.get("_subject"))) != c:
            add(f"- {l.abbr} {sec.code} `{e['id']}`: {c}")
    return "\n".join(w) + "\n"


def code_ok(ref, tail):
    """A reference that belongs to this title: none of another title's marks or a clause's end between them."""
    return not re.search(r"\*|;|[a-z]\.\s", tail[:ref[0]])


# ---------------------------------------------------------------- the interface: the catalogue and its questions

CARD_FIELDS = ["id", "kind", "author", "editor", "translator", "director", "title", "script", "trans", "volume", "journal", "vol", "page", "link",
               "paren", "year", "years", "place", "publisher", "online", "c", "in", "edition_of", "translates", "short", "files_under", "also_under", "n",
               "tags", "aliases"]


def letter(cid):
    ch = cid[2:3]
    return ch if ch.isalpha() else "0"


class Catalogue:
    """The cards, by id. Nothing outside this module reads works/ (STYLE: the interface)."""

    def __init__(self, root=store.ROOT):
        self.root = root
        self.dir = os.path.join(root, "works")
        self.cards = {}          # id -> the card as stored
        self.alias = {}
        self.file_of = {}
        if os.path.isdir(self.dir):
            for fn in sorted(os.listdir(self.dir)):
                if not fn.endswith(".yaml"):
                    continue
                doc = store.load_yaml(os.path.join(self.dir, fn)) or {}
                for c in doc.get("cards") or []:
                    self.cards[c["id"]] = c
                    self.file_of[c["id"]] = fn
                    for a in store.as_list(c.get("aliases")):
                        self.alias[a] = c["id"]
        self._fields = {}

    def get(self, cid):
        return self.cards.get(self.alias.get(cid, cid))

    def fields(self, cid):
        """The card's fields for sorting, short forms and queries: a verbatim card's read from its citation."""
        if cid not in self._fields:
            c = self.get(cid)
            if c is None:
                return None
            f = dict(loose(c["c"]) or thesis(c["c"]) or {}) if c.get("c") else {}
            f.update(c)
            self._fields[cid] = f
        return self._fields[cid]

    def chain(self, cid):
        """The card and every card it is `in`, nearest first."""
        out, seen = [], set()
        while cid and cid not in seen:
            c = self.get(cid)
            if c is None:
                break
            seen.add(cid)
            out.append(c)
            cid = c.get("in")
        return out

    def tags(self, cid):
        """Its own tags and every container's (STYLE 4)."""
        return [t for c in self.chain(cid) for t in store.as_list(c.get("tags"))]

    def render(self, cid, omit_author=False, caps=False):
        return render(self.get(cid), omit_author, self, caps)

    def save(self, cid=None):
        """Write the card files (all, or the one holding `cid`)."""
        groups = {}
        for c in self.cards.values():
            groups.setdefault(self.file_of.get(c["id"]) or f"{letter(c['id'])}.yaml", []).append(c)
        os.makedirs(self.dir, exist_ok=True)
        for fn, cs in groups.items():
            if cid and fn != self.file_of.get(cid):
                continue
            cs.sort(key=lambda c: c["id"])
            for c in cs:
                self.file_of[c["id"]] = fn
            store.dump_yaml({"cards": [order(c) for c in cs]}, os.path.join(self.dir, fn),
                            header=[f"The works catalogue: cards whose id begins w.{fn[:-5]}. "
                                    "The fields: tools/bib/works.py. Run ./bib check after editing."])


def order(c):
    out = {k: c[k] for k in CARD_FIELDS if k in c and c[k] not in (None, [], "")}
    out.update({k: v for k, v in c.items() if k not in out and not k.startswith("_")})
    return out


def omit_author(e, sec, card, prev=None):
    """Under a person's subject line the author it names is not repeated (STYLE 2), unless the listing says
    `byline: true` (or names the cards that print it: `byline: [w.…]`). In a listing of several works marked
    `ditto: true`, a work by the same authors as the one before it does not repeat them."""
    from .refs import Refs
    if e.get("ditto") and prev is not None and card.get("author") and card.get("author") == prev.get("author"):
        return True              # a listing of one author's works names the author once, at the first
    b = e.get("byline")
    if b is True or card["id"] in store.as_list(b) or not e.get("s") or not card.get("author") or \
            not Refs.is_people_section(sec):
        return False
    return store.fold(card["author"][0]) == store.fold(subject_name(e["s"]))


def listing_note(e, cards):
    """The note a listing shows: the card note, then its own (STYLE 1). A listing citing several works shows its own
    note alone."""
    own = e.get("n")
    if len(cards) != 1 or e.get("card_note") in ("replace", "omit"):
        return own
    cn = cards[0].get("n")
    return " ".join(x for x in (cn, own) if x) or None


def resolve(series):
    """Give each listing that points to cards its citation and notes, in memory (store.stored_form takes them off)."""
    cat = series.works
    for lst in series.lists.values():
        for sec, e in lst.entries():
            if not e.get("work"):
                continue
            ids = store.as_list(e["work"])
            cards = [cat.get(i) for i in ids]
            if any(c is None for c in cards):
                e["_missing"] = [i for i, c in zip(ids, cards) if c is None]
                continue
            cs = [render(c, omit_author(e, sec, c, cards[i - 1] if i else None), cat) for i, c in enumerate(cards)]
            shown_c = cs if isinstance(e["work"], list) else cs[0]
            shown_n = listing_note(e, cards)
            e["_derived"] = {"c": (shown_c, None), "n": (shown_n, e.get("n"))}
            e["c"] = shown_c
            if shown_n is None:
                e.pop("n", None)
            else:
                e["n"] = shown_n


# ---------------------------------------------------------------- where, and queries

def where(series):
    """card id -> [(list, section, entry)]: every listing that points to it (the reverse index; built once a run)."""
    if getattr(series, "_where", None) is None:
        out = {}
        for lst in series.lists.values():
            for sec, e in lst.entries():
                for cid in store.as_list(e.get("work")):
                    out.setdefault(series.works.alias.get(cid, cid), []).append((lst, sec, e))
        series._where = out
    return series._where


def attributes(series, cid):
    """What a card answers to in a query: its tags and its containers' (STYLE 4); and, worked out, kind:, year:,
    pub:1990s, author:<surname>, in:<list>, section:<list>.<code>, form:structured|verbatim."""
    cat = series.works
    f = cat.fields(cid) or {}
    out = set(cat.tags(cid))
    out.add("kind:" + (f.get("kind") or "book"))
    out.add("form:" + ("verbatim" if f.get("c") else "structured"))
    y = re.match(r"\d{4}", str(f.get("year") or ""))
    if y:
        out.add("year:" + y.group(0))
        out.add("pub:" + y.group(0)[:3] + "0s")
    for a in f.get("author") or []:
        out.add("author:" + store.slug(surname(a), 3))
    for lst, sec, _ in where(series).get(cid, []):
        out.add("in:" + lst.key)
        out.add(f"section:{lst.key}.{sec.code}")
    return out


def index(series):
    """attribute -> set of card ids (built once a run; a query is set arithmetic on it)."""
    if getattr(series, "_windex", None) is None:
        idx = {}
        for cid in series.works.cards:
            for a in attributes(series, cid):
                idx.setdefault(a, set()).add(cid)
        series._windex = idx
    return series._windex


def query(series, all_of=(), any_of=(), none_of=()):
    """The cards answering every one of all_of, at least one of any_of (where given), and none of none_of. An
    attribute ending in ':' matches any value ('in:' is any list); a prefix ending in '*' matches by prefix
    ('section:vn.II.C*')."""
    idx = index(series)

    def ids(a):
        if a.endswith("*") or a.endswith(":"):
            p = a.rstrip("*")
            return set().union(*(v for k, v in idx.items() if k.startswith(p))) if any(k.startswith(p) for k in idx) else set()
        return idx.get(a, set())
    out = set(series.works.cards)
    for a in all_of:
        out &= ids(a)
    if any_of:
        out &= set().union(*(ids(a) for a in any_of))
    for a in none_of:
        out -= ids(a)
    return out


def sort_key(series, how):
    cat = series.works

    def k(cid):
        f = cat.fields(cid) or {}
        who = store.fold(surname(f["author"][0])) if f.get("author") else ""
        t = re.sub(r"^(the|a|an) ", "", store.fold(plain(f.get("title") or "")))
        y = str(f.get("year") or "")
        if how in ("year", "title", "id"):
            return {"year": (y, who, t), "title": (t, y), "id": (cid,)}[how]
        return filing(series, cid)[1]          # the A–Z bibliography's order (FILING)
    return k


def line(series, cid):
    """One line for a listing of cards: the id, the citation, where it is listed."""
    cat = series.works
    ws = sorted({f"{l.abbr} {s.code}" for l, s, _ in where(series).get(cid, [])})
    parts = [k for k, c in cat.cards.items() if c.get("in") == cid]
    out = f"{cid}\n    {plain(cat.render(cid))}"
    if parts:
        out += f"\n    holds: {', '.join(sorted(parts))}"
    return out + (f"\n    listed: {', '.join(ws)}" if ws else "" if parts else "\n    listed: nowhere")


# ---------------------------------------------------------------- filing (the A–Z bibliography)
#
# FILING (the owner's rules, Oct. 13, 2026):
#  1. A work files under its first-listed author's surname; a film under its director's ("Lee, Spike"), the Bluebook
#     notwithstanding; then by year, then by short title.
#  2. A corporate author files under the organization's name only where the card names it as author ("U.S.
#     Commission on Civil Rights"); nothing is added to a card to make one.
#  3. A work with no author (an edited volume, a series, a film with no director named) files under its short title,
#     the leading article dropped ("Cambridge History of the Vietnam War"), another language's definite article too
#     (*La Guerre du Vietnam* under G; not the name Lê: *Le Duc Tho–Kissinger Negotiations* under L).
#  4. Headings invert a name written in running order ("Beschloss, Michael R."; a particle stays with the surname: "De
#     Palma, Brian", "de Gaulle, Charles"); a name written in its own order, family name first (Vietnamese, Chinese,
#     Japanese: "Võ Nguyên Giáp", "Zhou Enlai 周恩来"), a single name, or an organization stands as written.
#  5. A title beginning with a number files under the number spelled out ("The 30-Year War" under Thirty, "77
#     Conversations" under Seventy-seven, "1876" under Eighteen seventy-six).
#  6. A compilation of one writer's texts (his papers, letters, speeches, diaries, an autobiography put together by
#     others) files under the writer, though he is not its author in the bibliographic sense (the owner's ruling, Oct.
#     15, 2026): `files_under` on the card ("Agrarian Reform as Unfinished Business: The Selected Papers of Wolf
#     Ladejinsky (Louis J. Walinsky ed., 1977)" under Ladejinsky; the Public Papers under each President). The White
#     House tapes, edited, under the President who recorded them (*Taking Charge* under Johnson; *Kennedy, Johnson, and
#     the Quest for Justice* under Kennedy, and Johnson as a ghost; the owner's ruling, Oct. 16, 2026), though many
#     speak in them. Other recordings, and records of talks, files under the one or few named persons they record or
#     are attributable to (the owner's ruling, Oct. 16, 2026): *Vietnam Chronicles: The Abrams Tapes* under Abrams;
#     *Changing an Army*, DePuy's oral history, under DePuy; *The Kissinger Transcripts* under Kissinger. Not a study
#     that draws on them (Hughes, *Chasing Shadows*), nor a film cut from them, which files as a film (FILING 1, 3: *The
#     Lady Bird Diaries* under Porter; the owner's ruling, Oct. 16, 2026: a film is too brief beside its sources, too
#     far from its subject's control, and too much its makers' to be its subject's). A book of many writers or speakers (a documentary
#     reader, letters home, an oral history of many) stays under its title or editor.
#  7. A work is entered again (a ghost: the citation, and "Filed under" its place) under each of its other names: a
#     second or later author, the writer it was written "with", an editor, a translator, and a name the card gives in
#     `also_under` (the writer behind a pseudonym: Cincinnatus [Cecil B. Currey] under Currey).
#  8. One person written two ways files under one heading: names that differ only in their marks (Andrade,
#     Andradé; Moise, Moïse; Bui Tin, Bùi Tín) under the form with the marks; others by SAME (William Colby under
#     William E. Colby). Each citation keeps the name as its card writes it.
#  9. A heading for a work filed by its title is its short title, the article and subtitle dropped, in italics
#     ("*Cambridge History of the Vietnam War*"); the citation under it keeps its own face.

ORG = re.compile(r"\b(?:Commission|Council|Committee|Department|Institute|Office|Conference|Force|Friends|Students|"
                 r"Veterans|Society|Association|Foundation|Bureau|Agency|Board|Center|League|Union|University|Press|"
                 r"Bundesbank|Đảng|Viện|Ban|Bộ)\b|\b(?:Comm|Dept|Inst|Off|Serv)\.|^\[")
NOT_AUTHOR = re.compile(r"^(?:Comment|Note|Memorandum|Speech|Điện Biên Phủ)\b")   # read as an author, and not one
VIET = re.compile(r"[ăâđêôơưĂÂĐÊÔƠƯ\u1ea0-\u1ef9]")
CJK = re.compile(r"[\u3000-\u9fff]")
VN_FAMILY = {"lam", "nguyen", "tran", "le", "pham", "hoang", "huynh", "phan", "vu", "vo", "dang", "bui", "do", "ho", "ngo",
             "duong", "ly", "cao", "ton", "trinh", "dinh", "doan", "luu", "ha", "ta", "chu", "truong", "dong"}
# names the rules above cannot tell, as the cards write them: in their own order, or the surname where it is not the
# last word
OWN_ORDER = {"Hoang Van Chi", "Ngo Van Chieu", "Pham Van Luu", "Pham Van Minh", "Pham Van Son", "Tran Van Don",
             "Tran Van Tra", "Van Tien Dung", "Hoai Thanh", "Cao Minh", "Nguyen Huu Nguyen", "Xuân Phuong",
             "Vinh-Loc", "Li Danhui", "Malcolm X", "Cincinnatus [Cecil B. Currey]", "Nhã Ca"}
CN_FAMILY = set(                          # the common Chinese family names, in pinyin: what `check` asks about
    "ai an bai bao bian bo bu cai cao cen chen cheng chi cong cui dai deng ding dong du duan fan fang feng fu gao ge "
    "geng gong gu guan guo han hao he hong hou hu hua huang ji jia jiang jin kang kong kuang lai lei li liang liao lin "
    "ling liu long lu lü luo ma mao meng mo mu ni nie niu ou pan pang pei peng pu qi qian qiao qin qiu qu quan rao ren "
    "ruan shao shen shi shu song su sun tan tang tao teng tian tong tu wan wang wei wen wu xi xia xiao xie xin xing "
    "xiong xu xue yan yang yao ye yin yu yuan yue zang zeng zhai zhang zhao zheng zhong zhou zhu zong zou zuo".split())


def _name_order():
    """sources/name-order.yaml: names written family name first with no characters (own), and names that only look
    so (western)."""
    path = os.path.join(store.ROOT, "sources", "name-order.yaml")
    d = store.load_yaml(path) if os.path.exists(path) else {}
    return set(d.get("own") or ()), set(d.get("western") or ())


NAME_OWN, NAME_WESTERN = _name_order()
OWN_ORDER |= NAME_OWN


def name_order_doubt(name):
    """True where a card's name begins with a Chinese family name, has no characters, is read given name first, and
    is in neither list of sources/name-order.yaml: `check` asks which it is."""
    bare = re.sub(r"\s+et al\.\??$|\?$", "", str(name)).strip()
    w = bare.split()
    return (2 <= len(w) <= 3 and bool(re.fullmatch(r"[A-Za-zü' -]+", bare)) and w[0].lower() in CN_FAMILY
            and bare not in NAME_WESTERN and not name_parts(bare)[0])


SURNAME = {"Aurélie Basha i Novosejt": "Basha i Novosejt", "Nicholas deB. Katzenbach": "Katzenbach",
           "Carl J. Bon Tempo": "Bon Tempo"}
RUNNING = {"Le Ly Hayslip", "Duong Van Mai Elliott"}
PARTICLE = {"de", "De", "Del", "van", "Van", "von", "Von", "du", "Du", "la", "La", "le", "Le", "del", "der", "da", "di",
            "St.", "St"}
NETWORK = re.compile(r"^(?:CBS|NBC|ABC|HBO|PBS|FX|TNT|CNN|BBC|Starz|Netflix|Discovery|Apple|Sky|WGBH|Library|"
                     r"Mothers|David L\. Wolper|Henry Hampton)\b")


# one person written two ways in the cards (the owner's merges, Oct. 15, 2026): the heading's form. Each citation keeps the
# name as its card writes it; a name written two ways only by its marks (Andrade, Andradé) joins without an entry here
# (the A–Z page takes the form with the marks).
SAME = {"William Colby": "William E. Colby", "John W. Dean": "John W. Dean III",
        "Everett McKinley Dirksen": "Everett M. Dirksen", "John Ehrlichman": "John D. Ehrlichman",
        "Mai Elliott": "Duong Van Mai Elliott", "Mai V. Elliott": "Duong Van Mai Elliott",
        "Bernard Fall": "Bernard B. Fall", "Cecil Currey": "Cecil B. Currey", "Edwin Moïse": "Edwin E. Moïse",
        "Arthur Schlesinger": "Arthur M. Schlesinger Jr.", "Arthur M. Schlesinger, Jr.": "Arthur M. Schlesinger Jr.",
        "Thomas L. Ahern": "Thomas L. Ahern, Jr."}


def filed_name(cid, cat):
    """The name a card files under (FILING 1-2), as written, or None: the writer whose texts a compilation collects
    (`files_under`: 'Agrarian Reform as Unfinished Business: The Selected Papers of Wolf Ladejinsky' under Ladejinsky,
    its editor's name a ghost; FILING 6), the director of a film, else the first author."""
    f = cat.fields(cid) or {}
    if f.get("files_under"):
        return f["files_under"]
    if f.get("director"):
        return f["director"][0]
    p = f.get("paren") or ""
    m = re.match(r"^(.+?)(?: dirs?\.,?)?(?: (?:PBS|HBO|ABC|CBS|NBC))? (?:19|20)\d\d", p)
    if m and not f.get("author") and not NETWORK.match(p) and "ed." not in p and "vols." not in p:
        names = split_names(m.group(1))
        if names and all(is_person(n) and len(n.split()) > 1 for n in names):
            return names[0]                  # a film whose card prints its director without "dir." ("Robert Rossen 1949")
    a = f.get("author") or []
    if not a:
        return None
    n = a[0]
    if NOT_AUTHOR.match(n):
        return None
    if len(n.split()) == 1 and len(a) > 1 and is_person(a[1]):     # "Jim and Sybil Stockdale"
        return n + " " + surname(a[1])
    return n


def name_parts(name):
    """A name a card writes, read for filing (FILING 4): (in its own order?, surname, given names, suffixes, the name
    without "et al."). A name in its own order (or an organization) is all surname."""
    bare = re.sub(r"\s+et al\.\??$|\?$", "", name).strip()
    own = (bare in OWN_ORDER or CJK.search(bare) or ORG.search(bare) or len(bare.split()) == 1
           or not is_person(re.sub(r"\s*\[[^\]]*\]|\s*\([^)]*\)", "", bare)))
    words = [store.fold(w) for w in bare.split()]
    if bare in SURNAME:
        own = False
    elif not own and "." not in bare:        # a Vietnamese name: family name first, unless the card turns it round
        if VIET.search(bare) or words[0] in VN_FAMILY and re.search(r"[À-ÿ]", bare):
            own = not (words[-1] in VN_FAMILY and words[0] not in VN_FAMILY)      # "Hữu An Nguyễn"
        else:
            own = words[0] in VN_FAMILY and words[-1] not in VN_FAMILY and "-" not in bare and bare not in RUNNING
    if own:
        return True, bare, "", [], bare
    words = bare.split()
    suffix = [w for w in words if w.strip(",") in SUFFIX]
    words = [w.strip(",") for w in words if w.strip(",") not in SUFFIX]
    sur = SURNAME.get(bare)
    if sur:
        given = bare[:bare.index(sur)].strip()
    else:
        i = len(words) - 1
        while i > 1 and words[i - 1] in PARTICLE:
            i -= 1
        sur, given = " ".join(words[i:]), " ".join(words[:i])
    return False, sur, given, suffix, bare


def heading(name):
    """(the heading, its sort form) for a name a card files under (FILING 4); a name written two ways under its one
    form (SAME)."""
    name = SAME.get(name, name)
    own, sur, given, suffix, bare = name_parts(name)
    if own:                         # a corporate author's translation (L2 [24af]) is not part of its heading
        bare = re.sub(r"\s*\[[^\]]*\]", "", bare).strip()
        return bare, store.fold(re.sub(r"^(?:The|A|An) ", "", bare))
    shown = f"{sur}, {given}" + "".join(", " + s for s in suffix)
    return shown, store.fold(f"{sur} {given} {' '.join(suffix)}")


# ---------------------------------------------------------------- the short form
#
# SHORT FORM (the calendar's citations; the owner's ruling, Oct. 13, 2026): "Surname, *Main Title*", the main title
# the title to its colon, the leading article dropped ("Beschloss, *Crisis Years*"); two authors "Fursenko & Naftali",
# three or more "Bundy et al."; a writer the work was written "with" kept ("Goldwater with Casserly") (the surname alone though two authors share it: the title tells them apart); a name in
# its own order whole ("Lưu Văn Lợi"); a work without an author its title alone. A card's
# `short` (markup, as the short form is to print) overrides.

# a series whose volumes are titled "Series: Volume" ("The United States Army in Vietnam: Advice and Support: The Early
# Years"): the short form takes the volume's title ("Spector, *Advice and Support*")
SERIES = {"The United States Army in Vietnam", "U.S. Marines in Vietnam", "The United States Air Force in Southeast Asia",
          "The Years of Lyndon Johnson", "Combat Operations"}


def short_form(cid, cat):
    c = cat.get(cid)
    if c is None:
        return cid
    if c.get("short"):
        return c["short"]
    f = cat.fields(cid) or {}
    title = f.get("title") or ""
    t = short_title(title)
    while t in SERIES and len(title) > len(t) + 2:         # a volume of a series: its own title
        title = title[len(t) + 2:]
        t = short_title(title)
    t = re.sub(r"^(?:The|A|An) (?=\S)", "", t)
    if t and t[0].islower():
        t = t[0].upper() + t[1:]
    names = [n for n in f.get("author") or [] if not NOT_AUTHOR.match(n) and not n.startswith("with ")]
    vol = f", {f['volume']}" if f.get("volume") and not f.get("journal") else ""     # STYLE 9
    if vol:                                  # the volume names it: the span the full title carries is not repeated
        t = re.sub(r",\s*\d{4}[–-]\d{2,4}$", "", t)
    if not names:
        return f"*{t}*{vol}"
    surs = []
    for i, n in enumerate(names):
        own, sur, given, suffix, bare = name_parts(n)
        if own and CJK.search(sur):                        # the name without its own script
            sur = CJK.sub("", sur).strip()
        if own and "[" in sur:                             # a corporate author's translation: the first cite's
            sur = re.sub(r"\s*\[[^\]]*\]", "", sur).strip()  # alone (L2 [24af])
        if len(n.split()) == 1 and i + 1 < len(names):     # "Jim and Sybil Stockdale": one surname
            continue
        if sur not in surs:
            surs.append(sur)
    if len(names) == 1 and re.search(r"\bet al\.", names[0]) or len(surs) > 2:
        who = surs[0] + " et al."
    else:
        who = " & ".join(surs)
    # a writer "with" whom the work was written keeps his place: "Goldwater with Casserly"
    byline = c["c"].split(", *")[0] if c.get("c") and not c["c"].startswith("*") else ", ".join(c.get("author") or [])
    m = re.search(r",? with (.+)$", byline)
    if m:
        who += " with " + " & ".join(name_parts(x)[1] for x in re.split(r"\s*(?:&|\band\b)\s*", m.group(1)) if x.strip())
    return f"{who}, *{t}*{vol}"


ONES = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen "
        "seventeen eighteen nineteen").split()
TENS = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()
ORDINAL = {"one": "first", "two": "second", "three": "third", "five": "fifth", "eight": "eighth", "nine": "ninth",
           "twelve": "twelfth"}


def spelled(n):
    """A number as it is said: 77 'seventy seven', 480 'four hundred eighty', a year 'nineteen sixty three'."""
    if n < 20:
        return ONES[n]
    if n < 100:
        return TENS[n // 10] + (" " + ONES[n % 10] if n % 10 else "")
    if 1100 <= n < 2000 and n % 100:
        return spelled(n // 100) + " " + spelled(n % 100)
    if n < 1000:
        return ONES[n // 100] + " hundred" + (" " + spelled(n % 100) if n % 100 else "")
    return spelled(n // 1000) + " thousand" + (" " + spelled(n % 1000) if n % 1000 else "")


def words_for_numbers(key):
    """A folded sort key with its leading number spelled out (FILING 5): '30 year war' 'thirty year war', '7th
    infantry' 'seventh infantry'."""
    m = re.match(r"(\d+)(st|nd|rd|th)?\b", key)
    if not m:
        return key
    w = spelled(int(m.group(1)))
    if m.group(2):
        last = w.split()[-1]
        w = w[:-len(last)] + ORDINAL.get(last, (last[:-1] + "ie" if last.endswith("y") else last) + "th")
    return w + key[m.end():]


# a leading article, English or another language's definite article (FILING 3): not the Vietnamese name Lê
ARTICLE = re.compile(r"^(?:(?:The|A|An|La|Le|Les|El|Los|Las|Lo|Il|Gli|Der|Die|Das) (?!Duc |Duan |Ly |Van )|L['’](?=\w))")


def filing(series, cid):
    """(heading or None, sort key) for a card in the A–Z bibliography (FILING): a work with an author or director
    files under the heading, then year, then short title; one without, under its short title, then year."""
    cat = series.works
    f = cat.fields(cid) or {}
    t = words_for_numbers(store.fold(ARTICLE.sub("", short_title(plain(f.get("title") or f.get("c") or "")))))
    y = str(f.get("year") or "")
    who = filed_name(cid, cat)
    if who:
        h, k = heading(who)
        return h, (k, y, t)
    return None, (t, y, t)


def ghost_names(cid, cat):
    """The names a work is also entered under on the A–Z page (FILING 7, the owner's request, Oct. 15, 2026): its other
    authors, the writer it was written "with", its editors and translators, and a name the card gives in `also_under`
    (a pseudonym's writer: Cincinnatus [Cecil B. Currey] also under Currey); not the name it files under."""
    f = cat.fields(cid) or {}
    c = cat.get(cid) or {}
    names = list((f.get("author") or [])[1:]) if not f.get("files_under") else list(f.get("author") or [])
    byline = c["c"].split(", *")[0] if c.get("c") and not c["c"].startswith("*") else ""
    m = re.search(r",? with (.+)$", byline)
    if m:
        names += [x.strip() for x in re.split(r"\s*(?:&|\band\b)\s*", m.group(1)) if x.strip()]
    for role in ("editor", "translator"):
        names += f.get(role) or []
    names += store.as_list(c.get("also_under"))
    own = filed_name(cid, cat)
    out = []
    for n in names:
        n = re.sub(r"^with ", "", n).strip()
        if not n or NOT_AUTHOR.match(n) or not is_person(re.sub(r"\s*\[[^\]]*\]", "", n)) and not ORG.search(n):
            continue
        if own and heading(n)[0] == heading(own)[0] or n in out:
            continue
        out.append(n)
    return out


# ---------------------------------------------------------------- check

PUBLISHER = re.compile(r"\b(?:Press|Books|Publish\w*|Verlag|Éditions|Library of America|Morrow|Norton|Knopf|Doubleday|"
                       r"Macmillan|Harper|Random House|Houghton|Viking|Scribner|Putnam|Wiley|Routledge|Praeger|"
                       r"Little, Brown|Schuster|Co\.|Inc\.)")

def problems(series):
    """(level, where, message): errors fail `check`; warnings are shown."""
    cat = series.works
    out = []
    seen = {}
    for cid, c in cat.cards.items():
        where = f"works/{cat.file_of.get(cid)}"
        if not re.match(r"^w\.[a-z0-9][a-z0-9-]*$", cid):
            out.append(("error", where, f"{cid}: a card id is w. and lowercase words joined by hyphens"))
        if not c.get("c") and not c.get("title"):
            out.append(("error", where, f"{cid}: a card needs a title (structured) or c (verbatim)"))
        for nm in [x for k in ("author", "editor", "translator") for x in store.as_list(c.get(k))]:
            if name_order_doubt(nm):
                out.append(("warn", where, f"{cid}: is {nm!r} written family name first? List it under own: or "
                                           f"western: in sources/name-order.yaml  [name-order]"))
        if c.get("c") and c.get("title"):
            out.append(("error", where, f"{cid}: a card is structured (title) or verbatim (c), not both"))
        if not c.get("c") and not c.get("year") and not c.get("paren") and not c.get("in"):
            out.append(("error", where, f"{cid}: a structured card needs a year"))
        if not short_form(cid, cat).replace("*", "").strip(" ,"):      # it would print as "**" (Dec. 29, 2026)
            out.append(("error", where, f"{cid}: no short form can be made from its citation; give it `short:`"))
        for k in ("in", "edition_of", "translates"):
            if c.get(k) and cat.get(c[k]) is None:
                out.append(("error", where, f"{cid}: {k}: {c[k]} is no card"))
        x, steps = c.get("in"), set()
        while x and x not in steps:
            if x == cid:
                out.append(("error", where, f"{cid}: its `in` comes round to itself"))
                break
            steps.add(x)
            x = (cat.get(x) or {}).get("in")
        if PUBLISHER.search(c.get("paren") or "") and not re.search(r"\bed\.", c.get("paren")) \
                and "ok:publisher" not in store.as_list(c.get("tags")):
            out.append(("warn", where, f"{cid}: no publisher in the parenthetical: {c['paren']} [publisher]"))
        if cat.file_of.get(cid) != f"{letter(cid)}.yaml":
            out.append(("warn", where, f"{cid}: belongs in works/{letter(cid)}.yaml"))
        for a in [cid] + store.as_list(c.get("aliases")):
            if a in seen and seen[a] != cid:
                out.append(("error", where, f"{a}: two cards claim this id"))
            seen[a] = cid
    w = where_all(series)
    for lst in series.lists.values():
        for sec, e in lst.entries():
            for cid in e.get("_missing") or []:
                out.append(("error", e["id"], f"work: {cid} is no card"))
            if e.get("work"):
                b = e.get("byline")
                if isinstance(b, list) and not set(b) <= set(store.as_list(e["work"])):
                    out.append(("error", e["id"], "byline names a card the entry does not point to"))
                if e.get("card_note") not in (None, "replace", "omit"):
                    out.append(("error", e["id"], "card_note is replace or omit"))
    loose_ = [e["id"] for lst in series.lists.values() for sec, e in lst.entries() if adoptable(series, lst, sec, e)]
    if loose_:
        out.append(("warn", "lists/", f"{len(loose_)} entries cite works as text; ./bib works adopt "
                    f"{' '.join(loose_[:3])}{' …' if len(loose_) > 3 else ''} (or --all) makes them cards"))
    cited = set()                       # the cards the text points to ([[w.…]]: the calendar's citations)
    for lst in series.lists.values():
        for sec, e in lst.entries():
            for fld in ("n", "c", "r", "c2", "c3"):
                for m in re.finditer(r"\[\[(w\.[^\]|]+)", e.get(fld) if isinstance(e.get(fld), str) else ""):
                    cited.add(cat.alias.get(m.group(1).strip(), m.group(1).strip()))
    out += translations(series)
    from . import printed                # the daybook's FRUS rows point to the Bulletin's and Current Documents' cards
    cited |= printed.cards()
    unused = [cid for cid in cat.cards if cid not in w and cid not in cited]
    if unused:
        out.append(("warn", "works/", f"{len(unused)} cards nothing points to: {', '.join(sorted(unused)[:5])}"
                    + (" …" if len(unused) > 5 else "")))
    return out


def translations(series):
    """Derivative cards (the owner, Nov. 12, 2026; 17 U.S.C. § 101's sense): a translation's card names its original
    (`translates: w.x`). A citation shows only the work cited; a calendar entry that reads the translation Y as a source
    carries "Check: [[X]] ..." until it cites the original X too (the parallel form "[[w.y]], 123, translating [[w.x]],
    123", or X as an item of its own), or says "Not in [[X]]". Errors."""
    from . import claims
    cat = series.works
    orig = {cid: c["translates"] for cid, c in cat.cards.items() if c.get("translates")}
    out = []
    if not orig:
        return out
    cards_in = lambda s: {cat.alias.get(m.group(1).strip(), m.group(1).strip())
                          for m in re.finditer(r"\[\[(w\.[^\]|]+)", s)}
    for lst in series.lists.values():
        if lst.kind != "calendar":
            continue
        for sec, e in lst.entries():
            n = e.get("n") if isinstance(e.get("n"), str) else ""
            if "[[w." not in n:
                continue
            if not cards_in(n) & set(orig):      # no translation in the note at all: nothing read to ask about
                continue
            srcs, other = claims.note_parts(n)
            read = set().union(*(cards_in(s) for s in srcs)) if srcs else set()
            flagged = set().union(*(cards_in(s) for s in other if s.startswith("Check:") or "Not in [[" in s)) \
                if other else set()
            for y in sorted(read & set(orig)):
                x = orig[y]
                if x not in read and x not in flagged:
                    out.append(("error", e["id"], f"{y} is a translation of {x}: cite {x} too (\"[[{y}]], 123, "
                                f"translating [[{x}]], 123\"), or add \"Check: [[{x}]] ...\" or \"Not in [[{x}]]\" "
                                "[translation]"))
    return out


def where_all(series):
    """Every card something points to: a listing, or another card (`in`, `edition_of`, `translates`)."""
    used = set(where(series))
    for c in series.works.cards.values():
        used |= {c[k] for k in ("in", "edition_of", "translates") if c.get(k)}
    return used


# ---------------------------------------------------------------- adopting a citation written as text

def new_id(f, taken):
    if not f.get("title") and f.get("c"):       # a card written whole whose fields cannot be parsed (an organization as
        m = re.search(r"\*([^*]+)\*", f["c"])   # author, a report): its first italic title, else the citation's head
        f = {"title": m.group(1) if m else plain(f["c"]).split(",")[0], "year": f.get("year")}
    who = store.slug(surname(f["author"][0]), 3) if f.get("author") else ""
    t = re.sub(r"^(the|a|an)-", "", store.slug(short_title(plain(f["title"])), 6))
    t = "-".join(t.split("-")[:4])
    base = "w." + "-".join(x for x in (who, t) if x)
    cid = base
    if cid in taken and f.get("year"):
        cid = f"{base}-{store.slug(str(f['year']), 2)}"
    n = 2
    while cid in taken:
        cid, n = f"{base}-{n}", n + 1
    return cid


def likely_same(cat, f):
    """The cards that are probably the work `f` describes: the same first author's surname (or both without an author)
    and the main titles (before a colon, leading article dropped) alike, two-thirds of the longer's words shared."""
    def main(t):
        t = re.split(r":\s", plain(t or ""), 1)[0]
        return set(re.findall(r"[a-z0-9]{3,}", store.fold(t))) - {"the", "and", "for", "with", "from"}
    want = main(f.get("title") or (fields_of(f["c"]) or {}).get("title") if f.get("c") else f.get("title"))
    who = store.fold(surname(f["author"][0])) if f.get("author") else None
    out = []
    for cid in cat.cards:
        g = cat.fields(cid) or {}
        ga = g.get("author") or g.get("editor")
        gw = store.fold(surname(ga[0])) if isinstance(ga, list) and ga else None
        if (who or gw) and who != gw:
            continue
        have = main(g.get("title"))
        if want and have and len(want & have) * 3 >= 2 * max(len(want), len(have)):
            out.append(cid)
    return out


def adoptable(series, lst, sec, e):
    """The fields of each citation line of an entry that cites works as text, or None (no `c`, a pointer already,
    the calendar, a person in Part III, or a line that is no work: a case, a law, a speech)."""
    from .refs import Refs
    if lst.kind == "calendar" or e.get("work") or not e.get("c"):
        return None
    if Refs.is_people_section(sec) and (sec.code or "").startswith("III"):
        return None
    subj = e.get("s") if Refs.is_people_section(sec) and e.get("s") else None
    cs = store.as_list(e["c"])
    fs = [fields_of(c, subj) for c in cs]
    if any(f is None for f in fs):
        return None
    for i in range(1, len(fs)):          # one author named once for several works (ditto)
        if not fs[i].get("author") and fs[i - 1].get("author") and cs[i].lstrip().startswith("*") \
                and not fs[i].get("editor") and not fs[i - 1].get("_subject"):
            fs[i]["author"] = list(fs[i - 1]["author"])
            fs[i]["_ditto"] = True
    return list(zip(cs, fs))


def adopt(series, entries):
    """Make each entry's works cards (or find the card already holding the same citation), and point the entry at
    them; the note stays the listing's. Returns [(entry id, [card ids], [new card ids])]."""
    cat = series.works
    by_full = {render(c, cat=cat): cid for cid, c in cat.cards.items()}
    taken = set(cat.cards) | set(cat.alias)
    done = []
    for lst, sec, e in entries:
        pairs = adoptable(series, lst, sec, e)
        if not pairs:
            continue
        ids, new, byline = [], [], []
        subj = e.get("s")
        for c, f in pairs:
            if f.get("c"):
                card = {"c": c, "author": f["author"]} if f.get("_subject") or f.get("_ditto") else {"c": c}
            else:
                card = {k: v for k, v in f.items() if not k.startswith("_")}
            full = render(card, cat=cat)
            cid = by_full.get(full)
            if cid is None:
                cid = new_id(f, taken)
                taken.add(cid)
                cat.cards[cid] = {"id": cid, **card}
                cat.file_of[cid] = f"{letter(cid)}.yaml"
                by_full[full] = cid
                new.append(cid)
            ids.append(cid)
            if subj and not f.get("_subject") and card.get("author") and \
                    store.fold(card["author"][0]) == store.fold(subject_name(subj)):
                byline.append(cid)
        e["work"] = ids if isinstance(e["c"], list) else ids[0]
        del e["c"]
        if any(f.get("_ditto") for _, f in pairs):
            e["ditto"] = True
        if byline:
            e["byline"] = True if len(byline) == len(ids) else byline
        done.append((e["id"], ids, new))
    return done


# ---------------------------------------------------------------- combining two cards of one work

def merged_note(a, b):
    """Two cards' notes as one: each said once; a note that only points to another list ("Also Opp.", "See I.C.")
    gives way, the lists holding one card now (STYLE 1)."""
    pointer = re.compile(r"^(?:Also|See)\b[^.]*(?:\.[^.]*)?\.?$")
    notes = [x.strip() for x in (a, b) if x and x.strip()]
    real = [x for x in notes if not pointer.match(x)] or notes[:1]
    out = []
    for x in real:
        if not any(store.fold(x) in store.fold(y) for y in out):
            out = [y for y in out if store.fold(y) not in store.fold(x)] + [x]
    return " ".join(out) or None


def combine(series, keep, drop):
    """Fold card `drop` into `keep`: its id becomes an alias of keep's (old pointers still resolve); the notes, tags
    and aliases are joined; every listing, every [[w.…]] in the text, and every card `in`, `edition_of` or
    `translates` it is pointed at keep. Returns the sections changed (to save); the catalogue is saved by the caller."""
    cat = series.works
    k, d = cat.get(keep), cat.get(drop)
    if k is None or d is None or k is d:
        raise ValueError(f"combine {keep} {drop}: no such card, or the same one")
    keep, drop = k["id"], d["id"]
    n = merged_note(k.get("n"), d.get("n"))
    if n:
        k["n"] = n
    else:
        k.pop("n", None)
    tags = store.as_list(k.get("tags")) + [t for t in store.as_list(d.get("tags")) if t not in store.as_list(k.get("tags"))]
    if tags:
        k["tags"] = tags
    k["aliases"] = [a for a in store.as_list(k.get("aliases")) + [drop] + store.as_list(d.get("aliases")) if a != keep]
    for c in cat.cards.values():
        for fld in ("in", "edition_of", "translates"):
            if c.get(fld) == drop:
                c[fld] = keep
    del cat.cards[drop]
    for a in k["aliases"]:
        cat.alias[a] = keep
    cat._fields.pop(keep, None)
    cat._fields.pop(drop, None)
    rx = re.compile(r"\[\[" + re.escape(drop) + r"(\|[^\]]*)?\]\]")
    touched = {}
    for lst in series.lists.values():
        for sec, e in lst.entries():
            hit = False
            ws = store.as_list(e.get("work"))
            if drop in ws:
                ws = list(dict.fromkeys(keep if w == drop else w for w in ws))
                e["work"] = ws if isinstance(e["work"], list) and len(ws) > 1 else ws[0]
                if isinstance(e.get("byline"), list):
                    e["byline"] = list(dict.fromkeys(keep if w == drop else w for w in e["byline"]))
                hit = True
            for fld in ("n", "c", "r", "c2", "c3"):
                v = e.get(fld)
                if isinstance(v, str) and rx.search(v) and not (e.get("_derived") and fld in e["_derived"]):
                    e[fld] = rx.sub(lambda m: f"[[{keep}{m.group(1) or ''}]]", v)
                    hit = True
            if hit:
                touched[id(sec)] = sec
    series._where = None
    series._windex = None
    return list(touched.values())


# ---------------------------------------------------------------- first citations
#
# FIRST CITE (the owner's request, Oct. 13, 2026: "the full citation for every bibliographic item on its first
# appearance"): in each half of the calendar, the first entry that points to a card ([[w.…]]) prints its full
# citation, linked to the A–Z bibliography; the entries after it, its short form. [[w.…|full]] prints it in full
# wherever it stands.
#
# BLUEBOOK FIRST CITE (the owner's request, Nov. 5, 2026, with Bluebook 3.2(a) and 15.3): the full citation takes its
# pinpoint where the Bluebook puts it, after the title and before the year, the entry's parenthetical after the year:
# 'Julian E. Zelizer, *Taxing America: ... 1945–1975*, at 257 (1998) (corporate payments speeded)' (', at' only where
# the title ends in a numeral, Arabic or Roman); 'Andrew L. Johns, *Vietnam's Second Front: ...* 139 (2010)'; an
# article's or chapter's after its first page, '1, 15'; a set's volume after the title in Roman, as the short form
# has it, not Bluebook's '3 *The Gallup Poll ...*, at 1862' (the owner, Nov. 13, 2026): '*The Gallup Poll ...*, III,
# 1862 (1972)'. Distinct pinpoints with parentheticals of their own after a semicolon, '; *id*. at 260 (the count)'.
# A pinpoint that is no page (a document, a chapter) stays after the year. The data keeps one form, '[[w.x]], 257
# (paren)', which the claims read; the short forms after the first are as they were. with_first_cites, split_full.

FULL = "\x01full"
HEAD = "\x01head"      # the full citation's head, its pinpoint and year after (BLUEBOOK FIRST CITE)


def held(series, e):
    """The cards an entry's citation block points to, in its order (firsts.py, STYLE 1)."""
    from . import footnotes
    cat = series.works
    shown = (e.get("n") or "") + "".join(" " + t for _, t in footnotes.unread(series, e)[0])   # STYLE 7
    return [cat.alias.get(x, x) for x in (m.group(1).strip()
                                          for m in re.finditer(r"\[\[(w\.[^\]|]+)(\|[^\]]*)?\]\]", shown))]


def first_cites(series):
    """{(entry id, card id)}: each card's first citation in each half of the calendar, in the order the pages show
    the entries (dayorder.page_rows: page by page, by date, a day's entries in the day's own order)."""
    from . import firsts
    return firsts.table(series, "_first_cites")


# One cited work: its card, its pinpoint (no period before a space: "Jan. 17" ends no pinpoint, it is not in one), and
# its parenthetical whole, one level of parentheses within ("(the rising, from Jan. 17; the attack)"). A pinpoint
# stops at a parenthesis, so a work inside another's "(cited by [[w.a]], 54 n.10)" never joins a run outside it.
_PAREN = r"\((?:[^()]|\([^()]*\))*\)"
# A pinpoint's own abbreviations take a space after their period ("ch. 3 at nn.37–40", "pp. 12–14"); a date's do not.
# None runs past its line: the footnotes come here joined by newlines, and "534 n." once took the next one in with it;
# nor into the note's next sentence ("357 n. To check: ...").
_PIN_ABBR = "|".join(f"(?<=\\b{a})" for a in ("ch", "chs", "p", "pp", "n", "nn", "no", "nos", "vol", "vols", "pt", "doc",
                                              "docs", "app", "sec"))
PIN = r"[^;.()\[\]\n]*(?:(?:\.[^;\s()]|(?:" + _PIN_ABBR + r")\.[^\S\n](?![A-Z][a-z]))[^;.()\[\]\n]*)*"
WORK_ITEM = r"\[\[w\.[^\]]+\]\](?:," + PIN + r")?(?:\s*" + _PAREN + r")?"
WORK_RUN = re.compile(WORK_ITEM + r"(?:;\s+" + WORK_ITEM + r")+")


def ordered(series, text):
    """A calendar note's works in order (the owner's rule, Oct. 14, 2026): a run of works cited one after another
    ('[[w.a]]; [[w.b]], 290; [[w.c]]') by the year of publication, then the first author's surname (or the short
    title, for a work without an author), then the short title. Each keeps its pinpoint; the rest of the note is
    left as written."""
    from . import citeform                  # sets together, by the date (citeform.py, STYLE 4)

    def sub(m):
        return "; ".join(citeform.order(series, re.findall(WORK_ITEM, m.group(0))))
    return WORK_RUN.sub(sub, text or "")


def split_full(full):
    """A full citation split where Bluebook puts the pinpoint (BLUEBOOK FIRST CITE): (head, tail), the tail the
    closing parenthetical, the year's ('(1998)', '(Editor ed., 2006)'), with any '([online](...))' after it; head
    what comes before. A citation with no closing parenthetical: (full, '')."""
    t, on = full.rstrip(), ""
    m = re.search(r"\s*\(\[online\]\([^)]*\)\)$", t)
    if m:
        t, on = t[:m.start()], t[m.start():]
    if not t.endswith(")"):
        return full, ""
    depth, i = 0, len(t) - 1
    while i >= 0:
        depth += {")": 1, "(": -1}.get(t[i], 0)
        if depth == 0:
            break
        i -= 1
    if i <= 0:
        return full, ""
    j = i
    while j > 0 and t[j - 1] == " ":
        j -= 1
    return t[:j], t[j:] + on


# The long form's linked part (STYLE 12): the author, the italic title, and straight after it the title in its own script
# (characters somewhere before the next bracket or parenthesis) and its English in square brackets, no link's text.
_IN_SCRIPT = r"(?:[^\[(*]|(?<! )\([^()]*\))*?"      # its own brackets, "大事記(1919.5–1990.12)", but not the year's
LINKED = re.compile(r"^(?:[^*\[]|\[[^\[\]*]*\](?!\())*\*[^*]+\*(?: " + _IN_SCRIPT + r"[\u0400-\u04ff\u3040-\u30ff\u3400-\u9fff\uac00-\ud7af]"
                    + _IN_SCRIPT + r"(?=$| \[| \(|, ))?(?: \[(?:[^\[\]]|\[[^\[\]]*\])+\](?!\())?")


def linked_head(full):
    """The part of a full citation that is the link to its card, or None where it has no italic title."""
    m = LINKED.match(full)
    return m.group(0) if m else None


MADE_PUBLIC = re.compile(r"Made public\b(?:(?!\. [A-Z]).)*$", re.S)      # the sentence still open


def once(before, par, card):
    """The note's parenthetical after a card printed in full, without the year the card has given (STYLE 13)."""
    y = str((card or {}).get("year") or "")
    m = re.match(r"\((\d{4}(?:[–-]\d{2,4})?)(?:[;,] (.*))?\)$", par, re.S)
    if not (m and y and m.group(1) == y and MADE_PUBLIC.search(before)):
        return par
    return f"({m.group(2)})" if m.group(2) else ""


ROMAN_END = re.compile(r"(?:\d|\b[IVXLC]+)$")
PAGE_PIN = re.compile(r"^(?:\d|[ivxlc]+(?:$|[\s,–-]))")


def roman_int(r):
    v = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100}
    n = 0
    for a, b in zip(r, r[1:] + " "):
        n += -v[a] if b in v and v[b] > v[a] else v[a]
    return n


def bluebook_pin(head, pin):
    """The pinpoint in its place (Bluebook 3.2(a), 15.3; the owner, Nov. 5, 2026): straight after a book's title,
    ', at' where the title ends in a numeral, Arabic or Roman ('*... 1945–1975*, at 257'); after an article's or a
    chapter's first page, a comma ('1, 15')."""
    bare = markup.strip_links(head).rstrip()
    if bare.endswith("*"):
        return (", at " if ROMAN_END.search(bare[:-1]) else " ") + pin
    return ", " + pin


def with_first_cites(series, e, text):
    """The entry's note with its first citations marked to print in full (FIRST CITE), the pinpoint and its
    parenthetical in Bluebook's places (BLUEBOOK FIRST CITE): 'Author, *Title* 257 (1998) (the vote)'; a second
    pinpoint with a parenthetical of its own after a semicolon, '*id*. at 260 (the count)'. A pinpoint not a page
    (a document, a chapter, a note alone) keeps the old form, after the year: 'Author, *Title* (1972), doc. 4'; a
    volume of a set and its page as the short form has them, not Bluebook's '3 *Title* 1862': 'III, 1862' ->
    '*Title*, III, 1862 (1972)' (the owner, Nov. 13, 2026)."""
    first, cat, done = first_cites(series), series.works, set()

    def sub(m):
        cid = cat.alias.get(m.group(1).strip(), m.group(1).strip())
        if (m.group(2) and m.group(2)[1:] not in ("full",)) or (e["id"], cid) not in first or cid in done:
            return m.group(0)
        done.add(cid)
        card = cat.get(cid)
        pin = (m.group(3) or "").lstrip(",").strip()
        par = run(once(m.string[:m.start()], (m.group(4) or "").strip(), card))    # a work cited inside the parenthetical, its first cite too
        rest = run(m.group(5) or "")
        vol = ""
        mv = re.match(r"^([IVXLC]+),\s*(\d.*)$", pin)      # a volume of a set, as the short form has it (the owner,
        if mv:                                              # Nov. 13, 2026): 'Author, *Title*, III, 1862 (1972)'
            vol, pin = mv.group(1), mv.group(2)
        pin = re.sub(r"\b(nn?)$", r"\1.", pin)            # "534 n." at a note's end: the period is the abbreviation's too
        if card is None or not pin or not PAGE_PIN.match(pin):
            raw = m.group(4) or ""
            own = once(m.string[:m.start()], raw.strip(), card)
            return f"[[{m.group(1)}|{FULL}]]" + (m.group(3) or "") + (
                raw if own == raw.strip() else " " + own if own else "") + (m.group(5) or "")
        head, tail = split_full(render(card, cat=cat))
        at = f", {vol}, {pin}" if vol else bluebook_pin(head, pin)
        out = f"[[{m.group(1)}|{HEAD}]]" + at + tail + (" " + par if par else "")
        for x in re.finditer(r",\s*(" + PIN + r")\s*(" + _PAREN + r")", rest):
            out += f"; *id*. at {x.group(1).strip()} {x.group(2)}"
        return out
    def run(t):
        return re.sub(r"\[\[(w\.[^\]|]+)(\|[^\]]*)?\]\](,\s*" + PIN + r")?(\s*" + _PAREN + r")?((?:,\s*" + PIN
                      + r"\s*" + _PAREN + r")*)", sub, t)
    return run(text or "")
