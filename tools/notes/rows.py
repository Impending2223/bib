"""A month's rows for the comprehensive notes pass, and the name tags its cites call for (the owner, Nov. 29, 2026: "What
I want is a more comprehensive notes pass. Do you have a suggestion on how to do that efficiently?";
notes/proposals/notes-pass-comprehensive-2026-11-29.md; the reader's brief, R33a and R17).

    python3 -I tools/notes/rows.py --month 1960-02 [--patch-date 2026-11-29]

writes notes/notes-pass/rows-<month>.tsv, the patch inbox/<date>-notes-names-<month>.yaml (`names` ops) and
notes/notes-pass/names-unmatched-<month>.tsv, and prints the counts. Hand the patch to `./bib patch-check`.

STYLE
 1. The month: the calendar entries whose `date` falls in it, a month-dated entry among them, in the order the build
    shows them (chron.sort: by place, a day's entries by dayorder's order, `follows` honored, subentries after their
    parent).
 2. A cite's parenthetical: a parenthetical of an item among the note's sources (claims.note_parts: not "To check:",
    "See", "Names:", "Check:", "Made public:"), the item's links read as their text, so a link's address is none.
    Its head is what stands before it in the item: a card by its id, then the pinpoint ("w.deng-xiaoping-nianpu-1904,
    III, 1528"). A part of it that only names a witness ("cited by [[w.x]], 351 n.142", "citing ..."), a part between
    semicolons, is no substance and is left out of the count and the row.
 3. A row an entry that has at least one parenthetical of four words or more that is no variant (notesub.VARIANT:
    "gives", "dates it", "reads" ...); only those parentheticals are in the row. Columns: id, day (the `date`, and
    the `at:` of a loose date after it), thread, old (`read` where the old notes pass read the entry: an id in
    notes/notes-pass/batch-*.tsv), the line (cut marks off, links as their text), then a column a parenthetical,
    "head: (text)".
 4. The words the line lacks, marked in [brackets]: a word is in the line where its folded form is (no accents or
    case; a plural's or possessive's s off; a number by its digits; a run of characters as a substring). A small word
    ("the", "of", "and" ...) is marked only inside a run of lacking words, never at its edge; a card's id never. The
    source's own square brackets are shown as ⟨ ⟩, so that every [ ] in a row is the script's.
 5. Persons, matched as notesub matches them (notesub.surnames; STYLE 1 there): in a parenthetical of three words or
    more that is no variant, its quotations and italic titles aside, a calendar `name:` key's two first words in
    either order ("Chen Yi", "Dean Rusk"), or its first word alone where six letters or more and no common word, or a
    Chinese surname of three letters or more ("Deng"); the full name tried first, its surname then not again. Each
    part between semicolons read alone. Left, and listed (6): a thing named for him (nametags.NAMED_FOR after it,
    "the Rogers plan"; "named for" before it); a person the part says the source does not name ("Yang Shangkun not
    named"); a bare surname next to another capitalized word, part of a name the calendar does not tag ("Wang
    Bingxiang", "West Guangdong"; a title before it, "President Gronchi", is no name); a person in a part that names
    a year not the entry's ("Deng Xiaoping's speech of July 8, 1963"), a later account. Not read at all: a
    document's heading at a part's head, its writer and addressee the record's ("Lodge to Herter, Feb. 9:", HEADING).
 6. Who it is. A full name points to the keys whose two first words it is; a surname to every key with that first
    word. Of those, the persons on the entry's day and thread: keys the calendar tags on entries of that thread (its
    `thread` or `also`), the span of those entries' dates taking in the entry's day; where none, coming within a year
    of it (WINDOW: a thread's first entries, early 1960, would otherwise find no one yet tagged; a bare "Winston" in
    the sit-ins is the city, and the welfare commissioner is in no sit-ins entry). Exactly one, and not already
    tagged on the entry: the patch adds its `name:` tag (a `names` op with tags alone: the "Names:" line is for the
    persons of `c`, and a reader moving a person into `c` adds him there). A form any of whose keys the entry already
    tags is left. Otherwise the form is listed in names-unmatched-<month>.tsv (id, the form, the keys it points to,
    why: none on the day and thread, several, or the reason of 5). A card's own subject (w.deng-xiaoping-nianpu-1904) does not decide:
    the column of keys shows it to the reader.
 7. Nothing is merged: the patch goes to patch-check, then to the merge. Run again on a tree that has the tags, the
    script finds nothing to add for them.
"""
import argparse
import datetime
import glob
import os
import re
import sys
import unicodedata

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bib import chron, claims, cuts, markup, nametags, notesub, store  # noqa: E402

SMALL = set("""a an the of and or in on at to by for from with as is was are were be been his her its their he she it
they them him this that these those which who whom not no but than then into over under after before about also
there here has had have do did""".split())
WITNESS = re.compile(r"^\s*(?:cited by|citing|quoted by|quoting)\b", re.I)
WORD = re.compile("[\u2e80-\u9fff\uf900-\ufaff\u3000-\u303f]+|[\\w\u2019'.,-]*\\w")
CJK = re.compile("[\u2e80-\u9fff\uf900-\ufaff]")
ITAL = re.compile(r"\*[^*]+\*")
BREAK = re.compile(r"[;:\"“”()⟨⟩]")       # a run of marked words ends at these (STYLE 4)
MONTHS = {"Jan", "Feb", "Mar", "Apr", "May", "June", "July", "Aug", "Sept", "Oct", "Nov", "Dec", "January", "February",
          "March", "April", "August", "September", "October", "November", "December"}
# a document's heading at a part's head, its writer and addressee the record's, not the act's: "Lodge to Herter, Feb. 9:"
HEADING = re.compile(r"^\s*[A-Z][\w.'’ -]{1,40}? to (?:the )?[A-Z][\w.'’ -]{1,40}?(?:, [A-Z][a-z]{2,4}\.? \d{1,2}(?:, \d{4})?)?:")
NAMED_FOR_BEFORE = re.compile(r"\b(?:named|renamed) (?:for|after) $|\bfor whom $")
NOT_NAMED = re.compile(r"(?:'s?)? (?:is |are )?not (?:named|mentioned|listed|there|present)\b")
WINDOW = 1                  # years either side of the entry's day within which a person's thread span must reach (STYLE 6)


# --- the parentheticals (STYLE 2, 3) -------------------------------------------------------------------------------

def _text(s):
    """Links as their text; a card's [[w.x]] as w.x, an entry's [[id|text]] as text."""
    s = markup.strip_links(s)
    s = re.sub(r"\[\[[^\]|]*\|([^\]]*)\]\]", r"\1", s)
    return re.sub(r"\[\[([^\]|]+)\]\]", r"\1", s)


def substance(p):
    """The parenthetical less its parts that only name a witness (STYLE 2)."""
    return "; ".join(x.strip() for x in p.split(";") if x.strip() and not WITNESS.match(x))


def qualifies(p, words=4):
    """A parenthetical of `words` words or more that is no variant (STYLE 3, 5)."""
    return len(p.split()) >= words and not notesub.VARIANT.search(p)


def parentheticals(n):
    """[(head, parenthetical, card id or None)] of the note's sources, in order (STYLE 2)."""
    out = []
    for item in claims.note_parts(n)[0]:
        k = claims.item_key(item)
        card = k[1] if k[0] == "card" else None
        t = _text(item)
        for m in notesub._PARENS.finditer(t):
            head = re.sub(r"\s+", " ", notesub._PARENS.sub(" ", t[:m.start()])).strip().rstrip(",").strip()
            out.append((head, m.group(1), card))
    return out


# --- the words the line lacks (STYLE 4) ----------------------------------------------------------------------------

def _norm(w):
    w = unicodedata.normalize("NFKD", w)
    w = "".join(ch for ch in w if not unicodedata.combining(ch)).lower().replace("’", "'").strip(".,-'")
    if re.fullmatch(r"[\d.,]+", w):
        return re.sub(r"\D", "", w)
    w = re.sub(r"'s$", "", w)
    if len(w) > 3 and w.endswith("s") and not w.endswith("ss"):
        w = w[:-1]
    return w


def line_words(line):
    return {_norm(w) for w in WORD.findall(line)}


def mark(p, line):
    """The parenthetical with the runs of words the line lacks in [brackets] (STYLE 4)."""
    p = p.replace("[", "⟨").replace("]", "⟩")
    have = line_words(line)
    toks = list(WORD.finditer(p))
    state = []                      # True lacking, False present, None small (decided by its neighbours)
    for m in toks:
        w = m.group(0)
        if CJK.search(w):
            state.append(w not in line)
        elif w.startswith("w.") or not _norm(w) or w in MONTHS or re.fullmatch(r"19\d\d", w) or \
                (state and re.fullmatch(r"\d{1,2}", w) and toks[len(state) - 1].group(0) in MONTHS):
            state.append(False)
        elif _norm(w) in SMALL:
            state.append(None)
        else:
            state.append(_norm(w) not in have)
    for i, s in enumerate(state):   # a small word inside a run of lacking words joins it
        if s is None:
            left = state[i - 1] if i and not BREAK.search(p[toks[i - 1].end():toks[i].start()]) else False
            right = state[i + 1] if i + 1 < len(toks) and not BREAK.search(p[toks[i].end():toks[i + 1].start()]) else False
            left, right = left is True or left == "join", right is True or right is None
            state[i] = "join" if left is True and right is True else False
    out, last, i = [], 0, 0
    while i < len(toks):
        if state[i] is True:
            j = i
            while j + 1 < len(toks) and state[j + 1] in (True, "join") and \
                    not BREAK.search(p[toks[j].end():toks[j + 1].start()]):
                j += 1
            while state[j] == "join":
                j -= 1
            out.append(p[last:toks[i].start()] + "[" + p[toks[i].start():toks[j].end()] + "]")
            last = toks[j].end()
            i = j + 1
        else:
            i += 1
    out.append(p[last:])
    return "".join(out)


# --- persons (STYLE 5, 6) ------------------------------------------------------------------------------------------

def _range(date):
    d = str(date or "")
    if len(d) >= 10:
        return d[:10], d[:10]
    if len(d) == 7:
        return d + "-01", d + "-31"
    if len(d) == 4:
        return d + "-01-01", d + "-12-31"
    return None


class Index:
    """The calendar's `name:` keys: full names and surnames (notesub's forms), and where each key is tagged."""

    def __init__(self, entries):
        self.full, self.sur, self.first = {}, set(), {}
        self.span = {}              # key -> {thread: (lo, hi)}
        for e in entries:
            r = _range(e.get("date"))
            threads = {e.get("thread")} | set(store.as_list(e.get("also")))
            for t in e.get("tags") or []:
                t = str(t)
                if not t.startswith("name:"):
                    continue
                key = t[5:]
                w = [x.capitalize() for x in key.split("-") if x]
                if len(w) >= 2:
                    for f in (f"{w[0]} {w[1]}", f"{w[1]} {w[0]}"):
                        self.full.setdefault(f, set()).add(key)
                if w:
                    self.first.setdefault(w[0], set()).add(key)
                    if len(w[0]) >= 6 and w[0] not in notesub.COMMON:
                        self.sur.add(w[0])
                    elif len(w[0]) >= 3 and w[0] not in notesub.COMMON and w[0] not in notesub.SHORT_WORDS \
                            and notesub._chinese_key(w):
                        self.sur.add(w[0])
                if r:
                    sp = self.span.setdefault(key, {})
                    for th in threads:
                        if th:
                            lo, hi = sp.get(th, r)
                            sp[th] = (min(lo, r[0]), max(hi, r[1]))

    def persons(self, p, year=None):
        """[(form, its keys, why it is left or None)] a parenthetical names (STYLE 5, 6), in order, each form once."""
        out, forms = [], set()
        for seg in p.split(";"):
            seg = HEADING.sub(" ", seg)
            bare = ITAL.sub(" ", notesub.QUOTE.sub(" ", seg))
            other = year and any(y != year for y in re.findall(r"\b(19[4-9]\d)\b", bare))
            caps = list(re.finditer(r"\b[A-Z][a-z]+\b", bare))
            hits, used = [], set()
            for a, b in zip(caps, caps[1:]):
                f = f"{a.group(0)} {b.group(0)}"
                if f in self.full and bare[a.start():b.end()] == f:
                    used |= {a.start(), b.start()}
                    hits.append((f, set(self.full[f]), a.start(), b.end()))
            for i, m in enumerate(caps):
                w = m.group(0)
                if m.start() in used or w not in self.sur:
                    continue
                if any(w in h[0].split() for h in hits):
                    continue
                nxt = caps[i + 1] if i + 1 < len(caps) else None
                prv = caps[i - 1] if i else None
                longer = (nxt is not None and bare[m.end():nxt.start()] == " " and nxt.group(0) not in MONTHS) or \
                         (prv is not None and bare[prv.end():m.start()] == " " and prv.group(0) not in nametags.TITLES)
                hits.append((w, set(self.first[w]), m.start(), m.end(), "part of another name" if longer else None))
            for h in sorted(hits, key=lambda h: h[2]):
                form, keys, i, j = h[:4]
                why = h[4] if len(h) > 4 else None
                if form in forms:
                    continue
                forms.add(form)
                if NAMED_FOR_BEFORE.search(bare[:i]) or nametags.NAMED_FOR.match(bare[j:]):
                    why = "a thing named for him"
                elif NOT_NAMED.match(bare[j:]):
                    why = "the source does not name him"
                elif other and not why:
                    why = "in an account of another year"
                out.append((form, keys, why))
        return out

    def on(self, keys, e, years=WINDOW):
        """The keys tagged on the entry's thread over a span that takes in its day, or comes within `years` of it
        (STYLE 6)."""
        r = _range(e.get("date"))
        th = e.get("thread")
        out = set()
        if r:
            r = (f"{int(r[0][:4]) - years:04d}{r[0][4:]}", f"{int(r[1][:4]) + years:04d}{r[1][4:]}")
        for k in keys:
            s = self.span.get(k, {}).get(th)
            if r and s and s[0] <= r[1] and r[0] <= s[1]:
                out.add(k)
        return out


def names_for(index, e):
    """(tags to add, [(form, keys, why)] left) for an entry (STYLE 5, 6)."""
    tags = {str(t) for t in e.get("tags") or []}
    year = str(e.get("date") or "")[:4] or None
    add, left, seen = [], [], set()
    for head, p, card in parentheticals(e.get("n") or ""):
        if not qualifies(p, 3):
            continue
        for form, keys, why in index.persons(p, year):
            if form in seen or any(f"name:{k}" in tags or f"name:{k}" in add for k in keys):
                continue
            seen.add(form)
            here = set() if why else (index.on(keys, e, 0) or index.on(keys, e))
            if len(here) == 1:
                add.append(f"name:{next(iter(here))}")
            else:
                left.append((form, sorted(keys), why or ("several on the day and thread" if here else
                                                         "none on the day and thread")))
    return add, left


# --- the month ------------------------------------------------------------------------------------------------------

def old_pass_ids(root):
    ids = set()
    for f in glob.glob(os.path.join(root, "notes", "notes-pass", "batch-*.tsv")):
        with open(f, encoding="utf-8") as fh:
            for line in fh:
                cols = line.rstrip("\n").split("\t")
                if len(cols) > 1 and cols[1].startswith("cal."):
                    ids.add(cols[1])
    return ids


def month_entries(series, month):
    es = [e for _, e in claims.calendar(series) if str(e.get("date") or "").startswith(month)]
    return chron.sort(series.lists["cal"], es)


def _cell(s):
    return re.sub(r"\s+", " ", str(s or "")).strip()


def row(e, old):
    """The entry's row (STYLE 3), or None."""
    line = _text(cuts.strip(e.get("c") or "")[0])
    cells = []
    for head, p, _ in parentheticals(e.get("n") or ""):
        p = substance(p)
        if qualifies(p):
            cells.append(f"{head}: ({mark(p, line)})")
    if not cells:
        return None
    day = str(e.get("date") or "") + (f" ({e['at']})" if e.get("at") else "")
    return [e["id"], day, e.get("thread") or "", "read" if e["id"] in old else "", line] + cells


def run(series, month, root, patch_date):
    es = month_entries(series, month)
    old = old_pass_ids(root)
    index = Index(e for _, e in claims.calendar(series))
    rows, ops, unmatched = [], [], []
    for e in es:
        r = row(e, old)
        if r:
            rows.append(r)
        add, left = names_for(index, e)
        if add:
            ops.append({"names": {"id": e["id"], "tags": add}})
        unmatched += [(e["id"], f, ", ".join(k), why) for f, k, why in left]
    rows_path = os.path.join(root, "notes", "notes-pass", f"rows-{month}.tsv")
    with open(rows_path, "w", encoding="utf-8") as fh:
        fh.write("id\tday\tthread\told\tline\tparentheticals (the words the line lacks in [brackets])\n")
        for r in rows:
            fh.write("\t".join(_cell(x) for x in r) + "\n")
    un_path = os.path.join(root, "notes", "notes-pass", f"names-unmatched-{month}.tsv")
    with open(un_path, "w", encoding="utf-8") as fh:
        fh.write("id\tform\tkeys\twhy\n")
        for u in unmatched:
            fh.write("\t".join(_cell(x) for x in u) + "\n")
    name = f"{patch_date}-notes-names-{month}"
    patch_path = os.path.join(root, "inbox", f"{name}.yaml")
    store.dump_yaml({"patch": name,
                     "by": f"tools/notes/rows.py (the comprehensive notes pass, its script half: the name tags a cite's "
                           f"parenthetical calls for, {month}; notes/proposals/notes-pass-comprehensive-2026-11-29.md)",
                     "ops": ops}, patch_path)
    counts = {"entries": len(es), "rows": len(rows), "rows read by the old pass": sum(1 for r in rows if r[3]),
              "tags added": sum(len(o["names"]["tags"]) for o in ops), "entries tagged": len(ops),
              "names unmatched": len(unmatched)}
    return counts, (rows_path, patch_path, un_path)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--month", required=True, help="YYYY-MM")
    ap.add_argument("--patch-date", default=datetime.date.today().isoformat())
    a = ap.parse_args(argv)
    if not re.fullmatch(r"\d{4}-\d{2}", a.month):
        ap.error("--month YYYY-MM")
    counts, paths = run(store.Series(), a.month, store.ROOT, a.patch_date)
    for p in paths:
        print("wrote", os.path.relpath(p, store.ROOT))
    for k, v in counts.items():
        print(f"{k}: {v}")


if __name__ == "__main__":
    main()
