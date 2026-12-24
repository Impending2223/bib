"""A newspaper page set beside the lines a patch made from it, for the reader's last comparison (S11).

    python3 tools/daybook/beside.py PATCH ISSUE.txt PAGE [FROM TO]        FROM TO: the numbers of the first and last item
    python3 tools/daybook/beside.py --calendar ISSUE.txt PAGE [FROM TO]   the lines of the calendar in place of a patch's

STYLE (keep it):
 1. Reads only; writes nothing. ISSUE.txt is an issue's clean text: "##### 1960-02-09 p. 1 ..." opens a page, "=== HEADLINE"
    an item (the form of the *Cankao xiaoxi* copies).
 2. Each item is printed whole, and below it, whole, every line of the patch whose note gives its headline and cites the page
    (.../1960/02/09/1/). An op without a headline that cites the page (words added to an entry in the tree) is listed at the end.
 3. The headline is matched by its characters alone, punctuation left out, or by its first eight, since a title may be cut short.
"""
import glob
import re
import sys

import yaml

LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)


def han(s):
    return re.sub(r"[^\u4e00-\u9fff0-9]", "", s)


def items(text, page):
    """(the issue's date, [(headline, body), ...]) of one page."""
    day = re.search(r"##### (\S+) p\.", text)[1]
    body = re.search(rf"##### {day} p\. {page} .*?\n(.*?)(?=\n##### |\Z)", text, re.S)[1]
    return day, [tuple(x.partition("\n")[::2]) for x in re.split(r"(?:^|\n)=== ", body)[1:]]


def lines(ops, day, page):
    """[(op, its id, when and place, the words, every character of it), ...] of the ops that cite the page."""
    out, addr = [], day.replace("-", "/") + f"/{page}/"
    for o in ops:
        op, v = next(iter(o.items()))
        if not isinstance(v, dict):
            continue
        v = v.get("entry", v)
        whole = yaml.dump(v, allow_unicode=True, width=10 ** 9)
        if addr in whole:
            words = v.get("c") or v.get("words") or v.get("set") or v.get("item") or ""
            out.append((op, v.get("id"), f"{v.get('when', '')}; {v.get('place', '')}", words, han(whole)))
    return out


def calendar(day, page):
    """Every entry of the calendar's month files that cite the page, as ops."""
    out = []
    for f in sorted(glob.glob("lists/cal/[0-9]*.yaml")):
        text = open(f, encoding="utf-8").read()
        if day.replace("-", "/") + f"/{page}/" in text:
            doc = yaml.load(text, LOADER)
            out += [{"calendar": e} for e in (doc if isinstance(doc, list) else next(v for v in doc.values() if isinstance(v, list)))]
    return out


def main(patch, issue, page, first=1, last=10 ** 6):
    day, its = items(open(issue, encoding="utf-8").read(), page)
    ops = calendar(day, page) if patch == "--calendar" else yaml.load(open(patch, encoding="utf-8"), LOADER)["ops"]
    rows, used = lines(ops, day, page), set()
    for n, (head, body) in enumerate(its, 1):
        h = han(head)
        mine = [j for j, r in enumerate(rows) if h and (h in r[4] or len(h) > 8 and h[:8] in r[4])]
        used.update(mine)
        if not int(first) <= n <= int(last):
            continue
        print(f"\n===== {day} p. {page}, item {n}: {head}\n{body.strip()}")
        for j in mine:
            print("\n  >> {} {} [{}]: {}".format(*rows[j][:4]))
        if not mine:
            print("\n  >> NO LINE FOUND BY THE HEADLINE")
    for j, r in enumerate(rows):
        if j not in used:
            print("\n(cites the page, no headline) {} {} [{}]: {}".format(*r[:4]))


if __name__ == "__main__":
    if len(sys.argv) not in (4, 6):
        sys.exit(__doc__)
    main(*sys.argv[1:])
