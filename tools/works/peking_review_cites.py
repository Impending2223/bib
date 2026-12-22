"""The calendar's citations of the *Peking Review*, listed with what each entry already gives of the Chinese original
(L7 [775c]; the queue, "Chinese-language citations": the English edition is replaced by the *Renmin ribao*'s or the
*Hongqi*'s own text, by a reader).

    python3 tools/works/peking_review_cites.py            the counts
    python3 tools/works/peking_review_cites.py --write    notes/cjk/peking-review-cites.tsv written afresh

STYLE
1. A citation: the paper by its card or by name, in italics or plain, with a number, a volume or a day after it, in an
   entry's note or gloss. One paper, issue and page cited twice in an entry ("Made public:" and "To check:") is one
   row, its fullest form; `times` says how often. The paper named in prose, or as an actor in the line, is no row.
   The *Beijing Review*, the same paper's name from 1979, is a row, told by its own column.
2. Columns: entry; the title before the citation, where the note gives one in quotation marks; the citation, to its
   page; times; paper; the original: each citation of the *Renmin ribao* or the *Hongqi* in the entry, with the title
   in quotation marks before it; the characters of titles the entry gives in quotation marks (its line and note).
3. A list only: nothing is matched by the script. An original in the entry may be another item's.
"""
import argparse
import collections
import glob
import os
import re
import sys

import yaml

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(REPO, "tools"))
from bib import zhcite  # noqa: E402

NAME = r"(?:\[\[w\.(?P<card>peking-review)(?:\|[^\]]*)?\]\]|(?P<i>\*?)(?P<name>Peking Review|Beijing Review)(?P=i))"
DATE = zhcite.DATE
ISSUE = (r"(?:(?:[Vv]ol\. ?)?[IVX\d]+,? )?(?:\(?[Ss]upp\.\)? to )?(?:[Nn]os?\. ?\d+(?:[–-]\d+)?|\d+ \((?=[A-Z]))"
         r"(?:(?:,| of)? ?\(?(?:" + DATE + r"|19\d\d)\)?)?")
PAGES = r"(?:(?:,| at) (?:pp?\. ?)?\d+(?:[–-]\d+)?(?:, \d+(?:[–-]\d+)?(?! \w+\.? \d{4}))*)?"
CITE = re.compile(r"(?:(?<!\[)\[(?=\*|P|B))?" + NAME + r"(?: \([^()]{2,30}\))?,? ?\[?(?P<when>" + ISSUE + "|" + DATE + r")(?:\s?\(\[\[w\.peking-review\]\]\))?(?P<page>"
                  + PAGES + r")(?:\]\([^)\s]+\))?")
ORIG = re.compile(r"(?:\[\[w\.(?:renmin-ribao|hongqi)\]\]|\*?(?:Renmin ribao|Hongqi)\*?(?: 《?[人红紅][^\s,.;)]*)?),? "
                  r"(?:\[[^\]]+\]\([^)\s]+\)|(?:(?:19\d\d, )?nos?\. \d+[^;.\[]{0,24}|" + DATE + r")(?:, \d+)?)")
TITLE = re.compile(r"[\"“]([^\"“”]+?),?[\"”](?: [^\s\"(),.;]*[" + zhcite.CJK_CH + r"][^\"(),.;]*)?(?: \(\"[^\"]*\"\))?,? (?:in )?(?:the )?$")
ZH = re.compile(r"\"[^\"]*\" ([《〈]?[" + zhcite.CJK_CH + r"][^\"()\[\].,;:A-Za-z]*)")


def texts(e):
    g = e.get("gloss")
    for x in [e.get("n")] + ([g] if isinstance(g, dict) else g if isinstance(g, list) else []):
        t = x.get("text") if isinstance(x, dict) else x
        if isinstance(t, str):
            yield t


def rows(root=REPO):
    out = []
    for f in sorted(glob.glob(os.path.join(root, "lists", "*", "*.yaml"))):
        text = open(f, encoding="utf-8").read()
        if "eking-review" not in text and "eking Review" not in text and "Beijing Review" not in text:
            continue
        for e in yaml.load(text, Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)).get("entries") or []:
            by = collections.OrderedDict()
            for t in texts(e):
                for m in CITE.finditer(t):
                    day = re.search(DATE, m.group("when"))
                    no = re.search(r"\d+(?=\D*$)", m.group("when")) if not day else None
                    paper = "Beijing Review" if m.group("name") == "Beijing Review" else "Peking Review"
                    page = re.search(r"\d+", m.group("page"))
                    key = (paper, day.group(0) if day else no and no.group(0), page and page.group(0))
                    if page is None:                # the issue alone: the row that gives its page, where one does
                        key = next((k for k in by if k[:2] == key[:2]), key)
                    elif key[:2] + (None,) in by:
                        by[key] = by.pop(key[:2] + (None,))
                    title = TITLE.search(t[:m.start()])
                    got = by.setdefault(key, ["", "", 0])
                    got[0] = max(got[0], title.group(1) if title else "", key=len)
                    got[1] = max(got[1], m.group(0), key=len)
                    got[2] += 1
            if not by:
                continue
            orig = []
            for t in texts(e):
                for m in ORIG.finditer(t):
                    title = TITLE.search(t[:m.start()])
                    s = (f'"{title.group(1)}", ' if title else "") + m.group(0).strip()
                    if s not in orig:
                        orig.append(s)
            zh = list(dict.fromkeys(x.strip() for t in [str(e.get("c") or ""), *texts(e)] for x in ZH.findall(t)))
            for (paper, *_), (title, cite, n) in by.items():
                out.append((e["id"], title, cite, str(n), paper, "; ".join(orig), "; ".join(zh)))
    return out


HEAD = ("entry", "title before it", "citation", "times", "paper", "original in the entry (Renmin ribao, Hongqi)",
        "titles in characters in the entry")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--root", default=REPO)
    a = ap.parse_args()
    got = rows(a.root)
    if a.write:
        path = os.path.join(a.root, "notes", "cjk", "peking-review-cites.tsv")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("\t".join(HEAD) + "\n")
            for r in got:
                fh.write("\t".join(re.sub(r"\s+", " ", x) for x in r) + "\n")
    n = collections.Counter(r[4] for r in got)
    print(f"{len(got)} citations in {len({r[0] for r in got})} entries: " + ", ".join(f"{k} {v}" for k, v in n.items()))
    print(f"with a citation of the original in the entry: {sum(bool(r[5]) for r in got)}; with a title in characters: "
          f"{sum(bool(r[6]) for r in got)}; cited {sum(int(r[3]) for r in got)} times in all")


if __name__ == "__main__":
    main()
