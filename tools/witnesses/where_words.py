"""The words of a witness's `where` that only repeat what another field of its row, or an edge, already says, taken out
(the owner, Dec. 30, 2026: "Yes, I approve the cleanup in that order").

    python3 tools/witnesses/where_words.py [--out DIR] [--write]

`where` is the repository and file. Readers also wrote there who cites the record, whether it is held and read, and where
FRUS prints it; the build then filtered the words out of the citation (footnotes.py, _PROV).

STYLE
 1. A clause goes only where its whole sense is proven elsewhere; a clause with one word more stays, and is listed with why.
 2. "cited by", "as quoted in", "named or quoted by" a work: an edge of that work must reach the row. The work is known by
    its id ("w.ddf-1960"), by the names in CITERS, by "the editors' note" and the like (any edge), or by the author's or title's words in its card. Where the clause gives
    a page, an edge must stand at that page (and that note, where it gives one; the note's letter aside). A page run where
    the edge has the first page alone is more than the edge says: listed, or, of a work in BY_WORDS, the edge takes the run.
    "Quoted" makes the edge that proves it a quotation.
 3. A clause that names a work's page and note, of a row no edge of that work reaches at all: the edge is made, then the
    words go. So for a page of a work without notes (BY_WORDS), its anchor the record's slug. "Quoted" makes the edge a quotation.
 4. "not held": `open` says so, or a narrower word, which stays ("closed archive", "not found"). An `open` that is empty,
    "none known" or "not recorded" becomes "not held" (30 rows, each looked at: none of the records was seen).
    "not read": where `read` is not true.
 4a. "cited by X, II, 653 n.40 (p. 315)": the page is the file's own, and stays ("p. 315").
 5. "printed in FRUS 1961–63, XII, doc. 88", or the print alone: where `copies` has that very document.
 6. An empty `where` goes. "Repository not given in the note", "published" and the like are for another step.
 7. Rerunnable: nothing more to take out, nothing changed.
"""
import argparse
import collections
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
from tools.bib import store, witnesses  # noqa: E402

SAID = re.compile(r"(?:as )?(cited|quoted|named|described|listed|reported|mentioned|given|noted|named or quoted|described or quoted) "
                  r"(?:by|in|at) (?!FRUS)(?P<by>.+)$", re.I)
CITERS = [(re.compile(p, re.I), ids) for p, ids in (
    (r"(?:the )?\*?Wengao\b\*?", ["jianguo-yilai-mao-zedong"]),
    (r"(?:the )?\*?Mao Zedong zhuan\b\*?", ["mao-zedong-zhuan"]),
    (r"(?:the )?\*?Mubei\b\*?", ["yang-jisheng-mubei"]),
    (r"(?:the )?\*?Tiandi fanfu\b\*?", ["yang-jisheng-tiandi-fanfu"]),
    (r"(?:the )?\*?Zalan jiu shijie\b\*?", ["pu-weihua-zalan-jiu-shijie"]),
    (r"(?:the )?\*?Chen Yun nianpu\b\*?", ["chen-yun-nianpu-xiuding"]),
    (r"(?:the )?\*?Yang Shangkun riji\b\*?", ["yang-shangkun-riji"]),
    (r"(?:the )?\*?Deng Xiaoping nianpu\b\*?", ["deng-xiaoping-nianpu-1904"]),
    (r"\*?CQ Weekly Report\b\*?", ["cq-weekly-report"]),
    (r"AAPD 1961\b", ["aapd-1961"]), (r"AAPD 1963\b", ["aapd-1963"]), (r"AAPD 1962\b", ["akten-zur-auswartigen-politik"]),
    (r"DDF 1960\b", ["ddf-1960"]), (r"DDF 1962\b", ["ddf-1962"]),
    (r"Prezidium TsK KPSS 1954[–-]1964", ["prezidium-tsk-kpss-1954"]),
    (r"Li (?:&|and) Xia, \*?Mao and the Sino-Soviet Split\*?", ["danhui-1959-1973"]),
    (r"S\. Rep\. No\. 94-755, bk\. III\b", ["sen-church-final-report-book-iii"]),
    (r"S\. Rep\. No\. 94-755, bk\. II\b", ["sen-church-final-report-book-ii"]),
    (r"Dikötter(?=,? \((?:2016|2017)\b)", ["dikotter-cultural-revolution", "dikotter-maos-great-famine"]),
    (r"Beschloss(?! ?,? ?\*?(?:Mayday|Taking))(?:, \*?(?:The )?Crisis Years\*?)?", ["beschloss-crisis-years"]),
    (r"Buchanan$", ["buchanan-greatest-comeback"]),
    (r"Beschloss, \*?Mayday\*?", ["beschloss-mayday"]))]
EDITION = re.compile(r"^,? ?(?:\((?:19|20)\d\d(?: ed\.)?\)|(?:19|20)\d\d ed\.(?=,|$))")
PAGE = re.compile(r"^(?:(?P<vol>[IVXL]+), )?(?:no\. \d+, )?(?P<p>ch\.\d+|\d+)(?:[–-](?P<to>\d+))?(?: nn?\. ?(?P<n>\d+[a-z]?))?$")
DAY = re.compile(r"^(?:Jan|Feb|Mar|Apr|May|June|July|Aug|Sept|Oct|Nov|Dec)\w*\.? \d+(?:[–-]\d+)?, (?P<y>19\d\d), (?P<p>\d+)$")
BY_WORDS = {"cq-weekly-report", "buchanan-greatest-comeback"}     # no notes: an edge's anchor is the page and the record's slug
STOP = {"the", "and", "for", "from", "with", "years"}


def words(s):
    return {t for t in re.findall(r"[^\W\d_]{4,}", s.lower()) if t not in STOP}


def split_cards(by, series, near):
    """(the cards the words name, the rest of them) or (None, by). near: the cards whose edges reach the row."""
    m = re.match(r"\[*w\.([a-z0-9-]+)\]*", by)
    if m:
        c = series.works.alias.get("w." + m[1], "w." + m[1])[2:]
        return [c], by[m.end():]
    for pat, ids in CITERS:
        m = pat.match(by)
        if m:
            return ids, by[m.end():]
    m = re.match(r"(.*?)(?=,? \((?:19|20)\d\d|, [IVXL]+, |, \d|$)", by)
    name = words(m[1])
    for c in near:
        f = series.works.fields("w." + c) or {}
        has = words(" ".join(str(x) for x in f.values() if isinstance(x, (str, list))))
        if name and name <= has:
            return [c], by[m.end():]
    return None, by


def places(rest):
    """[(volume, page, to, note)] of the words after the work's name; None where they say something else."""
    rest = EDITION.sub("", rest).strip(" ,;")
    rest = re.sub(r" \(no note\)$|, no note$", "", rest)
    rest = re.sub(r"ch\. (?=\d)", "ch.", rest[1:-1] if re.fullmatch(r"\([^()]*\)", rest) else rest)
    if not rest:
        return []
    d = DAY.match(re.sub(r", pp?\. (?=\d)", ", ", rest))
    if d:
        return [(d["y"], d["p"], None, None)]
    if re.fullmatch(r"[IVXL]+", rest):           # a volume alone
        return [(rest, None, None, None)]
    rest = re.sub(r"(n\.)(\d+)[–-](\d+)", lambda m: ", ".join(f"n.{i}" for i in range(int(m[2]), int(m[3]) + 1))
                  if int(m[2]) < int(m[3]) < int(m[2]) + 9 else m[0], rest)
    out, vol = [], None
    for bit in re.split(r"; |(?<=[\da-z]), (?=(?:\d+|[IVXL]+, \d+) n\.|n\.\d)|(?<=[\da-z]) and (?=(?:[IVXL]+, )?(?:\d+ )?n\.\d)", rest):
        if re.fullmatch(r"n\.\d+[a-z]?", bit) and out:            # "ch.77 n.59, n.65"
            out.append((vol, out[-1][1], None, bit[2:]))
            continue
        m = PAGE.match(bit.strip())
        if not m:
            return None
        vol = m["vol"] or vol
        out.append((vol, m["p"], m["to"], m["n"]))
    return out


def at_parts(at):
    m = re.match(r"^(?:(?P<vol>[IVXL]+), |(?P<y>\d{4}):)?(?P<p>[^\s–-]+)(?:[–-](?P<to>\d+))? n\.(?P<n>.+)$", at)
    return m and (m["vol"] or m["y"], m["p"], m["to"], m["n"])


def at_page(at, place):
    a = at_parts(at)
    vol, p, to, n = place
    if a and p is None:
        return a[0] == vol
    if a and not a[0] and vol and vol.isdigit():           # a day's sitting of a hearing in one volume
        vol = None
    return bool(a) and (a[0] or None) == (vol or None) and a[1] == p and (not to or a[2] == to) and \
        (not n or re.sub(r"(?<=\d)[a-z]$", "", a[3]) == re.sub(r"(?<=\d)[a-z]$", "", n) and (n == a[3] or not n[-1].isalpha() or not a[3][-1].isalpha()))


def clause(seg, w, reach, series):
    """(True, new edges, kind) where the clause may go; (False, why)."""
    s = seg.strip()
    if s == "not held":
        return True, []                          # `open` says so, or takes it (STYLE 4)
    if s == "not read":
        return (True, []) if w.get("read") is not True else (False, "not read, `read: true`")
    fr = re.fullmatch(r"(?:as )?(?:(?:printed|published)(?:,| in)? )?FRUS,? .*?docs?\. \d+a?", s, re.I)
    if fr:
        ks = witnesses.frus_key_of_copy(s)
        kin = key(s)
        ok = any(key(str(c)) == kin for c in w.get("copies") or []) if kin else False
        return (True, []) if ok else (False, "the print, not in `copies`" if ks or kin else "a print not read")
    m = SAID.match(s)
    if not m:
        return None
    if re.fullmatch(r"the (?:text|authors|editors' note|collection|hearings?|work cited)", m["by"]):
        return (True, []) if reach else (False, "no edge from the work")
    near = [c for c, _ in reach]
    cards, rest = split_cards(m["by"], series, near)
    if cards is None:
        return False, "the work is not known"
    mine = [(c, at) for c, at in reach if c in cards]
    ps = places(rest)
    if ps is None:
        return False, "the clause says more"
    kind = "quotation" if m[1].lower() == "quoted" else "citation"
    if not ps:
        return (True, [(c, at, "quotes") for c, at in mine] if kind == "quotation" and len(mine) == 1 else []) \
            if mine else (False, "no edge from the work")
    lack = [p for p in ps if not any(at_page(at, p) for _, at in mine)]
    if not lack:
        return True, [(c, at, "quotes") for c, at in mine if any(at_page(at, p) for p in ps)] if kind == "quotation" else []
    if any(p[1] is None for p in lack):
        return False, "no edge from the work in that volume"
    if not mine and len(cards) == 1 and cards[0] in BY_WORDS and not any(p[3] for p in lack):
        slug = str(w["id"]).split(".", 2)[2]
        return True, [(cards[0], f"{v}:{p} n.{slug}" if v else p + (f"–{to}" if to else "") + f" n.{slug}", kind)
                      for v, p, to, _ in lack]
    if len(lack) == 1 and cards[0] in BY_WORDS and lack[0][2] and not lack[0][3]:       # the edge takes the run
        v, p, to, _ = lack[0]
        for c, at in mine:
            x = at_parts(at)
            if x and x[0] == v and x[1] == p and not x[2] and not x[3].isdigit():
                return True, [(c, at.replace(f"{p} n.", f"{p}–{to} n.", 1), "was " + at)]
    if any(p[2] for p in lack):
        return False, "a run of pages the edge has not"
    if mine and not all(p[3] for p in lack):
        return False, "another page than the edge's"
    if len(cards) == 1 and all(p[3] and re.match(r"\d", p[1]) for p in lack) and series.works.get("w." + cards[0]):
        return True, [(cards[0], (f"{v}, " if v else "") + f"{p} n.{n}", kind) for v, p, _, n in lack]
    return False, "no edge from the work at that page"


def key(s):
    """A FRUS document's id, of "FRUS 1961–63, X–XII, microfiche supp., doc. 29" or of its address."""
    m = re.search(r"historicaldocuments/(frus[\w-]+/d\d+)", s)
    if m:
        return m[1]
    m = re.search(r"FRUS,? (\d{4})[–-](\d\d), (?:vol\. )?([IVXL]+)(?:[–/-]([IVXL]+))?(?:, (pt\. ?(\d)|microfiche supp\w*\.?))?, docs?\. (\d+)", s)
    if not m:
        return None
    r = witnesses._roman
    return (f"frus{m[1]}-{m[2]}v{r(m[3]):02d}" + (f"-{r(m[4]):02d}" if m[4] else "")
            + (f"p{m[6]}" if m[6] else "mSupp" if m[5] else "") + f"/d{m[7]}")


def one(w, reach, series):
    """(`where` without its repeats, the edges to make, [(the clause, why it stays)], [the clauses gone])."""
    keep, new, stay, gone = [], [], [], []
    for seg in witnesses._split_top(str(w.get("where") or "")):
        tail = re.search(r"\s*\(([^()]*(?:\([^()]*\)[^()]*)*)\)$", seg)
        whole = clause(seg, w, reach, series)
        if whole is None and seg.endswith(", not held"):          # "cited by Beschloss, not held"
            whole = clause(seg[:-10], w, reach, series) if clause("not held", w, reach, series)[0] else None
        elif whole is not None and not whole[0] and seg.endswith(", not held") and clause("not held", w, reach, series)[0]:
            whole = clause(seg[:-10], w, reach, series)
        if whole and not whole[0] and (pp := re.search(r" \((pp?\. [\d–-]+)\)$", seg)):   # the page of the file cited
            bare = clause(seg[:pp.start()], w, reach, series)
            if bare and bare[0] and len(re.findall(r" n\.", seg)) == 1:
                whole = bare
                keep.append(pp[1])
        if whole and whole[0]:
            gone.append(seg)
            new += whole[1]
            continue
        if tail and whole is None:
            inner = [clause(x, w, reach, series) for x in witnesses._split_top(tail[1])]
            if all(i and i[0] for i in inner):
                gone.append(tail[0].strip())
                new += [e for i in inner for e in i[1]]
                keep.append(seg[:tail.start()].strip())
                continue
            for i in inner:
                if i and not i[0]:
                    stay.append((tail[1], i[1]))
        elif whole:
            stay.append((seg, whole[1]))
        keep.append(seg)
    return "; ".join(x for x in keep if x), new, stay, gone


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    series = store.Series()
    rows, edges, _ = witnesses.load()
    to = collections.defaultdict(list)
    for c, es in edges.items():
        for e in es:
            to[e["of"]].append((c[2:], e["at"]))
    done, left, made, turned, n = {}, [], [], [], 0
    for wid, w in rows.items():
        rest, new, stay, gone = one(w, to[wid], series)
        left += [(wid, s, why) for s, why in stay]
        if gone:
            done[wid] = rest
            n += len(gone)
            made += [(c, {"at": at, "of": wid, "kind": k}) for c, at, k in new if k in witnesses.EDGES]
            turned += [(c, wid, at, k) for c, at, k in new if k not in witnesses.EDGES]
    print(f"{len(done)} rows, {n} clauses go; {len(made)} edges made, {len(turned)} touched; {len(left)} clauses stay:",
          dict(collections.Counter(x[2] for x in left).most_common()))
    if a.out:
        with open(os.path.join(a.out, "where-gone.tsv"), "w") as f:
            for x, rest in done.items():
                w = rows[x]
                f.write("\t".join([x, str(w["where"]), rest, str(w.get("open")), str(w.get("read")),
                                   "; ".join(f"{c} {at}" for c, at in to[x]), "; ".join(map(str, w.get("copies") or [])),
                                   "; ".join(f"{c} {e['at']}" for c, e in made if e["of"] == x)]) + "\n")
        with open(os.path.join(a.out, "where-left.tsv"), "w") as f:
            for x, s, why in left:
                f.write("\t".join([why, x, s, "; ".join(f"{c} {at}" for c, at in to[x])]) + "\n")
    if a.write:
        write(done, made, turned)


def write(done, made, turned):
    for c in {t[0] for t in turned}:
        path = os.path.join(witnesses.BYWORK, c + ".yaml")
        es = store.load_yaml(path)
        for _, wid, at, k in [t for t in turned if t[0] == c]:
            for e in es:
                if e["of"] == wid and k == "quotes" and e["at"] == at and e["kind"] == "citation":
                    e["kind"] = "quotation"
                elif e["of"] == wid and k == "was " + e["at"]:
                    e["at"] = at
        store.dump_yaml(es, path, header=head(path))
    by = collections.defaultdict(list)
    for c, e in made:
        by[c].append(e)
    for c, es in by.items():
        path = os.path.join(witnesses.BYWORK, c + ".yaml")
        old = store.load_yaml(path) if os.path.exists(path) else []
        store.dump_yaml(old + [e for e in es if e not in old], path,
                        header=head(path) if os.path.exists(path) else [f"w.{c}: its edges."])
    for path in witnesses.files() + witnesses.pending_files():
        rs, hit = store.load_yaml(path), False
        for r in rs:
            if r.get("id") in done:
                hit = True
                if re.search(r"\bnot held\b", str(r["where"])) and not re.search(r"\bnot held\b", done[r["id"]]) \
                        and r.get("open") in (None, "none known", "not recorded"):
                    r["open"] = "not held"
                if done[r["id"]]:
                    r["where"] = done[r["id"]]
                else:
                    del r["where"]
        if hit:
            store.dump_yaml(rs, path, header=head(path))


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
