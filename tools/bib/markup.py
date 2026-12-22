"""The inline markup used in entry text, and its conversion to HTML.

    *Title*              italics (titles of works, case names, foreign words)
    [text](https://...)  an outside link
    [[id]]               a link to another entry, shown as that entry's label
                         (a calendar entry's date, e.g. "Apr. 15-19")
    [[id|text]]          the same, shown as "text"

Nothing else is special. Write "&", quotes, and dashes as themselves.
"""
import html
import re

from . import copies

REF_RE = re.compile(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]")
URL = r"https?://(?:[^()\s]|\([^()\s]*\))+"     # a web address; it may hold (...): undocs.org/S/RES/232(1966)
LINK_RE = re.compile(r"\[([^\[\]]+)\]\((" + URL + r")\)")   # [text](url), the one link pattern: 1 the text, 2 the url
ITAL_RE = re.compile(r"\*([^*]+)\*")


def strip_links(text):
    """Text with each [text](url) link replaced by its text."""
    return LINK_RE.sub(r"\1", text)


def refs(text):
    """Ids referenced by [[...]] in text."""
    return [m.group(1) for m in REF_RE.finditer(text or "")]


# A card of the works catalogue linked from the text ([[w.beschloss-crisis-years]]): shown by its short form, linked to
# its entry in the A–Z bibliography (tools/bib/works.py, SHORT FORM). store.Series sets WORKS: card id -> short form.
WORKS = None
WORKS_FULL = None          # card id -> its full citation (markup), for a first citation (works.py, FIRST CITE)
WORKS_PAGE = "works.html"


def _works_href(cid):
    """The card's entry: works.html#id, or its letter's page where the A–Z bibliography is split (tools/bib/pages.py)."""
    from . import pages
    return pages.works_href(cid)

WORKS_ID = lambda cid: cid     # an alias -> the card's own id (set by store.Series)
FULL_MARKS = ("\x01full", "full", "\x01head")


def work_label(eid):
    return WORKS(eid) if WORKS and eid.startswith("w.") else None


AT_PAGE = re.compile(r",\s+(?=\d)")


def _visible(m):
    """The text a work's reference shows (its short form, or its full citation's head), plain."""
    eid, shown = m.group(1).strip(), m.group(2)
    sf = work_label(eid)
    if sf is None:
        return None
    if shown in FULL_MARKS and WORKS_FULL:
        full = WORKS_FULL(WORKS_ID(eid))
        if shown == "\x01head":
            from . import works
            full = works.split_full(full)[0]
        sf = full
    elif shown:
        sf = shown
    return re.sub(r"[*\[\]]|\([^)]*\)\s*$", "", sf).strip()


def _at(text):
    """Bluebook 3.2(a): a title ending in a numeral takes "at" before the page, so the page is not read as part of it
    ("Kaplan et al., *McNamara Ascendancy, 1961–1965*, at 468"; the owner, Nov. 13, 2026). Arabic pages only: a
    volume ("I, 556") or a document ("doc. 12") reads plainly."""
    out, last = [], 0
    for m in REF_RE.finditer(text):
        if m.group(2) == "\x01head":      # a first cite's head: works.bluebook_pin placed its pinpoint already, so a
            continue                       # chapter's first page takes no second "at" (the owner, Nov. 23, 2026)
        v = _visible(m)
        if v and re.search(r"\d$", v):
            a = AT_PAGE.match(text, m.end())
            if a:
                out.append(text[last:m.end()] + ", at ")
                last = a.end()
                continue
    out.append(text[last:])
    return "".join(out) if len(out) > 1 else text


# WHOLE LINK (the owner, Dec. 19, 2026: "fix the CKXX citation links so our hyperlink covers the whole from 'CKXX'
# through the page number ... I want the CKXX hyperlinks to match the NYT hyperlinks"): a paper's card cited with its
# linked date and page ('[[w.cankao-xiaoxi]], [Jan. 13, 1960, 3](https://…)') prints as one link to the page's copy,
# the paper's long or short form, the date and the page; the card keeps the citation in the Works pages.
# The *Renmin ribao* too (the owner, Dec. 19, 2026: "please go make the RMRB links cover the whole citation too").
WHOLE_LINK = ("w.cankao-xiaoxi", "w.renmin-ribao")
WHOLE_RE = re.compile(r"\[\[(" + "|".join(re.escape(c) for c in WHOLE_LINK) + r")(?:\|([^\]]*))?\]\], \[([^\]]+)\]\((https?://[^)\s]+)\)")


def to_html(text, resolve=None):
    """resolve(id, shown_text) -> html for an internal reference, or None if unknown."""
    if text is None:
        return ""
    held = []

    def hold(s):
        held.append(s)
        return f"\x00{len(held) - 1}\x00"

    def ref(m):
        eid, shown = m.group(1).strip(), m.group(2)
        sf = work_label(eid)
        if sf is not None:
            eid = WORKS_ID(eid)
        if sf is not None and shown in FULL_MARKS and WORKS_FULL:
            full = WORKS_FULL(eid)           # the full citation, its author and title the link
            if shown == "\x01head":           # its head alone, the pinpoint and year after (works.py, BLUEBOOK FIRST CITE)
                from . import works
                full = works.split_full(full)[0]
            from .works import linked_head    # the whole title: its characters and English too (works.py, STYLE 12)
            lead = linked_head(full)
            if not lead:
                return hold(to_html(full))
            return hold(f'<a class="x xw xf" href="{_works_href(html.escape(eid))}">{_inline(lead)}</a>'
                        + to_html(full[len(lead):]))
        if sf is not None:
            return hold(f'<a class="x xw" href="{_works_href(html.escape(eid))}">{_inline(shown or sf)}</a>')
        out = resolve(eid, shown) if resolve else None
        if out is None:
            out = html.escape(shown or eid, quote=False)
        return hold(out)

    def link(m):                             # a Public Papers cite takes its APP document after it (ppp.py, STYLE 5)
        url = m.group(2)
        after = ""
        if "/pkg/PPP-" in url:
            from . import ppp
            after = ppp.note_paren(url, m.group(1), m.string[:m.start()], m.string[m.end():])
        return hold(f'<a href="{html.escape(url)}">{_inline(m.group(1))}</a>' + after)

    def whole(m, url=None):                  # WHOLE LINK: the paper, its date and page, one link to the copy
        cid, shown = m.group(1), m.group(2)
        sf = work_label(cid)
        if sf is None:
            return m.group(0)
        label = sf
        if shown in FULL_MARKS and WORKS_FULL:
            label = WORKS_FULL(WORKS_ID(cid))
            if shown == "\x01head":
                from . import works
                label = works.split_full(label)[0]
        return hold(f'<a href="{html.escape(url or m.group(4))}">{_inline(label + ", " + m.group(3))}</a>')

    def copy(m):                             # a page whose copy's address is in the register (copies.py)
        url = copies.url_for(m.group(1), int(m.group(4)))
        return whole(m, url) if url else m.group(0)

    t = WHOLE_RE.sub(whole, _at(text))
    if "[[w." in t and copies.cite_re():
        t = copies.cite_re().sub(copy, t)
    t = REF_RE.sub(ref, t)
    t = LINK_RE.sub(link, t)
    t = _inline(t)
    return re.sub(r"\x00(\d+)\x00", lambda m: held[int(m.group(1))], t)


# The name dot between characters (巴巴卡·尼昂), shown full width, as the owner wrote it (Nov. 21, 2026: "Could we
# give the full-width 中点 for CJK surnames and given names rather than the simple, unspaced '·'? '巴巴卡・尼昂'?").
# The data keeps the dot as the readers typed it; only the page changes.
_CJK = "㐀-䶿一-鿿豈-﫿ぁ-ヿ"
MIDDOT_RE = re.compile(rf"(?<=[{_CJK}])·(?=[{_CJK}])")


def _inline(t):
    t = html.escape(t, quote=False)
    return ITAL_RE.sub(r"<i>\1</i>", MIDDOT_RE.sub("・", t))


def plain(text, label=None):
    """Text with the markup removed. label(id) gives the shown text of [[id]]."""
    if text is None:
        return ""
    t = REF_RE.sub(lambda m: (m.group(2) if m.group(2) not in FULL_MARKS else None) or work_label(m.group(1).strip())
                   or (label(m.group(1)) if label else m.group(1)), text)
    t = LINK_RE.sub(r"\1", t)
    return ITAL_RE.sub(r"\1", t)


def italics(text):
    """The italicized spans in text (titles, mostly)."""
    return ITAL_RE.findall(LINK_RE.sub(r"\1", text or ""))


_TC = []


def title_case_module():
    """tools/cites/title_case.py, loaded once: the short words of a title in the Bluebook's case (its STYLE)."""
    if not _TC:
        import importlib.util
        import os
        p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "cites", "title_case.py")
        sp = importlib.util.spec_from_file_location("title_case", p)
        m = importlib.util.module_from_spec(sp)
        sp.loader.exec_module(m)
        _TC.append(m)
    return _TC[0]


def lower_from(t):
    """A document's title with its short words in the Bluebook's case, rule 8(a) (tools/cites/title_case.py, its STYLE;
    the owner, Dec. 19, 2026): 'Memorandum From Rusk to Kennedy' -> 'Memorandum from Rusk to Kennedy'."""
    return title_case_module().title_case(t)
