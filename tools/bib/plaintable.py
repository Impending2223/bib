"""A table a source prints, set at the calendar entry that tells of it (the owner, Dec. 31, 2026: "information given in
the line or the citation block to be presented in tabular form"): one file a table, sources/tables/<key>.yaml, and the
tag `table:<key>` on the entry. Nothing here is computed: the figures are the source's.

    title:   the table's name, as the contents list it ("Nonwhite population, 22 cities, 1950 and 1960"): brief
    groups:  [[a heading over columns, how many], ...], in the columns' order; '' over a column with none (optional)
    columns: the headings
    rows:    [[...], ...], a cell a column; a number is printed with its thousands comma, text as it is written
    notes:   paragraphs under it (optional)
    source:  what it is printed in, in the calendar's markup without cards

STYLE
 1. The first column is words, set left; the others figures, set right. A minus sign is U+2212, a rise has its plus sign
    where the column is a change (write '+47.2' in quotation marks).
 2. The columns most wanted first: a phone shows some five, the rest by scrolling in the table's own box.
 3. The rows in the source's order, unless its order says nothing.
"""
import os
import re

import yaml

from . import contents, store

DIR = os.path.join(store.ROOT, "sources", "tables")
TAG = re.compile(r"^table:([\w-]+)$")
_C = {}


def load(key):
    path = os.path.join(DIR, f"{key}.yaml")
    if not os.path.exists(path):
        return None
    at = os.stat(path).st_mtime_ns
    if _C.get(key, (None,))[0] != at:
        with open(path, encoding="utf-8") as f:
            _C[key] = (at, yaml.safe_load(f))
    return _C[key][1]


def title(key):
    return str((load(key) or {}).get("title") or key)


def _cell(v):
    return f"{v:,}" if isinstance(v, int) else re.sub(r"^-(?=\d)", "−", str(v))


def block(key):
    from .oilworld import esc
    from .smart import smarten
    T = load(key)
    ital = lambda s: re.sub(r"\*(.+?)\*", r"<i>\1</i>", esc(smarten(str(s))))
    head = ""
    if T.get("groups"):
        head = "<tr>" + "".join(f'<th colspan="{n}"{"" if g else " class=" + chr(34) + "ptn" + chr(34)}>{ital(g)}</th>' for g, n in T["groups"]) + "</tr>"
    head += "<tr>" + "".join(f"<th>{ital(c)}</th>" for c in T["columns"]) + "</tr>"
    body = "".join("<tr>" + "".join(f"<td>{ital(_cell(v))}</td>" for v in r) + "</tr>" for r in T["rows"])
    return (f'<div class="pt"><div class="ptw"><table><thead>{head}</thead><tbody>{body}</tbody></table></div>'
            + "".join(f'<p class="ptp">{ital(n)}</p>' for n in T.get("notes") or [])
            + f'<p class="ptp">{ital(T["source"])}</p></div>')


STYLE = """<style id="ptstyle">
.pt{margin:.6rem 0 1rem;font-family:var(--sans);font-size:.78rem}
.ptw{overflow-x:auto}
.pt table{border-collapse:collapse}
.pt th,.pt td{text-align:right;padding:.2rem .5rem;white-space:nowrap;font-variant-numeric:tabular-nums}
.pt th{font-weight:600;color:var(--muted);vertical-align:bottom}
.pt thead tr:last-child th{border-bottom:1px solid var(--rule)}
.pt thead tr:first-child:not(:last-child) th:not(.ptn){border-bottom:1px solid var(--rule);text-align:center}
.pt th:first-child,.pt td:first-child{text-align:left;padding-left:0}
.ptp{color:var(--muted);margin:.35rem 0 0}
</style>"""


def tagged(series):
    """[(key, entry id)] for every calendar entry tagged for a table."""
    return [(m.group(1), e["id"]) for lst in series.lists.values() if lst.kind == "calendar"
            for _, e in store.for_tables(lst) for m in (TAG.match(str(t)) for t in e.get("tags") or []) if m]


def inject(page, series):
    used = False
    for key, eid in tagged(series):
        if load(key):
            page, k = contents.put(page, eid, block(key), "table", key)
            used = used or bool(k)
    if used and 'id="ptstyle"' not in page:
        page = page.replace("</head>", STYLE + "\n</head>", 1)
    return page


def problems(series):
    """For ./bib check: a tag with no file, a file with no tag or two, a row not of the columns' number."""
    out, seen = [], {}
    for key, eid in tagged(series):
        if load(key) is None:
            out.append((eid, f"table:{key}: no sources/tables/{key}.yaml"))
        elif key in seen:
            out.append((eid, f"table:{key}: on {seen[key]} too"))
        seen.setdefault(key, eid)
    for f in sorted(os.listdir(DIR)) if os.path.isdir(DIR) else []:
        key, ext = os.path.splitext(f)
        if ext != ".yaml":
            continue
        T, at = load(key) or {}, f"sources/tables/{f}"
        miss = [k for k in ("title", "columns", "rows", "source") if not T.get(k)]
        if miss:
            out.append((at, f"no {', '.join(miss)}"))
            continue
        n = len(T["columns"])
        out += [(at, f"row {r[:1]}: {len(r)} cells for {n} columns") for r in T["rows"] if len(r) != n]
        if T.get("groups") and sum(k for _, k in T["groups"]) != n:
            out.append((at, "the groups do not cover the columns"))
        if key not in seen:
            out.append((at, f"no entry is tagged table:{key}"))
    return out
