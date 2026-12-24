"""What git leaves open when the sessions' branches are joined, settled: run after `git merge BRANCH`, before the commit.

    python3 tools/settle_merge.py          then `git commit --no-edit`, `./bib conflicts`, `./bib check`

STYLE (keep it):
 1. A file of rows both sides added to (ROWS) keeps both sides' rows, a row once; a register of witnesses, an id once,
    and a row changed is put together from the whole rows of the three sides, never from git's lines (`rows_whole`:
    rows alike in their last lines were cut short by git's open places, Dec. 23, 2026); so a key of the registers of people, polities and provenance (KEYED). A file only the queue session edits (OURS) keeps our side. Any other file is named, not touched.
 2. One id given on the two branches to two events (an entry whose line is in conflict and has no base): both stand.
    Ours keeps the id; theirs takes the next number no id or alias has, and what their branch wrote to that id (links, `follows:`,
    witnesses, patches, notes) is changed with it. A flagged pair may still be one event: `./bib dupes` tells.
    A thread made on both is one thread, our row standing. Ours is the side main is on: its ids are published and
    never move, so a join that brings main into a branch without it is refused (`wrong_side`); it is made from main.
 3. An entry both sides changed (its conflict has a base) is left for a person.
"""
import glob
import os
import re
import subprocess
import sys
from collections import Counter

ROWS = ("inbox/new-entries.tsv", "rules/owner-words/", "sources/witnesses/",
        "sources/places.yaml", "notes/leads.md", "notes/press.md", "notes/procurement.md")
KEYED = ("sources/people.yaml", "sources/polities.yaml", "sources/provenance.yaml")
OURS = ("notes/threads.md", "work/", "notes/proposals/frus-survey.tsv")
MARK = re.compile(r"(?ms)^<<<<<<< [^\n]*\n(.*?)^=======\n(.*?)^>>>>>>> [^\n]*\n")
RID = re.compile(r"(?m)^(?:- |  )id: (\S+)")


def git(*a):
    return subprocess.run(["git", *a], capture_output=True, text=True).stdout


def both(f, s):
    """The text with every open place settled by keeping both sides (STYLE 1)."""
    def one(m):
        a, b = m[1], m[2]
        if f.startswith(OURS):
            return a
        if f.startswith("rules/"):
            return a.rstrip("\n") + "\n\n" + b.lstrip("\n")
        if f.startswith("sources/witnesses/") and "/by-work/" not in f:
            have = set(RID.findall(s[:m.start()] + a + s[m.end():]))
            parts = [p for p in re.split(r"(?m)^(?=- )", b) if p]
            return a + "".join(p for p in parts if not (RID.search(p) and RID.search(p)[1] in have))
        if f in KEYED:
            have = {x.split(": ")[0] for x in (s[:m.start()] + a + s[m.end():]).split("\n")}
            return a + "".join(x + "\n" for x in b.rstrip("\n").split("\n") if x and x.split(": ")[0] not in have)
        have = set(a.split("\n"))
        return a + "".join(x + "\n" for x in b.rstrip("\n").split("\n") if x not in have)
    return MARK.sub(one, s)


def fields(row):
    """[(field, its text)] of a register's row, in order: the id's line first."""
    out = []
    for x in row.rstrip("\n").split("\n"):
        m = re.match(r"(?:- |  )([a-z_]+):", x)
        if m:
            out.append([m[1], x + "\n"])
        elif out:
            out[-1][1] += x + "\n"
    return out


def rows_whole(merged, base, ours, theirs):
    """The merged register of witnesses with each row whole (STYLE 1): one side's row where only that side has it or
    changed it; where both did, ours, a field theirs alone changed taken from it, and a field either has kept."""
    def rows(s):
        ps = re.split(r"(?m)^(?=- )", s)                 # a row's `id` is not always its first field
        return ps[0], {RID.search(p)[1]: p.rstrip("\n") + "\n" for p in ps[1:]}
    head, m = rows(merged)
    b, o, t = (rows(x)[1] for x in (base, ours, theirs))
    for i in [*o, *t]:                                   # one git's lines lost altogether
        if i not in m and not (i in b and (i not in o or i not in t)):
            m[i] = ""
    out = []
    for i in m:
        if i not in o or i not in t:
            out.append(o.get(i) or t.get(i) or m[i])
        elif o[i] == t[i] or t[i] == b.get(i):
            out.append(o[i])
        elif o[i] == b.get(i):
            out.append(t[i])
        else:
            fb, ft = dict(fields(b.get(i, ""))), dict(fields(t[i]))
            fo = dict(fields(o[i]))
            for k, x in ft.items():
                if k not in fo and k not in fb or k in fo and fo[k] == fb.get(k):
                    fo[k] = x
            out.append("".join(x for k, x in fo.items() if not (k in fb and k not in ft and fo[k] == fb[k])))
    return head + "".join(out)


def block(s, i):
    m = re.search(r"(?ms)^  - id: " + re.escape(i) + r"\n.*?(?=^  - id: |^\S|\Z)", s)
    return m and m[0]


def twice_given(s):
    """The ids of a section file whose line is in conflict and has no base (STYLE 2)."""
    out = []
    for m in re.finditer(r"(?ms)^  - id: (\S+)\n.*?(?=^  - id: |^\S|\Z)", s):
        if re.search(r"(?m)^      - field: c\n(?:        .*\n)*?        base: null\n", m[0]):
            out.append(m[1])
    return out


def split_ids(theirs):
    files = sorted(glob.glob("lists/cal/*.yaml"))
    text = {f: open(f, encoding="utf-8").read() for f in files}
    ids = {i for s in text.values() for i in re.findall(r"(?m)^  - id: (\S+)", s)}
    ids |= {i for s in text.values() for a in re.findall(r"(?m)^    aliases: \[(.*)\]$", s) for i in a.split(", ")}
    ids |= {i for s in text.values() for a in re.findall(r"(?m)^    aliases:\n((?:      - .*\n)+)", s)
            for i in re.findall(r"- (\S+)", a)}
    new = {}
    for f, s in text.items():
        for i in twice_given(s):
            o, t = block(git("show", f"HEAD:{f}"), i), block(git("show", f"{theirs}:{f}"), i)
            if not o or not t:
                print("by hand:", i)
                continue
            if i.startswith("cal.thread."):
                s = s.replace(block(s, i), o)
                print("one thread, our row:", i)
                continue
            stem, n = re.sub(r"(?<=[a-z])-\d{1,2}$", "", i), 2
            while f"{stem}-{n}" in ids:
                n += 1
            new[i] = f"{stem}-{n}"
            ids.add(new[i])
            s = s.replace(block(s, i), o + t.replace("id: " + i, "id: " + new[i], 1))
            print(f"two events: {i}; theirs is now {new[i]}")
        if s != text[f]:
            with open(f, "w", encoding="utf-8") as fh:
                fh.write(s)
    if not new:
        return
    pat = re.compile("(?:" + "|".join(map(re.escape, new)) + r")(?![\w-])")
    named = git("grep", "-lE", "|".join(map(re.escape, new)), theirs, "--", "lists", "sources/witnesses", "notes",
                "inbox").split("\n")
    for f in filter(None, named):
        f = f.split(":", 1)[1]
        if not os.path.exists(f):
            continue
        had = Counter(git("show", f"HEAD:{f}").split("\n"))
        want = {x for x in git("show", f"{theirs}:{f}").split("\n")
                if not had[x] and pat.search(x) and not x.startswith("  - id: ")}
        with open(f, encoding="utf-8") as fh:
            lines = fh.read().split("\n")
        lines = [pat.sub(lambda m: new[m[0]], x) if x in want else x for x in lines]
        with open(f, "w", encoding="utf-8") as fh:
            fh.write("\n".join(lines))
        for x in want:
            print(f"  {f}: {x.strip()[:100]}")


def wrong_side(ours, theirs, main="origin/main"):
    """Theirs brings a main that ours lacks: ours would keep its ids and main's published ones would move."""
    def holds(c):
        return subprocess.run(["git", "merge-base", "--is-ancestor", main, c], capture_output=True).returncode == 0
    return bool(git("rev-parse", "-q", "--verify", main).strip()) and holds(theirs) and not holds(ours)


def main():
    theirs = git("rev-parse", "-q", "--verify", "MERGE_HEAD").strip()
    if not theirs:
        sys.exit("no merge is open")
    if wrong_side("HEAD", theirs):
        sys.exit("main is the side merged in, and its published ids would be renumbered (STYLE 2). Join from main:\n"
                 "  git merge --abort; git checkout --detach origin/main; git merge BRANCH; python3 tools/settle_merge.py")
    left = 0
    for f in filter(None, git("diff", "--name-only", "--diff-filter=U").split("\n")):
        if not f.startswith(ROWS + KEYED + OURS):
            print("by hand:", f)
            left = 1
            continue
        with open(f, encoding="utf-8") as fh:
            s = both(f, fh.read())
        if f.startswith("sources/witnesses/") and "/by-work/" not in f:
            s = rows_whole(s, *(git("show", f":{n}:{f}") for n in (1, 2, 3)))
        with open(f, "w", encoding="utf-8") as fh:
            fh.write(s)
        git("add", f)
    hand = [":!" + f for f in filter(None, git("diff", "--name-only", "--diff-filter=U").split("\n"))]
    split_ids(theirs)
    git("add", "-u", "--", "lists", "sources", "notes", "inbox", *hand)      # a file left by hand stays unmerged
    return left


if __name__ == "__main__":
    sys.exit(main())
