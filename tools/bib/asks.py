"""The owner's requests, each with "done? Y / N / part / other" and its proof (the owner, Jan. 1, 2027: "Surely this is
something you could force yourself to do mechanically? "Is this done? Y/N/other"").

    ./bib asks                 the requests not done, oldest first, and the counts
    ./bib asks new             a row, "N", for every request in rules/owner-words/ dated START or later that has none
    ./bib asks new --since 2026-12-23      the same from an earlier day (the backlog)
    ./bib asks set KEY Y|N|part|other [--test CMD] [--proof WORDS] [--who SESSION]
    ./bib asks test [KEY ...]  run the tests of the requests marked Y; exit 1 if one finds a case left

STYLE
1. work/asks.tsv: key, asked (the day), who, done, test, proof, words (the first WIDTH characters). The words in full are
   in rules/owner-words/, which is the record; this file only says what came of them. It sets no order: work/queue.md does.
2. A request is a quoted paragraph or a quoted bullet with the lines under it, up to the next bullet or blank quoted line; a
   quoted heading and a line of links alone are not one. Its key is the first five hex digits of the SHA-1 of its words,
   white space folded: it holds wherever a merge puts the section.
3. "Y" needs a proof a machine or a reader can check: a `test`, a shell command that prints the number of cases left (0), or
   the commit that did it in `proof`. Where the request names a kind of fault ("the citations to X"), it takes a test, so
   that what a script missed is counted. "part" and "other" say in `proof` what is left, or why it is not work (a
   question, answered; words on something else).
4. check() is called by ./bib rules: a request dated START or later with no row, a "Y" with no proof, a "part" or "other"
   with none, an unknown word, and a key twice are errors. So the owner's words cannot be committed without their rows, and
   a row cannot be called done on a say-so.
5. The file merges by union (.gitattributes): a key twice, from two branches, is settled by `./bib asks new`, which keeps
   the row that differs from a fresh one.
"""
import argparse
import concurrent.futures
import datetime
import glob
import hashlib
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
COLS = ["key", "asked", "who", "done", "test", "proof", "words"]
DONE = ("Y", "N", "part", "other")
START = "2027-01-01"
WIDTH = 160
MONTHS = {m: i + 1 for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split())}
HEAD = re.compile(r"^## ([A-Z][a-z]{2})[a-z]*\.? (\d{1,2}), (\d{4})")
LINKS = re.compile(r"^\s*(?:https?://\S+\s*)+$")


def _file():
    return os.path.join(ROOT, "work", "asks.tsv")


def key(words):
    return hashlib.sha1(" ".join(words.split()).encode("utf-8")).hexdigest()[:5]


def requests(text):
    """[(day, words)] of an owner-words file (STYLE 2)."""
    out, day, cur = [], None, []

    def close():
        words = " ".join(" ".join(cur).split())
        if day and words and not LINKS.match(words):
            out.append((day, words))
        cur.clear()

    for line in text.split("\n"):
        m = HEAD.match(line)
        if line.startswith("## "):
            close()
            day = f"{m[3]}-{MONTHS[m[1]]:02d}-{int(m[2]):02d}" if m else None
            continue
        if not line.startswith(">"):
            close()
            continue
        said = line[1:].strip()
        if not said or said.startswith("#"):
            close()
            continue
        if said.startswith("- "):
            close()
            said = said[2:]
        cur.append(said)
    close()
    return out


def asked(since=START):
    """{key: (day, words)} of every request of that day or later."""
    out = {}
    for path in sorted(glob.glob(os.path.join(ROOT, "rules", "owner-words", "*.md"))):
        with open(path, encoding="utf-8") as f:
            for day, words in requests(f.read()):
                if day >= since:
                    out.setdefault(key(words), (day, words))
    return out


def load():
    if not os.path.exists(_file()):
        return []
    with open(_file(), encoding="utf-8") as f:
        lines = [x for x in f.read().split("\n") if x]
    return [dict(zip(COLS, (x.split("\t") + [""] * len(COLS))[:len(COLS)])) for x in lines[1:]]


def save(rows):
    rows = sorted(rows, key=lambda r: r["asked"])
    with open(_file(), "w", encoding="utf-8") as f:
        f.write("\t".join(COLS) + "\n")
        for r in rows:
            f.write("\t".join(" ".join(r[c].split()) for c in COLS) + "\n")


def faults(rows, want):
    out, seen = [], set()
    for r in rows:
        k = r["key"]
        if k in seen:
            out.append(f"{k}: twice; run ./bib asks new")
        seen.add(k)
        if r["done"] not in DONE:
            out.append(f"{k}: done is {r['done']!r}, not one of {', '.join(DONE)}")
        elif r["done"] == "Y" and not r["test"] and not re.search(r"\b[0-9a-f]{7,40}\b", r["proof"]):
            out.append(f"{k}: Y with no test and no commit: {r['words'][:70]}")
        elif r["done"] in ("part", "other") and not r["proof"]:
            out.append(f"{k}: {r['done']} that does not say what is left, or why: {r['words'][:60]}")
    for k, (day, words) in want.items():
        if k not in seen:
            out.append(f"{k}: the owner's request of {day} has no row; run ./bib asks new: {words[:70]}")
    return out


def check():
    return [f"work/asks.tsv: {x}" for x in faults(load(), asked())]


def new(since=START):
    rows, kept = load(), {}
    for r in rows:
        if r["key"] not in kept or kept[r["key"]]["done"] == "N":
            kept[r["key"]] = r
    n = 0
    for k, (day, words) in asked(since).items():
        if k not in kept:
            kept[k] = dict(key=k, asked=day, who="", done="N", test="", proof="", words=words[:WIDTH])
            n += 1
    save(list(kept.values()))
    return n


def run_test(r):
    p = subprocess.run(r["test"], shell=True, cwd=ROOT, capture_output=True, text=True, timeout=300)
    return r, p.stdout.strip() or (p.stderr.strip()[-200:] or "nothing printed")


def test(keys=()):
    rows = [r for r in load() if r["test"] and (r["key"] in keys if keys else r["done"] == "Y")]
    bad = 0
    with concurrent.futures.ThreadPoolExecutor(4) as pool:
        for r, got in pool.map(run_test, rows):
            if got != "0":
                bad += 1
                print(f"{r['key']}  left: {got}  {r['words'][:90]}")
    print(f"{len(rows)} tests, {bad} with cases left")
    return 1 if bad else 0


def listing():
    rows = load()
    for r in rows:
        if r["done"] in ("N", "part"):
            print(f"{r['key']}  {r['asked']}  {r['done']:<4}  {r['who'] or '-'}  {r['words'][:100]}"
                  + (f"  [{r['proof']}]" if r["proof"] else ""))
    print(", ".join(f"{d} {sum(r['done'] == d for r in rows)}" for d in DONE))
    return 0


def set_row(k, done, **given):
    rows = load()
    hit = [r for r in rows if r["key"] == k]
    if not hit:
        print(f"no request {k}")
        return 1
    hit[0].update({"done": done}, **{c: v for c, v in given.items() if v is not None})
    bad = [x for x in faults(hit, {})]
    if bad:
        print("\n".join(bad))
        return 1
    save(rows)
    return 0


def main(argv):
    ap = argparse.ArgumentParser(prog="./bib asks", description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd")
    x = sub.add_parser("new")
    x.add_argument("--since", default=START, type=lambda s: datetime.date.fromisoformat(s).isoformat())
    x = sub.add_parser("set")
    x.add_argument("key")
    x.add_argument("done", choices=DONE)
    for c in ("test", "proof", "who"):
        x.add_argument("--" + c)
    x = sub.add_parser("test")
    x.add_argument("keys", nargs="*")
    a = ap.parse_args(argv)
    if a.cmd == "new":
        print(f"{new(a.since)} rows added")
        return 0
    if a.cmd == "set":
        return set_row(a.key, a.done, test=a.test, proof=a.proof, who=a.who)
    if a.cmd == "test":
        return test(a.keys)
    return listing()


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
