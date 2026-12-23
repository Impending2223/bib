"""STYLE: the quotations of a work's calendar entries, looked for in the work's own text.

    python3 tools/works/quote_check.py --card w.x=text.txt [--card w.y=text.txt] --out DIR

For a re-check of the entries that quote a book (first made for Fursenko and Naftali). The text file is the owner's
copy as plain text (`pdftotext`, or an EPUB with its tags taken out), outside the repository. Every quotation of four
letters or more in the line (`c`) of a dated calendar entry citing a card is looked for in the texts of the cards the
entry cites, letters and figures alone compared, so that spacing, case, punctuation and a word broken at a line's end
do not matter; a scan's misread letters are allowed for, one in ten. Where the entry keeps a claim map, only the
parts given to the card are looked at. A quotation is cut at an ellipsis or a bracket and each piece looked for. Two files are written in DIR:

- `not-found.txt`: the quotations no text holds, with the nearest passage of the same words where there is one, and
  "+" where the entry cites another work or record, from which the words may come;
- `found.txt`: the quotations found, each with the passage around it, for a reader to see who says the words.

A line printed is a place to look, not a fault: a scan's text has errors of its own. Reads only.
Test: tests/unit/test_quote_check.py.
"""
import argparse
import difflib
import glob
import os
import re

import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
L = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
AROUND = 260


class Text:
    """A text and its letters and figures alone, each with its place in the text."""

    def __init__(self, raw):
        self.raw = re.sub(r"\s+", " ", raw)
        low = [(ch.lower(), i) for i, ch in enumerate(self.raw) if ch.isalnum() and len(ch.lower()) == 1]
        self.key = "".join(c for c, _ in low)
        self.at = [i for _, i in low]

    def around(self, k, n):
        a, b = self.at[k], self.at[min(k + n, len(self.at)) - 1]
        return self.raw[max(0, a - AROUND):a] + "<<" + self.raw[a:b + 1] + ">>" + self.raw[b + 1:b + 1 + AROUND]

    def near(self, q):
        """The passage holding the longest run of the quotation's letters, where that is a sixth of it or more."""
        k = key(q)
        best, size = None, max(8, len(k) // 6)
        for i in range(0, max(1, len(k) - size + 1)):
            while i + size <= len(k) and (j := self.key.find(k[i:i + size])) >= 0:
                best, size = (j, size), size + 1
        return self.around(*best) if best else None

    def rough(self, q):
        """Where the quotation stands but for a scan's misreadings (nine letters in ten the same), or None."""
        k = key(q)
        for i in range(0, max(1, len(k) - 7), 4):
            j = -1
            while len(k) >= 12 and (j := self.key.find(k[i:i + 8], j + 1)) >= 0:
                a = max(0, j - i)
                m = difflib.SequenceMatcher(None, k, self.key[a:a + len(k) + 6], autojunk=False)
                if sum(b.size for b in m.get_matching_blocks()) >= .9 * len(k):
                    return a
        return None


def key(s):
    return "".join(ch for ch in s.lower() if ch.isalnum())


def pieces(q):
    return [p for p in re.split(r"\s*(?:…|\. ?\. ?\.|\[[^\]]*\])\s*", q) if len(key(p)) >= 4]


def quotations(e, card=None):
    """The quotations of the line; with a card, those of the parts the claim map gives to it (all, where none is kept)."""
    line = e.get("c") or ""
    rows = [r for r in (e.get("src") or {}).get("rows") or [] if card and r.startswith(card + " ")]
    if not rows or any(re.search(r": (all|.*\?)$", r) for r in rows):
        return re.findall(r'"([^"]+)"', re.sub(r"\{\d+\}", "", line))
    mine = {x for r in rows for x in r.rsplit(": ", 1)[-1].split(", ")}
    out, at = [], 0
    for m in re.finditer(r"\{(\d+)\}", line):
        if m.group(1) in mine:
            out += re.findall(r'"([^"]+)"', line[at:m.start()])
        at = m.end()
    return out


def entries(root):
    for f in sorted(glob.glob(os.path.join(root, "lists", "cal", "1*.yaml"))):
        with open(f, encoding="utf-8") as fh:
            yield from yaml.load(fh, L).get("entries") or []


def look(e, texts):
    """(found: [(quotation, card, passage)], not found: [(quotation, near passage or None)]) for one entry."""
    cards = [c for c in texts if f"[[{c}]]" in (e.get("n") or "") or f"[[{c}|" in (e.get("n") or "")]
    yes, no = [], []
    of = {c: quotations(e, c) for c in cards}
    for q in dict.fromkeys(q for qs in of.values() for q in qs):
        ps = pieces(q)
        if not ps:
            continue
        for c in [c for c in cards if q in of[c]]:
            hits = [k if (k := texts[c].key.find(key(p))) >= 0 else texts[c].rough(p) for p in ps]
            if None not in hits:
                yes.append((q, c, texts[c].around(hits[0], len(key(ps[0])))))
                break
        else:
            no.append((q, next((x for c in cards if (x := texts[c].near(q))), None)))
    return yes, no


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--card", action="append", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    texts = {}
    for x in a.card:
        c, p = x.split("=", 1)
        with open(p, encoding="utf-8", errors="replace") as fh:
            texts[c] = Text(fh.read())
    os.makedirs(a.out, exist_ok=True)
    n = yes_n = no_n = 0
    with open(os.path.join(a.out, "found.txt"), "w", encoding="utf-8") as fy, \
            open(os.path.join(a.out, "not-found.txt"), "w", encoding="utf-8") as fn:
        for e in entries(ROOT):
            note = e.get("n") or ""
            if not any(f"[[{c}" in note for c in texts):
                continue
            yes, no = look(e, texts)
            n += bool(yes or no)
            yes_n, no_n = yes_n + len(yes), no_n + len(no)
            others = "+ " if set(re.findall(r"\[\[(w\.[^\]|]+)", note)) - set(texts) or "](http" in note else ""
            for fh, rows in ((fy, yes), (fn, no)):
                if rows:
                    fh.write(f"== {others}{e['id']}: {e.get('c')}\n   note: {note}\n")
            for q, c, p in yes:
                fy.write(f'   "{q}" {c}: {p}\n')
            for q, p in no:
                fn.write(f'   "{q}" NEAR: {p or "nothing"}\n')
    print(f"{n} entries with quotations; {yes_n} quotations found, {no_n} not found")


if __name__ == "__main__":
    main()
