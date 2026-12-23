"""STYLE: the reread trial's reference (notes/reread-trial/README.md, "The reference"): the acts of the lists'
documents, listed by an Opus reader who sees no arm's work. Writes under JUDGE, outside the repository, and
notes/reread-trial/ref/.

    python3 tools/workflow/reread_ref.py batches      JUDGE/ref/batch-NN.txt: the documents, about SIZE characters a batch
    python3 tools/workflow/reread_ref.py prompt NN    the reference reader's prompt, in JUDGE/ref/prompt-NN.md
    python3 tools/workflow/reread_ref.py check NN     its answer: every document of the batch, every line well formed
    python3 tools/workflow/reread_ref.py gather       every answer to notes/reread-trial/ref/acts.jsonl, the acts numbered

A line of an answer is one act: {"doc", "day", "who", "act", "points": [...]}; a document with none has one line with
"none": why. The points are the act's substance (C9), each in a few words.
"""
import collections
import glob
import json
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
JUDGE = os.environ.get("REREAD_JUDGE", "/home/user/judge")
TEXTS = "/home/user/readings/r1/texts/1963-05-%s.txt"
OUT = os.path.join(ROOT, "notes", "reread-trial", "ref")
LISTS = ["1", "2", "4", "5", "6", "7"]
SIZE = 52000
RULES = ["C1", "C3", "C5", "C6", "C7", "C8", "C9", "C10"]

PROMPT = """You list what a set of documents records, for a reference that other work will be measured against. Work only with the files named here; do not look in any repository.

Read two files whole:
1. {rules}: the rules that say what a unit is, how fine a unit is, and what is not told. They are the standard.
2. {batch}: the documents, each with its source note and footnotes. Each begins at a line of "=" with its key.

For each document, list every unit (C5, C7) that it dates within the span, however loosely: the document's own act (the paper, the meeting, the telegram's message), every separate act or word its text reports that has its own actor and day, and those its source note, footnotes or editorial note tell. Leave out only what C10 leaves out. Where C8 joins matter to the sitting or record (a speaker's views, a position, a sub-point), it is not a unit of its own: put it among that unit's points. Where C8 allows either way, list it as a unit of its own if it has its own actor, substance and day. One unit told by two documents of your file is listed once, under the document that tells it best.

For each unit give its points: the substance a line of the calendar should carry by C9 (what was proposed, argued, asked, refused or decided, and the figures that matter). Each point is one thing, in a few words, checkable against a line. Give the points a line of about 100 words would hold for a rich record (up to about ten, the chief ones first), and one or two for a bare act. The handling of the paper (its number, classification, drafting, transmission) is never a point. Do not repeat the actor, the day or the bare fact of the act as a point.

Write your answer with the Write tool to {out}, one JSON object a line, in the order of the documents:
{{"doc": "frus:frus1961-63v03/d102", "day": "1963-05-01", "who": "Phillips", "act": "to Brent: an evaluation of the hamlet program", "points": ["real progress in many provinces", "..."]}}
"day" is YYYY-MM-DD, or YYYY-MM or YYYY for a loose date, or "by YYYY-MM-DD" where only the report's day dates it. A document with no unit has one line: {{"doc": "...", "none": "why"}}.

Work from your own reading, document by document; no script may choose or word the units. Then answer in one line with the number of units.
"""


def docs(lst):
    """[(key, text)] of a list, in its order."""
    with open(TEXTS % lst, encoding="utf-8") as f:
        parts = [p for p in f.read().split("=" * 100 + "\n") if p.strip()]
    return [(p.split(" | ", 1)[0].strip(), p.strip()) for p in parts]


def rules_file():
    path = os.path.join(JUDGE, "rules.md")
    os.makedirs(JUDGE, exist_ok=True)
    with open(os.path.join(ROOT, "rules", "content.md"), encoding="utf-8") as f:
        text = f.read()
    out = []
    for r in RULES:
        m = re.search(r"^\*\*%s \[.*?(?=^\*\*C\d+ \[|^## )" % r, text, re.M | re.S)
        out.append(m.group(0).strip())
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n\n".join(out) + "\n")
    return path


def batches():
    rules_file()
    os.makedirs(os.path.join(JUDGE, "ref"), exist_ok=True)
    n = 0
    for lst in LISTS:
        ds = docs(lst)
        total = sum(len(t) for _, t in ds)
        k = max(1, round(total / SIZE))
        cur, done, made = [], 0, 0
        for i, (key, t) in enumerate(ds):
            cur.append(t)
            done += len(t)
            if i == len(ds) - 1 or (made < k - 1 and done >= total * (made + 1) / k):
                n, made = n + 1, made + 1
                with open(batch(n), "w", encoding="utf-8") as f:
                    f.write("\n\n".join("=" * 100 + "\n" + t for t in cur) + "\n")
                print("%02d list %s: %d documents, %d characters" % (n, lst, len(cur), sum(map(len, cur))))
                cur = []


def batch(n):
    return os.path.join(JUDGE, "ref", "batch-%02d.txt" % int(n))


def answer(n):
    return os.path.join(JUDGE, "ref", "acts-%02d.jsonl" % int(n))


def prompt(n):
    p = os.path.join(JUDGE, "ref", "prompt-%02d.md" % int(n))
    with open(p, "w") as f:
        f.write(PROMPT.format(rules=os.path.join(JUDGE, "rules.md"), batch=batch(n), out=answer(n)))
    print(p)


def keys(n):
    with open(batch(n), encoding="utf-8") as f:
        return re.findall(r"^={100}\n(\S+) \|", f.read(), re.M)


def rows(n):
    with open(answer(n), encoding="utf-8") as f:
        return [json.loads(x) for x in f if x.strip()]


def check(n):
    want, got, bad = keys(n), rows(n), []
    for i, r in enumerate(got, 1):
        if r.get("doc") not in want:
            bad.append("line %d: no such document: %s" % (i, r.get("doc")))
        if "none" not in r and not (r.get("who") and r.get("act") and isinstance(r.get("points"), list) and r["points"]
                                    and re.match(r"(by )?\d{4}(-\d\d){0,2}$", str(r.get("day")))):
            bad.append("line %d: a field missing or malformed" % i)
    bad += ["no line for %s" % k for k in want if k not in {r.get("doc") for r in got}]
    acts = [r for r in got if "none" not in r]
    print("%s: %d documents, %d acts, %d points, %d faults" % (n, len(want), len(acts), sum(len(r.get("points") or []) for r in acts), len(bad)))
    for b in bad:
        print("  " + b)


def gather():
    os.makedirs(OUT, exist_ok=True)
    where = {k: lst for lst in LISTS for k, _ in docs(lst)}
    seen = collections.Counter()
    with open(os.path.join(OUT, "acts.jsonl"), "w", encoding="utf-8") as f:
        for n in range(1, len(glob.glob(os.path.join(JUDGE, "ref", "batch-*.txt"))) + 1):
            for r in rows(n):
                if "none" in r:
                    continue
                seen[r["doc"]] += 1
                r = dict(id="%s#%d" % (r["doc"][5:], seen[r["doc"]]), list=where[r["doc"]], **r)
                f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(sum(seen.values()), "acts on", len(seen), "documents")


if __name__ == "__main__":
    globals()[{"batches": "batches", "prompt": "prompt", "check": "check", "gather": "gather"}[sys.argv[1]]](*sys.argv[2:])
