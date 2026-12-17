"""The most-cited works not yet procured: every card the calendar cites, with its cites counted, less the cards a Drive
record shows on hand. Written at each build (`./bib build`, a full build or `build cal`/`build works`) and by
`./bib works unprocured`, to notes/proposals/most-cited-unprocured.csv; never a page of the site.

The owner, Dec. 5, 2026: "What are the most cited works we have yet to procure?", then "could you make refreshing the
list part of each build run?" The first copy and its method: notes/proposals/most-cited-unprocured.md.

STYLE:
 1. A cite is a card's link, `[[w.…]]`, in a calendar entry's `c` or `n`, or the "To check:" items the page adds for
    unread records (footnotes.unread, as works.first_cites reads them), each link counted; and a card named only in
    the entry's claim map (`src` rows, `w.card ...` or `via w.card ...`) once for the entry. An alias counts for its
    card. The thread entries (`cal.thread.*`) are not counted.
 2. A cite under "To check:" (a work named as a source but not yet read) is counted apart as well: the list's first
    order. Then all cites, then the first date cited, then the card's id.
 3. A card is on hand where a record names it as held (RECORDS): the card columns of the Drive's card lists,
    inventories and reading plan; the card a book-check file is about (named in its title or first paragraph; where
    neither names one, the card the file is named for); in the Drive additions and inventory notes, a card named on a
    line that also gives a Drive file id (so a card named as wanted is not taken for held); the cards of a collection
    the inventory of document collections marks held (its `held` column "yes"; a row holding a part, "vols 5, 6
    yes", does not say which of its cards is held, and gives none); and the cards of sources/on-hand.yaml, the works
    read from an open copy online (*Renmin ribao*, *Cankao xiaoxi*, *Peking Review*). A card is on hand too where a
    card it is part of (`in:`) is. A card is matched whole: w.zhu-de-nianpu-xinbian on hand does not make
    w.zhu-de-nianpu so (the first copy matched within ids, and so took some earlier editions for held).
 4. The cautions of the first copy stand: a work can be on hand under another card, or another edition, and so show
    here wrongly; and the count is of cites, not of claims.
 5. Where the tree has no notes/proposals/ (the test fixture), the build writes nothing and says nothing.
"""
import csv
import glob
import io
import os
import re

from . import store
from .markup import plain

OUT = os.path.join("notes", "proposals", "most-cited-unprocured.csv")
COLUMNS = ["rank", "to_check_cites", "all_cites", "first_date", "last_date", "card", "work"]

# the Drive records (STYLE 3), relative to the root: (glob, how it is read)
RECORDS = [
    ("notes/drive-cards*.tsv", "tsv"),
    ("notes/drive-inventory*.tsv", "tsv"),
    ("notes/proposals/drive-reading-plan.tsv", "tsv"),
    ("notes/book-checks/*.md", "head"),
    ("notes/drive-additions*.md", "lines"),
    ("notes/drive-inventory*.md", "lines"),
    ("notes/proposals/drive-additions*.md", "lines"),
    ("notes/proposals/document-collections-inventory.tsv", "collections"),
    ("sources/on-hand.yaml", "yaml"),
]
CARD_COLUMNS = ("card", "work_or_card")

CARD = re.compile(r"(?<![\w.])w\.[a-z0-9][a-z0-9-]*[a-z0-9]")
LINK = re.compile(r"\[\[(w\.[^\]|]+)(?:\|[^\]]*)?\]\]")
# a Drive file id: 25 to 44 letters, digits, _ and -, beginning 0 or 1, with a capital in it, standing alone
DRIVE_ID = re.compile(r"(?<![\w.-])[01](?=[\w-]*[A-Z])[A-Za-z0-9_-]{24,43}(?![\w-])")
SRC_CARD = re.compile(r"^(?:via )?(w\.[^\s:]+)")


def _cards_in(text):
    return CARD.findall(text or "")


def held(root=None):
    """The card ids (as written) the Drive records name as on hand, and the record files read (STYLE 3)."""
    root = root or store.ROOT
    out, files = set(), []
    for pat, how in RECORDS:
        for path in sorted(glob.glob(os.path.join(root, pat))):
            files.append(os.path.relpath(path, root))
            text = open(path, encoding="utf-8").read()
            if how == "tsv":
                rows = csv.DictReader(io.StringIO(text), delimiter="\t")
                for r in rows:
                    for col in CARD_COLUMNS:
                        out.update(_cards_in(r.get(col)))
            elif how == "collections":
                for r in csv.DictReader(io.StringIO(text), delimiter="\t"):
                    if (r.get("held") or "").strip().lower().startswith("yes"):    # not a part held: which card?
                        out.update(_cards_in(r.get("card")))
            elif how == "yaml":
                out.update(str(k) for k in (store.load_yaml(path) or {}))
            elif how == "head":
                paras = [p for p in re.split(r"\n\s*\n", text) if p.strip()]
                named = set()
                for p in paras[:2]:
                    if p.lstrip().startswith("## "):
                        break
                    named.update(_cards_in(p))
                if not named:                    # the file named for its card
                    stem = os.path.splitext(os.path.basename(path))[0]
                    named.add(stem if stem.startswith("w.") else "w." + stem)
                out.update(named)
            else:
                for line in text.splitlines():
                    if DRIVE_ID.search(line):
                        out.update(_cards_in(line))
    return out, files


def _to_check_spans(text):
    """The (start, end) of each "To check:" sentence in a note."""
    from .claims import OWN_SENTENCE
    from .notemerge import sentences
    spans, pos = [], 0
    for s in sentences(text or ""):
        for c in OWN_SENTENCE.split(s):
            c = c.strip()
            if not c:
                continue
            i = text.find(c, pos)
            if i < 0:
                continue
            pos = i + len(c)
            if c.startswith("To check:"):
                spans.append((i, pos))
    return spans


def cites(series):
    """{card id: [to-check cites, all cites, first date, last date]} over the calendar (STYLE 1, 2)."""
    from . import footnotes
    cat, out = series.works, {}

    def add(cid, date, check):
        cid = cid.strip()
        cid = cat.alias.get(cid, cid)
        row = out.setdefault(cid, [0, 0, None, None])
        row[0] += 1 if check else 0
        row[1] += 1
        if date:
            row[2] = date if row[2] is None or date < row[2] else row[2]
            row[3] = date if row[3] is None or date > row[3] else row[3]
        return cid

    for lst in series.lists.values():
        if lst.kind != "calendar":
            continue
        for _, e in lst.entries():
            if e["id"].startswith(f"{lst.key}.thread."):
                continue
            date = str(e.get("date") or "") or None
            seen = set()
            for c in store.as_list(e.get("c")):
                for m in LINK.finditer(c if isinstance(c, str) else ""):
                    seen.add(add(m.group(1), date, False))
            n = e.get("n") if isinstance(e.get("n"), str) else ""
            spans = _to_check_spans(n)
            for m in LINK.finditer(n):
                seen.add(add(m.group(1), date, any(a <= m.start() < b for a, b in spans)))
            try:
                added = footnotes.unread(series, e)[0] if n else []
            except Exception:
                added = []
            for _, item in added:
                for m in LINK.finditer(item or ""):
                    seen.add(add(m.group(1), date, True))
            src = e.get("src")
            rows = src.get("rows") if isinstance(src, dict) else None
            for r in rows or []:
                m = SRC_CARD.match(str(r))
                if m:
                    cid = cat.alias.get(m.group(1), m.group(1))
                    if cid not in seen:
                        seen.add(add(cid, date, False))
    return out


def unprocured(series, root=None):
    """The list's rows, in order (STYLE 2), and the counts: (rows, cited, on hand among the cited, record files)."""
    cat = series.works
    names, files = held(root)
    have = {cat.alias.get(c, c) for c in names}
    counted = cites(series)

    def on_hand(cid):
        seen = set()
        while cid and cid not in seen:
            if cid in have:
                return True
            seen.add(cid)
            card = cat.get(cid)
            cid = card.get("in") if card else None
            cid = cat.alias.get(cid, cid) if cid else None
        return False

    left = [(cid, v) for cid, v in counted.items() if not on_hand(cid)]
    left.sort(key=lambda x: (-x[1][0], -x[1][1], x[1][2] or "9999", x[0]))
    rows = []
    for i, (cid, (chk, allc, first, last)) in enumerate(left, 1):
        work = plain(cat.render(cid)) if cat.get(cid) else f"(no card: {cid})"
        rows.append([i, chk, allc, first or "", last or "", cid, work])
    return rows, len(counted), len(counted) - len(left), files


def write(series, root=None, rows=None):
    """Write the CSV (OUT); returns its path and a line for the build's output, or (None, None) where the tree keeps
    no proposals (STYLE 5). `rows`: (rows, cited, on hand) as unprocured gave them, where the caller has them."""
    root = root or store.ROOT
    if not os.path.isdir(os.path.join(root, os.path.dirname(OUT))):
        return None, None
    rows, cited, have = rows or unprocured(series, root)[:3]
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(COLUMNS)
    w.writerows(rows)
    path = os.path.join(root, OUT)
    store.atomic_write(path, buf.getvalue())
    return path, (f"{OUT}: {len(rows):,} cited works not on hand (of {cited:,} cited; "
                  f"{have:,} on hand by the records)")


def after_build(series, which):
    """The build's step: the CSV rewritten after a full build, `build cal` or `build works`; the line to print, or
    None."""
    cal_keys = {l.key for l in series.lists.values() if l.kind == "calendar"}
    if which not in (None, "works") and which not in cal_keys:
        return None
    return write(series)[1]
