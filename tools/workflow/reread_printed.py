"""The reread trial: how much of each document's text was printed to a Sonnet reader before and after its drafts were written.

    python3 tools/workflow/reread_printed.py

A document's text is cut into pieces of 60 letters and figures; a piece is seen when a tool's reply holds it.
"""
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reread_ref as ref  # noqa: E402
import reread_score as rs  # noqa: E402


def flat(s):
    return re.sub(r"[^a-z0-9]", "", s.lower())


def main():
    with open(os.path.join(ref.OUT, "..", "before.tsv")) as f:
        step = {x.split("\t")[0]: x.split("\t")[1] for x in f}
    for lst in ref.LISTS:
        docs = {}
        for k, text in ref.docs(lst):
            t = flat(text.split("\n", 2)[-1])
            docs[k] = [t[i:i + 60] for i in range(0, max(1, len(t) - 60), 60)]
        for p in glob.glob(os.path.join(rs.LOGS, "agent-*.meta.json")):
            with open(p) as f:
                arm, l2, kind = rs.role(json.load(f)["description"])
            if l2 != lst or kind != "sonnet":
                continue
            replies, writes = [], []
            with open(p.replace(".meta.json", ".jsonl"), encoding="utf-8") as f:
                for x in f:
                    r = json.loads(x)
                    c = (r.get("message") or {}).get("content")
                    for b in c if isinstance(c, list) else []:
                        if b.get("type") == "tool_result":
                            c2 = b.get("content")
                            s = c2 if isinstance(c2, str) else " ".join(y.get("text", "") for y in c2 or [])
                            replies.append((r["timestamp"][11:19], flat(re.sub(r"(?m)^\s*\d+\t", "", s))))
            last = max((t for t, s in replies if any(q in s for d in docs.values() for q in d)), default="")
            # the first reading ends when nine documents in ten have been at least half printed
            half = sorted(next((t for t, s in _cum(replies, d)), "99") for d in docs.values())
            end = half[int(.9 * (len(half) - 1))]
            cut = step[lst] if arm == "b" else end
            after = [s for t, s in replies if t > cut]
            got = {k: sum(any(q in s for s in after) for q in d) / len(d) for k, d in docs.items()}
            print("list %s arm %s: %d docs; first reading done %s; counted from %s; last source text %s; printed again whole (>=90%%) %d, half or more %d, some %d, none %d; share of all text %.0f%%" % (
                lst, arm, len(docs), end, cut, last, sum(v >= .9 for v in got.values()), sum(v >= .5 for v in got.values()),
                sum(0 < v < .5 for v in got.values()), sum(v == 0 for v in got.values()),
                100 * sum(got[k] * len(docs[k]) for k in docs) / sum(map(len, docs.values()))))


def _cum(replies, d):
    seen = set()
    for t, s in replies:
        seen |= {i for i, q in enumerate(d) if q in s}
        if len(seen) >= len(d) / 2:
            yield t, s
            return


if __name__ == "__main__":
    main()
