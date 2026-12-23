"""STYLE: the reread trial (notes/reread-trial/README.md): what arm b's reader of a list did, step by step, from its
transcript, to find where the reread begins (the steps found: notes/reread-trial/before.tsv).

    python3 tools/workflow/reread_steps.py steps LIST        arm b's reader step by step: replies, commands, snapshots
"""
import glob
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reread_trial as rt  # noqa: E402

LOGS = os.path.expanduser("~/.claude/projects/-home-user-bib/d3f0afe7-efb9-51f6-9beb-973d8e998710/subagents")


def steps(lst):
    """Every reply's words and commands, cut short, with the snapshots between them by time."""
    want = "list %s (third tree)" % lst
    path = [p for p in glob.glob(os.path.join(LOGS, "*.meta.json")) if want in open(p).read() and "Read FRUS" in open(p).read()][0]
    snaps = [(os.path.basename(p)[:-5], os.path.getsize(p)) for p in sorted(glob.glob(os.path.join(rt.TRIAL, "snapshots", "b", rt.src(lst) + "-sonnet", "*.yaml")))]
    rows = [(s, "SNAPSHOT %d bytes" % z) for s, z in snaps]
    with open(path.replace(".meta.json", ".jsonl"), encoding="utf-8") as f:
        for x in f:
            r = json.loads(x)
            if r.get("type") != "assistant":
                continue
            ts = r["timestamp"][:19].replace("-", "").replace(":", "") + "Z"
            for c in r["message"]["content"]:
                if c["type"] == "text":
                    rows.append((ts, "SAYS " + c["text"][:400].replace("\n", " ")))
                elif c["type"] == "thinking" and c.get("thinking"):
                    rows.append((ts, "THINKS " + c["thinking"][:400].replace("\n", " ")))
                elif c["type"] == "tool_use":
                    rows.append((ts, c["name"] + " " + json.dumps(c["input"], ensure_ascii=False)[:300]))
    for ts, w in sorted(rows, key=lambda x: x[0]):
        print(ts[9:15], w)


if __name__ == "__main__":
    globals()[{"steps": "steps"}[sys.argv[1]]](*sys.argv[2:])
