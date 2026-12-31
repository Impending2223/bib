"""The whole calendar as one EPUB (the owner, Nov. 23, 2026: "How big would an EPUB of the whole calendar be? Could you
make one for me?"): `python3 -m tools.bib.calbook` writes build/ebooks/calendar.epub from the built calendar pages.

STYLE
 1. The text is the site's own: each calendar page's days (`div.day`) and week headings (`h3.wk`), as `./bib build cal`
    rendered them, so the book says what the pages say, in their order, with their notes, footnotes and thread links.
    Build the calendar first.
 2. Left out, being the page's controls or other books' matter: the contents navigator, the visibility panel, the
    threads' statements at the head of each page, the indicator tables, the maps and seat charts, the day's documents
    lists (they are the daybook's ebooks), scripts, buttons and forms, the permalink mark.
 3. A file a month, a month over PART in parts at its week headings; a heading for each month. The contents: years,
    then months, then weeks.
 4. Links: to an anchor in the book, inside the book; anything else to the site (SITE), so a name, a work's card or a
    day's other page opens in the browser.
 5. The style: the site's own rules for the classes kept, taken from the page's stylesheet with its colour and font
    tokens resolved (many readers lack CSS variables); the fonts are the readers' own (EPUB readers do not load web
    fonts from Google); no fixed or absolute positioning, no hover.
 6. Validated with ebooks.validate (structure, well-formed files, inner links).
 7. The thread lines ("⟨⟨ Testing ⟩⟩" under each entry, a line a thread: build.thread_nav), which the web pages no longer
    carry (the owner, Nov. 27, 2026: "Drop the threadlines from the bottom of the web entries ... Keep the threadlines
    on the ebook"), are put back here from the data, by the same function and renderer the pages used, in the place
    they had: after the entry's note and its To/From line, before its gloss (thread_lines).
 8. One page's tree in memory at a time: each day's text is kept compressed, its inner links as marks, and a file is put
    together as the book takes it (packed, linked). The whole calendar's trees at once took 6 GB, and GitHub's machine
    stopped the build for want of memory (Dec. 24, 2026).
"""
import datetime
import os
import re
import sys
import uuid
import zlib
from collections import namedtuple

import lxml.etree as LET
import lxml.html as LH

from . import ebooks, smart, store

SITE = ebooks.SITE
BUILD = os.path.join(store.ROOT, "build")
OUT = os.path.join(BUILD, "ebooks", "calendar.epub")
PART = 700 * 1024
MONTHS = ebooks.MONTHS
DROP_TAGS = {"script", "style", "details", "figure", "button", "select", "input", "label", "svg", "form", "noscript"}
DROP_CLASSES = {"pl", "tba", "tbt", "seam", "dtog", "cg", "cgmaps", "vnm"}
LINK = re.compile("\ue000(\\d+)\ue001")             # an inner link's mark in the packed text: its number in the list
LINK_ATTR = re.compile("[&<>\"\n\r\t]")
ATTR = {"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "\n": "&#10;", "\r": "&#13;", "\t": "&#9;"}
Piece = namedtuple("Piece", "size week id title text")   # an element: its length, a week heading or not, its id and words
KEEP_ATTRS = {"class", "id", "href", "title", "colspan", "rowspan", "lang", "dir", "scope"}


def page_keys():
    """The calendar's current parts in order (lists/cal/list.yaml, split)."""
    import yaml
    with open(os.path.join(store.ROOT, "lists", "cal", "list.yaml"), encoding="utf-8") as f:
        cfg = yaml.safe_load(f)
    return [p["page"] for p in cfg["split"]]


def month_of(el):
    """The month an element belongs to, 'YYYY-MM', or None."""
    i = el.get("id") or ""
    m = re.match(r"d(\d{4}-\d\d)-\d\d$", i) or re.match(r"ix-(\d{4}-\d\d)", i)
    if m:
        return m.group(1)
    for li in el.iter("li"):
        m = re.match(r"cal\.(\d{4}-\d\d)", li.get("id") or "")
        if m:
            return m.group(1)
    return None


def clean(el):
    for e in list(el.iter()):
        if not isinstance(e.tag, str):
            if e.getparent() is not None and isinstance(e, LET._Comment):
                e.drop_tree() if hasattr(e, "drop_tree") else e.getparent().remove(e)
            continue
        cls = set((e.get("class") or "").split())
        if e.tag in DROP_TAGS or cls & DROP_CLASSES or e.get("hidden") is not None:
            e.drop_tree()
            continue
        for a in list(e.attrib):
            if a not in KEEP_ATTRS:
                del e.attrib[a]
    return el


def css_from(page_html):
    """The site's rules for the classes kept, tokens resolved (STYLE 5)."""
    styles = "".join(re.findall(r"<style[^>]*>(.*?)</style>", page_html, re.S))
    styles = re.sub(r"/\*.*?\*/", "", styles, flags=re.S)
    tokens = {}
    for body in re.findall(r"(?<![\w-]):root\s*\{([^}]*)\}", styles):
        for k, v in re.findall(r"(--[\w-]+)\s*:\s*([^;]+)", body):
            tokens.setdefault(k, v.strip())
    # top level only: drop @media/@supports blocks
    flat, depth, buf = [], 0, ""
    i = 0
    while i < len(styles):
        ch = styles[i]
        if ch == "@" and depth == 0:
            j = styles.find("{", i)
            k = styles.find(";", i)
            if k != -1 and (j == -1 or k < j):
                i = k + 1
                continue
            d, i = 0, j
            while i < len(styles):
                d += styles[i] == "{"
                d -= styles[i] == "}"
                i += 1
                if d == 0:
                    break
            continue
        buf += ch
        if ch == "}":
            flat.append(buf.strip())
            buf = ""
        i += 1
    want = re.compile(r"(^|[\s>+~,(])(\.(day|dh|dn|wk|e|c|n|s|tn|tnl|tnb|fm|fk|fn|fu|rw|rubrow|dl|nm|x|rt|tm|tv|en|ec|ev|es|ep"
                      r"|cont|cl|bl|blw|blsrc|elsum|bld|blc|blv|blr|ecs|em|eno|w|pqi|sw|lk|src|au|ty|tx|cgn|cmk|mo|yr|sun"
                      r"|ix)\b|ol\.e|span\.c|span\.n)")
    out = []
    for r in flat:
        sel, _, body = r.partition("{")
        if not want.search(sel) or re.search(r":hover|#drawer|#rail|\.tocc|\.vis|nav\b|header", sel):
            continue
        body = body.rstrip("}")
        for _ in range(3):
            body = re.sub(r"var\((--[\w-]+)(?:,\s*([^()]*))?\)", lambda m: tokens.get(m.group(1), m.group(2) or "inherit"), body)
        body = re.sub(r"position\s*:\s*(sticky|fixed|absolute)", "position:static", body)
        out.append(f"{sel.strip()}{{{body}}}")
    base = ("body{font-family:Georgia,\"Times New Roman\",serif;line-height:1.45;margin:0 .6em;color:"
            + tokens.get("--ink", "#1A1E26") + "}\n"
            "h1,h2,h3{font-family:\"Helvetica Neue\",Arial,sans-serif}\nh2.mo{margin:1.2em 0 .4em}\n"
            "a{color:" + tokens.get("--accent", "#1F4FA3") + "}\n")
    return base + "\n".join(out) + "\n"


def thread_lines(series):
    """(id, page) -> the entry's thread lines as the pages rendered them before Nov. 27, 2026 ('' where it has none):
    build.thread_nav, with the calendar pages' own renderer, its quotation marks curled and its links routed to the
    part that holds each as the page's were (calsplit.route), so that a link to an entry the book lacks goes to its
    page on the site (STYLE 4, 7)."""
    from . import build, calsplit
    renderers, cache = {}, {}

    def lines(eid, page):
        hit = series.get(eid)
        if not hit or hit[0].kind != "calendar" or not hit[2].get("thread") or "when" not in hit[2]:
            return ""
        lst, sec, e = hit
        if e["id"] != eid:                       # an alias
            return ""
        if eid not in cache:
            if lst.key not in renderers:         # the calendar pages' own (build.list_text_html)
                renderers[lst.key] = build.list_text_html(series, lst.key)
            h = build.thread_nav(series, lst, e, (e.get("date") or "")[:4], renderers[lst.key])
            cache[eid] = smart.smarten(h) if h else ""      # its quotation marks curled, as the pages' are (smart.py)
        pages = [p["page"] for p in calsplit.parts(lst)]
        return calsplit.route(cache[eid], lst, pages.index(page) + 1 if page in pages else None) if cache[eid] else ""
    return lines


def put_lines(el, lines, page):
    """Each entry's thread lines into its box, after its note and To/From line, before its gloss (STYLE 7)."""
    for li in list(el.iter("li")):
        h = lines(li.get("id") or "", page)
        if not h or any(isinstance(c.tag, str) and c.get("class") == "tn" for c in li):   # a page built before: its own
            continue
        tn = clean(LH.fragment_fromstring(h))
        gl = next((c for c in li if isinstance(c.tag, str) and "gl" in (c.get("class") or "").split()), None)
        if gl is not None:
            gl.addprevious(tn)
        else:
            li.append(tn)


def packed(e, key, n, ids, links):
    """The element as a Piece: a second id of the same name dropped (inner links take the first), ids given its number n,
    each inner link a mark and its (page, fragment, the element's page) added to links (STYLE 4, 8)."""
    size, page = len(LET.tostring(e, encoding="unicode")), key if e.get("id") else ""
    for x in e.iter():
        if not isinstance(x.tag, str):
            continue
        if x.get("id"):
            size += len(f' data-page="{key}"')    # the length a part is measured by, as it was when the trees were kept
            if x.get("id") in ids:
                del x.attrib["id"]
            else:
                ids[x.get("id")] = n
        h = x.get("href") if x.tag == "a" else None
        if h and not h.startswith(("http:", "https:", "mailto:")):
            f, _, frag = h.partition("#")
            links.append((f, frag, page))
            x.set("href", f"\ue000{len(links) - 1}\ue001")
    week = e.tag == "h3"
    return Piece(size, week, e.get("id"), e.text_content().strip() if week else "",
                 zlib.compress(LET.tostring(e, encoding="unicode", method="xml").encode("utf-8"), 1))


def build(out=OUT, series=None):
    keys = page_keys()
    if series is None:
        series = store.Series()
    lines = thread_lines(series)
    nav, ids, css, count = [], {}, None, 0
    links = []                                    # the inner links, each a (page, fragment, the element's page)
    chunks = []                                   # (month, [one element's (size, week id, week title, packed text)])
    for key in keys:
        path = os.path.join(BUILD, key + ".html")
        if not os.path.exists(path):
            print(f"calbook: {key}.html not built; skipped")
            continue
        with open(path, encoding="utf-8") as f:
            raw = f.read()
        if css is None:
            css = css_from(raw)
        root = LH.document_fromstring(raw)
        main = root.find(".//main")
        els = [e for e in main if isinstance(e.tag, str) and
               ((e.tag == "div" and "day" in (e.get("class") or "").split()) or
                (e.tag == "h3" and "wk" in (e.get("class") or "").split()))]
        months = [month_of(e) for e in els]
        nxt = None
        for i in range(len(els) - 1, -1, -1):     # a week heading or undated block: the month of what follows
            months[i] = months[i] or nxt
            nxt = months[i]
        prev = None
        for i, m in enumerate(months):
            months[i] = m or prev
            prev = months[i]
        for e, m in zip(els, months):
            clean(e)
            put_lines(e, lines, key)
            if not chunks or chunks[-1][0] != m:
                chunks.append([m, []])
            chunks[-1][1].append(packed(e, key, count, ids, links))
            count += 1
            e.clear()                             # STYLE 8: the page's tree goes as its text is packed
        del root, main, els, raw
    # files: a month, or parts at week headings
    spine, where = [], []                         # where: an element's number -> its file's name
    for m, els in chunks:
        y, mo = int(m[:4]), int(m[5:])
        label = f"{MONTHS[mo - 1]} {y}"
        cur, size = [], 0
        fn = f"m{m}.xhtml"
        groups = []
        for e in els:
            if cur and size + e.size > PART and e.week:
                groups.append(cur)
                cur, size = [], 0
            cur.append(e)
            size += e.size
        if cur:
            groups.append(cur)
        weeks = []
        for gi, g in enumerate(groups):
            name = fn if gi == 0 else f"m{m}-{gi + 1}.xhtml"
            spine.append((name, m, label, g, gi == 0))
            for e in g:
                where.append(name)
                if e.week and e.id:
                    weeks.append((name, e.id, e.title))
        nav.append((y, m, label, fn, weeks))

    def linked(name, text):                       # STYLE 4: each inner link put where its anchor went
        def one(hit):
            f, frag, pg = links[int(hit.group(1))]
            if frag and frag in ids and (not f or f.endswith(".html")):
                tgt = where[ids[frag]]
                h = ("" if tgt == name else tgt) + "#" + frag
            else:
                h = SITE + (f or pg) + (("#" + frag) if frag else "")
            return LINK_ATTR.sub(lambda c: ATTR[c.group()], h)
        return LINK.sub(one, text)

    def body(name, m, label, g, first):
        out_parts = [f'<h2 class="mo" id="mo{m}">{ebooks.esc(label)}</h2>'] if first else []
        out_parts += [linked(name, zlib.decompress(e.text).decode("utf-8")) for e in g]
        return "\n".join(out_parts)
    # the book
    built = datetime.datetime.now(datetime.timezone.utc)
    stamp = built.strftime("%Y-%m-%dT%H:%M:%SZ")
    title = "Calendar, January 6, 1960, to 1970; with the presidential primaries of 1972 and 1976"
    ident = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, SITE + "calendar.epub"))
    tp = (f"<h1>{ebooks.esc(title)}</h1>"
          "<p>The calendar of the 1968 series, as the site prints it: every day of every page, with its entries, "
          "notes, footnotes and thread links; a file a month.</p>"
          f'<p>Built {built:%b. %-d, %Y}, from the pages at <a href="{SITE}cal.html">{SITE}cal.html</a>. Links to '
          "names, works and other pages open the site.</p>"
          "<p>Left out: the pages' navigator and visibility controls, the threads' statements, the indicator tables, "
          "the maps, and the days' documents lists (the documents are in the daybook's monthly ebooks).</p>")
    navl, cur_y = [], None
    for y, m, label, fn, weeks in nav:
        if y != cur_y:
            if cur_y is not None:
                navl.append("</ol></li>")
            navl.append(f'<li><a href="{fn}#mo{m}">{y}</a><ol>')
            cur_y = y
        wk = "".join(f'<li><a href="{f}#{ebooks.esc(i)}">{ebooks.esc(t)}</a></li>' for f, i, t in weeks)
        navl.append(f'<li><a href="{fn}#mo{m}">{ebooks.esc(label)}</a>' + (f"<ol>{wk}</ol>" if wk else "") + "</li>")
    navl.append("</ol></li>")
    navx = ('<nav epub:type="toc" id="toc"><h1>Contents</h1><ol><li><a href="title.xhtml">Title page</a></li>'
            + "".join(navl) + "</ol></nav>")
    items = ['<item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
             '<item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>',
             '<item id="css" href="style.css" media-type="text/css"/>',
             '<item id="title" href="title.xhtml" media-type="application/xhtml+xml"/>']
    refs = ['<itemref idref="title"/>', '<itemref idref="nav"/>']
    for k, (name, *_) in enumerate(spine):
        items.append(f'<item id="f{k}" href="{name}" media-type="application/xhtml+xml"/>')
        refs.append(f'<itemref idref="f{k}"/>')
    opf = ('<?xml version="1.0" encoding="utf-8"?>\n'
           '<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="en">\n'
           '<metadata xmlns:dc="http://purl.org/dc/elements/1.1/">\n'
           f'<dc:identifier id="uid">{ident}</dc:identifier>\n<dc:title>{ebooks.esc(title)}</dc:title>\n'
           '<dc:language>en</dc:language>\n<dc:creator>The 1968 series</dc:creator>\n'
           f'<dc:source>{SITE}cal.html</dc:source>\n<meta property="dcterms:modified">{stamp}</meta>\n'
           '</metadata>\n<manifest>\n' + "\n".join(items) + '\n</manifest>\n<spine toc="ncx">\n'
           + "\n".join(refs) + "\n</spine>\n</package>\n")
    pts, order = [], 0
    for y, m, label, fn, weeks in nav:
        order += 1
        pts.append(f'<navPoint id="n{order}" playOrder="{order}"><navLabel><text>{ebooks.esc(label)}</text>'
                   f'</navLabel><content src="{fn}#mo{m}"/></navPoint>')
    ncx = ('<?xml version="1.0" encoding="utf-8"?>\n<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1" '
           f'xml:lang="en">\n<head><meta name="dtb:uid" content="{ident}"/><meta name="dtb:depth" content="1"/>'
           '<meta name="dtb:totalPageCount" content="0"/><meta name="dtb:maxPageNumber" content="0"/></head>\n'
           f'<docTitle><text>{ebooks.esc(title)}</text></docTitle>\n<navMap>{"".join(pts)}</navMap>\n</ncx>\n')
    container = ('<?xml version="1.0" encoding="utf-8"?>\n'
                 '<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
                 '<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>'
                 '</rootfiles></container>\n')
    files = [("META-INF/container.xml", container), ("OEBPS/content.opf", opf), ("OEBPS/toc.ncx", ncx),
             ("OEBPS/style.css", css or ""), ("OEBPS/title.xhtml", ebooks.page(title, tp)),
             ("OEBPS/nav.xhtml", ebooks.page("Contents", navx))]
    raw = 0

    def each_file():                              # a file's text made as the book takes it (STYLE 8)
        nonlocal raw
        for name, text in files:
            raw += len(text.encode("utf-8"))
            yield name, text
        for name, m, label, g, first in spine:
            text = ebooks.page(label, body(name, m, label, g, first)).encode("utf-8")
            raw += len(text)
            yield f"OEBPS/{name}", text
    os.makedirs(os.path.dirname(out), exist_ok=True)
    ebooks.write_epub(out, each_file())
    return out, raw, len(spine)


if __name__ == "__main__":
    p, raw, n = build(sys.argv[1] if len(sys.argv) > 1 else OUT)
    print(f"{p}: {os.path.getsize(p) / 1e6:.1f} MB ({raw / 1e6:.0f} MB uncompressed, {n} files)")
    errs = ebooks.validate(p)
    print(f"validate: {len(errs)} problems", *errs[:20], sep="\n  ")
