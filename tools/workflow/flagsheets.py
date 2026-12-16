"""STYLE: sheets of a merge's duplicate flags, for a job that reads each flagged pair and says whether it is one act
(the Haiku test: the owner, Dec. 16, 2026, "run the Haiku test"; notes/workflow-trial.md). Reads only.

    python3 tools/workflow/flagsheets.py REV OUTDIR PARTS FLAGFILE...

1. The flags: `./bib conflicts` output saved after each merge (notes/workflow-trial/merge-flags-*.txt; read by
   tools/workflow/flags.py, parse): a flagged entry and the entries it may duplicate.
2. The entries are read as they stood at the commit REV (`git show REV:lists/cal/...`), so that what was changed
   since (an entry folded into another, a note joined) does not show the answer.
3. A flag on a sheet: a line "## FLAG n", the flagged entry on a line "A", each entry it may duplicate on a line
   "B1", "B2" ...; each line: id, thread (with `also:` after "+"), when, the whole `c`, and the first 300 characters
   of `n` after "source:". Tab-separated.
4. The flags are cut into PARTS sheets of near-equal length, in the order of the files and of the flags in them:
   OUTDIR/part-<k>.txt.
"""
import os
import subprocess
import sys

import yaml

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bib import store  # noqa: E402
import flags  # noqa: E402

Loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


def entries_at(rev):
    """{id: entry} of every calendar file at the commit."""
    names = subprocess.run(["git", "-C", store.ROOT, "ls-tree", "--name-only", rev, "lists/cal/"],
                           capture_output=True, text=True, check=True).stdout.split()
    out = {}
    for name in names:
        if not name.endswith(".yaml"):
            continue
        text = subprocess.run(["git", "-C", store.ROOT, "show", f"{rev}:{name}"],
                              capture_output=True, text=True, check=True).stdout
        for e in (yaml.load(text, Loader=Loader) or {}).get("entries") or []:
            if isinstance(e, dict) and e.get("id"):
                out[e["id"]] = e
    return out


def line(tag, e):
    th = str(e.get("thread") or "")
    if e.get("also"):
        th += "+" + ",".join(str(a) for a in e["also"])
    c = " ".join(str(e.get("c") or "").split())
    n = " ".join(str(e.get("n") or "").split())[:300]
    return f"{tag}\t{e['id']}\t{th}\t{e.get('when', '')}\t{c}\tsource: {n}"


def blocks(flaglist, ents):
    """The text of each flag (STYLE 3), numbered from 1; a flag whose entries are not all found is left out."""
    out = []
    for fid, others in flaglist:
        if fid not in ents or any(o not in ents for o in others):
            continue
        rows = [f"## FLAG {len(out) + 1}", line("A", ents[fid])]
        rows += [line(f"B{i}", ents[o]) for i, o in enumerate(others, 1)]
        out.append("\n".join(rows))
    return out


def cut(texts, parts):
    """STYLE 4: consecutive runs of near-equal length."""
    total = sum(len(t) for t in texts)
    out, cur, acc = [], [], 0
    for t in texts:
        cur.append(t)
        acc += len(t)
        if acc >= total * (len(out) + 1) / parts and len(out) < parts - 1:
            out.append(cur)
            cur = []
    out.append(cur)
    return [p for p in out if p]


def main(argv):
    if len(argv) < 4:
        print(__doc__)
        return 2
    rev, outdir, parts, files = argv[0], argv[1], int(argv[2]), argv[3:]
    flaglist = []
    for f in files:
        with open(f, encoding="utf-8") as fh:
            flaglist += list(flags.parse(fh.read()).items())
    ents = entries_at(rev)
    texts = blocks(flaglist, ents)
    os.makedirs(outdir, exist_ok=True)
    for k, part in enumerate(cut(texts, parts), 1):
        with open(os.path.join(outdir, f"part-{k}.txt"), "w", encoding="utf-8") as fh:
            fh.write("\n\n".join(part) + "\n")
        first, last = part[0].split("\n")[0], part[-1].split("\n")[0]
        print(f"part-{k}: {len(part)} flags ({first[3:]} to {last[3:]}), {sum(len(t) for t in part)} characters")
    print(f"{len(texts)} of {len(flaglist)} flags written")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
