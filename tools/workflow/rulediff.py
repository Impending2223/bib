"""Show a proposed change to the rules as a readable diff, in Markdown that wraps (no code blocks).

    python3 tools/workflow/rulediff.py OLD_ROOT NEW_ROOT PATH [PATH...] > preview.md

Each PATH (e.g. rules/content.md) is read under OLD_ROOT and under NEW_ROOT. A rule is one long paragraph, so each
changed paragraph is cut at its sentences and compared sentence by sentence. Each sentence is printed as a paragraph of
its own: one taken out as "*Out:* ~~...~~", one put in as "*In:* ...", one that stands as it is, for context, plain; "…"
marks the parts of the paragraph left out. Headings name the file, then the rule (C1 [c6d6], its title) or the list
item and the section it sits in.

STYLE 1 (Dec. 17, 2026): written for the owner, who asked that the diffs wrap ("I hate horizontal scrolling").
"""
import difflib
import os
import re
import sys

RULE = re.compile(r"\*\*(C\d+ \[\w+\])\. ([^*]+?)\.?\*\*")
ITEM = re.compile(r"- \*([^*]+)\*|(\d+)\. ")


def sentences(par):
    """A paragraph -> its sentences. A rule's number and key, and a list item's number, stay with what follows them."""
    parts = [x for x in re.split(r'(?<=[.:?)"])\s+(?=[A-Z*"(`])', par) if x]
    out = []
    for x in parts:
        if out and (re.fullmatch(r"(- )?\d+\.", out[-1]) or out[-1].endswith("].")):
            out[-1] += " " + x
        else:
            out.append(x)
    return out


def label(lines, k):
    """The heading for the changed paragraph at index k of lines (the old file's, or the new file's)."""
    line = lines[k]
    m = RULE.match(line)
    if m:
        return f"{m.group(1)}, {m.group(2)}"
    rule = section = None
    for j in range(k - 1, -1, -1):
        if rule is None and RULE.match(lines[j]):
            r = RULE.match(lines[j])
            rule = f"{r.group(1)}, {r.group(2)}"
        if section is None and lines[j].startswith("## "):
            section = lines[j][3:].strip()
        if rule and section:
            break
    m = ITEM.match(line)
    item = (m.group(1) or m.group(2)) if m else line[:40]
    where = rule or section
    return f"{where}: {item}" if where else item


def clauses(old, new):
    """Sentences replaced by others -> the change clause by clause (cut after each semicolon), so that a change to one
    clause of a long sentence shows as that clause; the clauses that stand are printed plain."""
    cut = lambda xs: [c for x in xs for c in re.split(r"(?<=;)\s+", x)]
    a, b, out = cut(old), cut(new), []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(a=a, b=b, autojunk=False).get_opcodes():
        if tag == "equal":
            out += a[i1:i2]
        else:
            out += [f"*Out:* ~~{s}~~" for s in a[i1:i2]] + [f"*In:* {s}" for s in b[j1:j2]]
    return out


def show(old, new, context=1):
    """Two lists of sentences -> Markdown paragraphs: the changes, with `context` sentences either side."""
    out = []
    ops = difflib.SequenceMatcher(a=old, b=new, autojunk=False).get_opcodes()
    for n, (tag, i1, i2, j1, j2) in enumerate(ops):
        if tag == "replace":
            out += clauses(old[i1:i2], new[j1:j2])
            continue
        if tag != "equal":
            out += [f"*Out:* ~~{s}~~" for s in old[i1:i2]]
            out += [f"*In:* {s}" for s in new[j1:j2]]
            continue
        keep, first, last = old[i1:i2], n == 0, n == len(ops) - 1
        if first and last:
            continue
        if first:
            out += (["…"] if len(keep) > context else []) + keep[-context:]
        elif last:
            out += keep[:context] + (["…"] if len(keep) > context else [])
        elif len(keep) <= 2 * context:
            out += keep
        else:
            out += keep[:context] + ["…"] + keep[-context:]
    return out


def diff_file(old_text, new_text, path):
    old, new = old_text.split("\n"), new_text.split("\n")
    out = [f"## `{path}`", ""]
    changed = False
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(a=old, b=new, autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        changed = True
        title = label(old, i1) if i2 > i1 else label(new, j1)
        a = [s for p in old[i1:i2] if p.strip() for s in sentences(p)]
        b = [s for p in new[j1:j2] if p.strip() for s in sentences(p)]
        out += [f"### {title}", ""]
        for para in show(a, b):
            out += [para, ""]
    return out if changed else []


def main(argv):
    if len(argv) < 3:
        sys.exit(__doc__)
    old_root, new_root, paths = argv[0], argv[1], argv[2:]
    out = []
    for p in paths:
        out += diff_file(open(os.path.join(old_root, p)).read(), open(os.path.join(new_root, p)).read(), p)
    sys.stdout.write("\n".join(out).rstrip() + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])
