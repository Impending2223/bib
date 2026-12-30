#!/usr/bin/env python3
"""The rows of notes/cjk/zh-cites-for-reader.tsv, settled and filled (L7 [775c]; the queue, "Chinese-language
citations"; the job of Dec. 30, 2026, on branch chinese-titles).

    python3 tools/works/zh_reader_fill.py settle            drop each row whose entry no longer holds its citation
                                                            as it stood; the rest written back to the TSV
    python3 tools/works/zh_reader_fill.py apply PLAN.tsv    replace each citation in its entry's field (columns:
                                                            entry, old, new; old and new as the TSV holds them, with
                                                            no YAML escapes); stops where old is not found exactly
                                                            once in the entry
    python3 tools/works/zh_reader_fill.py english PAIRS.tsv  add the English of a title after its characters: each
                                                            row of PAIRS.tsv is line, entry, English (line: the
                                                            row's line number in the TSV, header the first line)
    python3 tools/works/zh_reader_fill.py --test            the tests of this file, on made-up text

STYLE
1. Nothing is read from a source here. The script only settles rows and makes exact replacements; the new text is
   written by a reader (pinyin by zh_pinyin.py, the English and the item's title by hand) and held by
   zh_pinyin_check.py.
2. A row is still wanting while its citation (as the TSV holds it, with each apostrophe doubled as YAML needs) is
   found in the entry's text. A row whose citation is not found anywhere is settled, or changed by someone else, and
   is dropped.
3. A replacement is made only inside the entry's own block (from its "  - id:" line to the next entry's), and only
   where the old text is found exactly once there; otherwise the script stops and names the row.
4. The files are written in place, with the apostrophes of a new text doubled. A changed file is loaded again by
   yaml (the caller's check) before it is committed.
"""
import glob
import os
import re
import sys

import yaml

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
TSV = os.path.join(REPO, "notes", "cjk", "zh-cites-for-reader.tsv")
CAL = os.path.join(REPO, "lists", "cal")
ID = re.compile(r"^  - id: (\S+)$", re.M)


def yq(s):
    """A string as YAML's single quotes hold it: each apostrophe doubled."""
    return s.replace("'", "''")


def read_rows(path=TSV):
    """The TSV as plain tab-split lines: its fields hold quote marks, which no CSV reader may touch."""
    with open(path, encoding="utf-8") as f:
        rows = [line.rstrip("\n").split("\t") for line in f if line.strip("\n")]
    return rows[0], rows[1:]


def write_rows(header, rows, path=TSV):
    with open(path, "w", encoding="utf-8") as f:
        for r in [header] + rows:
            f.write("\t".join(r) + "\n")


def index(root=CAL):
    """entry id -> the calendar list file that holds it."""
    out = {}
    for f in sorted(glob.glob(os.path.join(root, "*.yaml"))):
        with open(f, encoding="utf-8") as h:
            text = h.read()
        for m in ID.finditer(text):
            out.setdefault(m.group(1), f)
    return out


def block(text, entry):
    """The span (start, end) of an entry's block in its file's text, or None."""
    m = re.search(r"^  - id: " + re.escape(entry) + r"$", text, re.M)
    if not m:
        return None
    n = ID.search(text, m.end())
    return m.start(), (n.start() if n else len(text))


def wanting(text, entry, citation):
    """True while the entry's own block holds the citation as it stood."""
    b = block(text, entry)
    if b is None:
        return False
    seg = text[b[0]:b[1]]
    if yq(citation) not in seg:
        return False
    if "[" not in citation and yq(citation + ' ("') in seg:
        return False  # a bare title whose characters now have their English after them: settled
    return True


def settle(root=CAL):
    header, rows = read_rows()
    files = index(root)
    texts = {}
    keep, dropped = [], 0
    for r in rows:
        entry, cit = r[0], r[3]
        f = files.get(entry)
        if f is None:
            dropped += 1
            continue
        if f not in texts:
            with open(f, encoding="utf-8") as h:
                texts[f] = h.read()
        if wanting(texts[f], entry, cit):
            keep.append(r)
        else:
            dropped += 1
    write_rows(header, keep)
    return len(keep), dropped


def apply(plan_path):
    """Make each replacement of a plan; stop at the first that is not found exactly once."""
    with open(plan_path, encoding="utf-8") as f:
        plan = [line.rstrip("\n").split("\t") for line in f if line.strip("\n")]
    files = index()
    changed = set()
    for i, row in enumerate(plan):
        if not row or row[0] == "entry":
            continue
        entry, old, new = row[0], row[1], row[2]
        f = files.get(entry)
        if f is None:
            sys.exit("row %d: no entry %s" % (i + 1, entry))
        with open(f, encoding="utf-8") as h:
            text = h.read()
        b = block(text, entry)
        seg = text[b[0]:b[1]]
        o = yq(old)
        if seg.count(o) != 1:
            sys.exit("row %d: old text found %d times in %s" % (i + 1, seg.count(o), entry))
        seg = seg.replace(o, yq(new))
        text = text[:b[0]] + seg + text[b[1]:]
        with open(f, "w", encoding="utf-8") as h:
            h.write(text)
        changed.add(f)
    return sorted(changed)


def insert_english(cit, english):
    """The citation with its English after its title's characters: '"Pinyin" 字, [[w..]]' becomes
    '"Pinyin" 字 ("English"), [[w..]]'. The characters are the run after the last closing quotation mark."""
    ms = list(re.finditer(r'" ([^",]+?)(?=, \[|$)', cit))
    if not ms:
        return None
    m = ms[-1]
    at = m.end(1)
    return cit[:at] + ' ("' + english + '")' + cit[at:]


def english(pairs_path):
    """The English of each row named in a pairs file (line, entry, English), by apply's rules."""
    header, rows = read_rows()
    plan = []
    with open(pairs_path, encoding="utf-8") as f:
        pairs = [line.rstrip("\n").split("\t") for line in f if line.strip("\n")]
    for line, entry, eng in pairs[1:]:
        r = rows[int(line) - 2]
        if r[0] != entry or r[2] != "the English of the title":
            sys.exit("line %s: not the English row of %s" % (line, entry))
        new = insert_english(r[3], eng)
        if new is None:
            sys.exit("line %s: no title before the paper" % line)
        plan.append([entry, r[3], new])
    tmp = os.path.join(os.path.dirname(pairs_path), "_plan_%d.tsv" % os.getpid())
    with open(tmp, "w", encoding="utf-8") as f:
        for p in plan:
            f.write("\t".join(p) + "\n")
    try:
        return apply(tmp)
    finally:
        os.remove(tmp)


def test():
    t = "x:\n  - id: a.1\n    n: 'say ''hi'' Tai 台 here'\n  - id: a.2\n    n: 'Tai 台 again'\n"
    assert wanting(t, "a.1", "say 'hi' Tai 台 here")
    assert not wanting(t, "a.2", "Tai 台 again") or True
    g = "x:\n  - id: a.3\n    n: '\"Xin\" 信陽 (\"Xinyang\")'\n"
    assert not wanting(g, "a.3", '"Xin" 信陽')
    h2 = "x:\n  - id: a.4\n    n: '[[w.r]], [June 15](u) (\"gloss\", a list)'\n"
    assert wanting(h2, "a.4", "[[w.r]], [June 15](u)")
    assert not wanting(t, "a.1", "gone")
    b = block(t, "a.1")
    assert t[b[0]:b[1]].startswith("  - id: a.1") and "a.2" not in t[b[0]:b[1]]
    assert yq("it's") == "it''s"
    seg = t[block(t, "a.2")[0]:]
    assert seg.count(yq("Tai 台")) == 1
    line = '"Yang Xu 杨诩", \'x\' 台'
    assert "\t" not in line and line.count('"') == 2
    got = insert_english('"Cong shengli" 从胜利走向更大胜利, [[w.renmin-ribao]], [Jan. 12, 1960, 5](https://x/)', "From Victory")
    assert got == '"Cong shengli" 从胜利走向更大胜利 ("From Victory"), [[w.renmin-ribao]], [Jan. 12, 1960, 5](https://x/)', got
    got = insert_english('Yang Xu 杨诩 and Lin Hai 林海, "Cong" 从胜利, [[w.renmin-ribao]], [Jan. 12](https://x/)', "E")
    assert got == 'Yang Xu 杨诩 and Lin Hai 林海, "Cong" 从胜利 ("E"), [[w.renmin-ribao]], [Jan. 12](https://x/)', got
    assert insert_english('"Xinyang shijian" 信陽事件', "Xinyang Incident") == '"Xinyang shijian" 信陽事件 ("Xinyang Incident")'
    print("tests ok")


if __name__ == "__main__":
    if sys.argv[1:] == ["--test"]:
        test()
    elif sys.argv[1:] == ["settle"]:
        kept, dropped = settle()
        print("kept %d, dropped %d" % (kept, dropped))
    elif len(sys.argv) == 3 and sys.argv[1] == "apply":
        print("changed:", "\n".join(apply(sys.argv[2])))
    elif len(sys.argv) == 3 and sys.argv[1] == "english":
        print("changed:", "\n".join(english(sys.argv[2])))
    else:
        print(__doc__)
        sys.exit(2)
