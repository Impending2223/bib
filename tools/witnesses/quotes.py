"""python3 -I tools/witnesses/quotes.py CARD PAGED OFFSET [CARD PAGED OFFSET ...] [--patch FILE] [--out DIR]

The words in quotation marks of each line that rests on one book alone, sought on the pages it cites, a page either side
(Dec. 29, 2026). PAGED is the book's text with a line "==== PDF p. N ..." at the head of each page; OFFSET is the PDF
page less the printed page, "12,121:20" where it changes (12, and 20 from printed 121). The text stays off the
repository. Printed for each book: counts,
then those that stand on another page (the cite is wrong, or the OFFSET), then those not found, the least like first, each beside the nearest
words of the page. Many are a scan's slip, or words run together over "he said"; a reader looks at each. It says nothing
of the words outside the marks. --patch: the adds of a patch instead of the calendar. --out: a file a book."""
import collections
import difflib
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from bib import store  # noqa: E402

LIKE, SHORT, RUN = .93, 8, 6


def norm(t):
    t = re.sub(r"[-¬\u00ad]\s*\n\s*", "", t)
    return re.sub(r"[^a-z0-9]+", "", t.lower())


def book(paged, offset):
    first, *steps = offset.split(",")
    steps = sorted((int(a), int(b)) for a, b in (s.split(":") for s in steps))
    raw, cur = collections.defaultdict(list), None
    for line in open(paged, errors="replace"):
        m = re.match(r"==== PDF p\. (\d+)", line)
        if m:
            pdf, cur = int(m[1]), None
            cur = pdf - int(first)
            for start, off in steps:
                if pdf - off >= start:
                    cur = pdf - off
            continue
        if cur is not None:
            raw[cur].append(line)
    return {k: norm("".join(v)) for k, v in raw.items()}


def pages(note, card):
    out = []
    for m in re.finditer(re.escape(f"[[{card}]]") + r",\s*(?:vol\. \d+,\s*)?((?:\d+(?:[–-]\d+)?(?:,\s*|\b))+)", note):
        for a, b in re.findall(r"(\d+)(?:[–-](\d+))?", m[1]):
            end = int(a[:max(0, len(a) - len(b))] + b) if b else int(a)
            out += range(int(a), min(end, int(a) + 30) + 1)
    return out


def nearest(txt, k):
    votes = collections.Counter()
    for i in range(0, max(1, len(k) - RUN + 1), 3):
        at = txt.find(k[i:i + RUN])
        while at >= 0:
            votes[max(0, at - i) // 4] += 1
            at = txt.find(k[i:i + RUN], at + 1)
    a = votes.most_common(1)[0][0] * 4 if votes else 0
    return txt[a:a + len(k) + 4]


def run(entries, card, paged, offset, out):
    text, n, bad, away = book(paged, offset), collections.Counter(), [], []
    for e in entries:
        note = e.get("n") or ""
        if f"[[{card}]]" not in note or "http" in note or set(re.findall(r"\[\[(w\.[^\]|]+)", note)) != {card}:
            continue
        ps = pages(note, card)
        if not ps:
            n["no page read"] += 1
            continue
        n["entries"] += 1
        txt = "".join(text.get(p, "") for p in range(min(ps) - 1, max(ps) + 2))
        line = re.sub(r"\{\d+\}", "", (e.get("c") or "").replace("“", '"').replace("”", '"'))
        for q in re.findall(r'"([^"]+)"', line):
            for part in re.split(r"\. \. \.(?: \.)?|…|\[[^\]]*\]", q):
                k = norm(part)
                if len(k) < SHORT:
                    continue
                n["quotations"] += 1
                if k in txt:
                    n["on the page"] += 1
                    continue
                other = next((p for p in sorted(text) if k in text[p]), None)
                if other is not None:
                    n["on another page"] += 1
                    away.append((e["id"], f"cited {ps[0]}, stands on {other}", part.strip()))
                    continue
                near = nearest(txt, k)
                like = difflib.SequenceMatcher(None, near, k, False).ratio()
                if like >= LIKE:
                    n["but for a letter or two"] += 1
                else:
                    n["not found"] += 1
                    bad.append((round(like, 2), e["id"], part.strip(), near))
    print(card, dict(n), file=out)
    for b in away:
        print("another page", *b, sep=" | ", file=out)
    for b in sorted(bad):
        print(*b, sep=" | ", file=out)


def main():
    a, opt = sys.argv[1:], {}
    for o in ("--patch", "--out"):
        if o in a:
            i = a.index(o)
            opt[o] = a[i + 1]
            del a[i:i + 2]
    if "--patch" in opt:
        entries = [o["add"]["entry"] for o in store.load_yaml(opt["--patch"])["ops"] if "add" in o]
    else:
        entries = [e for _, e in store.Series(ROOT).lists["cal"].entries()]
    for card, paged, offset in zip(a[::3], a[1::3], a[2::3]):
        if "--out" in opt:
            with open(os.path.join(opt["--out"], card + ".txt"), "w") as f:
                run(entries, card, paged, offset, f)
        else:
            run(entries, card, paged, offset, sys.stdout)


if __name__ == "__main__":
    main()
