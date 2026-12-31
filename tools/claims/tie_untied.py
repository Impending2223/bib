"""The sources tied to no sentence (claims.py, STYLE 12), tied from what each entry said when the source was put on it.

    git clone --bare --single-branch --branch main <address> /elsewhere/hist.git      the whole history: a session's clone is cut short
    python3 tools/claims/tie_untied.py --history /elsewhere/hist.git [--keep FILE] [--out FILE] [--show N] [--write]

The owner, Dec. 31, 2026: not "loose word matches rather than tracing the diffs on patches where it was possible to trace
the diffs". So the history is asked first, the cite's own words second, and what neither settles is listed for a reader.

STYLE
1. The history: every commit to lists/cal/ but the merges; for each untied entry, each version of its line, note and map
   (versions(); some six minutes; --keep keeps them in a file). The change that put a source on the note is the first
   whose note cites it at that page (put_on()).
2. Only the parts of today's line that stood in the line of that change (half of their runs of three words: share()) can be what the
   source was cited for. One such part: the source is tied to it. Where the change also added words, and tied them to
   another source, they are not this one's; where it brought this source and no other, they are.
3. A cite whose parenthetical limits nothing (a date, a time of day, "the chronology", "doc. 13", the document's own title:
   idle()) stands for the whole line as it then was (C25).
4. A tie from the history needs a word in common between what the parenthetical tells and the part: a reader sometimes put
   a source on an entry for what its line did not yet say. Where the parenthetical names a later part, by a quotation or three words
   found in no other part, the source is tied to that one, and to the first only for what it tells besides.
5. The cite's own words: each piece of the parenthetical (split at its semicolons) goes to the one part that holds its
   quotation, or two or more of its words that no other part holds and half of its words at least (place()). Every piece must
   find its part; where one fits no part, or two, the row is a reader's, listed with the parts found ("reader: some of its
   words"), for a tie to one part would hide that the source tells of others.
6. "not the hour", "no day; not the write-in": what the source does not give (NOT). It ties nothing, and the part it names is not the source's.
7. The rest is listed (--out: entry, row, why, parts, parenthetical). Nothing is guessed. A blind test of 130 rows (Dec. 31, 2026: a
   reader given the cite and the numbered sentences, not the answers) agreed on 156 of 165 sentences tied, could not say of 5, and
   denied 4, for which 5 and 6 were then tightened.
8. Left out: the entries that cite the Nixon biographies under repair (SKIP), and the rows of the works in THIRD, whose
   readers were at work on them on Dec. 31, 2026.
"""
import argparse
import collections
import csv
import multiprocessing
import os
import pickle
import random
import re
import subprocess
import sys
import textwrap

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bib import claims, cuts, store  # noqa: E402

SKIP = re.compile(r"\[\[w\.(?:ambrose-nixon|gellman-|black-richard|farrell-|wicker-one)[\w-]*\]\]")
THIRD = {"w.luthi-sino-soviet-split", "w.taubman-khrushchev", "w.beschloss-crisis-years", "w.zubok-failed-empire"}
SOURCE = ("card", "url", "text")

# ---- the history

HEAD = re.compile(rb"^ *- id: (\S+)[^\n]*$", re.M)


def _blocks(text, ids):
    """{id: its lines} of a section file, for the entries wanted."""
    ms, out = list(HEAD.finditer(text)), {}
    for i, m in enumerate(ms):
        k = m.group(1).decode()
        if k in ids:
            out[k] = text[m.start():ms[i + 1].start() if i + 1 < len(ms) else len(text)]
    return out


def _fields(block):
    if block is None:
        return None
    d = store.yaml.load(textwrap.dedent(block.decode()), getattr(store.yaml, "CSafeLoader", store.yaml.SafeLoader))[0]
    return {k: d[k] for k in ("c", "n", "src") if d.get(k) is not None}


def _walk(job):
    git, files, commits, ids = job
    p = subprocess.Popen(["git", "-C", git, "cat-file", "--batch"], stdin=subprocess.PIPE, stdout=subprocess.PIPE)
    last, out = {}, []

    def get(sha, f):
        if not sha.strip("0"):
            return {}
        if last.get(f, ("",))[0] == sha:
            return last[f][1]
        p.stdin.write(sha.encode() + b"\n")
        p.stdin.flush()
        size = int(p.stdout.readline().split()[2])
        text = p.stdout.read(size)
        p.stdout.read(1)
        return _blocks(text, ids)
    for i, (_, changed) in enumerate(commits):
        for a, b, f in changed:
            if f in files:
                x, y = get(a, f), get(b, f)
                last[f] = (b, y)
                out += [(k, i, x.get(k), y.get(k)) for k in x.keys() | y.keys() if x.get(k) != y.get(k)]
    p.stdin.close()
    return out


def versions(git, ids, jobs=2):
    """{id: [(commit, before, after)]}: each change to the entry's line, note or map, oldest first (STYLE 1)."""
    log = subprocess.run(["git", "-C", git, "log", "--no-merges", "--reverse", "--topo-order", "--raw", "--no-abbrev",
                          "--no-renames", "--format=@%h", "HEAD", "--", "lists/cal"], capture_output=True, text=True, check=True).stdout
    commits = []
    for line in log.splitlines():
        if line.startswith("@"):
            commits.append((line[1:], []))
        elif line.startswith(":"):
            p = line.split()
            commits[-1][1].append((p[2], p[3], p[5]))
    files = sorted({f for _, c in commits for *_, f in c})
    with multiprocessing.get_context("fork").Pool(jobs) as pool:
        got = [r for part in pool.map(_walk, [(git, set(files[i::jobs]), commits, ids) for i in range(jobs)]) for r in part]
    seen = collections.defaultdict(dict)
    for k, i, x, y in got:                          # an entry moved to another file: one change, not two
        o = seen[k].setdefault(i, [None, None])
        o[0], o[1] = x if x is not None else o[0], y if y is not None else o[1]
    out = {}
    for k, d in seen.items():
        vs = [(commits[i][0], _fields(x), _fields(y)) for i, (x, y) in sorted(d.items())]
        out[k] = [v for v in vs if v[1] != v[2] and v[2]]
    return out


# ---- words

TOK = re.compile(r"[一-鿿]|[A-Za-zÀ-ỹĀ-ž'’]+|\d+(?:[.,:]\d+)*")
HAN = re.compile(r"[一-鿿]")
STOP = set("""the a an of to and in on at for by with from as is was are were be been his her its their he she it they that this which
who not no or but had has have will would after before into over under than then there all some two three first one also about says
said tells asks calls told asked note footnote""".split())
MONTH = set("""jan feb mar apr may june july aug sept oct nov dec january february march april august september october november december
sunday monday tuesday wednesday thursday friday saturday""".split())
HOUR = set("""a.m p.m am pm a p m morning afternoon evening noon 上 午 下 晚 时 分 the same day and entry editors note to of""".split())
IDLE = set("""doc docs document documents no nos num protocol editors editor's editors' headnote heading memorandum telegram letter report record
records text texts excerpt excerpts extract extracts photograph caption map table chapter ch appendix annex part vol volume cmnd dzd
malin's n.y times translation translated print printed prints whole full in reprinted original draft minutes transcript summary source
sources footnote col cols column pp fn central archives archives' holdings diary chronicle by for its their his her edition ed eds page
pages opening end long short entry entries under undated dated""".split())
IDLE_START = re.compile(r"(?:printed (?:from|in|whole)|reprinted|(?:see )?n\.|citing |cited (?:by|in|from)|quoting |in (?:English|Chinese|Russian|French|"
                        r"German|translation))", re.I)
IDLE_FORMS = re.compile(r"^《[^》]*》$|\d+月|\d+日|\d+年|[上中下]旬|上午|下午|晚上?|凌晨|中午|\d+时|\d+分|\bnn?\.\s?\d+[\d–, &-]*|"
                        r"\b(?:the )?(?:chronology|index|caption|photograph)\b")


NOT = re.compile(r"^(?:but )?(?:not|no|nothing|without|neither)\b", re.I)
NOT_TAIL = re.compile(r", (?:but )?(?:not|nothing of|without) [^,;]*$")


def plain(s):
    s = re.sub(r"\]\(https?[^)]*\)", "]", cuts.strip(s or "")[0])
    return re.sub(r"[\[\]*]", "", s)


def toks(s):
    return [t.lower().replace("’", "'").strip("'") for t in TOK.findall(plain(s))]


def stem(x):
    if re.search(r"[^a-z']", x) or len(x) < 5:
        return x
    x = re.sub(r"'s$", "", x)
    for z in ("ings", "ing", "ers", "er", "ed", "es", "s", "ions", "ion"):
        if x.endswith(z) and len(x) - len(z) >= 3:
            x = x[:-len(z)]
            break
    return re.sub(r"(.)\1$", r"\1", x.rstrip("e"))


def content(s):
    """The words of a piece that can tell one part from another."""
    return {stem(x) for x in toks(s) if HAN.fullmatch(x) or (x not in STOP and x not in MONTH and len(x) > 1)}


def idle(piece):
    """A piece of a parenthetical that says when, or what the page is, and limits nothing (STYLE 3)."""
    p = IDLE_FORMS.sub(" ", piece.strip()).strip(" \"“”‘’'")
    if re.fullmatch(r"\d+[–-]\d+", piece.strip()):
        return False                              # a vote
    return bool(IDLE_START.match(piece.strip())) or all(
        x in MONTH or x in HOUR or x in IDLE or re.fullmatch(r"[\d.,:]+|[ivxl]+|[a-z]", x) for x in toks(p))


def share(part, text):
    """How much of a part stood in a text: of its runs of three words, those the text has."""
    a, b = toks(part), toks(text)
    if len(a) < 4:
        return 1.0 if a and f" {' '.join(a)} " in f" {' '.join(b)} " else 0.0
    runs = lambda t: {tuple(t[i:i + 3]) for i in range(len(t) - 2)}  # noqa: E731
    return len(runs(a) & runs(b)) / len(runs(a))


def place(piece, parts):
    """(the one part the piece speaks of, why, how strongly) or None (STYLE 5)."""
    w = content(piece)
    has = {n: w & {stem(x) for x in toks(t)} for n, t in parts.items()}
    quotes = [" ".join(toks(q)) for q in re.findall(r'"([^"]{8,})"', piece)]
    held = {n for n, t in parts.items() for q in quotes if " " in q and q in " ".join(toks(t))}
    if len(held) == 1:
        return held.pop(), "its quotation", 9
    only = {n: {x for x in s if sum(x in o for o in has.values()) == 1} for n, s in has.items()}
    a, *rest = sorted(parts, key=lambda n: (-len(only[n]), -len(has[n])))
    k, other, enough = len(only[a]), len(only[rest[0]]) if rest else 0, len(has[a]) >= (.6 if len(only[a]) < 3 else .5) * len(w)
    why = "words: " + ", ".join(sorted(only[a]))
    if enough and (k >= 2 and not other or k >= 4 and k >= 4 * other):
        return a, why, k
    if k and not other and len(w) <= 4 and (has[a] == w or len(w) <= 3 and len(has[a]) >= max(2, len(w) - 1)):
        return a, why, 1                          # a label of a word or three: "the veto"
    return None


# ---- one entry

def parenthetical(item):
    m = re.search(r"\((?!http)(.*)\)\s*$", re.sub(r"\]\(https?[^)]*\)", "]", item), re.S)
    return m.group(1) if m else ""


def pieces(paren):
    return [p for p in re.split(r";\s+|(?<=[a-z\"])\.\s+(?=[A-Z])", paren) if p.strip()]


def items(note):
    return [(it, claims.item_key(it)) for it in claims.note_parts(note or "")[0]]


def same(row, k):
    """Does an item of a note, by its key, name the source of a row at one of its pages?"""
    nums = lambda p: set(re.findall(r"\d+", str(p or ""))[:6])  # noqa: E731
    if k[0] != row[0]:
        return False
    if k[0] == "card":
        return k[1] == row[1] and (str(k[2]) == str(row[2]) or bool(nums(k[2]) & nums(row[2])))
    return k[1] == row[1] if k[0] == "url" else k[1][:20] == row[1][:20]


def parts_of(e):
    """{name: words} of the line's parts, by number, or by letter where it has no cut."""
    c, cu = cuts.strip(e["c"])
    us, ps = claims.units(c), cuts.parts(c, cu)
    if not cu:
        return dict(zip(claims.letters(len(us)), us))
    return {n: " ".join(us[i] for i in ix) for n, ix in ps or []}


def put_on(row, vs):
    """The change that put the source on the note: (commit, before, after)."""
    for h, x, y in vs:
        if any(same(row, k) for _, k in items(y.get("n"))):
            return h, x or {}, y
    return None


def tie(e, vs):
    """[(row, how, parts, commit, parenthetical)]; how opens "history", "words", "left out" or "reader"."""
    c, cu = cuts.strip(e["c"])
    rows, P, out = claims.untied(dict(e, c=c, cuts=cu) if cu else e), parts_of(e), []
    vs = list(vs)
    if not vs or vs[-1][2].get("c") != e["c"]:
        vs.append(("a merge", vs[-1][2] if vs else None, e))
    tied = [(claims.parse_row(r), r) for r in e["src"]["rows"]]
    tied = [(k, k[4].split(", ")) for k, _ in tied if k and k[0] in SOURCE and k[4] not in ("?", "all")]
    for r in rows:
        row = claims.parse_row(r)
        now = next((it for it, k in items(e.get("n")) if same(row, k)), "")
        paren = parenthetical(now)

        def say(how, parts=(), commit=""):
            out.append((r, how, [n for n in P if n in parts], commit, paren))
        if SKIP.search(e.get("n") or "") or row[1] in THIRD:
            say("left out: another session's")
            continue
        got = put_on(row, vs)
        if not got or not P:
            say("reader: not found in the history")
            continue
        h, x, y = got
        was, then = plain(x.get("c")), plain(y.get("c"))
        kx, ky = [k for _, k in items(x.get("n"))], [k for _, k in items(y.get("n"))]
        renamed = bool(x) and len(kx) >= len(ky)       # a cite's form changed, not a source added
        sh = {n: share(t, then) for n, t in P.items()}
        bound, grey = [n for n in P if sh[n] >= .5], [n for n in P if .15 < sh[n] < .5]
        how = "history: the one part the line then had"
        if was and was != then:
            new = [n for n in bound if share(P[n], was) < .5]
            old = [n for n in bound if n not in new]
            brought = [k for k in ky if k not in kx]
            theirs = {n for k, ns in tied for n in ns if any(same(k, z) for z in brought)}
            if new and len(brought) == 1 and not set(new) & theirs:
                bound, how = new, "history: the words the same change added, with no other source"
            elif new and set(new) <= theirs and old:
                bound, how = old, "history: what stood before; the words the same change added are another source's"
        if not bound:
            say("reader: the line of that time is not in today's", (), h)
            continue
        denied = [p for p in pieces(paren) if NOT.match(p)]
        real = [q for p in pieces(paren) if p not in denied for q in [NOT_TAIL.sub("", p)] if not idle(q)]
        barred = {g[0] for g in (place(NOT.sub("", p), P) for p in denied) if g}
        bound = [n for n in bound if n not in barred]
        sure = not grey and not renamed and bool(bound)
        if sure and not real:
            say(how if len(bound) == 1 else "history: the whole line of that time", bound, h)
            continue
        if sure and len(bound) == 1:
            at = [(p, place(p, P)) for p in real]
            far = {g[0] for _, g in at if g and g[2] >= 3 and g[0] not in bound}
            here = [p for p, g in at if not (g and g[0] not in bound)]
            fit = bool(set().union(*map(content, here)) & {stem(t) for t in toks(P[bound[0]])})
            if fit:
                say(how + (", and a later one its own words name" if far else ""), set(bound) | far, h)
            elif far:
                say("words: a part added later", far, h)
            else:
                say("reader: its words share none with the part it was put on", bound, h)
            continue
        may = {n: P[n] for n in P if n in bound or n in grey}
        at = [place(p, may) for p in real] if may else []
        found = {g[0] for g in at if g}
        say("words" if at and all(at) else "reader: some of its words found their part" if found else
            "reader: the line then had several parts", found or bound, h)
    return out


# ---- the run

_E, _V = {}, {}


def _one(k):
    return [(k, *t) for t in tie(_E[k], _V.get(k, []))]


def _save(sec):
    _E["series"].save_section(sec)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--history", required=True)
    ap.add_argument("--keep")
    ap.add_argument("--out")
    ap.add_argument("--show", type=int, default=0)
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    global _V
    s, held = store.Series(), {}
    for sec, e in s.lists["cal"].entries():
        if isinstance(e.get("src"), dict) and claims.untied(e):
            held[e["id"]] = (sec, e)
            c = cuts.insert(e["c"], e["cuts"]) if e.get("cuts") else e["c"]
            _E[e["id"]] = {"id": e["id"], "c": c, "n": e.get("n"), "src": e["src"]}
    if a.keep and os.path.exists(a.keep):
        with open(a.keep, "rb") as f:
            _V = pickle.load(f)
    else:
        _V = versions(a.history, set(held))
        if a.keep:
            with open(a.keep, "wb") as f:
                pickle.dump(_V, f)
    with multiprocessing.get_context("fork").Pool(3) as pool:
        got = [t for part in pool.imap(_one, sorted(held), chunksize=50) for t in part]
    n = collections.Counter(re.sub(r":.*", "", t[2]) for t in got)
    print(f"{len(got):,} rows in {len(held):,} entries: " + "; ".join(f"{k} {v:,}" for k, v in n.most_common()))
    for k, v in collections.Counter(t[2] for t in got).most_common():
        print(f"{v:7,}  {k}")
    if a.out:
        with open(a.out, "w", encoding="utf-8", newline="") as f:
            csv.writer(f, delimiter="\t", lineterminator="\n").writerows(
                [("entry", "row", "how", "parts", "commit", "words"), *((k, r, h, ", ".join(p), c, w) for k, r, h, p, c, w in got)])
    if a.show:
        random.seed(a.show)
        for h in sorted({t[2] for t in got}):
            print("\n#", h)
            xs = [t for t in got if t[2] == h]
            for k, r, _, p, c, w in random.sample(xs, min(a.show, len(xs))):
                print("==", k, "|", r, "|", c, "|", w[:300])
                for m, t in parts_of(_E[k]).items():
                    print("  ", "**" if m in p else "  ", m, plain(t)[:220])
    if a.write:
        secs, tied = {}, 0
        for k, r, h, p, *_ in got:
            if h.startswith(("history", "words")):
                sec, e = held[k]
                rows = e["src"]["rows"]
                rows[rows.index(r)] = f"{r[:-3]}: {', '.join(p)}"
                secs[id(sec)], tied = sec, tied + 1
        _E["series"] = s
        with multiprocessing.get_context("fork").Pool(4) as pool:
            pool.map(_save, list(secs.values()), chunksize=1)
        print(f"written: {tied:,} rows; now ./bib claims untied --lower")


if __name__ == "__main__":
    main()
