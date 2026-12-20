"""STYLE: Settle field conflicts that one merged patch left, where ours (the tree) and theirs (the patch) changed
different words of the same field since `base`: a three-way merge by words (git merge-file), written as the field.
A conflict whose changes touch the same words is left for the session. Run under the tree lock after
`./bib merge --auto`:   tools/withlock.sh python3 tools/threeway.py PATCHNAME [--dry]
Test: python3 tools/threeway.py --selftest"""
import os
import re
import subprocess
import sys
import tempfile
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def merge3(base, ours, theirs):
    """The words merged, or None where the two changed the same words."""
    with tempfile.TemporaryDirectory() as d:
        paths = []
        for nm, t in (("o", ours), ("b", base), ("t", theirs)):
            p = os.path.join(d, nm)
            with open(p, "w", encoding="utf-8") as f:
                f.write("\n".join(re.findall(r"\s+|[^\s]+", t)) + "\n")
            paths.append(p)
        r = subprocess.run(["git", "merge-file", "-p"] + paths, capture_output=True, text=True)
        if r.returncode != 0:
            return None
        return "".join(r.stdout.split("\n"))[:]


def _selftest():
    b = "A one. Names: X."
    o = "A one. Made public: Y. Names: X."
    t = "A one. Names: X, Z. Check: Z."
    assert merge3(b, o, t) == "A one. Made public: Y. Names: X, Z. Check: Z.", merge3(b, o, t)
    assert merge3("a b", "a c", "a d") is None
    print("ok")


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        _selftest()
        sys.exit(0)
    from tools.bib import store
    from tools.bib.merge import resolve
    name = sys.argv[1].removesuffix(".yaml").split("/")[-1]
    names = {name, re.sub(r"^\d{4}-\d{2}-\d{2}-", "", name)}
    dry = "--dry" in sys.argv
    series = store.Series()
    todo = []
    for lst in series.lists.values():
        for _s, e in lst.entries():
            for c in e.get("conflict") or []:
                if "field" in c and str(c.get("from", "")).removesuffix(".yaml") in names and all(
                        isinstance(c.get(k), str) for k in ("ours", "theirs", "base")):
                    todo.append((e["id"], c["field"]))
    done = left = 0
    for eid, field in todo:
        _l, _sec, cur = series.get(eid)
        c = next(x for x in cur["conflict"] if x.get("field") == field)
        m = merge3(c["base"], c["ours"], c["theirs"])
        if m is None:
            left += 1
            print("left", eid, field)
            continue
        if not dry:
            c["ours"] = m
            resolve(series, eid, "ours", field)
        done += 1
    print(f"{done} merged, {left} left")
