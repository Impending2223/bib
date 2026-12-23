#!/usr/bin/env python3
"""Laos entries that seem to tell one thing twice, left by a merge (the owner, Dec. 22, 2026).

    python3 tools/hammarskjold/laos_repeats.py       writes notes/leftovers/laos-repeats.tsv from the calendar

STYLE
1. Every entry of the laos thread, or with it under `also`, of any year. Words are compared by stem: folded to plain
   letters, an ending taken off, the first five letters kept ("appointed", "appoints", "appointment"; "Phoui's",
   "Phoui"); short and common words are left out; a figure counts whole.
2. `within`: two parts of one line (sentences, or clauses at a semicolon) of which the smaller has at least four
   stems and shares, weighted by how rare each stem is in these lines, 60 per cent or more of its weight with the other.
3. `pair`: two entries whose days are at most three apart (a loose date: its month or year), eight stems or more
   shared, and 65 per cent or more of the smaller line's weight. A pair is not `within`'s matter but the same fault.
4. A row is a guess: the reader decides."""
import csv
import datetime
import glob
import itertools
import math
import re
import unicodedata
from collections import Counter

import yaml

OUT = "notes/leftovers/laos-repeats.tsv"
STOP = set("""the a an of to in on at by for and or nor but with from as is was be been are were has have had having do does
did that this these those his her him their them they its it he she who whom whose which what when where while if not no
will would may might can could shall should must than then there here into out up down over under after before until since
against between among also only any all some each both either other another same such own more most very says said say
tells told tell one two three laos lao government""".split())


def stems(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s.lower().replace("đ", "d")) if not unicodedata.combining(c))
    s = re.sub(r"\{[\d, ]+\}|\]\([^)]*\)", " ", s)
    out = set(re.findall(r"\b\d[\d,.:]*\d\b|\b\d\b", s))
    for w in re.findall(r"[a-z]{3,}", re.sub(r"['’]s\b", "", s)):
        if w not in STOP:
            out.add(re.sub(r"(?:ing|ed|es|s|ment|tion)$", "", w)[:5] if len(w) > 5 else w.rstrip("s"))
    return out


def parts(c):
    c = re.sub(r"\{[\d, ]+\}", "", c)
    c = re.sub(r"\b(Gen|Brig|Maj|Col|Lt|Capt|Mr|Mrs|Dr|Jan|Feb|Mar|Apr|Aug|Sept|Oct|Nov|Dec|St|No|U\.S|U\.N)\.", r"\1", c)
    return [p.strip() for p in re.split(r"(?<=[.!?\"”])\s+(?=[A-ZÀ-Ỹ\"“])|;\s+", c) if p.strip()]


def span(d):
    d = str(d)
    if len(d) == 10:
        x = datetime.date.fromisoformat(d)
        return x - datetime.timedelta(3), x + datetime.timedelta(3)
    y, m = int(d[:4]), int(d[5:7]) if len(d) >= 7 else 0
    return datetime.date(y, m or 1, 1), datetime.date(y, m or 12, 28)


def main():
    E = []
    for f in sorted(glob.glob("lists/cal/*.yaml")):
        t = open(f, encoding="utf-8").read()
        if "laos" not in t:
            continue
        d = yaml.load(t, Loader=yaml.CSafeLoader)
        for x in d if isinstance(d, list) else (d or {}).get("entries", []):
            if isinstance(x, dict) and x.get("c") and (x.get("thread") == "laos" or "laos" in (x.get("also") or [])):
                E.append((str(x["date"]), x["id"], x["c"], stems(x["c"])))
    df = Counter(s for e in E for s in e[3])
    wt = lambda S: sum(math.log(len(E) / df[s]) for s in S if s in df)
    rows = []
    for d, i, c, _ in E:
        P = [(p, stems(p)) for p in parts(c)]
        for (a, A), (b, B) in itertools.combinations(P, 2):
            small, both = (A if wt(A) <= wt(B) else B), A & B
            if len(small) >= 4 and len(both) >= 3 and wt(both) >= .6 * wt(small):
                rows.append((d, "within", i, "", round(100 * wt(both) / wt(small)), a, b))
    E.sort(key=lambda e: e[0])
    S = [span(e[0]) for e in E]
    inv = {}
    for k, e in enumerate(E):
        for s in e[3]:
            if df[s] <= 400:
                inv.setdefault(s, []).append(k)
    for k, (d, i, c, A) in enumerate(E):
        near = Counter(j for s in A if df[s] <= 400 for j in inv[s] if j > k)
        for j, n in near.items():
            if n < 5 or S[j][0] > S[k][1] or S[k][0] > S[j][1]:
                continue
            B = E[j][3]
            both, small = A & B, min(wt(A), wt(B))
            if len(both) >= 8 and wt(both) >= .65 * small:
                rows.append((d, "pair", i, E[j][1], round(100 * wt(both) / small), c, E[j][2]))
    rows.sort()
    with open(OUT, "w", encoding="utf-8", newline="") as h:
        csv.writer(h, delimiter="\t", lineterminator="\n").writerows(
            [("date", "kind", "entry", "other entry", "per cent", "one", "the other")] + rows)
    print(len(E), "entries;", Counter(r[1] for r in rows), "rows;", len({r[2] for r in rows if r[1] == "within"}), "entries `within`")


if __name__ == "__main__":
    main()
