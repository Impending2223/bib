"""Fold the book-check files of one issue's readers into one.

    python3 tools/survey/cq_fold.py 1960-01-08 [1960-01-15 ...]

An issue of CQ is read by a Sonnet reader and two or three Haiku readers, each with a file of its own,
notes/book-checks/cq-weekly-report-cq-DATE[-PART]-MODEL.md, so that their trees never write to one file. After the
merge they become one file, notes/book-checks/cq-weekly-report-DATE.md: each reader's text whole, under its name,
its headings two levels down; and the readers' own files are removed.
"""
import glob
import os
import re
import sys

DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "notes", "book-checks")


def fold(date):
    pre = f"cq-weekly-report-cq-{date}"
    files = sorted(f for f in glob.glob(os.path.join(DIR, pre + "-*.md"))
                   if re.fullmatch(re.escape(pre) + r"(-[a-z])?-(sonnet|haiku)\.md", os.path.basename(f)))
    if not files:
        return f"{date}: no files"
    files.sort(key=lambda f: (not f.endswith("sonnet.md"), f))
    out = [f"# *Congressional Quarterly Weekly Report*, {date}: the readers' findings, by reader", ""]
    for f in files:
        name = os.path.basename(f)[len(pre) + 1:-3]
        text = open(f, encoding="utf-8").read().strip()
        text = re.sub(r"\A---\n(.*?)\n---\n", r"\1\n", text, flags=re.S)
        text = re.sub(r"^(#+) ", lambda m: "#" * min(6, len(m[1]) + 1) + " ", text, flags=re.M)
        out += [f"## Reader {name}", "", re.sub(r"\n{3,}", "\n\n", text), ""]
    to = os.path.join(DIR, f"cq-weekly-report-{date}.md")
    if os.path.exists(to):
        return f"{date}: {os.path.basename(to)} is there already; nothing done"
    open(to, "w", encoding="utf-8").write("\n".join(out))
    for f in files:
        os.remove(f)
    return f"{date}: {len(files)} files into {os.path.basename(to)}"


if __name__ == "__main__":
    for d in sys.argv[1:]:
        print(fold(d))
