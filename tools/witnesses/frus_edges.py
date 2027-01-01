"""The FRUS notes that cite a witness, moved from the words of its `where` to edges (the owner, Dec. 30, 2026:
"Yes, I approve the cleanup in that order").

    python3 tools/witnesses/frus_edges.py [--out DIR] [--write]

A reader who met a document in a FRUS note had no place for the link, FRUS having no card, and wrote it into the row:
`where: Department of State, Central Files, 611.53/3-2761 (cited by FRUS 1961–63, XIII, doc. 326 n.4)`. It goes to
sources/witnesses/by-work/frus1961-63v13.yaml: `{at: d326 n.4, of: x.…, kind: citation}`, and the words leave `where`.

STYLE
 1. The words that are the link: "cited by FRUS 1961–63, XIII, doc. 326 n.4", with "as", "quoted in", "described in" and
    the like (CITE). "FRUS 1958–60, VI, doc. 544" alone is the document's own print, no note's citation: left.
 2. Nothing is taken on the row's word: the note is read in sources/frus-text/ (every FRUS document the daybook files, its
    notes with it). The edge is made where the note holds the row's file number or its telegram's or paper's number (where
    the row gives the note's number: the file's designation too, "POL 1 CHINAT-US", "69 D 30"), or two telling words of
    its description (half of them, if it has more than four); the text just before the note's mark is read with it, since
    a note may say only "Dated June 2". The number is the one printed. Otherwise the row is listed, unchanged.
 3. A row that names the document and no note ("cited by FRUS 1961–63, XVI, doc. 321") gets the note that holds its
    number or file, if one note alone does; else the one that holds most of its telling words, three at least and two more
    than any other. Several that all name its number each get an edge; where
    the number stands only in the text, the note whose mark comes soonest after it. Where no note answers, the document itself may: an
    editorial note, or a telegram naming another; the edge is then `at: d326`, without a note, on the same proof (a
    document with notes: the number only). "Source note" is the document's first note. Otherwise listed.
 4. A volume in two parts named without the part ("FRUS 1958–60, VII, doc. 120") is the part whose note answers; both, or
    neither: listed.
 5. Of `where`, the link alone goes, with its brackets; what it says more ("para. 3; not held") stays. An empty `where`
    goes: whether a note gives no repository is another question (`where: not given`, a later step).
 6. Rerunnable: a row with its edge already, and no such words, is passed by.
 7. --eye: the ids of rows a person or session has read against the note and found right where the test fails (a note that
    says "Not found." of the letter its text names): their own number is taken, if the note exists.
 7a. The same words in `what` ("Telegram 2623 from Taipei (cited by FRUS 1964–68, XXX, doc. 245 n.2)") are read the same way, and
    so are "(FRUS 1964–68, XVI, doc. 268 n.3)", a note's number given, and "as FRUS 1964–68, XVI, doc. 221 n.2 cites it"
    (ASIS). A volume without its years ("FRUS XVII, doc. 75 n.2") takes them from the record's date. What stays of
    `what` is never empty. "(as FRUS cites it)" goes from `where` with them.
 8. A source note stands on the document's heading, which names the document itself: the heading is no proof. A row whose
    `copies` has the very document loses the words and gets no edge: the document is its print, not a note citing it.
"""
import argparse
import collections
import glob
import html
import json
import lzma
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from tools.bib import store, witnesses  # noqa: E402

VOL = r"(?:the )?FRUS,?\s*(\d{4})[–-](\d{2}),\s*(?:vol\. )?([IVXL]+)(?:[–/-]([IVXL]+))?(?:,\s*(pt\. ?\d|microfiche supp(?:\.|lement)))?"
NUMS = r"\d+(?:(?:[–-]|, (?:and )?| and |, nn?\.\s*| and nn?\.\s*)\d+)*"
SAID = r"\b(?:as )?(?:cited|quoted|summarized|described|mentioned|named|noted|given|reported|referred to) (?:by|in|at)\s+"
CITE = re.compile(SAID + VOL + r",\s*docs?\.\s*(\d+a?)(?:,?\s*(?:nn?\.\s*(" + NUMS + r")|(?:\(source note\)|, source note|source note\b)))?", re.I)
MORE = re.compile(r"(" + SAID + VOL + r",\s*docs?\.\s*\d+a?(?:,?\s*nn?\.\s*" + NUMS + r")?)(?:,|;| and|; and)\s+(?:([IVXL]+), )?doc\.\s*(\d+)\b", re.I)
GOES_ON = re.compile(r"^\s*(?:(?:,|;|and)\s*)?(?:docs?\.|[IVXL]+, doc|\d+,? n\.|n\.|\d|para|ref\b|on the)")
ASIDE = re.compile(r'<aside id="(f\w+?)n(\d+)"[^>]*>\s*(?:<p[^>]*>)?\s*<a class="nb"[^>]*>(\w+)</a>(.*?)</aside>', re.S)
BEFORE = 320                                     # so much of the text before a note's mark is read with it (STYLE 2)
DULL = set("from with that this state department telegram memorandum letter message conversation embassy secretary president "
           "meeting report paper note cable airgram January February March April June July August September October "
           "November December undated national security council record central files library johnson kennedy".lower().split())

ASIS = re.compile(r"\bas ((?:the )?FRUS,? [^()]*?docs?\. \d+[^()]*?) cites (?:it|them)\b")
BARE = re.compile(r"\((?=" + VOL + r",\s*doc\.\s*\d+,? n\.)")
YEARLESS = re.compile(r"\bFRUS,?\s+(?:vol\. )?(?=[IVXL]+,)")
SPAN = {1958: "1958–60", 1959: "1958–60", 1960: "1958–60", 1961: "1961–63", 1962: "1961–63", 1963: "1961–63",
        **{y: "1964–68" for y in range(1964, 1969)}}
VAGUE = re.compile(r"\s*\(as (?:the )?(?:FRUS|volume)(?: \d{4}[–-]\d\d| note)? cites(?: (?:it|them))?\)|, as the (?:FRUS )?note cites it$|^as the (?:FRUS )?note cites it$")


def set_out(s, date=""):
    """The ways of saying it, made the one CITE reads (STYLE 7a)."""
    y = SPAN.get(int(date[:4])) if re.match(r"\d{4}", date or "") else None
    if y:
        s = YEARLESS.sub(f"FRUS {y}, ", s)
    return BARE.sub("(cited by ", ASIS.sub(r"cited by \1", s))


def words(s):
    return {t for t in re.findall(r"[^\W\d_]{4,}", s.lower()) if t not in DULL}


def plain(s):
    s = html.unescape(re.sub(r"<[^>]+>", "", s))
    return s.replace("–", "-").replace("—", "-").replace("’", "'")


def notes_of(h, vol=""):
    """{the number printed: (the note, the text before its mark)}. The volumes of 1961-63 number the source note 0, those
    of 1964-68 number it 1; the file's own count (d119n2) starts at 1 in both."""
    out = {}
    for stem, i, n, t in ASIDE.findall(h):
        at = h.find(f'id="{stem}r{i}"')
        out[n] = (plain(t), plain(re.sub(r"^[^<]*>", "", h[max(0, at - 3 * BEFORE):at]))[-BEFORE:] if at > 0 else "")
    return {int(n): (t, "" if heads(t) or "mSupp" in vol else b) for n, (t, b) in out.items() if n.isdigit()}


def nearest(notes, nums):
    """Of several notes near one of the numbers (three digits at least, a committee's "303" aside), those whose own words
    hold it; else the one whose mark stands soonest after it."""
    nums = {n for n in nums if len(re.sub(r"\D", "", n)) > 2 and n != "303"}
    pat = re.compile("|".join(rf"(?<!\d){re.escape(n)}(?!\d)" for n in nums)) if nums else None
    if not pat:
        return []
    own = [n for n, (t, _) in notes.items() if pat.search(t) and not heads(t)]
    if own:
        return own
    far = {n: len(b) - max(m.end() for m in pat.finditer(b)) for n, (_, b) in notes.items() if pat.search(b)}
    return [min(far, key=far.get)] if far else []


def own_text(h):
    """A document's text without its heading and notes: an editorial note's is the editors' own."""
    body = plain(re.sub(r"</(?:p|h\d|div)>", "\n", ASIDE.sub("", h))).strip()
    return body.partition("\n")[2]


def heads(t):
    """Whether the note is the document's own source note, whose mark stands on the heading: the heading names the
    document itself, and is no proof that the note cites it."""
    return bool(re.match(r"\s*(?:\[?Source|Printed from)", t))


def own_print(w, m):
    """Whether `copies` names this very document."""
    for c in w.get("copies") or []:
        c = c if isinstance(c, str) else str(c)
        k = re.search(VOL + r",\s*(?:docs?\.|no\.)\s*(\d+a?)\b", c)
        if k and (k[1], k[2], k[3].upper(), k[6]) == (m[1], m[2], m[3].upper(), m[6]):
            return True
    return False


def documents():
    """{'1961-63v14/d119': its XHTML}"""
    out = {}
    for f in sorted(glob.glob(os.path.join(store.ROOT, "sources", "frus-text", "*.json.xz"))):
        for k, h in json.load(lzma.open(f))["docs"].items():
            out.setdefault(k.split(":")[-1].replace("frus", "", 1), h)
    return out


def volumes(m):
    """The volume ids a clause can mean."""
    y, v, v2, part = f"{m[1]}-{m[2]}", witnesses._roman(m[3].upper()), m[4], (m[5] or "").lower()
    if v2 or part.startswith("micro"):
        return [f"{y}v{v:02d}-{witnesses._roman(v2.upper()):02d}mSupp" if v2 else f"{y}v{v:02d}mSupp"]
    if part:
        return [f"{y}v{v:02d}p{part[-1]}"]
    return [f"{y}v{v:02d}", f"{y}v{v:02d}p1", f"{y}v{v:02d}p2"]


def marks(w, rest):
    """(the numbers that single the record out, its telling words)."""
    what = plain(str(w.get("what") or ""))
    what = re.sub(r"\b(?:Jan|Feb|Mar|Apr|May|June|July|Aug|Sept?|Oct|Nov|Dec)[a-z]*\.? \d{1,2}(?:-\d+)?\b", " ", what)
    nums = {n for n in re.findall(r"(?<![\d/.-])\d{2,}[\d-]*(?:/\d+)?(?![\d/]|\.\d)", what) if not re.fullmatch(r"19\d\d", n)}
    nums |= set(re.findall(r"\b[A-Z]{1,5}-\d[\d/-]*\d\b", what))            # "A-928", "JCSM-474-67"
    files = {f.rstrip(".,;)") for f in re.findall(r"\b\d{3}[A-Z]?\.\d\S*/\S+", plain(rest))}
    return nums | files, words(what)


def shelf(w, rest):
    """The file's own designation, where a numbered note is to be proved by it: "POL 1 CHINAT-US", "69 D 30", "S/8118"."""
    t = plain(rest + " " + str(w.get("what") or ""))
    return {re.sub(r"\s+", " ", x) for x in re.findall(
        r"\b(?:[A-Z]{2,5} \d[\d-]* [A-Z][A-Z -]+[A-Z]|[A-Z]{2,5} \d+(?:-\d+)?|\d\d [AD] \d+|[A-Z]/\d+|[A-Z]+-\d[\d/]*)(?![\w])", t)
            if not re.match(r"RG |LOT ", x)}


def holds(note, nums, ws):
    """(whether the note holds one of the numbers, how many of the words)."""
    note = " ".join(note)
    return any(re.search(rf"(?<![\d]){re.escape(n)}(?![\d])", note) for n in nums), len(ws & words(note))


def one(w, docs, eye=False, field="where"):
    """([(volume, 'd119 n.3')], the field without the links) or (None, why)."""
    wh, was = set_out(str(w[field]), str(w.get("date") or "")), None
    while wh != was:                              # "doc. 97 n.2 and doc. 106 n.5": two links
        was, wh = wh, MORE.sub(lambda m: f"{m[1]}; cited by FRUS {m[2]}–{m[3]}, {m[7] or m[4]}"
                               + (f", {m[6]}" if m[6] and not m[7] else "") + f", doc. {m[8]}", wh, count=1)
    ms = list(CITE.finditer(wh))
    if not ms:
        return None, "no such words"
    if any(GOES_ON.match(wh[m.end():]) for m in ms):
        return None, "the link goes on past the words read"
    rest = re.sub(r"\s*\(\s*§\s*\)|\s*[;,]\s*§|§\s*[;,]\s*|§", " ", CITE.sub("§", wh))
    rest = re.sub(r"\(\s*[;,]\s*", "(", re.sub(r"\s{2,}", " ", rest)).strip(" ;,")
    rest = re.sub(r"\(\s+", "(", re.sub(r"\s+([;,)])", r"\1", rest))
    rest = rest[1:-1] if re.fullmatch(r"\([^()]*\)", rest) else rest
    if field == "what":
        if not rest:
            return None, "nothing but the link"
        w, rest = dict(w, what=rest), str(w.get("where") or "")
    nums, ws = marks(w, rest)
    out = []
    for m in ms:
        vols = [v for v in volumes(m) if f"{v}/d{m[6]}" in docs]
        if not vols:
            return None, f"no such document on hand: {m[0]}"
        src = m[7] is None or "source note" in m[0].lower() or m[7] in ("0", "1")
        if src and own_print(w, m):               # the record is the document itself: `copies` says so already (STYLE 8)
            continue
        found = []
        for v in vols:
            notes = notes_of(docs[f"{v}/d{m[6]}"], v)
            if m[7] or "source note" in m[0].lower():
                want = []
                for p in re.split(r", (?:and )?| and |nn?\.\s*", m[7] or str(min(notes, default=0))):
                    if p.strip():
                        a, _, b = p.strip().replace("–", "-").partition("-")
                        want += range(int(a), int(b or a) + 1)
                if any(n not in notes for n in want):
                    continue
                files = shelf(w, rest)
                if eye:
                    found += [(v, n) for n in want]
                    continue
                ok = [n for n in want if any(x in re.sub(r"\s+", " ", " ".join(notes[n])) for x in files) or (lambda h: h[0] or h[1] >= max(2, len(ws) / 2 if len(ws) > 4 else 2)
                                          or (ws and h[1] == len(ws)))(holds(notes[n], nums, ws))]
                found += [(v, n) for n in ok]
            else:
                h = {n: holds(t, nums, ws) for n, t in notes.items()}
                sure = [n for n in h if h[n][0]]
                best = sorted(h, key=lambda n: -h[n][1])
                if len(sure) == 1:
                    found.append((v, sure[0]))
                elif not sure and best and h[best[0]][1] >= 3 and (len(best) == 1 or h[best[0]][1] >= h[best[1]][1] + 2):
                    found.append((v, best[0]))
                elif len(sure) > 1:
                    found += [(v, n) for n in nearest(notes, {x for x in nums if x in plain(w["what"])})]
                elif not sure:
                    text = own_text(docs[f"{v}/d{m[6]}"])
                    num, k = holds((text[200:] if notes else text,), nums, ws)      # a telegram opens with its own number
                    if num or not notes and k >= max(3 if len(ws) > 2 else 2, len(ws) / 2):
                        found.append((v, None))
        if not found:
            return None, ("the note does not answer" if m[7] else "no note of it, or several, answer") + f": {m[0]}"
        if len({v for v, _ in found}) > 1:
            return None, f"two parts answer: {m[0]}"
        kind = "quotation" if "quoted" in m[0].lower()[:12] else "citation"
        out += [(f"frus{v}", f"d{m[6]}" + (f" n.{n}" if n is not None else ""), kind) for v, n in found]
    return list(dict.fromkeys(out)), w["what"] if field == "what" else rest


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--eye", help="a file of ids read against their notes by hand: the number in the row stands (STYLE 7)")
    a = ap.parse_args()
    eye = set(open(a.eye).read().split()) if a.eye else set()
    docs, rows = documents(), witnesses.load()[0]
    done, left = {}, []
    for wid, w in rows.items():
        at, new = [], {}
        for field in ("where", "what"):
            if CITE.search(set_out(str(w.get(field) or ""), str(w.get("date") or ""))):
                got, rest = one(w, docs, wid in eye, field)
                if got is None:
                    left.append((wid, rest))
                else:
                    at += got
                    new[field] = rest
        if new and VAGUE.search(new.get("where", str(w.get("where") or ""))):
            new["where"] = VAGUE.sub("", new.get("where", str(w.get("where"))))
        if new:
            done[wid] = (list(dict.fromkeys(at)), new)
    print(f"{len(done)} rows, {sum(len(x[0]) for x in done.values())} edges; {len(left)} left:",
          dict(collections.Counter(y.split(":")[0] for _, y in left)))
    if a.out:
        with open(os.path.join(a.out, "frus-edges.tsv"), "w") as f:
            for x, (at, rest) in done.items():
                f.write("\t".join([x, rows[x]["what"], str(rows[x].get("where")), "; ".join(f"{v} {p}" for v, p, _ in at),
                                   str(rest.get("what")), str(rest.get("where"))]) + "\n")
        with open(os.path.join(a.out, "frus-left.tsv"), "w") as f:
            for x, why in left:
                f.write("\t".join([x, rows[x]["what"], str(rows[x].get("where")), why]) + "\n")
    if a.write:
        write(done)


def write(done):
    """The edges into by-work/, the words out of the years' files."""
    new = collections.defaultdict(list)
    for wid, (at, _) in done.items():
        for vol, p, kind in at:
            new[vol].append({"at": p, "of": wid, "kind": kind})
    for vol, es in new.items():
        path = os.path.join(witnesses.BYWORK, vol + ".yaml")
        old = store.load_yaml(path) if os.path.exists(path) else []
        es = old + [x for x in es if x not in old]
        es.sort(key=lambda x: [int(n) for n in re.findall(r"\d+", x["at"])[:2]])
        store.dump_yaml(es, path, header=[f"FRUS {vol[4:]}: its edges, document and note to the witness the note cites "
                                          "(tools/bib/witnesses.py; tools/witnesses/frus_edges.py)."])
    for path in witnesses.files():
        rs, hit = store.load_yaml(path), False
        for r in rs:
            if r.get("id") in done:
                hit = True
                for field, rest in done[r["id"]][1].items():
                    if rest:
                        r[field] = rest
                    else:
                        r.pop(field, None)
        if hit:
            store.dump_yaml(rs, path, header=head(path))
    print(f"{len(new)} volumes' files written")


def head(path):
    """The comment lines a file opens with."""
    out = []
    for line in open(path, encoding="utf-8"):
        if not line.startswith("#"):
            break
        out.append(line[1:].strip())
    return out


if __name__ == "__main__":
    main()
