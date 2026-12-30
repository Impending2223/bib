"""Settle the rows of notes/works/second-hand-left.tsv (works cited second-hand that second_hand_cards.py left without a
card): mark a row whose work has a card, make the card where it can be made, and write what is missing where it cannot.

    python3 tools/works/second_hand_settle.py            a dry run: the counts, and each new card
    python3 tools/works/second_hand_settle.py --write    the cards and the table

STYLE
1. In: tools/works/second_hand_settled.yaml, a decision a row, read by eye; each new card with the source it rests on. A row
   is found by its title and cite together, so the decisions outlive a re-sorting of the table. second_hand_cards.py --write
   makes the table anew: run this again after it.
2. A marked row says "has a card" or "carded" and names the card without a "?". A row that cannot be carded keeps its reason
   and gains "; missing: ...". No row is removed.
3. A new card is tagged source:second-hand, and lacks:year or lacks:given-name where so. A card already made with the same
   fields is reused: a second run changes nothing.
4. No card that exists is changed.
"""
import argparse
import os
import re
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(REPO, "tools"))
sys.path.insert(0, HERE)

from bib import works as W  # noqa: E402
import second_hand_cards as C  # noqa: E402

LEFT = os.path.join("notes", "works", "second-hand-left.tsv")
TAG = C.TAG


def card_of(spec):
    """The card to store, without its id."""
    out = {k: v for k, v in spec.items() if v}
    names = out.get("author") or []
    tags = [TAG]
    outside = re.sub(r"\*[^*]*\*", "", out.get("c") or "")         # a year in a title is not the year of publication
    if not (out.get("year") or "in" in out or re.search(r"(?:19|20)\d\d", outside)):
        tags.append("lacks:year")
    if any(len(n.split()) < 2 for n in names):
        tags.append("lacks:given-name")
    return dict(out, tags=tags)


def settle(cat, rows, decisions):
    """(ids of the cards made, decisions that matched no row); `rows` (lists of the table's columns) are changed in place."""
    at = {}
    for r in rows:
        at.setdefault((r[5], r[9]), []).append(r)
    taken = set(cat.cards) | set(cat.alias)
    made, unmatched = [], []
    for d in decisions:
        hit = at.get((d["title"], d["cite"]))
        if not hit:
            unmatched.append(d["cite"])
            continue
        if "missing" in d:
            for r in hit:
                r[0] = r[0].split("; missing: ")[0] + "; missing: " + d["missing"]
            continue
        if "card" in d:
            cid, why = cat.alias.get(d["card"], d["card"]), "has a card"
            if cid not in cat.cards:
                raise ValueError(f"no card {cid}")
        else:
            card, why = card_of(d["new"]), "carded"
            cid = next((i for i, c in cat.cards.items() if {k: v for k, v in c.items() if k != "id"} == card), None)
            if cid is None:
                cid = W.new_id(card, taken)
                taken.add(cid)
                cat.cards[cid] = {"id": cid, **card}
                cat.file_of[cid] = f"{W.letter(cid)}.yaml"
                made.append(cid)
        for r in hit:
            r[0], r[8] = why, cid
    cat._fields.clear()
    return made, unmatched


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args(argv)
    with open(os.path.join(HERE, "second_hand_settled.yaml"), encoding="utf-8") as fh:
        decisions = yaml.safe_load(fh)
    with open(os.path.join(REPO, LEFT), encoding="utf-8") as fh:
        head, *rows = [line.split("\t") for line in fh.read().splitlines()]
    cat = W.Catalogue(REPO)
    made, unmatched = settle(cat, rows, decisions)
    from bib.markup import plain
    for cid in made:
        print(cid, "=", plain(cat.render(cid)))
    print(f"{len(decisions)} decisions, {len(made)} cards made; matched no row: {unmatched}")
    if args.write:
        C.write(cat, made)
        with open(os.path.join(REPO, LEFT), "w", encoding="utf-8") as fh:
            fh.write("".join("\t".join(r) + "\n" for r in [head] + rows))


if __name__ == "__main__":
    main()
