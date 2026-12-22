"""The Chinese in the calendar's lines (L4 [5232]; tools/bib/cjk.py, STYLE 8 to 12): the table of its pinyin, which the
build reads, and the lists of what a reader has to settle.

    python3 tools/works/zh_line.py              the counts alone; nothing written (dry)
    python3 tools/works/zh_line.py --lists      the readers' lists written afresh (notes/cjk/); not the table
    python3 tools/works/zh_line.py --write      the table, sources/zh-line-pinyin.tsv, and the lists

Needs jieba and pypinyin (tools/works/zh_pinyin.py). The build does not: it reads the table.

STYLE
1. No entry is changed. The pinyin of a run of characters is one row of the table, whatever entries hold the run:
   `characters` (as the line has them, their outer marks off: cjk.core), `pinyin`, `kind`, `by`.
2. Which runs: those of a line the page may show or give in the citation with pinyin: a translation's, a term's, a
   quoted original's, characters standing alone (cjk.py, STYLE 8, 9); not a name's (a capitalized word in pinyin; an
   English name but for a document's or a term's, cjk.TERM; a name's reading in quotation marks; a run with the dot).
3. The pinyin, in this order: the table's own row where its `by` is not `script` (a reader's: never changed, never
   dropped); the pinyin the entries themselves give before the same characters, where a reader wrote it (`by` entry:
   '"Yinshua gongren zhi ge" 印刷工人之歌'; what the scripts made is known by notes/cjk/machine-pinyin-2026-12.tsv);
   zh_pinyin.pinyin (`by` script). A `script` or `entry` row no line needs any more goes.
4. `kind` is a reader's, blank otherwise: `name` (no characters in the line, none in the citation), `term` (Chinese the
   line keeps), `cite` (a translation). It wins over what the code finds. A reader who sets it, or betters the pinyin,
   writes his name or "reader" in `by`.
5. The lists, written afresh each run:
   notes/cjk/chinese-in-line-for-reader.tsv: words before characters which the code cannot tell for pinyin or for
     English, or for a slogan or an organ's name (cjk.py, STYLE 8d): settled by a `kind` in the table; and the runs
     to which an entry gives other pinyin than the script: the entry's is shown until a reader puts either right.
   notes/cjk/long-lines-chinese-terms.tsv: lines of 100 words or fewer that the characters and pinyin take past 100
     (L4, C9): a reader gives the term in translation. Words are counted as tools/sittings/parts.py counts them, by
     the spaces, in the line as shown. A line already over 100 is left as it is.
   notes/cjk/translated-without-chinese.tsv: a title, a slogan, a term or a quotation the line gives in English, in
     quotation marks or italics, whose Chinese neither the line nor the note has, in an entry whose first cited work
     is in Chinese; with the Chinese another entry gives for the same English, to be checked on the page. Ordinary
     words need none. A reader finds the Chinese on the page the entry cites; it is never made
     up from the English (L4). An English phrase may be the source's own quotation of a foreign text: then none.
"""
import argparse
import collections
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(REPO, "tools"))
sys.path.insert(0, HERE)

from bib import cjk, store  # noqa: E402

LIMIT = 100                                            # C9: "about 100 words"
HEAD = ("characters", "pinyin", "kind", "by")
NOTE = ("# The pinyin of the Chinese in the calendar's lines (L4 [5232]; tools/bib/cjk.py, STYLE 10). Written by "
        "tools/works/zh_line.py;\n# a row whose `by` is neither script nor entry is a reader's, and is never "
        "changed. `kind`: name, term, cite or blank.\n")
MACHINE = os.path.join("notes", "cjk", "machine-pinyin-2026-12.tsv")
QUOTED = re.compile(rf"(?P<lab>[\"“][^\"“”]+[\"”]) (?P<run>{cjk.CJK_RUN})")
PY_BEFORE = re.compile(rf"(?P<m>[\"*])(?P<py>[A-Za-zü'’ ,:;!?()—-]+)(?P=m) (?P<run>[《〈]?{cjk.CJK_RUN})")
PHRASE = re.compile(r"(?<![A-Za-z])(?:\"(?P<q>[^\"]+)\"|\*(?P<i>[^*]+)\*)")
DATE = re.compile(r"^(?:Jan|Feb|Mar|Apr|May|June|July|Aug|Sept|Oct|Nov|Dec)\.? \d+[,.;]?$")
TITLED = re.compile(r"(?:article|editorial|commentary|poem|poems|report|notice|directive|book|play|film|essay|song|letter|"
                    r"headed|titled|entitled|prints|note|circular|speech|opera|picture|cartoon|leaflet|pamphlet),? $", re.I)


def maker():
    """zh_pinyin.pinyin, each run once; 〇, which no dictionary reads, "ling"."""
    from zh_pinyin import pinyin
    cache = {}

    def make(k):
        if k not in cache:
            zh = re.sub("['‘]([^'‘’]*)['’]", "“\\1”", k)      # inner quotation marks as zh_pinyin reads them
            cache[k] = re.sub(" +", " ", pinyin(zh).replace("〇", "ling"))
        return cache[k]
    return make


def lines(series):
    for lst in series.lists.values():
        if lst.kind == "calendar":
            for _, e in lst.entries():
                for c in store.as_list(e.get("c")):
                    if isinstance(c, str):
                        yield e, c


def read_table(path):
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as fh:
        rows = [r for r in csv.reader(fh, delimiter="\t", quoting=csv.QUOTE_NONE) if r and not r[0].startswith("#")]
    return {r[0]: tuple((r + ["", "", ""])[1:4]) for r in rows[1:]}


def use(rows):
    """The rows as the table the display reads, in this process."""
    d = {k: (r[0], r[1]) for k, r in rows.items()}
    cjk.table = lambda: d
    cjk.walk.cache_clear()


def wanted(series, make):
    """The runs that need pinyin (STYLE 2). make: a run's pinyin, to tell a reading or a name from English."""
    out = set()

    def add(run):
        k = cjk.core(run)
        if cjk._script(k) == "han" and "·" not in k and re.search(r"[㐀-鿿]", k):
            out.add(k)
    for e, c in lines(series):
        if not cjk.HAS.search(c):
            continue
        long = []
        rest, _ = cjk.titles(c, long)
        for _, orig in cjk._quotes(rest)[1]:
            add(orig)
        for m in QUOTED.finditer(c):                     # split() keeps a reading of 2a in the line, with no pair
            lab, run = m.group("lab"), m.group("run")
            if "·" not in run and (cjk._english(lab) or not cjk._like(lab, make(cjk.core(run)))):
                add(run)
        w = cjk.walk(c)
        for run, _ in cjk.alone(w.line):
            add(run)
        for lab, run in w.pairs[len(long):]:             # the titles of 2c have their pinyin in the line
            inner = lab.strip("*\"“”'‘’")
            if lab[0] == "*":
                ok = inner[:1].islower() or cjk._english(inner) and not cjk.PERIODICAL.search(cjk.core(run))
            elif lab[0] in "\"“'‘" or lab[0].islower() or run[0] in "《〈":
                ok = True
            else:
                ok = cjk._english(lab) and (cjk.TERM.search(run) or cjk.CITE_BODIES and cjk.BODY.search(run))
            if ok:
                for r in re.split(", ", run):
                    add(r)
    return out


def readers_pinyin(series, root):
    """{characters: pinyin} the entries give before them, not made by a script (STYLE 3); the commonest where several."""
    made, path = set(), os.path.join(root, MACHINE)
    if os.path.exists(path):
        made = {tuple(ln.rstrip("\n").split("\t")[:2]) for ln in open(path, encoding="utf-8")}
        made |= {(cjk.core(a), b) for a, b in (x for x in made if len(x) == 2)}
    got = collections.defaultdict(collections.Counter)
    for lst in series.lists.values():
        for _, e in lst.entries():
            for f in ("c", "n"):
                for v in store.as_list(e.get(f)):
                    if not isinstance(v, str) or not cjk.HAS.search(v):
                        continue
                    for m in PY_BEFORE.finditer(v):
                        py, k = m.group("py").strip(), cjk.core(m.group("run"))
                        if (k, py) not in made and (m.group("run"), py) not in made \
                                and all(cjk.PINYIN.match(w) for w in re.findall(r"[A-Za-zü'’]+", py)):
                            got[k][py] += 1
    return got


def build_table(series, root, make):
    """{characters: (pinyin, kind, by)} (STYLE 3)."""
    old = read_table(os.path.join(root, cjk.TABLE))
    keep = {k: r for k, r in old.items() if r[2] not in ("script", "entry")}
    use(keep)
    given = readers_pinyin(series, root)
    out = {}
    for k in wanted(series, make):
        mine = make(k)
        best = next((py for py, _ in sorted(given.get(k, {}).items(), key=lambda x: (-x[1], x[0]))
                     if cjk._letters(py) == cjk._letters(mine) or len(k) > 3 and cjk._like(py, mine)
                     and abs(len(cjk._letters(py)) - len(cjk._letters(mine))) <= 3), None)
        out[k] = (best, "", "entry") if best else (mine, "", "script")
    out.update(keep)
    return out


def chinese_cards(series):
    return {cid for cid, c in series.works.cards.items() if re.search("[㐀-鿿]", str(c.get("script") or ""))}


def without_chinese(series):
    """The rows of notes/cjk/translated-without-chinese.tsv (STYLE 5)."""
    cards, rows, known = chinese_cards(series), [], {}
    for _, c in lines(series):
        for lab, _, zh in cjk.walk(c).cites:
            if lab[:1] in "*\"":
                known.setdefault(cjk._letters(lab), cjk.core(zh))
    alias = series.works.alias
    for e, c in lines(series):
        n = str(e.get("n") or "")
        m = re.search(r"\[\[(w\.[^\]|]+)", n)
        if not m or alias.get(m.group(1), m.group(1)) not in cards:
            continue
        w = cjk.walk(c)
        have = {cjk._letters(x) for x, _, _ in w.cites} | {cjk._letters(x) for x, _ in w.pairs + w.unsure}
        flat = cjk._letters(n)
        for m2 in PHRASE.finditer(w.line):
            t = m2.group("q") or m2.group("i")
            k = cjk._letters(t)
            if not cjk._english(t) or cjk.HAS.search(t) or k in have or any(k and k in h for h in have):
                continue
            if cjk.HAS.match(w.line[m2.end() + 1:m2.end() + 2]):
                continue
            if m2.group("i") and re.search(r"(?i)\b(?:daily|times|express|news|post|herald|tribune|journal|pravda|izvestia|observer)\b", t):
                continue                                 # a periodical
            if len(k) > 3 and k in flat and cjk.HAS.search(n[:max(0, n.find(t)) + len(t) + 40]):
                continue                                 # the note cites it, with characters
            words = len(t.split())
            if words == 1 and t.islower() or DATE.match(t):
                continue                                 # an ordinary word; a date
            kind = "title" if m2.group("i") or TITLED.search(w.line[:m2.start()]) else \
                "term or slogan" if words <= 6 else "quotation"
            rows.append((e["id"], kind, t, known.get(k, ""), alias.get(m.group(1), m.group(1))))
    return rows


def differ(rows, make):
    """[(characters, a reader's pinyin in an entry, the script's)] where the two differ in more than their division."""
    return [(k, r[0], make(k)) for k, r in sorted(rows.items())
            if r[2] == "entry" and cjk._letters(r[0]) != cjk._letters(make(k))]


def lists(series):
    """(the unsure, the long lines, the counts), as the page would show the lines (STYLE 5)."""
    unsure, long, n = {}, [], collections.Counter()
    for e, c in lines(series):
        if not cjk.HAS.search(c):
            continue
        n["lines with Chinese, Japanese or Korean characters"] += 1
        w = cjk.walk(c, cjk.later(series, e))
        old = [t for t in w.terms if t in cjk.later(series, e)]
        shown = [t for t in w.terms if t not in old]
        put = [(r, cjk.pinyin(r)) for r, _ in cjk.alone(c) if cjk.pinyin(r) and f"{cjk.pinyin(r).rstrip(' .,;')} {r}" in w.line]
        n["terms kept in Chinese, all"] += len(w.terms)
        n["terms with characters in the line"] += len(shown)
        n["characters alone given pinyin in the line"] += len(put)
        n["lines changed by a term's characters or pinyin"] += bool(shown or put)
        own = str(e.get("n") or "")
        new = [x for x in w.cites if not cjk.given(x, own)]
        n["translations with their Chinese"] += len(w.cites)
        n["translations given in the citation"] += len(new)
        n["translations whose pinyin and characters the note has already"] += len(w.cites) - len(new)
        n["entries whose citation gains words"] += bool(new)
        n["translations in the citation without pinyin"] += sum(1 for x in new if not x[1])
        for lab, run in w.unsure:
            r = unsure.setdefault((lab, cjk.core(run)), [cjk.pinyin(run), 0, e["id"]])
            r[1] += 1
        after = len(w.line.split())
        before = after - sum(len(t.split()) for t in shown) - sum(len(p.split()) for _, p in put)
        if before <= LIMIT < after:
            long.append((e["id"], before, after, "; ".join(shown + [r for r, _ in put])))
    return unsure, long, n


def write_tsv(path, head, rows, note=""):
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(note + "\t".join(head) + "\n")
        for r in rows:
            fh.write("\t".join(re.sub(r"\s+", " ", str(x)) for x in r) + "\n")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true", help="write the table and the lists")
    ap.add_argument("--lists", action="store_true", help="write the readers' lists alone")
    ap.add_argument("--root", default=store.ROOT)
    a = ap.parse_args()
    make = maker()
    series = store.Series()
    rows = build_table(series, a.root, make)
    use(rows)
    if a.write:
        write_tsv(os.path.join(a.root, cjk.TABLE), HEAD, [(k, *r) for k, r in sorted(rows.items())], NOTE)
    unsure, long, n = lists(series)
    without, unlike = without_chinese(series), differ(rows, make)
    if a.write or a.lists:
        d = os.path.join(a.root, "notes", "cjk")
        write_tsv(os.path.join(d, "chinese-in-line-for-reader.tsv"),
                  ("what to tell", "the words", "characters", "the script's pinyin", "times", "entry"),
                  sorted((("pinyin, a slogan, an organ or English", lab, run, *r) for (lab, run), r in unsure.items()),
                         key=lambda r: (-r[4], r[1]))
                  + [("which pinyin is right", py, k, mine, "", "") for k, py, mine in unlike])
        write_tsv(os.path.join(d, "long-lines-chinese-terms.tsv"), ("entry", "words without", "words with", "characters"), long)
        write_tsv(os.path.join(d, "translated-without-chinese.tsv"), ("entry", "kind", "English in the line", "Chinese another entry gives for it", "first cited work"), without)
    by = collections.Counter(r[2] for r in rows.values())
    print(f"the table: {len(rows)} rows ({', '.join(f'{k} {v}' for k, v in by.most_common())})" + ("" if a.write else ", not written (dry)"))
    for k, v in n.items():
        print(f"{v:7d} {k}")
    print(f"{len(unsure):7d} pairs of words and characters for a reader to tell ({sum(r[1] for r in unsure.values())} times)")
    print(f"{len(unlike):7d} runs whose pinyin in an entry is not the script's")
    print(f"{len(long):7d} lines taken past {LIMIT} words")
    print(f"{len(without):7d} translations without their Chinese, in {len({r[0] for r in without})} entries: "
          + ", ".join(f"{k} {v}" for k, v in collections.Counter(r[1] for r in without).most_common()))


if __name__ == "__main__":
    main()
