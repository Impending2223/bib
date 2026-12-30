"""Fill what the cards of works cited second-hand lack (tools/works/second_hand_cards.py wrote them from the cites alone),
from a source that prints it: a library catalogue, a title page, a citing book's note.

    python3 tools/works/second_hand_fill.py            a dry run: each card as it would be
    ... --write      the cards, and the `lacks` column of notes/works/second-hand-cards.tsv

STYLE
1. In: tools/works/second_hand_filled.yaml, a mapping card id -> any of `who` (every author, as printed, with characters
   where the source has them; an editor's where the card names editors), `year` (first publication), `script`, `trans`,
   and `from`, the source that prints them (kept for the reader of this file, never put on a card).
2. Only what the file gives is written; nothing is guessed. A part filled takes its lacks: tag off.
3. A verbatim book card that gets its year becomes a structured card (author, title, script, trans, year), which renders
   the same citation with the year. Any other verbatim card is mended in place: the names at its head, the characters
   after the title, the year at the end.
4. A structured card with editors in `paren` and no year takes `editor` and `year` in their place.
5. A second run changes nothing. No other card's lines are touched (second_hand_cards.write).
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

BOOK = re.compile(r"^(?:(?P<who>[^*]+?), )?\*(?P<title>[^*]+)\*(?: (?P<script>[^\[*()]*[\u3400-\u9fff][^\[*()]*?))?"
                  r"(?: \[(?P<trans>[^\]]+)\])?$")
HEAD = re.compile(r"^(?P<who>[^*\"]+?), (?=[*\"])")


def split_names(who):
    return [n for n in re.split(r", (?:and )?| and | & ", who) if n]


def has_year(card):
    if card.get("year"):
        return True
    return bool(re.search(r"\b(?:19|20)\d\d\b", card.get("c", "").rsplit("*", 1)[-1]))


def filled(card, data):
    """The card with what `data` gives."""
    c = {k: (list(v) if isinstance(v, list) else v) for k, v in card.items()}
    who, year, script, trans = data.get("who"), str(data.get("year") or ""), data.get("script"), data.get("trans")
    done = set()
    if "c" in c:
        m = BOOK.match(c["c"])
        if year and m and c.get("kind") in (None, "book") and not has_year(c):
            names = who or (split_names(m.group("who")) if m.group("who") else [])
            new = {"id": c["id"], "title": m.group("title"), "year": year}
            if names:
                new["author"] = names
            for k, v in (("script", script or m.group("script")), ("trans", trans or m.group("trans"))):
                if v:
                    new[k] = v
            new.update({k: v for k, v in c.items() if k not in ("c", "id")})
            c = new
        else:
            text = c["c"]
            if who:
                h = HEAD.match(text)
                if h:
                    text = W.join_names(who) + text[h.end("who"):]
            if script and not re.search(re.escape(script), text):
                text = re.sub(r"^([^*\"]*(?:\*[^*]+\*|\"[^\"]+\"))", lambda m: m.group(1) + " " + script, text, count=1)
            if trans and "[" not in text:
                after = script and script in text
                pat = re.escape(script) if after else r"^[^*\"]*(?:\*[^*]+\*|\"[^\"]+\")"
                text = re.sub(pat, lambda m: m.group(0) + f" [{trans}]", text, count=1)
            if year and not has_year(c):
                text += f" ({year})"
            c["c"] = text
    else:
        if who:
            c["editor" if c.get("editor") and not c.get("author") else "author"] = who
        if year and not c.get("year") and not c.get("in"):
            m = re.match(r"^(.*) eds?\.$", c.get("paren") or "")
            if m:
                c["editor"] = who or split_names(m.group(1))
                if who:
                    c.pop("author", None)
                del c["paren"]
            c["year"] = year
        if script:
            c["script"] = script
        if trans:
            c["trans"] = trans
    if who:
        done.add("lacks:given-name")
    if year or has_year(c):
        done.add("lacks:year")
    if c.get("tags"):
        c["tags"] = [t for t in c["tags"] if t not in done]
    return W.order(c)


def lacks_after(lacks, data, card):
    """The table's `lacks` cell with what is now filled taken out."""
    gone = set()
    if data.get("who"):
        gone |= {"given name", "author"}
    if "lacks:year" not in (card.get("tags") or []) and data.get("year"):
        gone.add("year")
    if data.get("script"):
        gone |= {"characters", "pinyin"}
    if data.get("trans"):
        gone.add("English")
    return ", ".join(x for x in lacks.split(", ") if x and x not in gone)


def run(root, data):
    cat = W.Catalogue(root)
    path = os.path.join(root, C.NOTES, "second-hand-cards.tsv")
    with open(path, encoding="utf-8") as fh:
        table = [line.split("\t") for line in fh.read().rstrip("\n").split("\n")]
    changed, missing = [], []
    for cid, d in data.items():
        card = cat.cards.get(cid)
        if card is None:
            missing.append(cid)
            continue
        new = filled(card, d)
        if new != W.order(card):
            cat.cards[cid] = new
            changed.append(cid)
        for r in table[1:]:
            if r[0] == cid:
                r[3] = lacks_after(r[3], d, cat.cards[cid])
    cat._fields.clear()
    return cat, changed, missing, table


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--root", default=REPO)
    ap.add_argument("--data", default=os.path.join(HERE, "second_hand_filled.yaml"))
    a = ap.parse_args(argv)
    with open(a.data, encoding="utf-8") as fh:
        data = yaml.safe_load(fh) or {}
    cat, changed, missing, table = run(a.root, data)
    for cid in changed:
        print(f"{cid}\n    {cat.render(cid)}")
    print(f"{len(data)} cards in the file, {len(changed)} changed; not found: {missing}")
    if a.write:
        C.write(cat, changed)
        with open(os.path.join(a.root, C.NOTES, "second-hand-cards.tsv"), "w", encoding="utf-8") as fh:
            fh.write("".join("\t".join(r) + "\n" for r in table))


if __name__ == "__main__":
    main()
