"""The names matched through Wikidata (tools/names/wikidata.py) taken into the register and the calendar, each with its
authority, and the others listed for a reader (rules/languages.md, L5; rules/content.md, C14, C17; the owner, Dec. 19,
2026, rules/owner-words/2026-12.md: "I'd be happy to use Wikipedia (and related projects) for CJK to Latin name
matching"; "I would like to mark what "source/authority" we're relying on"; "agents who find better
sources/authorities to replace the Wikidata ones").

    python3 -I tools/names/take_wikidata.py             what it would do, printed; nothing written
    python3 -I tools/names/take_wikidata.py --report    the two lists written, nothing else (run it before --write)
    python3 -I tools/names/take_wikidata.py --write     sources/people.yaml, sources/name-table.tsv (the old forms) and
                                                        the calendar written: run alone, with no merge at work, then
                                                        tools/names/table.py, ./bib check

    notes/names/wikidata-matches.tsv      read: the matches (status "match")
    notes/names/wikidata-evidence.tsv     read: a row a match, by hand (STYLE 2)
    notes/names/wikidata-for-reader.tsv   the matches not taken, each with every reason (--report)
    notes/names/wikidata-taken.md         every match taken, and the entries it changes (--report)

STYLE
1. A match is taken only where every one of these holds (`reasons`); else it goes to the reader's list:
   - the item is a person (wikidata.py asks for humans alone) and has a Latin form;
   - its nation is one the entries give him: his citizenship (NATIONS) is among the nations the match was compared
     with, by a `polity:` tag, the register or a thread; a nation only a thread gives does not count for the United
     States, the People's Republic or Taiwan, which every China thread gives to everyone in it. No citizenship: not
     taken;
   - its dates: he is 18 to 100 years old, and alive, on the day of each entry that asked. Dates the item lacks may
     stand in the evidence row, from its own Wikipedia article. No date of birth: not taken;
   - the characters are his whole name: written with the name dot, or of a nation whose names have none (nameforms.
     CJK_POLITIES); a foreign name with no dot is a surname alone (罗伯逊, 贾维). No Check says that the page is garbled
     or misprinted there, or offers another man ("perhaps Hannes Alfvén");
   - the evidence row says yes.
2. The evidence (`wikidata-evidence.tsv`): what the item (or its Wikipedia article) says of him and what the entries
   say, set side by side by hand; `holds` yes or no. The characters alone are no evidence: a common name (铃木一雄, 佐藤
   重雄, 横山茂) is another man until an office, a party, a trade or a work joins the two. A match with no row is not
   taken. A yes never overrides a reason of 1. `form`: the form to write, a Japanese or Korean name family name first;
   `form_from`: "item" (its words are the item's English label's, order and marks aside: checked) or "tree" (the
   calendar or a name entry has the form already, L1: checked). `names_as`: his "Names:" form where not `form`;
   `polity`; `true_name`: yes for a Chinese, Japanese, Korean or Vietnamese name, which keeps its characters in the
   register row; `dates`: STYLE 1; `also`: other spellings of him in the lines ("Sunama Ichiryō"), "old > new" where
   the new words are not his form; `key`: his register row, where neither the characters nor the form find it.
3. The register (sources/people.yaml): his row takes the form, `authority: wikidata:Q...`, the polity it lacked, and
   his characters for a true name; the key stays. No row, and no other source holds him: a new row at the end. A person
   another source holds (Part III, FRUS: Bitar) has no row; the note of the entry names the item (STYLE 5). A row with
   another authority is settled: nothing is changed for him.
4. The lines (`c`, `n`, `gloss`) of every calendar entry that gives his characters or the quoted Pinyin, asked or not:
   the quoted Pinyin ("Kutian Lijian") becomes the form, his characters after it kept (L4); its first word alone in
   quotation marks ("Kutian") the family name, unless the entry quotes another man of it; the Pinyin that opens a
   title's English ('("Sugu Rongyi holds a press conference')) the form; a title's own Pinyin stays. "Names:": his
   old forms become the form. An entry whose `c` names him takes his `name:` tag and his name in "Names:".
5. C17, a changed line names its record: an entry whose words change for him, or whose Check is answered, takes one
   sentence before "Names:": "Wikidata gives 袴田里见 as Hakamada Satomi (Q11626638)." An entry that only gains the tag
   takes none.
6. The Checks (`settle`). A Check is read clause by clause (";"). A clause that lists names ('the Latin forms of "A" 甲
   and "B" 乙'; '"A" 甲 and "B" 乙 in Latin letters'; "the names, from the Chinese 甲 and 乙") loses the names taken, and
   goes when none is left; so goes a clause that asks one man's name ("the leader's name in Latin letters") where the
   only name it asked (wikidata-matches.tsv) is taken. "The paper gives characters only" goes with the last clause it
   explains. A Check left with nothing goes whole. Any other wording stays as it is and is listed in the report.
7. The old form (Kutian Lijian; Sunama Ichiryō) stays in the names table as a form seen, with the new one as its `fix`
   (table.py, STYLE 7), so that check [name-table] holds the lines.
8. Run again, it finds the forms, tags, rows and sentences there and changes nothing.
9. An evidence row whose `holds` is "settled": a reader has settled the name by hand (the item taken from another
   source, another man, or no person). It is neither taken nor listed for a reader.
"""
import argparse
import csv
import os
import re
import sys
from collections import Counter, OrderedDict, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from bib import claims, lives, nameforms as N, notemerge, store  # noqa: E402
from bib.build import names_line  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import apply as A  # noqa: E402
from table import COLS, latin_of  # noqa: E402

NOTES = os.path.join(ROOT, "notes", "names")
MATCHES = os.path.join(NOTES, "wikidata-matches.tsv")
EVIDENCE = os.path.join(NOTES, "wikidata-evidence.tsv")
READER = os.path.join(NOTES, "wikidata-for-reader.tsv")
TAKEN = os.path.join(NOTES, "wikidata-taken.md")
REG = os.path.join(ROOT, "sources", "people.yaml")
NATIONS = {"Japan": "jp", "Empire of Japan": "jp", "Belgium": "be", "East Germany": "ddr", "United States": "us",
           "Syria": "sy", "Myanmar": "bu", "North Korea": "dprk", "South Korea": "rok", "Sweden": "se",
           "Soviet Union": "ussr", "Russia": "ussr", "Egypt": "uar", "Romania": "ro", "Indonesia": "id",
           "People's Republic of China": "prc", "Taiwan": "roc", "United Kingdom": "uk", "Cambodia": "kh",
           "Algeria": "dz", "South Vietnam": "rvn", "Vietnam": "drv", "North Vietnam": "drv", "France": "fr"}
EVERYONE = {"us", "prc", "roc"}                       # the nations every China thread gives (STYLE 1)
DOUBT = re.compile(r"garbled|misprint|\(perhaps|\?\)")
HAN = "㐀-䶿一-鿿豈-﫿"
RUN = rf"[{HAN}][{HAN}·]*"
CHECK = re.compile(r"Check: [^\n]*?(?:\.(?=\s|$)|$)")


def read(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


# ---------------------------------------------------------------- is the match taken? (STYLE 1, 2)
def words(s):
    return sorted(N.plain(w) for w in re.split(r"[\s-]+", s) if N.plain(w))


def nation(m):
    """The nation of the item that the entries give him too, or ''."""
    said = m["compared"]
    if not said.startswith("agrees with "):
        return ""
    given = {}
    for part in said[len("agrees with "):].split("; "):
        p, _, why = part.partition(" (")
        given[p] = [w.strip() for w in why.rstrip(")").split(",")]
    for c in m["citizenship"].split(", "):
        p = NATIONS.get(c)
        if p in given and (p not in EVERYONE or any(not w.startswith("thread ") for w in given[p])):
            return p
    return ""


def years(s):
    return [int(y) for y in re.findall(r"\b(1[89]\d\d|20\d\d)\b", s)]


def alive(born, died, day):
    """Whether a man of these dates is of age and living on a day ('1963-10-04')."""
    age = [int(day[:4]) - y for y in years(born)]
    if not any(18 <= a <= 100 for a in age):
        return False
    ds = [d.strip() for d in died.split("/") if d.strip()]
    return not ds or any(d >= day[:len(d)] for d in ds)


def doubted(check, chars):
    """Whether a Check doubts the characters: a doubt in a clause that gives them, or gives no characters at all."""
    return any(DOUBT.search(c) and (chars in c or not re.search(RUN, c)) for c in re.split(r"; | \| ", check))


def reasons(m, ev, known=()):
    """Why a match is not taken, every reason (STYLE 1, 2); [] where it is. known: the forms the tree has (folded)."""
    out = []
    if not m["en"].strip():
        out.append("the item gives no Latin form")
    p = nation(m)
    if not p:
        out.append("the item gives no citizenship" if not m["citizenship"].strip() else
                   f"its nation ({m['citizenship']}) is not one the entries give him")
    born, died = m["born"], m["died"]
    if ev and ev["dates"]:
        born, _, died = ev["dates"].partition(" / ")
    if not years(born):
        out.append("the item gives no date of birth")
    else:
        bad = [e for e in m["entries"].split() if not alive(born, died, e.split(".")[1])]
        if bad:
            out.append(f"the dates ({born or '?'} to {died or '?'}) do not fit {bad[0]}")
    ch = m["characters"]
    if not any(d in ch for d in N.DOT) and p and p not in N.CJK_POLITIES:
        out.append("the characters are a surname alone")
    if doubted(m["check"], ch):
        out.append("the Check doubts the characters or offers another name")
    if ev is None:
        out.append("not yet set beside the entries (no row in wikidata-evidence.tsv)")
    elif ev["holds"] != "yes":
        out.append(f"the item: {ev['item_says']}; the entries: {ev['entries_say']}")
    elif ev["form_from"] == "item" and words(ev["form"]) != words(m["en"]):
        out.append(f"the form {ev['form']} is not the item's {m['en']}")
    elif ev["form_from"] == "tree" and store.fold(ev["form"]) not in known:
        out.append(f"the tree has no {ev['form']}")
    return out


class Person:
    """One match taken: his characters, forms and register row."""

    def __init__(self, m, ev, key="", row=None, held=False):
        self.m, self.ev = m, ev
        self.chars, self.form, self.qid = m["characters"], ev["form"], m["qid"]
        self.was = m["written"].strip('"*') if m["written"].strip('"*') != self.form else ""
        self.key, self.row, self.held = key, row, held
        self.true = ev["true_name"] == "yes"
        self.sur = self.form.split()[0] if self.true else (ev["names_as"] or self.form.split()[-1])
        self.names_as = ev["names_as"] or self.form
        self.also = []
        for x in filter(None, (y.strip() for y in ev["also"].split(";"))):
            old, _, new = x.partition(" > ")
            self.also.append((old, new or self.form))
        self.label = self.form if words(self.form) == words(m["en"]) else m["en"]

    @property
    def authority(self):
        return f"wikidata:{self.qid}"

    def in_entry(self, e):
        txt = text_of(e)
        return (self.chars in txt or bool(self.was) and f'"{self.was}"' in txt or e["id"] in self.m["entries"].split()
                or any(re.search(rf"(?<!\w){re.escape(o)}(?!\w)", txt) for o, n in self.also if n == self.form))


def text_of(e):
    return "\n".join(str(x) for f in ("c", "n", "gloss") for x in store.as_list(e.get(f)) if x)


# ---------------------------------------------------------------- the words (STYLE 4)
def rewrite(t, p, others=False):
    """A text with his old forms written as his form. others: the entry quotes another man of his Pinyin surname."""
    if p.was:
        t = t.replace(f'"{p.was}"', p.form)
        t = re.sub(r'(?<=\(")' + re.escape(p.was) + r"(?= )", p.form, t)
        first = p.was.split()[0]
        if p.true and " " in p.was and not others:
            t = t.replace(f'"{first}"', p.sur)
    for old, new in p.also:
        t = re.sub(rf"(?<![\w'’-]){re.escape(old)}(?![\w-])", new, t)
    return t


def other_of_surname(txt, p):
    first = p.was.split()[0] if p.was else ""
    return bool(first) and any(m.group(1) != p.was for m in re.finditer(rf'"({re.escape(first)} [^"]+)"', txt)
                               if len(m.group(1).split()) == 2)


def old_names(p):
    """The folded forms a 'Names:' token may give him: the Pinyin, its first word, the key's words, the form's."""
    out = {store.fold(p.form)} | {store.fold(o) for o, n in p.also if n == p.form}
    if p.was:
        out |= {store.fold(p.was), store.fold(p.was.split()[0])}
    if p.key:
        out.add(re.sub(r" \d$", "", p.key.replace("-", " ")))
    return out


def in_names(n, p):
    """(the note with his 'Names:' token in his form, whether the line has him)."""
    parts = names_line(n)
    if not parts:
        return n, False
    start, body, _ = parts
    olds, has, out = old_names(p), False, []
    for k, tok in enumerate(re.split(r"(,\s*|;\s*|\s+and\s+)", body)):
        f = store.fold(tok)
        if k % 2 == 0 and tok in (p.names_as, p.form, p.sur):
            has = True
        elif k % 2 == 0 and f in olds:
            tok, has = p.names_as, True
        out.append(tok)
    return n[:start] + "".join(out) + n[start + len(body):], has


# ---------------------------------------------------------------- the Checks (STYLE 6)
ITEM = re.compile(rf'^(?:"(?P<lat>[^"]+)"(?: \(?(?P<ch>{RUN})\)?)?|(?P<ch2>{RUN})(?: \("(?P<lat2>[^"]+)"\))?)$')
LISTS = (
    (re.compile(r"^the (?P<kind>Latin|Japanese) forms? of (?P<list>.+)$"),
     lambda m, n: f"the {m.group('kind')} form{'s' if n > 1 else ''} of "),
    (re.compile(r"^(?P<list>.+?)(?P<gloss>, the Mandarin readings? of (?:a )?Japanese names?,)? in Latin letters$"), None),
    (re.compile(r"^the names?, from the Chinese (?P<list>.+)$"),
     lambda m, n: f"the name{'s' if n > 1 else ''}, from the Chinese "),
)
ONE = re.compile(r"^(?:(?:the|his|her) [\w' -]*\bname(?:, printed [^,]+,)? in Latin letters"
                 r"|[\w' -]+'s given name|the book gives the minister as \S+)$")
TWO = re.compile(r"^the readings of the two names$")
TAILS = re.compile(r"^(?:the (?:paper|book|nianpu) gives (?:the )?characters only|the book gives no further title"
                   r"|the Latin form is back-converted)$")


def join(items):
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " and " + items[-1]


def clause(c, taken, asked):
    """(what is left of a Check's clause, the persons it is answered for). asked: the names its Check asked for."""
    for rx, head in LISTS:
        m = rx.match(c)
        if not m:
            continue
        items = re.split(r", (?:and )?| and ", m.group("list"))
        got = [ITEM.match(i) for i in items]
        if not all(got):
            continue
        left, done = [], []
        for i, g in zip(items, got):
            ch, lat = g.group("ch") or g.group("ch2"), g.group("lat") or g.group("lat2")
            p = next((p for p in taken if (p.chars == ch if ch else p.was and p.was == lat)), None)
            (done if p else left).append(p or i)
        if not left or not done:
            return ("" if done else c), done
        return (head(m, len(left)) + join(left) if head else join(left) + " in Latin letters"), done
    bare = re.sub(r" \([^()]*\)$", "", c)
    mine = [p for p in taken if p.chars in asked]
    if ONE.match(bare) and len(asked) == 1 and mine or TWO.match(bare) and len(asked) == 2 and len(mine) == 2:
        return "", mine
    return c, []


def settle(n, taken, asked):
    """(the note with the Checks answered for `taken` out, the persons answered, the Checks that still name one of
    them). asked: {a Check's text: the names it asked for}."""
    done, stay = [], []

    def one(m):
        s = m.group(0)
        cs = s[len("Check: "):].rstrip(".").split("; ")
        out, ps = [], []
        for c in cs:
            if TAILS.match(c):
                if out and out[-1][1]:
                    out.append((c, True))
                elif not out:
                    out.append((c, True))
                continue
            left, d = clause(c, taken, asked.get(re.sub(r"\s+", " ", s).strip(), set()))
            ps += d
            out.append((left, bool(left)))
        if not ps:
            if any(p.chars in s or p.was and p.was in s for p in taken):
                stay.append(s)
            return s
        done.extend(p for p in ps if p not in done)
        left = [c for c, ok in out if ok and c]
        if not left or all(TAILS.match(c) for c in left):
            return "\0"
        new = "Check: " + "; ".join(left) + "."
        if any(p.chars in new for p in taken):
            stay.append(new)
        return new
    n2 = CHECK.sub(one, n)
    n2 = re.sub(r" ?\0", "", n2).strip() if "\0" in n2 else n2
    return n2, done, stay


# ---------------------------------------------------------------- the note's sentence and the names (STYLE 4, 5)
def tail_at(n):
    """Where a sentence goes before 'Names:', or, with none, before the Checks that end the note, or at its end."""
    parts = names_line(n)
    if parts:
        return parts[0] - len("Names: ")
    ss, k = notemerge.sentences(n), len(n)
    while ss and ss[-1].strip().startswith("Check:"):
        i = n.rfind(ss.pop().strip(), 0, k)
        if i < 0:
            break
        k = i
    return k


def put(n, at, sentence):
    head, rest = n[:at].rstrip(), n[at:].lstrip()
    return " ".join(x for x in (head, sentence, rest) if x)


def said(ps):
    return "Wikidata gives " + join([f"{p.chars} as {p.label} ({p.qid})" for p in ps]) + "."


def change(e, ps, asked):
    """One entry for the persons it gives: (what changed: {person: [words]}, the Checks that stay). e is changed."""
    did, answered, stay = defaultdict(list), [], []
    txt = text_of(e)
    n = e.get("n") if isinstance(e.get("n"), str) else ""
    if n:
        n2, answered, stay = settle(n, ps, asked)
        for p in answered:
            did[p.chars].append("Check answered")
        n = n2
    reworded = []
    for p in ps:
        others, before = other_of_surname(txt, p), (e.get("c"), n, str(e.get("gloss")))
        if isinstance(e.get("c"), str):
            c = A.stored_line(e)
            c2 = rewrite(c, p, others)
            if c2 != c:
                line(e, c2)
        n = rewrite(n, p, others)
        if e.get("gloss"):
            g = [rewrite(str(x), p, others) for x in store.as_list(e["gloss"])]
            if g != [str(x) for x in store.as_list(e["gloss"])]:
                e["gloss"] = g if isinstance(e["gloss"], list) else g[0]
        if (e.get("c"), n, str(e.get("gloss"))) != before:
            reworded.append(p)
            did[p.chars].append("words")
    add = []
    for p in ps:
        n2, has = in_names(n, p)
        if n2 != n:
            n = n2
            did[p.chars].append("Names:")
        tags = list(e.get("tags") or [])
        named = isinstance(e.get("c"), str) and re.search(rf"(?<![\w'’-]){re.escape(p.form)}(?![\w-])", e["c"])
        if named and p.key and f"name:{p.key}" not in tags:
            e["tags"] = tags + [f"name:{p.key}"]
            did[p.chars].append("tag")
            if not has:
                add.append(p.names_as)
    tell = [p for p in ps if (p in reworded or p in answered) and f"({p.qid})" not in n]
    if tell:
        n = put(n, tail_at(n), said(tell))
    if add:
        parts = names_line(n)
        if parts:
            end = parts[0] + len(parts[1])
            n = n[:end] + ", " + ", ".join(add) + (n[end:] if n[end:].strip() else ".")
        else:
            n = put(n, tail_at(n), "Names: " + ", ".join(add) + ".")
    if n != (e.get("n") or ""):
        e["n"] = n
    return dict(did), stay


def line(e, new):
    """The line set with its marks (apply.set_line). A name written otherwise moves no punctuation, so a claim map that
    was fresh stays so, its letters too, where the line has as many units as before."""
    src, old = e.get("src"), e.get("c") or ""
    fresh = isinstance(src, dict) and src.get("c") == claims.chash(old)
    A.set_line(e, new)
    if fresh and e["src"].get("c") != claims.chash(e["c"]) and len(claims.units(old)) == len(claims.units(e["c"])):
        e["src"] = dict(e["src"], c=claims.chash(e["c"]))


# ---------------------------------------------------------------- the register (STYLE 3)
def scalar(s):
    s = str(s)
    return "'" + s.replace("'", "''") + "'" if re.search(r"^[\"'\[{*&!|>%@`#-]|: | #|[,\[\]{}]|:$", s) else s


def row_text(key, r):
    body = []
    for f in lives.REG_FIELDS:
        if r.get(f):
            v = r[f]
            body.append(f"{f}: " + ("[" + ", ".join(v) + "]" if isinstance(v, list) else scalar(v)))
    return f"{key}: {{{', '.join(body)}}}\n"


def new_row(p):
    r = dict(p.row or {})
    r["name"] = p.form
    if p.true and not r.get("chars"):
        r["chars"] = p.chars
    if not r.get("polity") and p.ev["polity"]:
        r["polity"] = p.ev["polity"]
    r["authority"] = p.authority
    return r


def register_text(text, ps):
    """The register's text with the rows of the persons taken: each changed in its place, a new one at the end."""
    rows = {p.key: new_row(p) for p in ps if not p.held}
    out = []
    for ln in text.splitlines(keepends=True):
        m = re.match(r"^([a-z0-9-]+): \{.*\}\s*$", ln)
        if m and m.group(1) in rows:
            k = m.group(1)
            r = rows.pop(k)
            old = store.yaml.safe_load(ln)[k]
            ln = ln if old == r else row_text(k, r)
        out.append(ln)
    if rows and out and not out[-1].endswith("\n"):
        out[-1] += "\n"
    return "".join(out) + "".join(row_text(k, r) for k, r in rows.items())


# ---------------------------------------------------------------- the plan
def known_forms(series, entries, evidence):
    """The folded forms `form_from: tree` may name: a person's of the series, or one the calendar's lines write."""
    out = {store.fold(latin_of(n)): lives.key_of(q["name"]) for q in lives.everyone(series)
           for n in q["names"] | {q["name"]}}
    for ev in evidence.values():
        if ev["form_from"] == "tree" and store.fold(ev["form"]) not in out \
                and any(ev["form"] in str(e.get("c")) for e in entries):
            out[store.fold(ev["form"])] = ""
    return out


def plan(series):
    """(the persons taken, [(match, its evidence, reasons)] not taken, the calendar's entries, asked)."""
    evidence = {r["characters"]: r for r in read(EVIDENCE)}
    matches = read(MATCHES)
    entries = [(sec, e) for sec, e in series.lists["cal"].entries() if not e["id"].startswith("cal.thread.")]
    asked = defaultdict(lambda: defaultdict(set))    # entry id -> a Check's text -> the names it asked for
    for m in matches:
        for c in m["check"].split(" | "):
            for i in m["entries"].split():
                asked[i][re.sub(r"\s+", " ", c).strip()].add(m["characters"])
    known = known_forms(series, [e for _, e in entries], evidence)
    reg = lives.register()
    taken, left = [], []
    for m in matches:
        if m["status"] != "match":
            continue
        ev = evidence.get(m["characters"])
        if ev and ev["holds"] == "settled":          # settled by a reader by hand (STYLE 9)
            continue
        why = reasons(m, ev, known)
        if why:
            left.append((m, ev, why))
            continue
        k = (ev.get("key") or next((k for k, r in reg.items() if r.get("chars") == m["characters"]), "")
             or known.get(store.fold(ev["form"]), ""))
        row = reg.get(k) if k else None
        if row and row.get("authority") not in (None, f"wikidata:{m['qid']}"):
            left.append((m, ev, [f"the register has him by another authority ({row['authority']})"]))
            continue
        taken.append(Person(m, ev, k or lives.key_of(ev["form"]), row, held=bool(k) and row is None))
    return taken, left, entries, asked


def run(series, taken, entries, asked):
    """Every entry changed in memory: [(section, entry, the entry as it was, did, the Checks that stay)]."""
    out = []
    for sec, e in entries:
        ps = [p for p in taken if p.in_entry(e)]
        if not ps:
            continue
        old = {k: e.get(k) for k in ("c", "n", "gloss", "tags")}
        did, stay = change(e, ps, asked.get(e["id"], {}))
        if did or stay:
            out.append((sec, e, old, did, stay))
    return out


def table_rows(taken, have):
    """The old forms as rows of the names table, a `fix` each (STYLE 7). have: the (key, form) the table fixes already;
    a row the table has with no `fix` is given one, or the next table.py would drop it with the last line writing it."""
    out = []
    for p in taken:
        for old in ([p.was] if p.was else []) + [o for o, n in p.also if n == p.form]:
            if (p.key, old) not in have:
                r = dict.fromkeys(COLS, "")
                sys_ = N.reads_as(p.chars, old) if old == p.was else ""
                r.update(key=p.key, form=old, script="Latin", system=sys_ or "spelling", fix=p.form, seen="1",
                         where=f"fixed; the form before {p.authority}")
                out.append(r)
    return out


def write_table(rows):
    """The names table with these rows' fixes: in the row it has of the form, or in a new one at its end."""
    new = {(r["key"], r["form"]): r for r in rows}
    with open(N.table_path(), encoding="utf-8") as f:
        head = [ln for ln in f if ln.startswith("#")]
    out = []
    for r in N.table():
        n = new.pop((r["key"], r["form"]), None)
        out.append(dict(r, fix=n["fix"]) if n else r)
    body = [COLS] + [[str(r.get(c) or "") for c in COLS] for r in out + list(new.values())]
    store.atomic_write(N.table_path(), "".join(head) + "".join("\t".join(r) + "\n" for r in body))


# ---------------------------------------------------------------- the two lists
def report(taken, left, done):
    cols = ("characters", "written", "qid", "en", "born", "died", "citizenship", "reasons", "entries", "check")
    with open(READER, "w", encoding="utf-8") as f:
        f.write("\t".join(cols) + "\n")
        for m, _, why in left:
            f.write("\t".join("; ".join(why) if c == "reasons" else m[c] for c in cols) + "\n")
    out = ["# The Wikidata matches taken", "",
           "Written by `python3 -I tools/names/take_wikidata.py --report`, before `--write`. The evidence for each: "
           "`notes/names/wikidata-evidence.tsv`. The matches not taken: `notes/names/wikidata-for-reader.tsv`.", "",
           f"{len(taken)} matches taken; {sum(1 for x in done if x[3])} entries changed. After each entry, what "
           "changes in it: \"words\" (the name in the line, the note or the gloss), \"Names:\" (the name in that "
           "sentence), \"tag\" (his `name:` tag, new), \"Check answered\" (the Check on his name goes, or he goes out "
           "of a Check that asks for others too).", ""]
    for p in taken:
        now = ", ".join([f'"{p.was}"'] * bool(p.was) + [o for o, n in p.also if n == p.form]) or p.form
        row = ("held by another source, no row" if p.held else "its row changed" if p.row else "a new row")
        out.append(f"- {p.chars}: now {now}; new **{p.form}**; [{p.qid}](https://www.wikidata.org/wiki/{p.qid}) "
                   f"({p.m['en']}); `{p.key}`, {row}.")
        for _, e, _, did, _ in done:
            if did.get(p.chars):
                out.append(f"  - `{e['id']}`: {', '.join(OrderedDict.fromkeys(did[p.chars]))}")
    stay = [(e["id"], s) for _, e, _, _, st in done for s in st]
    out += ["", "## Checks that stay", "",
            "They name a person taken, and ask more than the match answers, or ask it in words the script does not "
            "read. For a reader.", ""]
    out += [f"- `{i}`: {s}" for i, s in stay]
    with open(TAKEN, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--report", action="store_true", help="write the two lists; nothing else")
    ap.add_argument("--show", action="store_true", help="print each entry's words before and after")
    a = ap.parse_args(argv)
    series = store.Series()
    taken, left, entries, asked = plan(series)
    done = run(series, taken, entries, asked)
    changed = [x for x in done if x[3]]
    text = open(REG, encoding="utf-8").read()
    new = register_text(text, taken)
    rows = table_rows(taken, {(r["key"], r["form"]) for r in N.table() if r["fix"]})
    kinds = Counter(w for x in changed for ws in x[3].values() for w in set(ws))
    print(f"{len(taken)} matches taken, {len(left)} for a reader; {len(changed)} entries to change "
          f"({', '.join(f'{k} {v}' for k, v in sorted(kinds.items()))}); "
          f"{sum(1 for x, y in zip(text.splitlines(), new.splitlines()) if x != y)} register rows to change, "
          f"{len(new.splitlines()) - len(text.splitlines())} to add; {len(rows)} old forms for the names table; "
          f"{sum(len(x[4]) for x in done)} Checks that stay")
    if a.show:
        for _, e, old, did, _ in changed:
            print("##", e["id"], did)
            for f in ("c", "n", "gloss", "tags"):
                if old[f] != e.get(f):
                    print(f"  - {f}: {old[f]}\n  + {f}: {e.get(f)}")
    if a.report:
        report(taken, left, done)
        print(f"written: {os.path.relpath(READER, ROOT)}, {os.path.relpath(TAKEN, ROOT)}")
    if not a.write:
        return 0
    if new != text:
        store.atomic_write(REG, new)
    if rows:
        write_table(rows)
    lives._REG.clear()
    lives._CACHE.clear()
    secs = {id(x[0]): x[0] for x in changed}
    for sec in secs.values():
        series.save_section(sec)
    print(f"written: {len(secs)} calendar files" + (", sources/people.yaml" if new != text else "")
          + (", sources/name-table.tsv: now run python3 -I tools/names/table.py" if rows else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
