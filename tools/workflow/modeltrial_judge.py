"""STYLE: the model trials' reference, third layer (work/proposals/model-trials.md, section 4): the questions the two
judges answer, blind, about the source. Reads notes/model-trial/ref/ (tools/workflow/modeltrial_ref.py); writes the
key under notes/model-trial/ref/judge/ and the judges' batches outside the repository, in /home/user/trials/judge/.

    python3 tools/workflow/modeltrial_judge.py items [LIST...]  the items, and the key (which run wrote what)
    python3 tools/workflow/modeltrial_judge.py batches [SIZE]   the judges' batch files (default 30 items a batch), for
                                                                the items no judge has answered, numbered on from the last
    python3 tools/workflow/modeltrial_judge.py check MODEL N    a judge's answers file for batch N: every item, valid
    python3 tools/workflow/modeltrial_judge.py prompt MODEL N   a judge's prompt for batch N
    python3 tools/workflow/modeltrial_judge.py doc KEY          a FRUS document whole, as the judges may read it
    python3 tools/workflow/modeltrial_judge.py compare          where the two judges agree and where they differ
    python3 tools/workflow/modeltrial_judge.py questionnaire    the owner's items (STYLE 7), in ref/judge/questionnaire.json
    python3 tools/workflow/modeltrial_judge.py owner FILE       the owner's answers (the page's db rows, JSON lines) to
                                                                ref/judge/answers-owner.tsv

1. A version is an entry as a run wrote it: its list, date, cited documents and line. The same version in a reader's
   patch and in its audit is one version (the audit left it as it was); the key keeps every run that wrote it.
2. A candidate act (a group of tools/workflow/modeltrial_ref.py) that every saved run of its list entered once, on
   the same day and citing the same documents, is settled without a judge, save one in five drawn by a hash of the
   group (seed SEED), the same draw however many lists are pooled. Every other group is judged: each of its versions
   is an `entry` item, and a group of two or more versions is also a `same` item.
3. What the judge sees: the passage (the document's head, its heading and dateline and the short lines before its
   text; its source note; and the paragraphs nearest the line; or the whole document when it is short), and the entry's facts: its date, place, the documents it cites, the names it tags and
   its line (`c`). Not its note, its id, its thread or the run that wrote it.
4. The questions, each with fixed answers:
   - entry/act: does the source record this act, event, condition, word or sign (C5)? yes, no, partly;
   - entry/date: does the source give this date for it (C6, C14)? yes, no, looser (the source dates it less
     closely), report (dated by the report, C6);
   - entry/facts: do the source's words support who acted and what the line says was done? yes, no, partly;
   (entry/one, "is the line one act (C7, C8)? yes, no", was asked of the judges of lists 2, 5 and 8; the owner
   dropped it from the set on Dec. 17, 2026, with the new C7 and C8 (rules/owner-words/2026-12.md). Its answers
   stay in the judges' files and are neither checked nor compared.)
   - same/same: which of the versions record the same act? the versions' letters, a bar between acts ("A C | B").
5. A group is named by its list and its least id, with ~2, ~3 ... where groups share one (runs reuse ids; the draw of
   point 2 goes by the name without it). An item's id is a hash of the versions it asks about, so items made again (another list added) keep their ids and
   the answers already given. The items are shuffled (seed SEED), so a group's items do not stand together.
6. compare: an answer of two judges that is the same stands; one that differs goes to the owner (the questionnaire).
7. questionnaire: about fifty items for the owner (proposal, section 4, "Fourth"): from each list, OWNER_DIFFER items
   drawn at random (seed SEED) from those the judges differ on in any question, and OWNER_AGREE from those they agree
   on in every question; and every entry item that cites no FRUS document (the judges had no passage for it), in
   place of a drawn one of its list. The owner sees what the judges saw, with neither judge's answers, and answers
   the same questions. Which pool an item came from is kept apart, in questionnaire-key.tsv. Drawn again
   (`questionnaire` when questionnaire-key.tsv exists), every item of the last draw still in its pool is kept, and
   each list is made up to its numbers from the rest, so that answers the owner has given stand.
"""
import csv
import glob
import hashlib
import json
import os
import random
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modeltrial_ref as ref  # noqa: E402
import modeltrial_marks as marks  # noqa: E402

JUDGE = os.path.join(ref.REF, "judge")
BATCHES = "/home/user/trials/judge"
SEED = 1961
SHORT_DOC = 2500
PASSAGES = 3
CLIP = 1500
HEAD = 200
SOURCE = re.compile(r"^\d+ Source: ")
OWNER_DIFFER = 10
OWNER_AGREE = 7
ANSWERS = {"act": ["yes", "no", "partly"], "date": ["yes", "no", "looser", "report"], "facts": ["yes", "no", "partly"]}
QUESTIONS = {
    "act": "Does the source record this act, event, condition, word or sign (C5)?",
    "date": "Does the source give this date for it (C6, C14)?",
    "facts": "Do the source's words support who acted and what the line says was done?",
    "same": "Which of the versions record the same act?",
}
VOL = re.compile(r"frus:frus(\d{4})-(\d\d)v(\d+)(?:p(\d+))?/d(\w+)")


def vkey(r):
    return (r["list"], r["date"], " ".join(sorted(r["docs"].split())), ref.norm(r["c"]))


def hid(prefix, *keys):
    """An item's id: a hash of what it asks about, the same whenever the items are made again."""
    return prefix + hashlib.sha1(repr(sorted(keys)).encode()).hexdigest()[:7]


def cite(key):
    m = VOL.match(key)
    if not m:
        return key
    y, z, v, p, d = m.groups()
    return "FRUS %s-%s, vol. %d%s, doc. %s" % (y, z, int(v), ", pt. %s" % p if p else "", d)


def words(s):
    return {w for w in ref.norm(s).split() if len(w) >= 4}


def head_and_source(ps):
    """The document's head (its heading, dateline and other short lines before the text) and its source note."""
    head = []
    for i, p in enumerate(ps[:5]):
        if i and len(p) > HEAD:
            break
        head.append(i)
    src = [i for i, p in enumerate(ps) if SOURCE.match(p)]
    return head, src[:1]


def passage(keys, line):
    """The head, the source note and the paragraphs nearest the line, for each document (STYLE 3)."""
    out = []
    want = words(line)
    for k in keys:
        ps = marks.passages(k)
        if not ps:
            continue
        if sum(len(p) for p in ps) <= SHORT_DOC:
            out.append((k, ps))
            continue
        head, src = head_and_source(ps)
        rest = [i for i in range(len(ps)) if i not in head and i not in src]
        ranked = sorted(rest, key=lambda i: (-len(words(ps[i]) & want), i))[:PASSAGES]
        keep = sorted(set(head) | set(src) | set(ranked))
        out.append((k, [ps[i][:CLIP] + (" [...]" if len(ps[i]) > CLIP else "") for i in keep]))
    return out


def facts(r):
    e = r["_entry"] or {}
    return {"date": r["date"], "when": str(e.get("when") or ""), "place": str(e.get("place") or e.get("where") or ""),
            "docs": r["docs"].split(), "names": [n[5:] for n in r["names"].split()], "line": r["c"]}


def build(lists=None):
    rows = [r for r in ref.pool_rows() if not lists or r["list"] in lists]
    gs = ref.groups(rows)
    stages = {}
    for r in rows:
        stages.setdefault(r["list"], set()).add((r["reader"], r["stage"]))
    items, key, taken = [], [], set()
    for g in gs:
        lst = g[0]["list"]
        versions = {}
        for r in g:
            versions.setdefault(vkey(r), []).append(r)
        runs = [(r["reader"], r["stage"]) for r in g]
        settled = (len(set(runs)) == len(runs) and set(runs) == stages[lst]
                   and len({(r["date"], " ".join(sorted(r["docs"].split()))) for r in g}) == 1)
        gid = "%s.%s" % (lst, min(r["id"] or "" for r in g))
        drawn = int(hashlib.sha1(("%s %s" % (SEED, gid)).encode()).hexdigest(), 16) % 5 == 0  # one in five
        n = 1
        while gid in taken:  # two groups can share their least id (runs reuse ids): the key keeps them apart
            n += 1
            gid = "%s.%s~%d" % (lst, min(r["id"] or "" for r in g), n)
        taken.add(gid)
        if settled and not drawn:
            key.append({"item": "", "group": gid, "kind": "settled", "letter": "",
                        "runs": " ".join("%s/%s:%s" % (r["reader"], r["stage"], r["id"]) for r in g)})
            continue
        vs = sorted(versions.values(), key=lambda v: (v[0]["date"], v[0]["c"]))
        letters = {}
        for n, v in enumerate(vs):
            r = v[0]
            iid = hid("E", vkey(r))
            letters[vkey(r)] = chr(65 + n) if n < 26 else "Z%d" % n
            items.append({"item": iid, "kind": "entry", "group": gid, "drawn": settled, "facts": facts(r),
                          "passage": passage(r["docs"].split(), r["c"])})
            key.append({"item": iid, "group": gid, "kind": "entry", "letter": letters[vkey(r)],
                        "runs": " ".join("%s/%s:%s" % (x["reader"], x["stage"], x["id"]) for x in v)})
        if len(vs) > 1:
            iid = hid("S", *[vkey(v[0]) for v in vs])
            docs = sorted({d for v in vs for d in v[0]["docs"].split()})
            items.append({"item": iid, "kind": "same", "group": gid, "drawn": settled,
                          "versions": [dict(facts(v[0]), letter=letters[vkey(v[0])]) for v in vs],
                          "passage": passage(docs, " ".join(v[0]["c"] for v in vs))})
            key.append({"item": iid, "group": gid, "kind": "same", "letter": " ".join(sorted(letters.values())),
                        "runs": ""})
    random.Random(SEED).shuffle(items)  # a group's items apart, in no run's order
    return items, key


def show_facts(f, letter=""):
    head = "%s) " % letter if letter else ""
    out = ["%sDate: %s%s" % (head, f["date"], " (when: %s)" % f["when"] if f["when"] else "")]
    if f["place"]:
        out.append("Place: %s" % f["place"])
    out.append("Cites: %s" % ("; ".join(cite(d) for d in f["docs"]) or "no FRUS document"))
    if f["names"]:
        out.append("Names: %s" % ", ".join(f["names"]))
    out.append("Line: %s" % f["line"])
    return "\n".join(("   " if letter and i else "") + s for i, s in enumerate(out))


def show(it):
    out = ["## %s" % it["item"], ""]
    for k, ps in it["passage"]:
        out.append("Source: %s (`%s`)" % (cite(k), k))
        out.extend("> " + p for p in ps)
        out.append("")
    if it["kind"] == "entry":
        out += ["The entry:", show_facts(it["facts"]), "",
                "Answer: act, date, facts."]
    else:
        out.append("The versions:")
        out += [show_facts(v, v["letter"]) for v in it["versions"]]
        out += ["", "Answer: same."]
    return "\n".join(out) + "\n"


def write_tsv(path, rows, cols):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(cols)
        for r in rows:
            w.writerow([str(r.get(c, "")).replace("\t", " ") for c in cols])


def rules_text(commit=None):
    """C5 to C9 of rules/content.md, at the base commit (the judges' rule, the same for both)."""
    if commit is None:
        with open(os.path.join(ref.OUT, "base.txt")) as f:
            commit = f.read().split()[0]
    txt = subprocess.run(["git", "-C", ref.ROOT, "show", "%s:rules/content.md" % commit], capture_output=True,
                         text=True, check=True).stdout
    m = re.search(r"\n(\*\*C5 \[.*?)\n\*\*C10 \[", txt, re.S)
    return m.group(1).strip()


PROMPT = """# Judge

You answer questions about historical sources for the calendar of the 1968 series, a calendar of dated acts and events of 1961-1974, kept in `/home/user/bib`. Each item shows a passage of a document of *Foreign Relations of the United States* (FRUS) and an entry, or several versions of an entry, that someone wrote from it. You judge what the source says, not how the entry is written: not its style, its length or its choice of words, except where a question asks.

## The rule the entries follow (rules C5 to C9 of `rules/content.md`)

{rules}

## The questions

For an item headed "Answer: act, date, facts":
- act: {act} Answer yes, no or partly (the source records part of what the line says happened).
- date: {date} Answer yes; no; looser (the source dates it less closely than the entry, a month for a day); or report (the source gives no day of its own and the entry takes the day of the report that tells it, as C6 directs).
- facts: {facts} Answer yes, no or partly (some of the line's actors or deeds are not in the source, or the source says otherwise).

For an item headed "Answer: same":
- same: {same} Give every version's letter once, with a bar between acts: "A B C" if all record one act, "A | B" if two, "A C | B" if A and C record one act and B another.

The passage is the document's heading and dateline, its source note, and the paragraphs nearest the entry, in the document's order; a short document is given whole. Where the passage is not enough to answer, read the whole document: `python3 tools/workflow/modeltrial_judge.py doc KEY`, run in `/home/user/bib`, where KEY is the document's key shown beside its source line. Read nothing else: no other file of the repository, no patch, no note, no other judge's answers.

## What you deliver

A file of answers, `{answers}`: a TSV with the header line `item	q	answer	note` and one line for each question of each item (three lines for an entry item, one for a same item). `answer` is one of the fixed answers; `note` is a few words where an answer needs them (what part, which date the source gives), or empty. Write it with a script or a heredoc, tabs between the columns. Then reply in one line: the number of items answered.

## The items

Batch file: `{batch}` ({n} items). Read it whole and answer every item.
"""


def prompt(model, n):
    batch = os.path.join(BATCHES, "batch-%02d.md" % n)
    with open(batch) as f:
        count = f.read().count("\n## ")
    return PROMPT.format(rules=rules_text(), answers=os.path.join(BATCHES, "answers-%s-%02d.tsv" % (model, n)),
                         batch=batch, n=count, **QUESTIONS)


def load_items():
    with open(os.path.join(JUDGE, "items.json")) as f:
        return json.load(f)


def partition(s):
    return sorted(sorted(x.split()) for x in str(s).upper().split("|") if x.split())


def answers(model):
    out = {}
    for p in sorted(glob.glob(os.path.join(BATCHES, "answers-%s-*.tsv" % model))):
        with open(p, newline="") as f:
            for r in csv.DictReader(f, delimiter="\t"):
                if r.get("item") and r.get("q"):
                    out[(r["item"].strip(), r["q"].strip())] = (str(r.get("answer") or "").strip().lower(),
                                                                str(r.get("note") or "").strip())
    return out


def batch_items(n):
    """The item ids of batch file N, in order."""
    with open(os.path.join(BATCHES, "batch-%02d.md" % n)) as f:
        return re.findall(r"^## (\S+)$", f.read(), re.M)


def check(model, n, items):
    """Faults in a judge's answers file for batch N: items or questions missing, answers not among the fixed ones."""
    by_id = {it["item"]: it for it in items}
    path = os.path.join(BATCHES, "answers-%s-%02d.tsv" % (model, n))
    if not os.path.exists(path):
        return ["no file " + path]
    got = {}
    with open(path, newline="") as f:
        for r in csv.DictReader(f, delimiter="\t"):
            got[(str(r.get("item") or "").strip(), str(r.get("q") or "").strip())] = str(r.get("answer") or "").strip()
    out = []
    for i in batch_items(n):
        it = by_id.get(i)
        if it is None:
            out.append("%s: not an item" % i)
            continue
        for q in (["same"] if it["kind"] == "same" else list(ANSWERS)):
            a = got.get((i, q))
            if a is None:
                out.append("%s %s: missing" % (i, q))
            elif q == "same":
                letters = sorted(x for part in partition(a) for x in part)
                if letters != sorted(v["letter"] for v in it["versions"]):
                    out.append("%s same: %r does not place each version once" % (i, a))
            elif a.lower() not in ANSWERS[q]:
                out.append("%s %s: %r is not a fixed answer" % (i, q, a))
    return out


def compare(a, b, items):
    """Rows of (item, q, sonnet, opus, agree); STYLE 5."""
    rows = []
    for it in items:
        qs = ["same"] if it["kind"] == "same" else list(ANSWERS)
        for q in qs:
            x, y = a.get((it["item"], q)), b.get((it["item"], q))
            xa, ya = (x or ("", ""))[0], (y or ("", ""))[0]
            if q == "same":
                agree = bool(xa) and partition(xa) == partition(ya)
            else:
                agree = bool(xa) and xa == ya and xa in ANSWERS[q]
            rows.append({"item": it["item"], "q": q, "sonnet": xa, "opus": ya, "agree": "yes" if agree else "no",
                         "sonnet_note": (x or ("", ""))[1], "opus_note": (y or ("", ""))[1],
                         "missing": " ".join(m for m, v in (("sonnet", x), ("opus", y)) if v is None)})
    return rows


def item_list(it):
    return it["group"].split(".")[0]


def questionnaire(items, rows, prior=()):
    """(chosen items, key rows); STYLE 7. prior: the key rows of the last draw."""
    seen, uniq = set(), []
    for it in items:
        if it["item"] not in seen:
            seen.add(it["item"])
            uniq.append(it)
    differ = {r["item"] for r in rows if r["agree"] != "yes"}
    rng = random.Random(SEED)
    chosen, key = [], []
    for lst in sorted({item_list(it) for it in uniq}):
        mine = [it for it in uniq if item_list(it) == lst]
        bare = [it for it in mine if it["kind"] == "entry" and not it["facts"]["docs"]]
        d = [it for it in mine if it["item"] in differ and it not in bare]
        a = [it for it in mine if it["item"] not in differ and it not in bare]
        nd = max(0, OWNER_DIFFER - len([it for it in bare if it["item"] in differ]))
        na = max(0, OWNER_AGREE - len([it for it in bare if it["item"] not in differ]))
        was = {k["item"]: k["pool"] for k in prior}
        kd = [it for it in d if was.get(it["item"]) == "judges differ"][:nd]
        ka = [it for it in a if was.get(it["item"]) == "judges agree"][:na]
        d = [it for it in d if it not in kd]
        a = [it for it in a if it not in ka]
        pick = ([(it, "no FRUS document") for it in bare]
                + [(it, "judges differ") for it in kd + rng.sample(d, min(nd - len(kd), len(d)))]
                + [(it, "judges agree") for it in ka + rng.sample(a, min(na - len(ka), len(a)))])
        for it, why in pick:
            chosen.append(it)
            key.append({"item": it["item"], "list": lst, "pool": why})
    order = list(range(len(chosen)))
    rng.shuffle(order)
    return [chosen[i] for i in order], [key[i] for i in order]


def owner_rows(lines):
    """The page's db rows (JSON lines of {id, data}) -> answers rows like a judge's: item, q, answer, note."""
    out = []
    for line in lines:
        line = line.strip()
        if not line.startswith("{"):
            continue
        d = json.loads(line)
        d = d.get("data", d)
        for q in list(ANSWERS) + ["same"]:
            if d.get(q):
                out.append({"item": d["item"], "q": q, "answer": str(d[q]).strip().lower() if q != "same" else
                            str(d[q]).strip().upper(), "note": str(d.get("note") or "").strip()})
    return out


def main(argv):
    what = argv[0] if argv else ""
    if what == "items":
        items, key = build(argv[1:] or None)
        os.makedirs(JUDGE, exist_ok=True)
        with open(os.path.join(JUDGE, "items.json"), "w") as f:
            json.dump(items, f, ensure_ascii=False, indent=1)
        write_tsv(os.path.join(JUDGE, "key.tsv"), key, ["item", "group", "kind", "letter", "runs"])
        print(len(items), "items:", sum(i["kind"] == "entry" for i in items), "entry,",
              sum(i["kind"] == "same" for i in items), "same;", sum(k["kind"] == "settled" for k in key),
              "groups settled without a judge")
    elif what == "batches":
        size = int(argv[1]) if len(argv) > 1 else 30
        os.makedirs(BATCHES, exist_ok=True)
        done = set()
        for m in ("sonnet", "opus"):
            done |= {i for i, _ in answers(m)}
        have = sorted(int(x) for x in re.findall(r"batch-(\d+)\.md", " ".join(os.listdir(BATCHES))))
        for n in have:
            done |= set(batch_items(n))  # a batch already written is a judge's to answer, not to deal again
        items = [it for it in load_items() if it["item"] not in done]
        first = (have[-1] if have else 0) + 1
        for n in range(0, len(items), size):
            with open(os.path.join(BATCHES, "batch-%02d.md" % (first + n // size)), "w") as f:
                f.write("# Items\n\n" + "\n".join(show(it) for it in items[n:n + size]))
        print((len(items) + size - 1) // size, "new batches in", BATCHES, "from", first)
    elif what == "prompt":
        print(prompt(argv[1], int(argv[2])))
    elif what == "check":
        faults = check(argv[1], int(argv[2]), load_items())
        print("\n".join(faults) if faults else "batch %s, %s: every item answered" % (argv[2], argv[1]))
        sys.exit(1 if faults else 0)
    elif what == "doc":
        for p in marks.passages(argv[1]):
            print(p + "\n")
    elif what == "compare":
        items = load_items()
        rows = compare(answers("sonnet"), answers("opus"), items)
        write_tsv(os.path.join(JUDGE, "compare.tsv"), rows,
                  ["item", "q", "sonnet", "opus", "agree", "missing", "sonnet_note", "opus_note"])
        print(len(rows), "answers;", sum(r["agree"] == "yes" for r in rows), "agree;",
              sum(bool(r["missing"]) for r in rows), "missing")
    elif what == "questionnaire":
        with open(os.path.join(JUDGE, "compare.tsv"), newline="") as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
        prior = []
        if os.path.exists(os.path.join(JUDGE, "questionnaire-key.tsv")):
            with open(os.path.join(JUDGE, "questionnaire-key.tsv"), newline="") as f:
                prior = list(csv.DictReader(f, delimiter="\t"))
        chosen, key = questionnaire(load_items(), rows, prior)
        with open(os.path.join(JUDGE, "questionnaire.json"), "w") as f:
            json.dump(chosen, f, ensure_ascii=False, indent=1)
        write_tsv(os.path.join(JUDGE, "questionnaire-key.tsv"), key, ["item", "list", "pool"])
        print(len(chosen), "items;", ", ".join("%s %d" % (p, sum(k["pool"] == p for k in key))
                                               for p in ("judges differ", "judges agree", "no FRUS document")))
    elif what == "owner":
        with open(argv[1]) as f:
            rows = owner_rows(f)
        write_tsv(os.path.join(JUDGE, "answers-owner.tsv"), rows, ["item", "q", "answer", "note"])
        print(len(rows), "answers;", len({r["item"] for r in rows}), "items")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main(sys.argv[1:])
