"""The Vietnamese official war history's first edition noted as "Printed for internal circulation" (C28 [a230]; the
owner's answer of Dec. 15, 2026 to item 12 of archive/proposals/old-rulings-short-list.md, over old minor ruling 5 (a),
which had it "Circulated in Vietnam"). Nothing is read from a source: the card's own note says the first edition
(1995-2012) circulated in the army only, and its second edition (2013) is the year the entries give.

    python3 tools/works/war_history_internal.py            a dry run: the counts and the entries it would change
    python3 tools/works/war_history_internal.py --write    the calendar's files rewritten in place
    --root DIR                                             another checkout, or a copy

STYLE
1. An entry is changed where its `n` cites the history's card (CARD, or its alias) and holds the sentence
   "Made public: 2013." exactly, and no "Printed for internal circulation" yet. After that sentence it takes
   NOTE: " Printed for internal circulation: the first edition of [[w.lich-su-khang-chien-chong-my]] (1995–2012)."
   (C28: a printing that falls short is noted beside "Made public:").
2. An entry whose note also cites another card of 2013 (the card's `year`, or a year in brackets at the end of its
   citation) is not changed: the 2013 may be that work's. It is listed (`skipped`), for a reader.
3. Only the `n` line of the entry is touched, as text: the rest of the file is left byte for byte.
"""
import argparse
import glob
import os
import re
import sys

import yaml

CARD = "w.lich-su-khang-chien-chong-my"
ALIASES = (CARD, "w.nam-lich-su-khang-chien")
SENT = "Made public: 2013."
NOTE = " Printed for internal circulation: the first edition of [[%s]] (1995–2012)." % CARD
LINK = re.compile(r"\[\[(w\.[^\]]+)\]\]")
YEAR_END = re.compile(r"\((?:[^()]*?\D)?(\d{4})\)\s*$")


def card_years(root):
    """{card id or alias: year string or None} from works/*.yaml."""
    out = {}
    for f in sorted(glob.glob(os.path.join(root, "works", "*.yaml"))):
        with open(f, encoding="utf-8") as fh:
            d = yaml.safe_load(fh) or {}
        for w in d.get("cards") or []:
            if not isinstance(w, dict) or "id" not in w:
                continue
            y = w.get("year")
            if not y:
                m = YEAR_END.search(str(w.get("c") or ""))
                y = m.group(1) if m else None
            for k in [w["id"]] + list(w.get("aliases") or []):
                out[k] = str(y) if y else None
    return out


def change_note(n, years):
    """(new n, reason): reason 'changed', 'skipped' (STYLE 2), or None (not in scope)."""
    if SENT not in n or "Printed for internal circulation" in n:
        return n, None
    cited = set(LINK.findall(n))
    if not cited & set(ALIASES):
        return n, None
    others = [c for c in cited if c not in ALIASES and years.get(c) == "2013"]
    if others:
        return n, "skipped"
    return n.replace(SENT, SENT + NOTE, 1), "changed"


def change_text(text, years):
    """The calendar file's text with every entry in scope changed; (text, [(id, reason)])."""
    out, log, cur = [], [], None
    for line in text.split("\n"):
        m = re.match(r"  - id: (\S+)$", line)
        if m:
            cur = m.group(1)
        if line.startswith("    n: ") and cur:
            raw = line[len("    n: "):]
            if raw.startswith("'") and raw.endswith("'"):
                n = raw[1:-1].replace("''", "'")
                new, why = change_note(n, years)
                if why:
                    log.append((cur, why))
                if why == "changed":
                    line = "    n: '" + new.replace("'", "''") + "'"
            elif raw.startswith('"'):
                pass                                 # never written by the store for a note with a link
            else:
                new, why = change_note(raw, years)
                if why:
                    log.append((cur, why))
                if why == "changed":
                    line = "    n: '" + new.replace("'", "''") + "'"
        out.append(line)
    return "\n".join(out), log


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--root", default=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    a = ap.parse_args(argv)
    years = card_years(a.root)
    allog = []
    for f in sorted(glob.glob(os.path.join(a.root, "lists", "cal", "*.yaml"))):
        with open(f, encoding="utf-8") as fh:
            text = fh.read()
        new, log = change_text(text, years)
        allog += log
        if a.write and new != text:
            with open(f, "w", encoding="utf-8") as fh:
                fh.write(new)
    for i, why in allog:
        print(why, i)
    print("changed", sum(1 for _, w in allog if w == "changed"), "skipped", sum(1 for _, w in allog if w == "skipped"),
          file=sys.stderr)


if __name__ == "__main__":
    main()
