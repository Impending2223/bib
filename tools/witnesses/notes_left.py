"""Which entries rest on a work's note whose record the page still does not give, by the registry, for a reader (the
owner, Dec. 29, 2026: "I am troubled by how frequently the records underlying the AAPD, DDF, and CPSU series don't make
it into our citation block, as a "To check:" or otherwise").

    python3 -I tools/witnesses/notes_left.py [CARD ...] [--out FILE] [--series]

    CARD      the works (w.…); --series, the document series (SERIES); neither, every work the registry has rows for
    --out     the list: card, entry, page and note, why, the line's first words

STYLE
1. The page gives a record where the note has "To check:", the build adds one (footnotes.unread), or the cite's own words
   name it ("1377 n.5 (Kroll's telegram 486 of June 19)"). The rest are listed, with why: "not registered" (no by-work
   row at that page and number: the note was not read, or names no record), or "not its record" (the registry's record is
   older than the event, or is not plainly the line's: footnotes.by_note).
2. It reads and writes nothing in the lists. Run it after a book's or a series' last merge, and when a reader is wanted.
"""
import collections
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from tools.bib import claims, footnotes, store  # noqa: E402

SERIES = ["w.akten-zur-auswartigen-politik", "w.aapd-1961", "w.aapd-1963", "w.ddf-1960", "w.ddf-1962",
          "w.prezidium-tsk-kpss-1954", "w.ideologicheskiye-komissii-tsk-kpss"]


def scan(series, cards=None):
    """({card: Counter}, [(card, entry, notes, why, words)])"""
    idx, alias = footnotes._by_anchor(series), series.works.alias
    cards = set(cards or {k[0] for k in idx})
    count, left = collections.defaultdict(collections.Counter), []
    for _, e in series.lists["cal"].entries():
        n = str(e.get("n") or "")
        if "n." not in n or "[[w." not in n:
            continue
        at = collections.defaultdict(list)
        for it in claims.note_parts(n)[0]:
            k = claims.item_key(it)
            if k[0] == "card" and alias.get(k[1], k[1]) in cards:
                at[alias.get(k[1], k[1])] += footnotes.anchors(k[2])
        at = {c: v for c, v in at.items() if v}
        if not at:
            continue
        added, held = footnotes.unread(series, e)
        for c, notes in at.items():
            regd = [x for x in notes if idx.get((c,) + x)]
            why = "had it" if "To check:" in n else "added by the build" if added else "named in the cite" if held else \
                "not its record" if regd else "not registered"
            count[c][why] += 1
            if why.startswith("not "):
                left.append((c, e["id"], "; ".join(f"{p} n.{q}" for p, q in notes), why, str(e.get("c") or "")[:140]))
    return count, sorted(left)


def main():
    a = sys.argv[1:]
    out = a[a.index("--out") + 1] if "--out" in a else None
    cards = SERIES if "--series" in a else [x for x in a if x.startswith("w.")]
    count, left = scan(store.Series(ROOT), cards)
    for c, k in sorted(count.items(), key=lambda kv: -sum(kv[1].values())):
        print(f"{c}: {sum(k.values())} entries on a note; " + ", ".join(f"{w} {v}" for w, v in k.most_common()))
    if out:
        store.atomic_write(out, "card\tentry\tpage and note\twhy\tline\n" + "".join("\t".join(r) + "\n" for r in left))
        print(f"{len(left)} left, in {out}")


if __name__ == "__main__":
    main()
