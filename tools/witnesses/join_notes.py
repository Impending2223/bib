"""The witnesses behind a book's text joined to the entries that cite it, by script (the owner, Dec. 29, 2026,
rules/owner-words/2026-12.md, "the Nixon book runs": "their read and cited pages must be collated with their notes
pages, and their witnesses/ultimate sources identified, named, and put behind a "To check:""). The book's notes must
be in the registry already (sources/witnesses/by-work/<card>.yaml: page and note to witness); this finds which note
each part of an entry's line rests on, and writes the `via <card> PAGE n.NOTE` rows of its claim map, from which the
build prints "To check: ... (cited by ...)" (tools/bib/footnotes.py, STYLE 7). It ties by shared words, so its rows are a
draft: a reader who had no part in it checks them against the pages before they go in (S14). For a book read before its
records were tied; a reader now ties each record while reading (C30; notes/guide/reading.md, "The notes pass"). The ties
it made of itself in the Nixon books were wrong in an eighth to two thirds of the entries readers then checked (Dec. 30,
2026): a note that closes a paragraph with five or six records gives them all to every sentence, and in a scan that lost
its note marks the tie falls on the next note.

    pdftotext COPY.pdf COPY.txt                                   (the copy stays in the scratchpad)
    python3 -I tools/witnesses/join_notes.py CARD COPY.txt --less 22,170:30 [--write] [--left FILE] [--show N]

    --less    the PDF's page less the book's: 22 to p. 170, 30 after (a PDF page 106 is the book's 84)
    --reach   how many characters before its mark a note is taken to cover (default 1500; 600 for a book of few notes)
    --min     the share of a unit's weight a match needs (default MIN; 0.6 for a book of few notes)
    --vol     the volume the registry writes before the page ("II, 43 n.10")
    --paren   the copy prints its marks in parentheses, "Houston. (218)" (the House assassinations report)
    --matches FILE   every join beside the text it rests on, for a reader to pass or refuse
    --refuse FILE    the ids of the entries whose join the reader refused: left alone (--by-day: "ID 59e", that note only)
    --bare    only the entries whose note has no "To check:" cited by the book yet
    --left    the entries, and the parts of their lines, no note was found for: id, pages, why, the words

STYLE
1. The text of a cited page is cut at its note marks: a number after a stop, a comma, a quotation mark or a
   parenthesis, that the registry gives a note on that page (or the next, where a sentence runs over) and that follows
   the last. A stretch between two marks rests on the note at its end; one that holds a mark the copy's text lost
   (a scan's small figures) might rest on either, and joins nothing.
2. A unit of the line (claims.units) that a row of the claim map gives to the card at those pages (or any unit, where
   the map is the mechanical one) goes to the stretch that shares most of its telling words: names, figures, words of
   four letters or more, each weighed by how rare it is on those pages. It is taken at MIN of the unit's weight or
   more; a quotation of three words or more found in a stretch settles it.
3. The rows: every letter of the note (n.44a to n.44d) that the registry holds, for the units it carries (`all` where
   it carries them all). More than MANY of them: those whose date or words touch the line, if any do. A row is worked out
   in the units' letters and written on the numbers of the line's parts, the line cut where the row needs it
   (letters_to_numbers.with_rows): no word of the line changes, and every source keeps the words it had.
4. An entry with `via` rows for the card is left alone. An entry with no stored map takes the mechanical map's rows
   and these; a stored map keeps its rows, their numbers renewed where a part is cut in two. An entry whose rows
   cannot be put on numbers (a stale map; a source that would lose words) is not written, and is listed by --left.
5. --by-record (no copy): a book whose notes are keyed by page and words, its registry rows "274 n.text". A record of
   the page's notes goes to the parts of a line that share its day and a telling word of its description, or, where it
   has no day, three such words. That leaves most of the book's entries, listed by --left, for a reader.
6. --by-day (no copy): a book of numbered notes whose marks a scan garbles. A dated record of a note on the cited page
   (or the next) goes to the entry of the same day: to the parts the book carries that share a telling word with its
   description, or to the one part it carries. Entries that name a record cited by the book already are left alone.
"""
import collections
import math
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from tools.bib import claims, footnotes, store  # noqa: E402
from tools.witnesses import letters_to_numbers  # noqa: E402

MIN, MANY = 0.45, 5
STOP = set("""that this with from have been were they their there which would could about after before when what where
while will also into over more than them then said says some such only other upon being does made make most must""".split())
WORD = re.compile(r"[^\W\d_][\w'’]*[^\W_]|\d[\d,.]*\d|\d")


def telling(t):
    out = []
    for w in WORD.findall(re.sub(r"\]\([^)]*\)|\[\[[^\]]*\]\]|\{\d+\}", " ", t).replace("­", "").replace("-", " ")):
        f = store.fold(re.sub(r"['’]s?$", "", w)).lower()
        if f[:1].isdigit() or (len(f) > 3 and f not in STOP) or (w[:1].isupper() and len(f) > 2):
            out.append(f if f[:1].isdigit() else f[:6])          # a stem, near enough
    return out


def pages_of(pin):
    out = []
    for a, b in re.findall(r"(?<![\w.])(\d{1,4})(?:[–-](\d{1,4}))?", re.sub(r"\bn+\.\s*\d+\w*|\bvol\. \d+,", "", str(pin))):
        lo = int(a)
        hi = int(a[:max(0, len(a) - len(b))] + b) if b else lo
        out += range(lo, min(hi, lo + 12) + 1)
    return out


class Book:
    def __init__(self, card, txt, less, reg, reach=1500, vol="", paren=False):
        self.reach = reach
        self.paren = paren
        self.mark = r"\(\s?{n}\s?\)" if paren else r"(?<=[.,;:?!”\"’')\]—a-z])\s?{n}(?=[\s—]|$)"
        self.card = card
        self.pp = open(txt, encoding="utf-8", errors="replace").read().split("\f")
        self.steps = [(0, int(less.split(",")[0]))] + [tuple(map(int, x.split(":"))) for x in less.split(",")[1:]]
        self.notes = collections.defaultdict(dict)               # page -> {number: [letters]}
        for (c, p, n), w in reg.items():
            m = re.match(r"(\d+)([a-z]*)$", str(n))
            if c == card and vol:
                p = str(p).removeprefix(f"{vol}, ")
            if c == card and m and str(p).isdigit():
                self.notes[int(p)].setdefault(int(m[1]), []).append(str(n))
        self.kept = {}

    def text(self, p):
        d = [x for a, x in self.steps if p > a][-1]
        i = p + d - 1
        return self.pp[i] if 0 <= i < len(self.pp) else ""

    def stretches(self, p):
        """[(text, page of the mark, note number)] of a page, the last run on into the next page's first mark."""
        if p in self.kept:
            return self.kept[p]
        t, out, at, lost = self.text(p), [], 0, False        # lost: a mark the copy's text does not show
        body = re.sub(r"\s+", " ", t)
        if self.paren:                                          # every mark is seen, registered or not: cut at each
            b2, own = re.sub(r"\s+", " ", self.text(p + 1)), self.notes.get(p, {})
            for m in re.finditer(r"\(\s?(\d{1,3})\s?\)", body):
                out.append((body[at:m.start()], p, int(m[1]) if int(m[1]) in own else 0))
                at = m.end()
            m = re.search(r"\(\s?(\d{1,3})\s?\)", b2)
            if m:
                k = int(m[1]) if int(m[1]) in self.notes.get(p + 1, {}) else 0
                out.append((body[at:] + " " + b2[:m.start()], p + 1, k))
            self.kept[p] = out
            return out
        for n in sorted(self.notes.get(p, {})):
            m = re.compile(self.mark.replace("{n}", str(n))).search(body, at)
            if m:
                st = max(at, body.find(" ", max(0, m.start() - self.reach)))
                if st > at:
                    out.append((body[at:st], p, 0))              # too far before the note to rest on it
                out.append((body[st:m.start()], p, 0 if lost else n))
                at, lost = m.end(), False
            else:
                lost = True
        rest = body[at:]
        nxt = self.notes.get(p + 1, {})
        if rest.strip() and nxt:
            n = min(nxt)
            b2 = re.sub(r"\s+", " ", self.text(p + 1))
            m = re.compile(self.mark.replace("{n}", str(n))).search(b2)
            if m:
                out.append((rest + " " + b2[:m.start()], p + 1, 0 if lost else n))
        self.kept[p] = out
        return out


def place(unit, ss, least=MIN):
    """The stretch a unit rests on: (index, score) or None (STYLE 2)."""
    bags = [collections.Counter(telling(s[0])) for s in ss]
    df = collections.Counter(w for b in bags for w in b)
    idf = lambda w: math.log(1 + len(bags) / (1 + df.get(w, 0))) + (0.6 if w[:1].isdigit() else 0.2)
    ws = set(telling(unit))
    for q in re.findall(r'["“]([^"”]+)["”]', unit):
        q = " ".join(telling(q))
        if len(q.split()) > 2:
            hits = [i for i, s in enumerate(ss) if q in " ".join(telling(s[0]))]
            if len(hits) == 1:
                return hits[0], 1.0
    if len(ws) < (3 if least < 0.5 else 5):
        return None
    total = sum(map(idf, ws))
    sc = sorted(((sum(idf(w) for w in ws if w in b) / total, i) for i, b in enumerate(bags)), reverse=True)
    if sc and sc[0][0] >= least and (len(sc) < 2 or sc[0][0] - sc[1][0] > 0.04):
        return sc[0][1], sc[0][0]
    return None


def touch(w, e):
    """Whether a witness's date or words touch the line (STYLE 3)."""
    d = str(w.get("date") or "")
    if len(d) == 10 and d == str(e.get("date")):
        return True
    return len(set(telling(str(w.get("what") or ""))) & set(telling(str(e.get("c"))))) > 1


def put(e, new, n, left, pages=""):
    """The entry with its new rows, on numbers, counted; None, and listed, where they cannot be written (STYLE 4)."""
    try:
        done = letters_to_numbers.with_rows(e, new)
    except (ValueError, KeyError, IndexError) as x:
        n["not written"] += 1
        left.append(f"{e['id']}\t{pages}\tnot written: {x}\t{' / '.join(new)}")
        return None
    n["joined"] += 1
    n["rows"] += len(new)
    return done


def by_day(card, series, a):
    """STYLE 6: a book whose marks the copy's text garbles: the page and the day settle the note."""
    reg, known, at = footnotes._register(series), footnotes._load(series)[0], collections.defaultdict(list)
    for (c, p, m), w in reg.items():
        k = known.get((w or {}).get("id"))
        if c == card and str(p).isdigit() and k and len(str(k.get("date") or "")) == 10:
            at[int(p)].append((m, k))
    n, touched, left, shown = collections.Counter(), {}, [], []
    lines = [x.split() for x in open(a[a.index("--refuse") + 1]) if x.strip()] if "--refuse" in a else []
    refused = {x[0] for x in lines if len(x) == 1}             # "ID" the whole entry; "ID 59e 59f" those notes only
    parts = {(x[0], m) for x in lines for m in x[1:]}
    for sec, e in series.lists["cal"].entries():
        note = str(e.get("n") or "")
        if not re.search(re.escape(card) + r"(?![\w-])", note) or not isinstance(e.get("c"), str) or e["id"] in refused:
            continue
        rows = [str(r) for r in ((e.get("src") or {}).get("rows") if isinstance(e.get("src"), dict) else None) or []]
        if any(r.startswith(f"via {card} ") for r in rows) or f"cited by [[{card}]]" in note:
            n["had"] += 1
            continue
        us, new, why = claims.units(e["c"]), [], []
        ls = claims.letters(len(us))
        for _, kind, key, pin, _, spec, _ in claims.resolve(e):
            if kind != "card" or key != card or not pin:
                continue
            on, pp = [l for l in ls if spec == "?" or l in (spec or ())], pages_of(pin)
            for p in pp + [q + 1 for q in pp if q + 1 not in pp]:
                for m, k in at.get(p, []):
                    if (e["id"], m) in parts or str(k["date"]) != str(e.get("date")) or any(r.startswith(f"via {card} {p} n.{m}:") for r in new):
                        continue
                    own = set(telling(str(k.get("what") or ""))) - set(telling("January February March April May June "
                          "July August September October November December")) - DULL
                    hit = [l for l in on if len(on) == 1 or own & set(telling(us[ls.index(l)]))]
                    if hit:
                        new.append(f"via {card} {p} n.{m}: " + ("all" if len(hit) == len(us) else ", ".join(hit)))
                        why.append(k.get("what"))
        done = put(e, new, n, left) if new else None
        if not done:
            n["none"] += not new
            continue
        shown.append(f"{e['id']}\nLINE: {done['c']}\n" + "\n".join(
            f"{r} | {w}" for r, w in zip(done["src"]["rows"][-len(new):], why)))
        if "--write" in a:
            e.clear()
            e.update(done)
            touched[id(sec)] = sec
    for sec in touched.values():
        series.save_section(sec)
    if "--matches" in a:
        store.atomic_write(a[a.index("--matches") + 1], "\n\n".join(shown) + "\n")
    print(dict(n), *left, sep="\n")


def by_record(card, series, a):
    """STYLE 5: a book whose notes are keyed by page and words, not numbers."""
    known, at = footnotes._load(series)[0], collections.defaultdict(list)
    path = os.path.join(ROOT, "sources", "witnesses", "by-work", card[2:] + ".yaml")
    for r in store.load_yaml(path) or []:
        m = re.match(r"(\d+) n\.text$", str(r.get("at")))
        if m and known.get(r["of"]):
            at[int(m.group(1))].append(r["of"])
    seen = collections.Counter(w for ws in at.values() for w in set(ws))
    n, touched, left = collections.Counter(), {}, []
    for sec, e in series.lists["cal"].entries():
        if not re.search(re.escape(card) + r"(?![\w-])", str(e.get("n") or "")) or not isinstance(e.get("c"), str):
            continue
        src = e.get("src") if isinstance(e.get("src"), dict) else None
        rows = [str(r) for r in (src or {}).get("rows") or []] or list((claims.mechanical(e) or {"rows": []})["rows"])
        ls, new = claims.letters(len(claims.units(e["c"]))), []
        us = claims.units(e["c"])
        for _, kind, key, pin, _, spec, _ in claims.resolve(e):
            for p in pages_of(pin) if kind == "card" and key == card and pin else []:
                for w in dict.fromkeys(at.get(p, [])):
                    if any(r.startswith(f"via {w}:") for r in rows + new) or str(w) in str(e.get("n")):
                        continue
                    k, on = known[w], [l for l in ls if spec == "?" or l in (spec or ())]   # no field: "date"
                    day = str(k.get("date") or "")
                    same = len(day) == 10 and day == str(e.get("date"))
                    own = set(telling(re.sub(r"\b(Nixon|Kennedy|Eisenhower|Johnson|papers|President|interview|OH)\b", "",
                                             str(k.get("what") or "")))) - DULL
                    need = 1 if same else 99 if len(day) == 10 else 3
                    hit = [l for l in on if len(own & set(telling(us[ls.index(l)]))) >= need]
                    if hit:
                        new.append(f"via {w}: " + ("all" if len(hit) == len(us) else ", ".join(hit)))
        if not new:
            n["none"] += 1
            left.append(f"{e['id']}\t\tno record matched\t{e['c'][:120]}")
            continue
        done = put(e, new, n, left)
        if not done:
            continue
        new = done["src"]["rows"][-len(new):]
        if "--show" in a:
            print(e["id"], "|", e["c"][:260], "|", [(r, known[r.split(":")[0][4:]].get("what", "")[:110]) for r in new], "\n")
        if "--write" in a:
            e.clear()
            e.update(done)
            touched[id(sec)] = sec
    for sec in touched.values():
        series.save_section(sec)
    if "--left" in a:
        store.atomic_write(a[a.index("--left") + 1], "id\tpages\twhy\twords\n" + "\n".join(left) + "\n")
    print(dict(n), "edges by page:", sum(map(len, at.values())), "records:", len(seen))


DULL = set("new york times washington post history oral library campaign election elections presidential republican "
           "democratic national committee memo memorandum letter".split())


def main():
    a = sys.argv[1:]
    if "--by-record" in a:
        return by_record(a[0], store.Series(ROOT), a)
    if "--by-day" in a:
        return by_day(a[0], store.Series(ROOT), a)
    card, txt = a[0], a[1]
    vol = a[a.index("--vol") + 1] if "--vol" in a else ""
    least = float(a[a.index("--min") + 1]) if "--min" in a else MIN
    pre = f"{vol}, " if vol else ""
    series = store.Series(ROOT)
    reg, known = footnotes._register(series), footnotes._load(series)[0]
    book = Book(card, txt, a[a.index("--less") + 1], reg, int(a[a.index("--reach") + 1]) if "--reach" in a else 1500, vol, "--paren" in a)
    canon = lambda c: series.works.alias.get(c, c)
    n, left, shown, touched = collections.Counter(), [], [], {}
    refused = set(open(a[a.index("--refuse") + 1]).read().split()) if "--refuse" in a else set()
    for sec, e in series.lists["cal"].entries():
        if not re.search(re.escape(card) + r"(?![\w-])", str(e.get("n") or "")) or not isinstance(e.get("c"), str):
            continue
        if "--bare" in a and re.search(r"To check:.*cited by \[\[" + re.escape(card) + r"\]\]", str(e.get("n")), re.S):
            n["has its To check"] += 1
            continue
        src = e.get("src") if isinstance(e.get("src"), dict) else None
        rows = [str(r) for r in (src or {}).get("rows") or []]
        if any(r.startswith(f"via {card} ") for r in rows):
            n["had"] += 1
            continue
        us, ls = claims.units(e["c"]), None
        ls = claims.letters(len(us))
        want = collections.defaultdict(set)                      # page -> letters
        for _, kind, key, pin, _, spec, _ in claims.resolve(e):
            if kind == "card" and canon(key) == card and pin:
                for p in pages_of(pin):
                    want[p] |= set(ls) if spec == "?" else set(spec)
        if not want:
            n["no page"] += 1
            left.append(f"{e['id']}\t\tno page in the map\t")
            continue
        ss = [s for p in sorted(want) for s in book.stretches(p)]
        ss = list({(s[1], s[2] or s[0][:60]): s for s in ss}.values())
        if not ss:
            n["no note on the page"] += 1
            left.append(f"{e['id']}\t{', '.join(map(str, sorted(want)))}\tno note on the page\t")
            continue
        got = collections.defaultdict(list)
        cand = [l for l in ls if any(l in v for v in want.values())]
        if e["id"] in refused:
            n["refused"] += 1
            continue
        for l in cand:
            hit = place(us[ls.index(l)], ss, least)
            if hit and ss[hit[0]][2]:
                got[ss[hit[0]][1:]].append(l)
        if not got:
            hit = place(e["c"], ss, least)                              # the whole line at once
            if hit and ss[hit[0]][2]:
                got[ss[hit[0]][1:]] = cand
        miss = [l for l in cand if not any(l in v for v in got.values())]
        if not got:
            n["no stretch"] += 1
            left.append(f"{e['id']}\t{', '.join(map(str, sorted(want)))}\tno stretch\t{e['c'][:120]}")
            continue
        new = []
        for (p, num), units in got.items():
            marks = sorted(book.notes[p][num])
            if len(marks) > MANY:
                near = [m for m in marks if touch(known.get((reg[(card, f"{pre}{p}", m)] or {}).get("id")) or {}, e)]
                marks = near or marks
            spec = "all" if len(units) == len(us) else ", ".join(units)
            new += [f"via {card} {pre}{p} n.{m}: {spec}" for m in marks]
        done = put(e, new, n, left, ", ".join(map(str, sorted(want))))
        if not done:
            continue
        new = done["src"]["rows"][-len(new):]
        if miss:
            n["part left"] += 1
            left.append(f"{e['id']}\t{', '.join(map(str, sorted(want)))}\tpart\t{' / '.join(us[ls.index(l)][:80] for l in miss)}")
        shown.append((e, new, [s for s in ss if s[1:] in got]))
        if "--write" in a:
            e.clear()
            e.update(done)
            touched[id(sec)] = sec
    for sec in touched.values():
        series.save_section(sec)
    if "--left" in a:
        store.atomic_write(a[a.index("--left") + 1], "id\tpages\twhy\twords\n" + "\n".join(left) + "\n")
    if "--matches" in a:                                       # every join with the stretch it was made from, to be read
        store.atomic_write(a[a.index("--matches") + 1], "\n\n".join(
            f"{e['id']}\nLINE: {e['c']}\n" + "\n".join(new) + "\n" + "\n".join(f"TEXT {s[1]} n.{s[2]}: {s[0].strip()}" for s in ss)
            for e, new, ss in shown) + "\n")
    k = int(a[a.index("--show") + 1]) if "--show" in a else 0
    for e, new, ss in shown[:: max(1, len(shown) // k)] if k else []:
        print(e["id"], "|", e["c"][:300], "|", new, "|", [s[0][-260:] for s in ss], "\n")
    print(dict(n))


if __name__ == "__main__":
    main()
