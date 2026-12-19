"""The end-to-end test (tools/workflow/modeltrial.py, point 11): for each merge, the acts its sources had that the
merged patch has not, and how many of those still have a source's id in the merged patch (kept as an alias by
`./bib combine`, or linked): an act folded into another entry's line, which the pooled scoring cannot count as found.

    python3 tools/workflow/modeltrial_folds.py
"""
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modeltrial_score as S  # noqa: E402

MERGES = (("mg", ("sm1/reader", "hm1/reader")), ("ma", ("so/audit-opus",)), ("mo", ("sm1/reader", "hm1/reader")),
          ("m3", ("sm1/reader", "hm1/reader", "hl/reader")))


def main():
    versions, same, _, _, _ = S.load()
    real = {}
    for g, part in S.acts(versions, same).items():
        for n, letters in enumerate(part):
            vs = [versions[(g, x)] for x in letters]
            if any(v["ans"].get("act") in ("yes", "partly", "") for v in vs):
                real[(g, n)] = (g.split(".")[0], vs)
    for m, srcs in MERGES:
        for lst in "258":
            ps = glob.glob(os.path.join(S.ref.ROOT, "notes", "model-trial", m, lst, "reader",
                                        "*-frus-1961-09-%s-*.yaml" % lst))
            if not ps:
                continue
            with open(ps[0]) as f:
                text = f.read()
            lost = folded = 0
            for l, vs in real.values():
                if l != lst:
                    continue
                runs = [r.split(":", 1) for v in vs for r in v["runs"]]
                had = [eid for run, eid in runs if run in srcs]
                if had and not any(run == m + "/reader" for run, _ in runs):
                    lost += 1
                    if any(re.search(r"(?<![\w.-])%s(?![\w-])" % re.escape(e), text) for e in had):
                        folded += 1
            print("%s, list %s: acts the sources had and the merge has not: %d; of them, a source's id still in the "
                  "merged patch: %d" % (m, lst, lost, folded))


if __name__ == "__main__":
    main()
