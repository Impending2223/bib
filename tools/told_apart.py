"""Take out of the calendar's lines the sentence that says only that other matters stand in other entries ("The risks
are told apart.", "Views told apart."), which speaks of our own division of the record and not of the event (the owner,
Dec. 29, 2026). The subentries print under the entry, and "See" links print from the build, so nothing is lost.

    python3 -I tools/told_apart.py            what it would change
    python3 -I tools/told_apart.py --write    change it

A one-time repair, done on Dec. 29, 2026: `./bib patch-check` refuses the words now (patchcheck.py, STYLE 22). It took the
only mention of a matter from 114 lines (notes/told-apart-lost-2026-12-29.tsv): read what it would change before running it.
Those lines name the matter again since Dec. 30, 2026.

STYLE
1. Goes whole: a sentence that ends "(is, are) told apart", "told separately" or "told in (a, the, its) part(s)" and
   says nothing else. Its part of the claim map goes with it: where the sentence is a part of its own its number goes,
   the later numbers move down and its rows' sources pass to the part before; where it shares a part with earlier
   words, the part ends at them.
2. Keeps its facts: a sentence that tells something and only adds the phrase loses the phrase (", told apart"). Those
   that need other words are in HAND.
3. The words in a source's sense (Mao: two kinds of borders "are to be told apart") are left: no `are told apart` form
   with "to be", "must", "can", "should", or in a quotation.
"""
import collections
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from tools.bib import claims, cuts, store  # noqa: E402

PHRASE = r"told (?:apart|separately|in (?:a |the |its |their )?parts?)"
SENT = re.compile(r'(?:(?<=[.!?"”}]))\s+([A-Z][^.{}]*?\b(?:is |are |were |was |each )?' + PHRASE + r')\.(\{(\d+)\})?(?=\s|$)')
KEEP = re.compile(r'\b(?:to be|must|can|cannot|should|not) (?:be )?told apart|["“][^"“”]*told apart')
TAIL = re.compile(r",? (?:also )?(?:each )?" + PHRASE + r"$")
# STYLE 2: sentences that tell something themselves, by the words they open with
TELLS = ("They recite ", "The ministers then take up ", "Metz, Dijon", "Bitan will ", "Chalfont gives ")
HAND = {                                    # id: (the words, the words in their place)
    "cal.1961-08-04.iran-2": ("Things are worse, as Komer sets out apart, and he proposes a crisis footing, also told apart.",
                              "Things are worse, and he proposes a crisis footing."),
    "cal.1962-02-02.berlin-and-vienna-6": ("For the ambassadors' information, not the government's position; the split, Germany, "
        "the German–Soviet talks and the January offer are told apart.",
        "He writes for the ambassadors' information; it is not the government's position."),
    "cal.1961-06-16.vietnam": ("it is to be offered one of the terms told in the part.", "it is to be offered one of two terms."),
    "cal.1961-08-03.laos-2": ("de facto partition, is told apart, as is the planning Johnson asks for it.",
                              "de facto partition: Johnson asks for planning."),
    "cal.1961-08-05.china": ("Taken in turn, told apart: the officers'", "Taken in turn: the officers'"),
    "cal.1963-05-25.economy": ("The rest, to about 12:15, is told in parts:", "The rest, to about 12:15:"),
    "cal.1963-11-28.soviet-union-leadership-6": ("Surkov and Ilyichev are told apart; Salynsky,", "Surkov and Ilyichev speak; Salynsky,"),
    "cal.1964-04-01.vietnam-4": ("pressures on the North, told apart.", "pressures on the North."),
    "cal.1964-05-01.economy": ("The report's results, targets, recommendations and military savings are told apart, as is "
        "Dillon's memorandum of the day on the May 4 meeting.", "Dillon also sends a memorandum on the May 4 meeting."),
    "cal.1966-02-22.soviet-union-leadership": ("nuclear-free zones, told apart.", "nuclear-free zones."),
    "cal.1966-02-28.middle-east": ("a powerful lever; what each country would welcome is told apart.", "a powerful lever."),
    "cal.1966-03-26.india-and-china-food": None,
    "cal.1966-05-02.israel": ("change; why Israel raided, told apart.", "change."),
    "cal.1966-10-14.testing-npt": ("Also taken up, told apart, are Rhodesia,", "Also taken up are Rhodesia,"),
    "cal.1960-01-16.congress": None,
}
HAND = {k: v for k, v in HAND.items() if v}
WHOLE = {                                   # sentences STYLE 1's pattern does not reach, whole
    "cal.1960-01-16.congress": "Its points on propaganda and nationalism and on socialism and private capitalism, as the "
                               "St. Louis Post-Dispatch reports them on Jan. 31, are told apart.",
    "cal.1965-02-04.cyprus": "The U.S. position, Soviet and Turkish aims, talks, the mediator and the island told apart.",
    "cal.1966-04-19.china-2": "Goldberg's case for \"Two Chinas\" and the proposed group are told apart.",
    "cal.1966-03-26.india-and-china-food": "The recommended U.S. answer told apart.",
}
NOTE = [(re.compile(r"; [^;()]*? (?:is |are )told apart(?=\))"), ""),               # "(…; the Shah on X is told apart)"
        (re.compile(r"; [^;.()]*? (?:is|are) told apart\."), "."),
        (re.compile(r"(?<=\. )Parted from the Papers, (?:(?!told separately).){0,160}? told separately\.(?: |$)"), ""),
        (re.compile(r"; [^;.()]*? (?:is|are) told separately\."), "."),
        (re.compile(r"(?<=\. )Aldrich's Apr\. 11 suggestion \(n\.3\) is told apart, under its own day\. "), ""),
        (re.compile(r"(?<=\. )The items of FRUS [^.]*? supp\., doc\. 245 are each told in the parts\. "), ""),
        (re.compile(r"(?<=\. )[^.]*?'s [^.;]*? are told apart\.(?: |$)"), ""),
        (re.compile(r", told apart(?: under this entry|, under its own day)?(?=\.)"), "")]


def line(e):
    """(the new stored line, {old part number: new} or None for one gone) of an entry, or (None, None)."""
    old = cuts.insert(e["c"], e.get("cuts") or [])
    s, gone = old, []
    if e["id"] in HAND:
        a, b = HAND[e["id"]]
        s = s.replace(a, b, 1)
    if e["id"] in WHOLE:
        spans = [re.search(r"\s+" + re.escape(WHOLE[e["id"]]) + r"(\{(\d+)\})?", s)]
    else:
        spans = [m for m in SENT.finditer(s)]
    for m in reversed([x for x in spans if x]):
        words = m[0]
        if e["id"] not in WHOLE and KEEP.search(words):
            continue
        num = m[len(m.groups())]
        body = re.sub(r"\{\d+\}$", "", words).strip()
        if body.startswith(TELLS):
            s = s[:m.start()] + " " + TAIL.sub("", body[:-1]) + "." + (f"{{{num}}}" if num else "") + s[m.end():]
        elif num and s[:m.start()].endswith("}"):
            gone.append(int(num))
            s = s[:m.start()] + s[m.end():]
        else:
            s = s[:m.start()] + (f"{{{num}}}" if num else "") + s[m.end():]
    if s == old:
        return None, None
    moved = {}
    for g in gone:                          # its number goes; what stood on it stands on the part before (STYLE 1)
        order = [int(x) for x in re.findall(r"\{(\d+)\}", old)]
        at = order.index(g)
        moved[g] = order[at - 1]
    return s, moved


def rows(e, moved):
    src = e.get("src")
    if not src or not moved:
        return
    out = []
    for r in src.get("rows") or []:
        m = re.match(r"^(.*): ([^:]*)$", r)
        if m and re.fullmatch(r"\w+(?:, \w+)*", m[2]):
            ts = [str(moved.get(int(t), t)) if t.isdigit() else t for t in m[2].split(", ")]
            r = f"{m[1]}: {', '.join(dict.fromkeys(ts))}"
        out.append(r)
    src["rows"] = list(dict.fromkeys(out))


def main():
    write, n, left = "--write" in sys.argv, collections.Counter(), []
    series = store.Series(ROOT)
    changed = {}
    for sec, e in series.lists["cal"].entries():
        c, note = e.get("c") or "", e.get("n") or ""
        if "told " not in c and "told " not in note:
            continue
        s, moved = line(e) if re.search(PHRASE, c) else (None, None)
        nn = note
        if re.search(PHRASE, note) and not re.search(r"told apart from|must be told apart", note) and "to be told apart" not in note:
            for a, b in NOTE:
                nn = a.sub(b, nn)
            nn = nn.strip()
        if s is None and nn == note:
            if re.search(PHRASE, c + note):
                left.append(f"{e['id']}: {re.search('.{0,60}' + PHRASE + '.{0,20}', c + ' ¶ ' + note)[0]}")
            continue
        if s is not None:
            n["lines"] += 1
            print(e["id"], "| …" + c[-130:], "\n    →", "…" + s[-110:], moved or "")
        if nn != note:
            n["notes"] += 1
            print(e["id"], "n |", set(note.split(". ")) - set(nn.split(". ")), "→", set(nn.split(". ")) - set(note.split(". ")))
        if write:
            if s is not None:
                was = (e.get("src") or {}).get("c") == claims.chash(c)
                rows(e, moved)
                cuts.set_line(e, s)
                if was:
                    e["src"]["c"] = claims.chash(e["c"])
            e["n"] = nn
            changed[id(sec)] = sec
    for sec in changed.values():
        series.save_section(sec)
    print(dict(n), "left:", *left, sep="\n")


if __name__ == "__main__":
    main()
