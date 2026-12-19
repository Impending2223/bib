"""STYLE: the model trials' reference, first layers (work/proposals/model-trials.md, section 4): every run's work
pooled, the checks a script can make, and the entries grouped into candidate acts. Reads the runs saved by
tools/workflow/modeltrial.py; writes only under notes/model-trial/ref/.

    python3 tools/workflow/modeltrial_ref.py pool       notes/model-trial/ref/pool.tsv: every op of every saved run
    python3 tools/workflow/modeltrial_ref.py checks     notes/model-trial/ref/checks.tsv: the script checks
    python3 tools/workflow/modeltrial_ref.py groups     notes/model-trial/ref/groups.tsv: candidate acts

1. A run is a saved stage (notes/model-trial/<R>/<LIST>/reader/ or audit-<A>/): its patch is read whole. Each `add`
   is an entry of the run; each other op (cite, primary, add-words, names, check, edit and the rest) is a touch on
   the entry it names, kept with the documents it cites.
2. A FRUS document is named by its address at history.state.gov (historicaldocuments/<volume>/<doc>), as
   frus:<volume>/<doc>, the survey's key; an address with the volume's "v" dropped (frus1961-6319, as one run
   wrote 42 of its 46) is read as the volume it means, the broken link being a fault of the line, not of the pool.
   A run's own documents are its list's (notes/frus-reading/1961-09-N.tsv).
3. The checks (pool rows of kind add), each a word in the row's `flags`, nothing judged:
   - nodoc: the entry cites no document of its list;
   - date: its date is not the day of any document of the list it cites, and no form of its day ("September 15",
     "Sept. 15", "15 September") stands in any of those documents' text;
   - quote:N: N quotations of four words or more in `c` or `n` stand in none of the cited documents' text (letters
     and digits compared, case and spacing ignored, markup off);
   - empty: no `c`.
4. The groups: the entries of one list are joined pair by pair, the likeliest pairs first, and two groups join only
   where no run has an entry in both: a group holds at most one entry of each run. Two entries can pair only where
   they cite a document in common and their days meet (tools/bib/dupes.py, its window), and only where their
   likeness reaches LINK. Likeness (`score`): the share of words in common (dupes.py's `ratio`), with more for the
   same day, names in common, a thread in common and the same documents; a run's entry before and after its own audit
   (the same reader, the same id) always pairs. Because a group holds one entry of a run at most, a chain of
   likenesses cannot pull a day's documents into one group. A group is a candidate act, not a finding: the judges
   and the owner decide what is one act (C7, C8).
"""
import csv
import glob
import html
import lzma
import json
import os
import re
import sys

import yaml

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bib import dupes, store  # noqa: E402
from bib.markup import plain  # noqa: E402

ROOT = store.ROOT
OUT = os.path.join(ROOT, "notes", "model-trial")
REF = os.path.join(OUT, "ref")
DOC = re.compile(r"history\.state\.gov/historicaldocuments/(frus[^/\s)]+)/([A-Za-z0-9_]+)")
LOSTV = re.compile(r"^(frus\d{4}-\d\d)(\d\d)")  # a volume with its "v" dropped (hm2, list 2): frus1961-6319
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
          "November", "December"]
SHORT = ["Jan.", "Feb.", "Mar.", "Apr.", "May", "June", "July", "Aug.", "Sept.", "Oct.", "Nov.", "Dec."]
QUOTE = re.compile(r'"([^"]{8,}?)"|“([^”]{8,}?)”')


def runs():
    """Every saved run: (reader, list, stage, path of its patch)."""
    out = []
    for d in sorted(glob.glob(os.path.join(OUT, "*", "*", "*"))):
        if not os.path.isdir(d):
            continue
        r, lst, stage = d.split(os.sep)[-3:]
        ps = [p for p in glob.glob(os.path.join(d, "*.yaml")) if "/witnesses" not in p and "frus-1961-09" in p
              and not os.path.basename(p).startswith(("audit-", "report-"))]
        ps = [p for p in ps if re.search(r"\d{4}-\d\d-\d\d-frus-1961-09-\d+-[a-z]\.yaml$", p)]
        if ps:
            out.append((r, lst, stage, ps[0]))
    return out


def docs_in(text):
    return sorted({"frus:%s/%s" % (LOSTV.sub(r"\1v\2", v), d) for v, d in DOC.findall(str(text or ""))})


def list_docs(lst):
    with open(os.path.join(ROOT, "notes", "frus-reading", "1961-09-%s.tsv" % lst), newline="") as f:
        return {r["key"]: r["date"][:10] for r in csv.DictReader(f, delimiter="\t")}


_TEXT = {}


def doc_text(key):
    """A FRUS document's plain text from sources/frus-text/ (its month's file), folded for comparing."""
    if not _TEXT:
        for p in glob.glob(os.path.join(ROOT, "sources", "frus-text", "1961-*.json.xz")):
            with lzma.open(p) as f:
                for k, v in json.load(f)["docs"].items():
                    _TEXT[k] = v
    raw = _TEXT.get(key)
    if raw is None:
        return None
    return html.unescape(re.sub(r"<[^>]+>", " ", raw))


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", str(s).lower()).strip()


def day_forms(iso):
    y, m, d = int(iso[:4]), int(iso[5:7]), int(iso[8:10])
    return [norm("%s %d" % (MONTHS[m - 1], d)), norm("%s %d" % (SHORT[m - 1], d)), norm("%d %s" % (d, MONTHS[m - 1]))]


def ops(path):
    with open(path) as f:
        p = yaml.safe_load(f) or {}
    for o in p.get("ops") or []:
        if isinstance(o, dict) and o:
            k = next(iter(o))
            yield k, o[k] or {}


SEARCH = os.path.join(OUT, "ref", "search", "reader")


def search_runs():
    """The one-in-five search (tools/workflow/modeltrial_search.py): its patch's new entries, each with the list whose
    documents it cites, as a run of its own ("search"). Its other ops touch the arms' entries copied into its tree and
    are not pooled."""
    lists = {lst: set(list_docs(lst)) for lst in ("2", "5", "8")}
    for p in glob.glob(os.path.join(SEARCH, "*-frus-1961-09-s.yaml")):
        for k, body in ops(p):
            if k != "add":
                continue
            e = body.get("entry") or body
            ds = set(docs_in(e.get("n"))) | set(docs_in(e.get("c")))
            lst = next((l for l in sorted(lists) if ds & lists[l]), None)
            if lst:
                yield lst, e


def pool_rows():
    rows = []
    for lst, e in search_runs():
        rows.append({"reader": "search", "list": lst, "stage": "reader", "kind": "add", "id": e.get("id"),
                     "date": str(e.get("date") or ""), "thread": e.get("thread") or "",
                     "names": " ".join(t for t in e.get("tags") or [] if str(t).startswith("name:")),
                     "docs": " ".join(docs_in(e.get("n")) + [d for d in docs_in(e.get("c")) if d not in
                                                            docs_in(e.get("n"))]),
                     "part_of": e.get("part_of") or "", "c": plain(str(e.get("c") or "")).replace("\n", " "),
                     "_entry": e})
    for r, lst, stage, path in runs():
        for k, body in ops(path):
            if k == "add":
                e = body.get("entry") or body
                rows.append({"reader": r, "list": lst, "stage": stage, "kind": "add", "id": e.get("id"),
                             "date": str(e.get("date") or ""), "thread": e.get("thread") or "",
                             "names": " ".join(t for t in e.get("tags") or [] if str(t).startswith("name:")),
                             "docs": " ".join(docs_in(e.get("n")) + [d for d in docs_in(e.get("c")) if d not in
                                                                    docs_in(e.get("n"))]),
                             "part_of": e.get("part_of") or "", "c": plain(str(e.get("c") or "")).replace("\n", " "),
                             "_entry": e})
            else:
                rows.append({"reader": r, "list": lst, "stage": stage, "kind": k, "id": body.get("id") or "",
                             "date": "", "thread": "", "names": " ".join(body.get("tags") or []),
                             "docs": " ".join(docs_in(json.dumps(body, ensure_ascii=False))), "part_of": "",
                             "c": plain(str(body.get("words") or body.get("text") or body.get("item") or ""))
                             .replace("\n", " "), "_entry": None})
    return rows


def flags(row):
    e = row["_entry"]
    if e is None:
        return ""
    out = []
    mine = list_docs(row["list"])
    cited = [d for d in row["docs"].split() if d in mine]
    if not str(e.get("c") or "").strip():
        out.append("empty")
    if not cited:
        out.append("nodoc")
    texts = [t for t in (doc_text(d) for d in row["docs"].split()) if t]
    folded = [norm(t) for t in texts]
    day = row["date"]
    if cited and len(day) == 10 and day not in {mine[d] for d in cited}:
        if not any(f in t for f in day_forms(day) for t in folded):
            out.append("date")
    if folded:
        miss = 0
        for m in QUOTE.finditer(str(e.get("c") or "") + " " + str(e.get("n") or "")):
            q = norm(plain(m.group(1) or m.group(2)))
            if len(q.split()) >= 4 and not any(q in t for t in folded):
                miss += 1
        if miss:
            out.append("quote:%d" % miss)
    return " ".join(out)


COLS = ["reader", "list", "stage", "kind", "id", "date", "thread", "names", "docs", "part_of", "flags", "c"]


def write(name, rows, cols):
    os.makedirs(REF, exist_ok=True)
    p = os.path.join(REF, name)
    with open(p, "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(cols)
        for r in rows:
            w.writerow([str(r.get(c, "")).replace("\t", " ") for c in cols])
    return p


LINK = 0.45


def score(a, b):
    """How alike two entries of different runs are (STYLE 4); None where they cannot be one act."""
    if not (a["_docs"] & b["_docs"]):
        return None
    if not dupes.meets(a["_item"], b["_item"]) and not dupes.meets(b["_item"], a["_item"]):
        return None
    if a["reader"] == b["reader"] and a["id"] and a["id"] == b["id"]:
        return 2.0  # one run's entry before and after its audit
    na, nb = a["_item"]["names"], b["_item"]["names"]
    s = dupes.ratio(a["_item"], b["_item"])
    s += 0.3 * (a["date"] == b["date"])
    s += 0.2 * (len(na & nb) / len(na | nb) if na | nb else 0)
    s += 0.15 * bool(a["_item"]["threads"] & b["_item"]["threads"])
    s += 0.1 * (a["_docs"] == b["_docs"])
    return s


def groups(rows):
    """Candidate acts (STYLE 4): lists of add rows."""
    adds = [r for r in rows if r["kind"] == "add"]
    for r in adds:
        r["_item"] = dupes.item(r["_entry"])
        r["_docs"] = set(r["docs"].split())
    parent = list(range(len(adds)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    runs_of = [{(r["list"], r["reader"], r["stage"])} for r in adds]
    pairs = []
    for i, a in enumerate(adds):
        for j in range(i + 1, len(adds)):
            b = adds[j]
            if a["list"] != b["list"] or (a["reader"], a["stage"]) == (b["reader"], b["stage"]):
                continue
            sc = score(a, b)
            if sc is not None and sc >= LINK:
                pairs.append((-sc, i, j))
    for _, i, j in sorted(pairs):
        ri, rj = find(i), find(j)
        if ri == rj or runs_of[ri] & runs_of[rj]:
            continue
        parent[ri] = rj
        runs_of[rj] |= runs_of[ri]
    out = {}
    for i, a in enumerate(adds):
        out.setdefault(find(i), []).append(a)
    return sorted(out.values(), key=lambda g: (g[0]["list"], min(x["date"] for x in g), g[0]["id"] or ""))


def main(argv):
    what = argv[0] if argv else "pool"
    rows = pool_rows()
    for r in rows:
        r["flags"] = flags(r) if what in ("checks", "pool") else ""
    if what == "pool":
        print(write("pool.tsv", rows, COLS), len(rows), "ops")
    elif what == "checks":
        bad = [r for r in rows if r["flags"]]
        print(write("checks.tsv", bad, COLS), len(bad), "flagged of", sum(r["kind"] == "add" for r in rows), "adds")
    elif what == "groups":
        gs = groups(rows)
        out = []
        for n, g in enumerate(gs, 1):
            for r in g:
                out.append(dict(r, group=n, runs=len({(x["reader"], x["stage"]) for x in g})))
        print(write("groups.tsv", out, ["group", "runs"] + COLS), len(gs), "groups")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
