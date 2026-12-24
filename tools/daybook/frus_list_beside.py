"""STYLE: FRUS documents of a reading list, each printed whole beside every entry that cites it, for the check from the page.

    python3 tools/daybook/frus_list_beside.py notes/frus-reading/1966-06-1.tsv              the documents, numbered, with their sizes
    python3 tools/daybook/frus_list_beside.py notes/frus-reading/1966-06-1.tsv 1 2 3        documents 1 to 3, beside the calendar's entries
    python3 tools/daybook/frus_list_beside.py notes/frus-reading/1966-06-1.tsv 1 --in P...  beside the ops of these patches instead

A print is cut into parts of at most LIMIT characters at a line's end, so that no terminal cuts it: `--part 2` gives the
next. An op or entry belongs to a document when its text holds the document's link. Links are shortened in the print.
Reads only; the text is frus_texts.py's.
"""
import argparse
import glob
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
LIMIT = 27000
URL = re.compile(r"\]\(https://history\.state\.gov/[^)]*\)")


def documents(tsv):
    with tempfile.TemporaryDirectory() as d:
        subprocess.run([sys.executable, os.path.join(ROOT, "tools/daybook/frus_texts.py"), tsv, d], check=True, stdout=subprocess.DEVNULL)
        with open(os.path.join(d, os.path.basename(tsv)[:-4] + ".txt"), encoding="utf-8") as f:
            parts = f.read().split("=" * 100 + "\n")[1:]
    return [(p.split(" | ")[0].split(":", 1)[1], p.strip()) for p in parts]


def pieces(paths):
    """Every op of the patches, or every entry of the calendar, as the text of its file."""
    if paths:
        for p in paths:
            with open(p, encoding="utf-8") as f:
                for x in re.split(r"(?m)^(?= *- (?:add|edit|cite|add-words|primary|to-check|check|src|names|also|follows|tag|variant|combine|delete|move|perhaps)\b)", f.read()):
                    yield x.rstrip()
        return
    for p in sorted(glob.glob(os.path.join(ROOT, "lists/cal/*.yaml"))):
        with open(p, encoding="utf-8") as f:
            for x in re.split(r"(?m)^(?= *- id: )", f.read()):
                yield x.rstrip()


def main(argv):
    a = argparse.ArgumentParser()
    a.add_argument("list")
    a.add_argument("number", nargs="*", type=int)
    a.add_argument("--in", dest="patches", nargs="+")
    a.add_argument("--part", type=int, default=1)
    a = a.parse_intermixed_args(argv)
    docs = documents(a.list)
    if not a.number:
        for n, (key, text) in enumerate(docs, 1):
            print("%3d  %-24s %7d characters  %s" % (n, key, len(text), text.split("\n")[3][:90] if text.count("\n") > 3 else ""))
        return
    want = [docs[n - 1] for n in a.number]
    found = {key: [] for key, _ in want}
    for x in pieces(a.patches):
        for key in found:
            if re.search(re.escape(key) + r"(?!\d)", x):
                found[key].append(x)
    out = []
    for key, text in want:
        out.append("=" * 80 + "\n" + text + "\n" + "-" * 30 + " %d entries of %s " % (len(found[key]), key) + "-" * 30)
        out += [URL.sub("]", x) for x in found[key]]
    parts, now = [], ""
    for line in "\n".join(out).split("\n"):
        for bit in [line[i:i + LIMIT] for i in range(0, len(line), LIMIT)] or [""]:
            if len(now) + len(bit) + 1 > LIMIT:
                parts.append(now)
                now = ""
            now += bit + "\n"
    parts.append(now)
    if not 1 <= a.part <= len(parts):
        sys.exit("parts 1 to %d" % len(parts))
    print(parts[a.part - 1] + "[part %d of %d%s]" % (a.part, len(parts), "; next: --part %d" % (a.part + 1) if a.part < len(parts) else ""))


if __name__ == "__main__":
    main(sys.argv[1:])
