"""The citation blocks written before the forms of Dec. 29, 2026 put right, once over the calendar (the owner, Dec. 29,
2026, his notes on the first days of the calendar; rules/owner-words/2026-12.md).

    python3 -I tools/citeblocks.py --dry-run [--show N]    what would change, N examples of each kind
    python3 -I tools/citeblocks.py                          the calendar written; the list for a reader's eye

STYLE
 1. "as in" (the owner: "these lines should go behind a "To check:" and the citation should simply be to the report
    itself"): 'Belmont to Tolson, memorandum, Nov. 26, 1962, as in [[w.x]], 91.' is the card at its page, and each
    document named before it, unread, goes behind "To check:" with '(cited by [[w.x]], 91)'. What a document's cite says
    beside it ('(the report calls O''Dell "Adviser B")', '; the leaflet reproduced') goes with the card, in a
    parenthetical; ', quoted' goes out. The same of a document given at a FRUS document's note ("Bonn telegram 904, Sept. 6,
    1964, as told in [FRUS 1964–68, XV, doc. 92](…) n.3."): the cite is the FRUS document and its note, and the other goes
    behind "To check:", with the entry's year or day where it has none, unless it stands there already. An article "as
    printed in" the Congressional Record is left: the Record prints it whole.
 2. A reference to a section of another list, "(K–J Adm. II.H.3)", "(Viet. II.J)", goes out; a sentence that held one
    word and the reference ("Statute (K–J Cong. II.J.2).") goes with it.
 3. The Church Committee's reports by a text link ("[S. Rep. No. 94-755, Book III, 132–33 (1976)](…)") are cited by
    their cards ("[[w.sen-church-final-report-book-iii]], 132–33"); the claim map's row with them.
 4. An author's name and a page alone ("Check: Gellman, 423, …") in a block that cites two works of his, or none: the
    card where one alone fits (after "Check:", the only card of his in the catalogue; of the block's, the only one cited within 40
    pages of that page), else a row of notes/names/author-only.tsv for a reader. Where the block cites one work of his
    the name stays (the owner: "tolerable (if disfavored)").
 5. A second run changes nothing.
"""
import argparse
import collections
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))

AS_IN = re.compile(r"^(?P<docs>.+?),? as (?:quoted |cited |printed |given )?in (?P<cite>\[\[(?P<card>w\.[^\]|]+)\]\](?:, (?P<pin>[^()]*?))?)"
                   r"(?P<par> \(.*\))?\.$", re.S)
AS_IN_FRUS = re.compile(r"^(?P<docs>.+?),? as (?:quoted |cited |printed |given |told |summarized )in "
                        r"(?P<cite>\[(?P<vol>FRUS [^\]]+)\]\([^()\s]+\)),?(?P<n> nn?\.\s?\d+)?(?P<par> \(.*\))?\.$", re.S)
MONTH_DAY = re.compile(r"\b(?:Jan|Feb|Mar|Apr|Aug|Sept|Oct|Nov|Dec|May|June|July)\.? \d+(?:, \d{4})?")
HEADS = ("To check: ", "Check: ", "Names: ", "See ", "Made public", "Order: ", "Conflict: ", "Gloss: ")
DOC = re.compile(r"\b1[89]\d\d\b|\b(?:Jan|Feb|Mar|Apr|Aug|Sept|Oct|Nov|Dec)\. \d|\b(?:May|June|July) \d|\b[Mm]emorandum\b|\b[Tt]able\b")
REF = re.compile(r"\s\((?:K[–-]J )?(?:Adm|Cong|Opp|Viet|MOW|CQ)\. [IVX]+(?:\.[^()]*)?\)")
BARE = re.compile(r"^\s*(?:Statute|Opinion|Recording|Ruling|Order|Transcript|Report|Decision)s?\s*\.?\s*$")
CHURCH = re.compile(r"\[S\. Rep\. No\. 94-755, Book (?P<b>[IV]+)(?:, (?P<pin>[^\]()]*?))?(?: \(1976\))?\]"
                    r"\((?P<url>https?://[^()\s]+)\)(?: \(1976\))?")
KEPT = re.compile(r"\]\((?:[^()\s]|\([^()\s]*\))+\)|\[\[[^\]]*\]\]|\[[^\]]*\]|\"[^\"]*\"|\*[^*]+\*")
NAMED = re.compile(r"(?P<open>^|(?<=Check: )|(?<=; )|(?<=\())(?P<sur>[A-Z][\w'’-]+), (?P<pin>(?:[IVX]+, )?\d{1,4}(?:[–-]\d{1,4})?)"
                   r"(?=, (?!19\d\d)|\)|: | \()")
MONTHS = {"May", "June", "July", "March", "April", "August"}


def book(b):
    return f"w.sen-church-final-report-book-{b.lower()}"


def _pin(p):
    return re.sub(r" and (?=nn?\.)", " & ", (p or "").strip().rstrip(","))


def as_in(sentence):
    """(the sentence as a cite of its card, the documents for "To check:") or None (STYLE 1)."""
    from bib.notemerge import items
    if sentence.startswith(HEADS):
        return None
    m = AS_IN.match(sentence)
    if not m:
        return None
    pin = _pin(m.group("pin"))
    cite = f"[[{m.group('card')}]]" + (f", {pin}" if pin else "")
    docs, said = [], []
    for d in items(m.group("docs")):
        d = re.sub(r",? (?:as )?quoted(?: and summarized)?$", "", d.strip())
        if not DOC.search(re.sub(r"\([^()]*\)", "", d)):
            said.append(d)
            continue
        p = re.search(r" \(((?!n\.)[^()]{12,})\)$", d)
        if p:
            said.append(p.group(1))
            d = d[:p.start()]
        t = re.match(r"^(.*\b1[89]\d\d), (record\w+ .+)$", d)
        if t:
            said.append(t.group(2))
            d = t.group(1)
        docs.append(d[0].upper() + d[1:])
    if not docs:
        return None
    par = (m.group("par") or "").strip()
    if par:
        said.insert(0, par[1:-1])
    return cite + (f" ({'; '.join(said)})" if said else "") + ".", [f"{d} (cited by {cite})" for d in docs]


def as_in_frus(sentence, note, date):
    """The same for a document given at a FRUS document's note; `date`, the entry's."""
    m = None if sentence.startswith(HEADS) else AS_IN_FRUS.match(sentence)
    if not m or "](" in m.group("docs"):
        return None
    n, par = (m.group("n") or "").strip(), (m.group("par") or "").strip()[1:-1]
    if not n:
        k = re.search(r"(?:^|; )(n\.\s?\d+)(?:, |; |$)", par)
        if k:
            n, par = k.group(1), (par[:k.start()] + "; " + par[k.end():]).strip("; ")
    cite = m.group("cite") + (" " + n if n else "")
    doc = re.sub(r" \(\"[^()]*\"\)$", "", m.group("docs"))
    unread = next((x for x in re.findall(r"To check: .*", note)), "")
    bare = MONTH_DAY.sub("", doc)
    num, who = re.search(r"\d[\w/–-]*\d\w?", bare), re.findall(r"\b[A-Z][a-z]+", bare)
    day = MONTH_DAY.search(doc)
    if num and num.group(0) in unread or not num and day and day.group(0)[:7] in unread and len(who) > 1 and all(w in unread for w in who):
        return f"{cite}{f' ({par})' if par else ''}.", []
    import datetime
    if not re.search(r"\b19\d\d$", doc) and re.fullmatch(r"\d{4}-\d\d-\d\d", str(date)):
        d = datetime.date.fromisoformat(str(date))
        mon = "Jan. Feb. Mar. Apr. May June July Aug. Sept. Oct. Nov. Dec.".split()[d.month - 1]
        doc += f", {d.year}" if doc.endswith(f"{mon} {d.day}") else f", {mon} {d.day}, {d.year}"
    return f"{cite}{f' ({par})' if par else ''}.", [f"{doc} (cited by {m.group('vol')}{' ' + n if n else ''})"]


def add_unread(note, docs):
    """The documents joined to the note's "To check:", or in a sentence of their own before "See", "Names:", "Check:"."""
    from bib.notemerge import sentences
    ss = sentences(note)
    docs = [d for d in docs if d not in note]
    if not docs:
        return note
    for i, s in enumerate(ss):
        if s.startswith("To check: "):
            ss[i] = (s[:-1] if s.endswith(".") else s) + "; " + "; ".join(docs) + "."
            return " ".join(ss)
    k = next((i for i, s in enumerate(ss) if s.startswith(("See ", "Names: ", "Check: "))), len(ss))
    return " ".join(ss[:k] + ["To check: " + "; ".join(docs) + "."] + ss[k:])


def refs_out(note):
    """STYLE 2."""
    if not REF.search(note):
        return note
    from bib.notemerge import sentences
    out = []
    for s in sentences(note):
        t = REF.sub("", s)
        if t != s and BARE.match(t):
            continue
        out.append(t)
    return " ".join(out)


def church(note):
    """STYLE 3."""
    return CHURCH.sub(lambda m: f"[[{book(m.group('b'))}]]" + (f", {m.group('pin').strip()}" if m.group("pin") else ""), note)


def church_rows(rows):
    out = []
    for r in rows:
        m = re.match(r"^(?:url )?(https?://\S*94755-(i{1,3}|iv|vi?)\.pdf\S*?): (.*)$", str(r))
        out.append(r if not m else None if m is None else f"{book(m.group(2))}: {m.group(3)}")
    return out


def surnames(cat):
    from bib import works
    of, cards = {}, collections.defaultdict(set)
    for cid in cat.cards:
        f = cat.fields(cid) or {}
        for a in f.get("author") or f.get("editor") or []:
            try:
                s = works.name_parts(a)[1]
            except Exception:
                continue
            if s:
                of.setdefault(cid, set()).add(s)
                cards[s].add(cid)
    return of, cards


def _pages(t):
    return [int(x) for x in re.findall(r"\d+", re.sub(r"\bnn?\.\s*\d+", "", t))]


def author_only(note, cat, of, cards, left):
    """STYLE 4: the note; left, a list to which each name no rule settles is added."""
    blank = KEPT.sub(lambda m: " " * len(m.group(0)), note)
    have = collections.defaultdict(lambda: collections.defaultdict(list))
    for m in re.finditer(r"\[\[(w\.[^\]|]+)[^\]]*\]\]([^;\[]*)", note):
        c = cat.alias.get(m.group(1), m.group(1))
        for s in of.get(c, ()):
            have[s][c] += _pages(m.group(2)[:60])
    out, last = [], 0
    for m in NAMED.finditer(blank):
        s, pin = m.group("sur"), m.group("pin")
        if s in MONTHS or s not in cards or len(have.get(s, ())) == 1:
            continue
        pg = _pages(pin)[-1] if _pages(pin) else 0
        if 1800 < pg < 2030:
            continue
        if s in have:
            fit = [c for c, ps in have[s].items() if any(abs(p - pg) <= 40 for p in ps)]
        else:
            fit = list(cards[s]) if len(cards[s]) == 1 and note[:m.start("sur")].endswith("Check: ") else []
        if len(fit) != 1:
            left.append((s, pin, note[max(0, m.start() - 60):m.end() + 60], sorted(have.get(s) or cards[s])))
            continue
        out += [note[last:m.start("sur")], f"[[{fit[0]}]], {pin}"]
        last = m.end()
    return "".join(out + [note[last:]])


def entry(e, cat, of, cards, left):
    """The entry put right in place: the kinds that changed it."""
    from bib.notemerge import sentences
    n = e.get("n")
    if not isinstance(n, str):
        return []
    did, was = [], n
    n = church(n)
    if n != was:
        did.append("church")
        src = e.get("src")
        if isinstance(src, dict) and src.get("rows"):
            src["rows"] = [r for r in church_rows(src["rows"]) if r]
    if " in [[w." in n or " in [FRUS " in n:
        docs, ss = [], []
        for s in sentences(n):
            got = as_in(s) or as_in_frus(s, n, e.get("date"))
            ss.append(got[0] if got else s)
            docs += got[1] if got else []
        if ss != sentences(n):
            n = add_unread(" ".join(ss), docs)
            did.append("as in")
    t = refs_out(n)
    if t != n:
        did.append("refs")
        n = t
    mine = []
    t = author_only(n, cat, of, cards, mine)
    left += [(e["id"], *x) for x in mine]
    if t != n:
        did.append("author")
        n = t
    if did:
        if n.strip():
            e["n"] = n.strip()
        else:
            e.pop("n")
    return did


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--show", type=int, default=0)
    a = ap.parse_args(argv)
    from bib import store
    series = store.Series(ROOT)
    cal = series.lists["cal"]
    of, cards = surnames(series.works)
    count, left, touched = collections.Counter(), [], []
    for sec in cal.walk():
        hit = False
        for e in sec.entries:
            if "when" not in e:
                continue
            was = e.get("n")
            for k in entry(e, series.works, of, cards, left):
                count[k] += 1
                hit = True
                if count[k] <= a.show:
                    print(f"== {k} {e['id']}\n-  {was}\n+  {e.get('n')}")
        if hit:
            touched.append(sec)
    print(dict(count), len(left), "names left for a reader")
    if not a.dry_run:
        for sec in touched:
            series.save_section(sec)
        p = os.path.join(ROOT, "notes", "names", "author-only.tsv")
        with open(p, "w", encoding="utf-8") as f:
            f.write("id\tname\tpin\twords\tcards it may be\n")
            f.writelines("\t".join((i, s, pin, " ".join(w.split()), " ".join(cs))) + "\n" for i, s, pin, w, cs in left)
    return 0


if __name__ == "__main__":
    sys.exit(main())
