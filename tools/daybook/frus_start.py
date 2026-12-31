"""STYLE: one FRUS reading list made ready for its reader (rules/running.md, S11, S12).

    python3 tools/daybook/frus_start.py 1966-01-1 --dir DIR [--day 2026-12-22] [--others 1966-01-2,1966-01-3] [--commit C]

Puts the list's text (tools/daybook/frus_texts.py) into DIR/texts/, then has `./bib assign reader frus-<list>` make the
tree, the scratch folder, the marks and the sheet (tools/bib/assign.py), and prints what that prints. The list must be
in the commit the tree is cut from. How FRUS is read and its lists are laid out: notes/guide/a-run.md.
"""
import argparse
import os
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("list")
    ap.add_argument("--dir", required=True)
    ap.add_argument("--day")
    ap.add_argument("--others", default="")
    ap.add_argument("--commit", default="HEAD")
    a = ap.parse_args(argv)
    d, rel = os.path.abspath(a.dir), "notes/frus-reading/%s.tsv" % a.list
    subprocess.run([sys.executable, os.path.join(ROOT, "tools/daybook/frus_texts.py"), os.path.join(ROOT, rel),
                    os.path.join(d, "texts")], check=True)
    others = ",".join("frus-" + x.strip() for x in a.others.split(",") if x.strip())
    return subprocess.run([os.path.join(ROOT, "bib"), "assign", "reader", "frus-" + a.list, "--source", "FRUS",
                           os.path.join(d, "texts", a.list + ".txt"), rel, "--dir", d, "--commit", a.commit]
                          + (["--others", others] if others else []) + (["--day", a.day] if a.day else []), cwd=ROOT).returncode


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
