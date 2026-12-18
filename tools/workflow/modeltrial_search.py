"""STYLE: the model trials' search for what no arm entered (work/proposals/model-trials.md, section 4: "An Opus reader
also reads one document in five for acts that no arm entered, to estimate what all four missed").

    python3 tools/workflow/modeltrial_search.py draw      notes/model-trial/ref/search/drawn.tsv: the documents drawn
    python3 tools/workflow/modeltrial_search.py patch     notes/model-trial/ref/search/arms.yaml: the arms' entries
    python3 tools/workflow/modeltrial_search.py setup     the search reader's tree, the arms' entries merged into it
    python3 tools/workflow/modeltrial_search.py prompt    the search reader's whole prompt

1. The draw: of each list's documents (notes/frus-reading/1961-09-N.tsv, lists LISTS), one in five, by a hash of the
   document's key with the seed SEED, the same draw whatever else changes.
2. What the arms entered: every candidate act (notes/model-trial/ref/groups.tsv) a version of which cites a drawn
   document, once, in one version: an audit's where there is one (the reader's work as its audit left it), else the
   reader's. Its id is made new (the arms' ids clash), and links to entries not carried ([[id]], follows:, part_of)
   are taken out; nothing else is changed.
3. The tree: the trial's base commit (notes/model-trial/base.txt), the arms' entries merged into it by `./bib merge
   --auto` (each id claimed in the tree's ledger; a `name:` tag of a person an arm added to its own register, not in
   the base, taken off), every duplicate the merge flags kept (`./bib resolve ID --take keep`): which are the same act is for the
   judges, not the search. The drawn documents' rows go into notes/frus-reading/1961-09-search.tsv in the tree.
4. The reader gets the reader's brief of the base commit and an assignment in its fixed form (S12), as the arms'
   readers did; its model is the proposal's (Opus). What it adds is what no arm entered; it goes to the judges with
   the rest (`modeltrial.py save` is not used: the search is not an arm).
"""
import csv
import hashlib
import os
import re
import subprocess
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modeltrial as mt  # noqa: E402

SEED = 1961
LISTS = ["2", "5", "8"]
REF = os.path.join(mt.OUT, "ref")
OUT = os.path.join(REF, "search")
TREE = os.path.join(mt.TRIALS, "s-search")
NAME = "frus-1961-09-s"
KEY = re.compile(r"historicaldocuments/(frus[\w-]+/d\w+)")
LINK = re.compile(r"\[\[(cal\.[^\]]+)\]\]")


def doc_key(row):
    """A list row's document key, frus:<volume>/<doc>."""
    k = str(row.get("key") or "").strip()
    if k.startswith("frus:"):
        return k
    for v in row.values():
        m = KEY.search(str(v or ""))
        if m:
            return "frus:" + m.group(1)
    return None


def list_rows(lst):
    with open(mt.listfile(lst), newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def drawn(key):
    return int(hashlib.sha1(("%s %s" % (SEED, key)).encode()).hexdigest(), 16) % 5 == 0


def draw():
    out = []
    for lst in LISTS:
        for row in list_rows(lst):
            k = doc_key(row)
            if k and drawn(k):
                out.append((lst, k, row))
    return out


def saved_entry(reader, lst, stage, eid, cache={}):
    d = os.path.join(mt.OUT, reader, lst, stage)
    if d not in cache:
        cache[d] = {}
        for p in os.listdir(d):
            if p.endswith(".yaml"):
                with open(os.path.join(d, p)) as f:
                    for op in (yaml.safe_load(f) or {}).get("ops") or []:
                        if "add" in op:
                            e = op["add"]["entry"]
                            cache[d][e["id"]] = e
    return cache[d].get(eid)


def arms_entries(keys):
    with open(os.path.join(REF, "groups.tsv"), newline="") as f:
        rows = [r for r in csv.DictReader(f, delimiter="\t") if r["kind"] == "add"]
    groups = {}
    for r in rows:
        groups.setdefault(r["group"], []).append(r)
    out = []
    for g in sorted(groups, key=int):
        vs = groups[g]
        if not any(set(v["docs"].split()) & keys for v in vs):
            continue
        v = sorted(vs, key=lambda v: (v["stage"] == "reader", v["reader"], v["id"]))[0]
        e = saved_entry(v["reader"], v["list"], v["stage"], v["id"])
        if e:
            out.append((g, e))
    return out


def clean(e, n):
    e = {k: v for k, v in e.items() if k not in ("follows", "part_of", "conflict", "perhaps")}
    e["id"] = "cal.%s.%s-s%d" % (e["date"], e["thread"], n)
    for k in ("c", "n"):
        if e.get(k):
            e[k] = LINK.sub("another entry", e[k])
            e[k] = re.sub(r"\s*See another entry( \([^)]*\))?\.", "", e[k]).strip()
    return e


def cmd_patch():
    d = draw()
    keys = {k for _, k, _ in d}
    ents = arms_entries(keys)
    ops = [{"add": {"entry": clean(e, i + 1)}} for i, (g, e) in enumerate(ents)]
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "arms.yaml"), "w") as f:
        yaml.safe_dump({"patch": "modeltrial-arms", "by": "the model trial's arms (pooled, one version a candidate act)",
                        "ops": ops}, f, allow_unicode=True, sort_keys=False, width=1000)
    with open(os.path.join(OUT, "arms-key.tsv"), "w") as f:
        f.write("id\tgroup\n" + "".join("%s\t%s\n" % (op["add"]["entry"]["id"], g) for op, (g, _) in zip(ops, ents)))
    print(len(ops), "entries of", len(keys), "documents")


def cmd_draw():
    d = draw()
    os.makedirs(OUT, exist_ok=True)
    with open(os.path.join(OUT, "drawn.tsv"), "w") as f:
        f.write("list\tdoc\n" + "".join("%s\t%s\n" % (lst, k) for lst, k, _ in d))
    for lst in LISTS:
        n = len(list_rows(lst))
        print("list %s: %d of %d" % (lst, sum(x[0] == lst for x in d), n))


def run(*args, cwd=TREE):
    return subprocess.run(args, cwd=cwd, capture_output=True, text=True)


def cmd_setup():
    if os.path.exists(TREE):
        sys.exit("already there: %s" % TREE)
    d = draw()
    mt.git("worktree", "add", "--detach", TREE, mt.base())
    rows = [row for _, _, row in d]
    with open(os.path.join(TREE, "notes", "frus-reading", "1961-09-search.tsv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), delimiter="\t", lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    p = os.path.join(TREE, "inbox", "modeltrial-arms.yaml")
    with open(os.path.join(OUT, "arms.yaml")) as f:
        patch = yaml.safe_load(f)
    with open(os.path.join(TREE, "inbox", "new-entries.tsv"), "a") as f:  # the ledger: each id claimed
        for op in patch["ops"]:
            e = op["add"]["entry"]
            f.write("\t".join([str(e["date"]), e["thread"], e["id"], re.sub(r"\s+", " ", e.get("c", ""))[:70],
                               "modeltrial-arms"]) + "\n")
    for attempt in range(2):
        with open(p, "w") as f:
            yaml.safe_dump(patch, f, allow_unicode=True, sort_keys=False, width=1000)
        r = run("./bib", "merge", "--auto", p)
        if "refused" not in r.stdout:
            break
        # a person an arm added to its own register is not in the base: the tag goes, the name stays in c
        bad = set(re.findall(r"tag (name:\S+) names no person", r.stdout))
        for op in patch["ops"]:
            e = op["add"]["entry"]
            if e.get("tags"):
                e["tags"] = [t for t in e["tags"] if t not in bad]
    print("\n".join(x for x in r.stdout.splitlines() if "warn" not in x)[-1500:], r.stderr[-800:])
    if os.path.exists(p):
        os.remove(p)
    r = run("./bib", "conflicts")
    ids = sorted(set(re.findall(r"^(cal\.\S+)", r.stdout, re.M)))
    for i in ids:
        run("./bib", "resolve", i, "--take", "keep")
    r = run("./bib", "check")
    print(len(ids), "duplicates kept;", (r.stdout.strip().splitlines() or [""])[-1])
    run("git", "add", "-A")
    run("git", "-c", "user.name=trial", "-c", "user.email=trial@localhost", "commit", "-q", "-m", "the arms' entries")
    print(TREE)


def prompt():
    brief = mt.git("show", "%s:rules/briefs/reader.md" % mt.base())
    head, sep, _ = brief.rpartition("## Assignment")
    form = brief[len(head):].split("\n", 1)[0]
    n = len(draw())
    days = "; ".join(mt.span(lst)[1] for lst in LISTS)
    lrel = "notes/frus-reading/1961-09-search.tsv"
    a = "\n".join([
        "- Sources: the FRUS documents listed in `%s` (%d documents, of %s, 1961); the copy: "
        "`sources/frus-text/1961-09.json.xz`, each document whole with its source note and footnotes, cited by "
        "document number (no page offset)." % (lrel, n, days),
        "- Patch: `inbox/%s-%s.yaml`, in the tree `%s` (run every `./bib` command there, and write every file there); "
        "its `by:` line: \"Claude (reader, the FRUS documents of `%s`), %s\". Book-check file: "
        "`notes/book-checks/%s.md`." % (mt.DATE, NAME, TREE, lrel, mt.DATE, NAME),
        "- Others at work: none in this tree.",
    ])
    return head + form + "\n\n" + a + "\n"


def main(argv):
    cmd = argv[0] if argv else ""
    if cmd == "draw":
        cmd_draw()
    elif cmd == "patch":
        cmd_patch()
    elif cmd == "setup":
        cmd_setup()
    elif cmd == "prompt":
        sys.stdout.write(prompt())
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
