"""The Church Committee's two reports cited by their cards, in every form they were typed in (the owner, Dec. 29, 2026,
and Jan. 1, 2027, rules/owner-words/; tools/citeblocks.py did one form of No. 94-755 and none of No. 94-465).

    python3 tools/church_cards.py            a dry run: each note changed, and what is left
    python3 tools/church_cards.py --write
    grep -rhoE 'S\\. Rep\\. (No\\. )?94-(465|755)' lists/cal | wc -l      prints 0 when it is done

STYLE
1. No. 94-465, the interim report, is w.sen-church-alleged-assassination-plots; No. 94-755, Book N, w.sen-church-final-
   report-book-n, and with no book the report's own card.
2. A linked cite keeps its page and its link, on the page: "[[w.…]], [139](https://…#page=149)". A link with no page
   opens the PDF's cover, which the card links: it goes, and its row of the claim map takes the card.
3. A typed cite, with or without the number, the title, the committee or the year: "[[w.…]], 72–73". The year stays only after
   "Made public:", where it is the matter.
4. Nothing else in the note changes.
"""
import argparse
import difflib
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PLOTS = "w.sen-church-alleged-assassination-plots"
REPORT = "w.sen-church-final-report"
NO = r"S\. Rep\. (?:No\. )?94-"
PIN = r"\d+(?:[–-]\d+)?(?: (?:& )?nn?\.\d+(?:[–-]\d+)?)?(?:, \d+(?:[–-]\d+)?(?! [A-Z]))*"
LINKED = re.compile(rf"\[{NO}465(?:, (?P<pin>[^\]()]+?))?(?: \(1975\))?\]\((?P<url>[^()\s]+)\)(?: \(1975\))?")
LINKED_BOOK = re.compile(rf"\[{NO}755, (?:Book|bk\.) (?P<b>[IV]+)(?:, (?P<pin>[^\]()]+?))?(?: \(1976\))?\]\((?P<url>[^()\s]+)\)(?: \(1976\))?")
TITLE = (r"(?:(?:the )?Church [Cc]ommittee, |S\. Select Comm\. to Study Governmental Operations with Respect to Intelligence Activities, )?"
         r"\*Alleged Assassination Plots Involving Foreign Leaders\*, ")
TYPED = re.compile(rf"(?:{TITLE})?{NO}465(?:, (?P<pin>{PIN}))?(?: \(1975\))?")
BY_TITLE = re.compile(r"(?:(?:the )?Church Committee, |Senate Select Committee, |U\.S\. Senate, )?(?:\*Alleged Assassination Plots(?: Involving Foreign Leaders)?(?:: An Interim Report)?\*"
                      r"|(?<=Church Committee, )Alleged Assassination Plots)(?: \(1975\))?(?:, (?P<pin>\d+(?:[–-]\d+)?n?(?:, \d+(?:[–-]\d+)?(?! [A-Z]))*))?(?!, Nov)")
SHORT = re.compile(r"\*Assassination Plots\* \(Church Committee, 1975\)(?:, (?P<pin>\d+(?:[–-]\d+)?))?")
TYPED_BOOK = re.compile(rf"(?P<mp>Made public: )?{NO}755(?:, (?:Book|bk\.) (?P<b>[IV]+))?(?:, (?P<pin>{PIN}))?(?P<y> \(1976\))?")


def book(b):
    return f"{REPORT}-book-{b.lower()}" if b else REPORT


NAMED = re.compile(r"(?:Senate|S\.) Select Comm\. to Study Governmental Operations with Respect to Intelligence Activities, \*Final Report\*, "
                   rf"(?:Book|bk\.) (?P<b>[IV]+), \[(?P<pin>[^\]]+)\]\((?P<url>[^()\s]+)\), {NO}755 \(1976\)")


def _cite(card, pin, url=None):
    return f"[[{card}]]" + (f", [{pin}]({url})" if pin and url else f", {pin}" if pin else "")


def note(n):
    """(the note, {a dropped link: its card})."""
    gone = {}

    def linked(card_of):
        def f(m):
            card = card_of(m)
            if not m.group("pin"):
                gone[m.group("url")] = card
            return _cite(card, m.group("pin"), m.group("url"))
        return f
    n = LINKED.sub(linked(lambda m: PLOTS), n)
    n = NAMED.sub(linked(lambda m: book(m.group("b"))), n)
    n = LINKED_BOOK.sub(linked(lambda m: book(m.group("b"))), n)
    n = TYPED.sub(lambda m: _cite(PLOTS, m.group("pin")), n)
    n = BY_TITLE.sub(lambda m: _cite(PLOTS, m.group("pin")), n)
    n = re.sub(rf"(?:the )?Church Committee, (?=\[\[{PLOTS}\]\])", "", n)
    n = SHORT.sub(lambda m: _cite(PLOTS, m.group("pin")), n)
    n = TYPED_BOOK.sub(lambda m: (m.group("mp") or "") + _cite(book(m.group("b")), m.group("pin"))
                       + (m.group("y") or "" if m.group("mp") else ""), n)
    return n.replace(f"[[{REPORT}]], bk;", f"[[{REPORT}]];"), gone


def rows(rs, gone):
    out = []
    for r in rs:
        for url, card in gone.items():
            if str(r).startswith(url + ": "):
                r = card + str(r)[len(url):]
        out.append(r)
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args(argv)
    sys.path.insert(0, ROOT)
    from tools.bib import store
    s = store.Series(ROOT)
    secs, k = {}, 0
    for sec, e in s.lists["cal"].entries():
        for f in ("n", "c"):
            old = e.get(f) or ""
            new, gone = note(old)
            if new == old:
                continue
            k += 1
            w, v = old.split(" "), new.split(" ")
            for t, i1, i2, j1, j2 in difflib.SequenceMatcher(None, w, v, autojunk=False).get_opcodes():
                if t != "equal":
                    print(f"{e['id']}: {' '.join(w[max(0, i1 - 2):i2 + 1])}\n    -> {' '.join(v[max(0, j1 - 2):j2 + 1])}")
            e[f] = new
            if gone and (e.get("src") or {}).get("rows"):
                e["src"]["rows"] = rows(e["src"]["rows"], gone)
            secs[id(sec)] = sec
    print(f"{k} notes")
    if a.write:
        for sec in secs.values():
            s.save_section(sec)


if __name__ == "__main__":
    main()
