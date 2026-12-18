"""Show a proposed change to the rules as a readable diff, in Markdown that wraps (no code blocks).

    python3 tools/workflow/rulediff.py OLD_ROOT NEW_ROOT PATH [PATH...] > preview.md

Each PATH (e.g. rules/content.md) is read under OLD_ROOT and under NEW_ROOT. A rule is one long paragraph, so each
changed paragraph is cut at its sentences and compared sentence by sentence. Each sentence is printed as a paragraph of
its own: one taken out as "*Out:* ~~...~~", one put in as "*In:* ...", one that stands as it is, for context, plain; "…"
marks the parts of the paragraph left out. Headings name the file, then the rule (C1 [c6d6], its title) or the list
item and the section it sits in. Where a change rewrites most of what it touches,
a sentence diff is a muddle: the text is shown whole instead (fewer than half its words stand), "*Now:*" and then "*Proposed:*".

STYLE 1 (Dec. 17, 2026): written for the owner, who asked that the diffs wrap ("I hate horizontal scrolling").
STYLE 2 (Dec. 17, 2026): a rewrite shown whole, Now and Proposed; a heading inside a rule names only the rule.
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
    if line.startswith("#"):
        return "The heading " + line.lstrip("#").strip()
    m = ITEM.match(line)
    item = (m.group(1) or m.group(2)) if m else None
    where = rule or section
    if item is None:
        return where or line[:40]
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


def rewritten(old, new):
    """Is most of the text rewritten? Fewer than half its words stand, counted over the sentences on both sides."""
    a, b = " ".join(old).split(), " ".join(new).split()
    return difflib.SequenceMatcher(a=a, b=b, autojunk=False).ratio() < 0.5


def blocks(lines):
    """Lines -> [(key, lines)]: a rule (key "C7") runs from its first line to the next rule or heading; a heading
    starts a block of its own (key: the heading), which holds what follows it up to the next rule or heading."""
    out, key, cur = [], None, []
    for line in lines:
        m = RULE.match(line)
        if m or line.startswith("#"):
            if cur:
                out.append((key, cur))
            key, cur = (m.group(1).split()[0] if m else line), [line]
        else:
            cur.append(line)
    if cur:
        out.append((key, cur))
    return out


def show_block(old, new, title):
    """One block changed -> its heading and the change: whole (Now, Proposed) where it is rewritten, else sentence
    by sentence."""
    cut = lambda p: [p.lstrip("#").strip()] if p.startswith("#") else sentences(p)
    a = [s for p in old if p.strip() for s in cut(p)]
    b = [s for p in new if p.strip() for s in cut(p)]
    out = [f"### {title}", ""]
    if a and b and rewritten(a, b):
        flat = lambda p: p.lstrip("#").strip() if p.startswith("#") else p
        out += ["*Now:*", ""] + [x for p in old if p.strip() for x in (flat(p), "")]
        out += ["*Proposed:*", ""]
        pars = [flat(p) for p in new if p.strip()]
        for k, p in enumerate(pars):
            nxt = pars[k + 1] if k + 1 < len(pars) else ""
            out += [p] + ([] if p.startswith("- ") and nxt.startswith("- ") else [""])
        return out
    for para in show(a, b):
        out += [para, ""]
    return out


def diff_file(old_text, new_text, path):
    old, new = blocks(old_text.split("\n")), blocks(new_text.split("\n"))
    out = []
    keys = difflib.SequenceMatcher(a=[k for k, _ in old], b=[k for k, _ in new], autojunk=False)
    for tag, i1, i2, j1, j2 in keys.get_opcodes():
        pairs = list(zip(old[i1:i2], new[j1:j2])) if tag in ("equal", "replace") and i2 - i1 == j2 - j1 else \
            [((None, sum((l for _, l in old[i1:i2]), [])), (None, sum((l for _, l in new[j1:j2]), [])))]
        for (ok, ol), (nk, nl) in pairs:
            if ol == nl:
                continue
            first = (ol or nl)[0]
            m = RULE.match(first)
            if m:
                out += show_block(ol, nl, f"{m.group(1)}, {m.group(2)}")
                continue
            for t, x1, x2, y1, y2 in difflib.SequenceMatcher(a=ol, b=nl, autojunk=False).get_opcodes():
                if t != "equal":
                    title = label(ol, x1) if x2 > x1 else label(nl, y1)
                    out += show_block(ol[x1:x2], nl[y1:y2], title)
    return [f"## `{path}`", ""] + out if out else []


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
