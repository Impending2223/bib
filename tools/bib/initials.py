"""Initials spelled out at their first on a calendar page (the owner, Dec. 31, 2026: "the SWP" should be spelled out on its
first appearance in the lines and in the citation blocks of each page).

STYLE
 1. Only the initials of sources/initials.yaml, {initials: name}. An entry is written with the initials its source uses;
    the page gives the name. The lines and the citation blocks each have their own first (firsts.py, `_first_ini_c` and
    `_first_ini_n`).
 2. The form is the Chicago Manual's (17th ed., 10.3): the name, the initials after it in parentheses, and the initials
    alone from then on: "a Socialist Workers Party (SWP) organizer", the article as the name asks it (10.9).
 3. A possessive never takes the parenthesis (7.17): before the initials have been given it is the name whole, "the
    Socialist Workers Party's black candidate", and the first plain use gives them. An entry with possessives alone asks
    firsts.table whether they have been given ("?SWP").
 4. Inside quotation marks the words stay, and the name follows in brackets: "the SWP [Socialist Workers Party]",
    "the SWP's [Socialist Workers Party's]". That gives the initials, possessive or not.
 5. Where the text has the name before the initials, they go after it there, "burglaries of the Socialist Workers Party
    (SWP): ... an SWP leader"; where it gives both itself, nothing is added. Initials in italics are a title's.
"""
import os
import re

from .store import ROOT, as_list, load_yaml

PATH = os.path.join(ROOT, "sources", "initials.yaml")
TAG = re.compile(r"<[^>]*>")
VOWEL = re.compile(r"(?i)[aeiou](?!ni(?:on|ted|ver))")
_KEPT = {}


def rows():
    if "rows" not in _KEPT:
        _KEPT["rows"] = load_yaml(PATH)
    return _KEPT["rows"]


def _words(h):
    """The HTML's text at its own length: tags and what is in italics blank, so a place in one is the place in the other."""
    h = re.sub(r"<(i|em)\b.*?</\1>", lambda m: "\x00" * len(m.group(0)), h, flags=re.S)
    return TAG.sub(lambda m: "\x00" * len(m.group(0)), h)


def _uses(t, k):
    """(the uses of the initials in a text, the place after its name where the initials go or None, whether it gives both)."""
    name = re.escape(rows()[k])
    told = re.search(rf"{name} \({k}\)", t)
    use = [m for m in re.finditer(rf"(?:\b([Aa])n? )?(?<![\w.&/–—-]){k}(['’]s)?(?![\w&/–—-])", t) if not told or m.start() > told.end()]
    full = None
    if use and not told:
        full = next((m.end() for m in re.finditer(rf"(?<![\w-]){name}(?!['’\w-])", t[:use[0].start()]) if not _quoted(t, m.start())), None)
    return use, full, bool(told)


def _quoted(t, i):
    b = t[:i].replace("&quot;", '"')
    return b.count('"') % 2 == 1 or b.count("“") > b.count("”")


def held(t):
    """The keys of a text: the initials it gives a reader plainly, or "?" and the initials where it has possessives alone."""
    out = []
    for k in rows():
        if k not in t:
            continue
        use, full, told = _uses(t, k)
        if told or full or any(not m.group(2) or _quoted(t, m.start()) for m in use):
            out.append(k)
        elif use:
            out.append("?" + k)
    return out


def _plain(s):
    """A field's words, its titles blank, as _words leaves the page's."""
    return re.sub(r"(?<!\*)\*[^*\n]+\*(?!\*)", "\x00", str(s or ""))


def held_line(series, e):
    return held(_plain("\n".join(map(str, as_list(e.get("c")))))) if "when" in e else []


def held_block(series, e):
    return held(_plain(e.get("n"))) if "when" in e else []


def spell(series, e, h, kind, done):
    """A line's or a note's HTML with the initials that are first on the page spelled out (STYLE 2 to 5). done: those an
    earlier part of the same line or block has given, added to."""
    if not h or not any(k in h for k in rows()):
        return h
    from . import firsts
    first = firsts.table(series, kind)
    for k, name in rows().items():
        if k in done or (e["id"], k) not in first and (e["id"], "?" + k) not in first:
            continue
        t = _words(h)
        use, full, told = _uses(t, k)
        if k in held(t):
            done.add(k)
        put = [(full, full, f" ({k})")] if full is not None else []       # (from, to, what stands there on the page)
        for m in use if not told and full is None else ():
            a, s = m.group(1), m.group(2) or ""
            quoted = _quoted(t, m.start())
            if quoted:
                put.append((m.end(), m.end(), f" [{name}{s}]"))
            else:
                art = "" if not a else a + ("n " if VOWEL.match(name) else " ")
                put.append((m.start(), m.end(), f"{art}{name}{s}" if s else f"{art}{name} ({k})"))
            if quoted or not s:
                break
        for a, b, x in reversed(sorted(put)):
            h = h[:a] + x + h[b:]
    return h
