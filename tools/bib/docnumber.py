"""A document's form and number in a calendar entry's line (C9 [e0be]: "A document's form and number (telegram 18,
airgram A-2), its classification, its file and its transmission go in the cite, never in the line.").

The rule was in force but nothing held a patch to it, and the readers' lines carried numbers again: on the model
trial's three lists of September 1961 (Dec. 18, 2026), the two readers' patches put one in 33 of 511 lines (Sonnet) and
38 of 273 (Haiku), and the merge of the two kept 40 of 534. The owner, Dec. 18, 2026: "I HATE telegram numbers"; and,
asked whether to add this check (an error in patch-check, a warning in check), "Please do. Immediate."

STYLE
 1. One detector, [doc-number]: in `c` (the line; c2 and c3 too) of a calendar entry, not a thread, a form a
    transmission is named by (FORMS: telegram, cable, airgram, despatch, message and msg, and the State Department's
    and the delegations' codes: Deptel, Embtel, Circtel, Tosec, Secto, Polto, Topol, Tedul, Dulte, Todel, Delto, Gadel,
    Delga, Usun, Niact), any case, singular or plural, then its number: "telegram 18", "cables 277 and 719",
    "Embtel 1234", "airgram A-2", "cable no. 117", "cable no. 35/NB", "msg 753".
 2. Not a number: a figure with a thousands comma ("cable 2,000"), or one followed by percent, words, pages, men or
    troops. "dispatch" is left out, being the verb ("dispatch 500 troops"); the State Department's spelling of the
    document is "despatch". A form without its number ("the Embassy's telegram of Sept. 7") is no finding. Nor is a
    paper whose number is its name and is cited as such: NSAM 109, NSC 5412, NIE 13-61, a directive or a resolution
    (not in FORMS).
 3. Measured on main (Dec. 18, 2026): 199 hits in the calendar's lines. Every hit of the rarer forms was read, and 40
    of the telegrams and cables drawn at random: none false.
 4. Levels: in `./bib check` a warning on every calendar entry (the lines already in, to be cleared as they are
    touched); in `./bib patch-check` an error on each number an add or an edit puts in a line that the line did not
    hold before (a number already in a line an edit leaves is no error of the patch's). The tag `ok:doc-number` on the
    entry silences both, for a line where the number is itself what is told.
 5. The message names the words and the fix: move the form and number to the cite (`n`).
"""
import re

FORMS = (r"telegrams?|tels?\.|cables?|airgrams?|despatch(?:es)?|messages?|msgs?|deptels?|embtels?|circtels?|"
         r"tosecs?|sectos?|poltos?|topols?|teduls?|dultes?|todels?|deltos?|gadels?|delgas?|usun|niact")
PAT = re.compile(r"\b(?:" + FORMS + r")\s+(?:(?:nos?\.|numbers?|#)\s*)?(?:[A-Z]{1,3}-?)?\d[\d\-/]*"
                 r"(?!\d|,\d|\s*(?:percent|per cent|words|pages|men|troops)\b)", re.I)
RULE = "doc-number"
TAG = "ok:" + RULE


def lines(e):
    out = []
    for f in ("c", "c2", "c3"):
        v = e.get(f)
        out += [v] if isinstance(v, str) else [x for x in v or [] if isinstance(x, str)]
    return out


def hits(e):
    """The form-and-number words in the entry's line, in order (STYLE 1, 2)."""
    return [m.group(0) for t in lines(e) for m in PAT.finditer(t)]


def message(found):
    return ("a document's form and number in the line (%s): it goes in the cite, never in the line (C9 [e0be]); "
            "move it to n, or tag ok:%s where the number is itself what is told" % (", ".join(found), RULE))


def finding(e):
    """The message for a calendar entry whose line holds a number, or None (STYLE 1, 4)."""
    if TAG in (e.get("tags") or []):
        return None
    found = hits(e)
    return message(found) if found else None


def new_finding(before, after):
    """patch-check's: the numbers `after` has in its line that `before` (None for an add) did not hold (STYLE 4)."""
    if TAG in (after.get("tags") or []):
        return None
    old = list(hits(before)) if before else []
    new = []
    for h in hits(after):
        if h in old:
            old.remove(h)
        else:
            new.append(h)
    return message(new) if new else None
