"""The readers' pinyin put back where tools/works/zh_cites.py replaced it with machine pinyin (the review of Dec. 17,
2026, of commit 11c4f641: "The owner asked for pinyin by script, not for readers' readings of names and places to be
overwritten"; C23 [748a], C13 [6b5b]).

    python3 -I tools/works/zh_pinyin_restore.py [--commit 11c4f641]           a dry run: each change
    python3 -I tools/works/zh_pinyin_restore.py --write                       the files rewritten in place

STYLE
1. Which entries: each calendar entry whose note the commit changed. Its note now may have changed since (a "Made
   public:" added after); a slot is put back only where its words are still the commit's.
2. What a reader wrote: in the note before the commit, the words in Latin letters directly before a run of characters
   (a title in quotation marks, "Guanyu Xiaoxihe gongshe ..." 《關於小溪河公社...》, or a name, Fan Zhizhong 范志中),
   keyed by the run's first eight characters (brackets and punctuation left out).
3. What the script wrote: the same in the note after it, before the same characters. Where the two differ only in
   spacing, capitals and the apostrophe (the syllables the same: "Guanyu xiaoxi He gongshe"), the reader's words are
   put back. In quotation marks, a reading that differs in a few letters is put back too (at least 0.75 alike, letters
   only: "Chuannong changjiao" for "chuan nongzhang jiao", "Anhui Boxian" for "Anhui haoxian"): the reader read the
   page. English words before the characters (a translation in the quote slot, nothing alike) are not pinyin, and are
   left (tools/works/zh_cites.py lost such translations in three entries; they were put back by hand on Dec. 17).
4. Only the `n:` line changes, its quoting kept (tools/works/newspaper_cites.py, emit). A second run changes nothing.
"""
import argparse
import difflib
import os
import re
import subprocess
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))

IDEO = r"\u3400-\u9fff\uf900-\ufaff"
CJK_RUN = re.compile(rf"[《〈「]?[{IDEO}][{IDEO}\u3000-\u303f\uff00-\uffef“”‘’·0-9]*")
LATIN = r"A-Za-zÀ-ɏüÜ'’\-"
QUOTED = re.compile(rf"\"([^\"\n]{{2,200}})\" (?=[《〈「]?[{IDEO}])")
WORDS = re.compile(rf"((?:[{LATIN}]+ )*[{LATIN}]+) (?=[《〈「]?[{IDEO}])")


def key(run):
    return "".join(re.findall(rf"[{IDEO}]", run))[:8]


def letters(s):
    return re.sub(r"[^a-zü]", "", s.lower())


def slots(n):
    """[(start, end, words, quoted, key)]: the Latin words directly before each run of characters (STYLE 2)."""
    out = []
    for rx, q in ((QUOTED, True), (WORDS, False)):
        for m in rx.finditer(n or ""):
            r = CJK_RUN.match(n, m.end())
            if r:
                out.append((m.start(1), m.end(1), m.group(1), q, key(r.group(0))))
    return out


def restore(old, new, then=None):
    """The new note with the reader's words put back (STYLE 3), and the list of (script's, reader's). `then`: the note
    as the commit left it; a slot whose words are no longer the commit's is left (STYLE 1)."""
    before, script = {}, None
    for s, e, w, q, k in slots(old):
        before.setdefault((k, q), w)
    if then is not None:
        script = {}
        for s, e, w, q, k in slots(then):
            script.setdefault((k, q), set()).add(w)
    edits, done = [], []
    for s, e, w, q, k in slots(new):
        r = before.get((k, q))
        if not r or r == w:
            continue
        if script is not None and not any(x == w or x.endswith(" " + w) or w.endswith(" " + x) or x.endswith(w)
                                          for x in script.get((k, q), ())):
            continue
        if not q:                     # a name before characters: the same syllables only, and only its last words
            lw, lr = w.split(), r.split()
            for i in range(1, len(lw) + 1):
                tail = " ".join(lw[-i:])
                for j in range(1, len(lr) + 1):
                    rt = " ".join(lr[-j:])
                    if letters(tail) == letters(rt) and tail != rt:
                        edits.append((e - len(tail), e, rt))
                        done.append((tail, rt))
                        break
                else:
                    continue
                break
            continue
        if letters(r) == letters(w) or difflib.SequenceMatcher(None, letters(r), letters(w)).ratio() >= 0.75:
            if not re.search(rf"[{IDEO}]", r):
                edits.append((s, e, r))
                done.append((w, r))
    seen = set()
    for s, e, r in sorted(edits, reverse=True):
        if any(not (e <= a or s >= b) for a, b in seen):
            continue
        seen.add((s, e))
        new = new[:s] + r + new[e:]
    return new, done


def n_lines(text):
    out, cur = {}, None
    for i, ln in enumerate(text.split("\n")):
        m = re.match(r"^  - id: (\S+)", ln)
        if m:
            cur = m.group(1)
        elif cur and ln.startswith("    n: "):
            out[cur] = (i, ln[len("    n: "):])
    return out


def run(root, commit, write):
    from newspaper_cites import emit
    git = ["git", "-C", root]
    files = subprocess.run(git + ["diff", "--name-only", commit + "^", commit, "--", "lists/cal"], check=True,
                           capture_output=True, text=True).stdout.split()
    total = 0
    for f in files:
        def show(rev):
            r = subprocess.run(git + ["show", f"{rev}:{f}"], capture_output=True, text=True)
            return r.stdout if r.returncode == 0 else ""
        old, then = n_lines(show(commit + "^")), n_lines(show(commit))
        path = os.path.join(root, f)
        if not os.path.exists(path):
            continue
        lines = open(path, encoding="utf-8").read().split("\n")
        now = n_lines("\n".join(lines))
        changed = False
        for i, (_, raw) in then.items():
            if i not in old or old[i][1] == raw or i not in now:
                continue
            j, cur_raw = now[i]
            a, b, cur = yaml.safe_load(old[i][1]), yaml.safe_load(raw), yaml.safe_load(cur_raw)
            if not isinstance(a, str) or not isinstance(b, str) or not isinstance(cur, str):
                continue
            nb, done = restore(a, cur, b)
            if not done:
                continue
            for w, r in done:
                print(f"{i}: {w!r} -> {r!r}")
            total += 1
            line = emit("    n: ", cur_raw, nb)
            assert yaml.safe_load(line[len("    n: "):]) == nb
            lines[j] = line
            changed = True
        if changed and write:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write("\n".join(lines))
    print(f"entries restored: {total}" + ("" if write else " (dry run: not written)"))
    return total


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--commit", default="11c4f641")
    ap.add_argument("--root", default=REPO)
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    run(os.path.abspath(a.root), a.commit, a.write)


if __name__ == "__main__":
    main()
