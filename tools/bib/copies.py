"""The copies of a periodical's pages whose addresses cannot be worked out from the citation (sources/page-copies.yaml).

The owner, Dec. 21, 2026: "since we're procuring the Keesing's and other items from a shared external folder whose URLs
can't be reconstructed after the fact, as the NYT, CKXX, and RMRB can, shouldn't these citations include external
links?"; "my new words say they should be linked".

STYLE
 1. A cite is a card of the register and one printed page or a span after it: '[[w.keesings-contemporary-archives]],
    17976', with 'vol. XIV, ' between them or not. Its page, or the span's first, is looked up in the register.
 2. A page listed there is linked to that page of the copy (url#page=N); the whole cite is the link, from the paper's
    name through the page, as a *Cankao xiaoxi* cite is (markup.py, WHOLE LINK).
 3. A page not listed, and a cite that carries a link already, stay as they are.
 4. The entry's text never holds the address: a copy that moves is corrected in one row.
"""
import os
import re

import yaml

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sources", "page-copies.yaml")
_REG = {}


def rows(path=PATH):
    """{card: [(first, last, url, pdf page of first)]}. A row out of form raises ValueError, naming it."""
    path = os.path.abspath(path)
    if path not in _REG:
        out = {}
        with open(path, encoding="utf-8") as fh:
            data = yaml.safe_load(fh) or {}
        for card, rs in data.items():
            for r in rs:
                m = re.fullmatch(r"(\d+)-(\d+)", str(r.get("pages")))
                if not (card.startswith("w.") and m and int(m[1]) <= int(m[2]) and isinstance(r.get("pdf"), int)
                        and r["pdf"] >= 1 and re.fullmatch(r"https?://[^\s#()]+", str(r.get("url"))) and r.get("seen")):
                    raise ValueError(f"sources/page-copies.yaml: {card}: a row out of form: {r}")
                out.setdefault(card, []).append((int(m[1]), int(m[2]), r["url"], r["pdf"]))
            spans = sorted(out.get(card, []))
            for a, b in zip(spans, spans[1:]):
                if b[0] <= a[1]:
                    raise ValueError(f"sources/page-copies.yaml: {card}: two rows hold p. {b[0]}")
        _REG[path] = out
    return _REG[path]


def url_for(card, page, path=PATH):
    """The address of a printed page's copy, or None."""
    for first, last, url, pdf in rows(path).get(card, ()):
        if first <= page <= last:
            return f"{url}#page={pdf + page - first}"
    return None


def cite_re(path=PATH):
    """A cite of a card of the register: 1 the card, 2 what it shows, 3 'vol. XIV, 17976' or '17976–77', 4 the page."""
    cards = rows(path)
    if not cards:
        return None
    return re.compile(r"\[\[(" + "|".join(re.escape(c) for c in sorted(cards)) + r")(?:\|([^\]]*))?\]\], "
                      r"((?:vol\. [IVXLC\d]+, )?(\d+)(?:[–-]\d+)?)(?![\d\]])")
