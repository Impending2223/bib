"""Economic indicators abroad: the United Kingdom, West Germany, France, Japan, Italy and Canada, by month (the owner's
choice, Dec. 30, 2026: "Full table"; "Show now, fill in later").

    sources/foreign-indicators/<country>-<measure>.yaml    one series, written by tools/indicators/make_foreign.py

`load` makes of them one indicator series a measure (abroad-cpi, abroad-industrial-production, abroad-unemployment,
abroad-reserves, abroad-discount-rate; kind: abroad), a row a month, {p, by: {country: its row}}: so the month's set, the
statements of concepts and the master page (tools/bib/indicators.py, tools/bib/concepts.py) take them as they take the
rest, with one statement a measure in indicators/concepts.yaml, not one a country.

STYLE (keep it):
 1. A division of the month's set, "Economic indicators abroad", after Oil and before Presidential approval. A line a
    country, in the order of COUNTRY, under the measure's own line, which has the month and the index's base and links to
    the measure's statement. A country with no figure for the month has no line.
 2. Prices, production, unemployment and reserves: Country | As first reported | Released | Revised, today. The two middle
    columns stand only in a month where a figure as first reported has been read (no vacant columns: the owner's ruling,
    Oct. 21, 2026); they come in as the *Federal Reserve Bulletin* is read.
 3. The central banks' rates in a second block, Rate | Percent, as the American rates (indicators STYLE 13): a rate is not
    revised, so one figure: as first printed where that has been read, else as a later issue prints it (`printed`), else today's.
 4. Cells: an index to one decimal with its change on the month and the year; unemployment a
    rate, its changes in points (the owner, Jan. 2, 2027): West Germany's and France's registered rates to two decimals,
    so low that one hides the month's change, the persons on hover; France a second line, the survey rate by estimate
    ("est."); Italy's the year's average, said in its line, no change on the month; reserves in $bn, two decimals; a bank rate to two decimals, its change only in a month it
    changed. The source on hover.
 5. The figure, its change on the month and its change on the year stand each in a column of its own, right-aligned, no
    rule between them, the same widths in every part and in the rates' block (the owner, Jan. 1, 2027: "The lack of
    alignment bothers me"). Where figures as first reported stand beside today's (2), each keeps one cell: a phone has no
    room for six columns.
 6. What a line's figure is ("registered", "survey (est.)", "1963 average") stands in grey after the country, as a unit
    does; a country with two lines is named once, and no rule parts them (the owner, Jan. 2, 2027).
 7. Reserves have in the third column the months of imports they would pay for, and each December a second line a
    country, "with gold", its total and its months (the owner, Jan. 2, 2027). Gold is had for year-ends only, until the
    *Bulletin*'s monthly table is read. The chart has a switch, Reserves | Months of imports.
"""
import os

from . import indchart, store

DIR = os.path.join(store.ROOT, "sources", "foreign-indicators")
COUNTRY = {"uk": "United Kingdom", "frg": "West Germany", "france": "France", "japan": "Japan", "italy": "Italy",
           "canada": "Canada"}
MEASURE = {"cpi": "Consumer prices", "industrial-production": "Industrial production", "unemployment": "Unemployment",
           "reserves": "Reserves other than gold", "discount-rate": "Central bank rate"}
LINE = ("uk", "uk_gold", "frg", "frg_gold", "france", "france_survey", "france_gold", "japan", "japan_gold", "italy",
        "italy_gold", "canada", "canada_gold")                       # a table's lines, in order
SERIES = tuple(f"abroad-{m}" for m in MEASURE)
RATE = "abroad-discount-rate"
TITLE = "Economic indicators abroad"
COLS = ("first", "printed", "now")


def load():
    """{abroad-<measure>: the series}, {} where the folder is missing."""
    out = {}
    for m, name in MEASURE.items():
        of, rows = {}, {}
        for c in LINE:
            f = os.path.join(DIR, f"{c}-{m}.yaml")
            if not os.path.exists(f):
                continue
            of[c] = d = store.load_yaml(f)
            for r in d.get("rows") or []:
                for p in [f"{r['p']}-{k:02d}" for k in range(1, 13)] if d.get("freq") == "A" else [str(r["p"])]:
                    rows.setdefault(p, {})[c] = r
        monthly = {str(r["p"]) for d in of.values() if d.get("freq") == "M" for r in d.get("rows") or []}
        rows = {p: x for p, x in rows.items() if p in monthly}          # a yearly figure makes no month of its own
        if rows:
            out[f"abroad-{m}"] = {"id": f"abroad-{m}", "name": f"{name} abroad", "freq": "M", "kind": "abroad", "of": of,
                                  "rows": [{"p": p, "by": rows[p]} for p in sorted(rows)]}
    return out


def label(d, c):
    """A line's name: the country, and what its figure is where the month has two of them or the figure is a year's."""
    how = d.get("how")
    if c.startswith("france") and how in ("registered", "survey"):
        return "France, " + ("registered" if how == "registered" else "survey (est.)")
    return COUNTRY[_country(c)] + (", with gold" if how == "gold" else "")


def line_name(d, c, x, again=False):
    """A line's name cell (STYLE 6): what the figure is stands in grey after the country; again: the country's second line."""
    from .indicators import esc, grey
    what = f"{x['p']} average" if d.get("freq") == "A" else label(d, c).removeprefix(COUNTRY[_country(c)]).lstrip(", ")
    return (grey(what) if again else esc(COUNTRY[_country(c)]) + (" " + grey(what) if what else ""))


def _country(c):
    return c.split("_")[0]


def _row(sid, d, c, x, cs):
    """A line's opening and name cell; cs: the countries of the lines, in order. A country's first line of two has no rule under it."""
    i = cs.index(c)
    again = i > 0 and _country(cs[i - 1]) == _country(c)
    two = i + 1 < len(cs) and _country(cs[i + 1]) == _country(c)
    return (f'<tr{" class=\"on\"" if two else ""}><td class="{indchart.CELL}">{indchart.button(f"{sid}.{c}", x["p"])}'
            f"{line_name(d, c, x, again)}</td>")


# ---------------------------------------------------------------- cells

def figure(d, r, col):
    """One country's figure in the column 'first' or 'now', with its changes; '' where there is none."""
    from .indicators import grey, num, signed, yoy_text
    v = r.get(col)
    if v is None:
        return ""
    c, y = {"first": (r.get("chg"), r.get("yoy")), "printed": (r.get("chg_printed"), None)}.get(
        col, (r.get("chg_now"), r.get("yoy_now")))
    unit = (d.get("now") or {}).get("unit") if col == "now" else r.get("unit")
    if d.get("kind") == "rate":
        return f"{num(v, 2)}%" + (f", {signed(c, 2)} pt" if c else "")
    if unit == "percent":
        nd = 2 if d.get("how") == "registered" else 1
        return (f"{num(v, nd)}%" + (f", {signed(round(c, nd), nd)} pt" if c is not None else "")
                + (f" ({signed(round(y, nd), nd)} pt {grey('y/y')})" if y is not None else ""))
    if unit == "millions of dollars":
        return (f"${num(v / 1000, 2)}bn" + (f", {signed(round(c / 1000, 2), 2)}bn" if c is not None else "")
                + (f" ({cover(r)})" if cover(r) and col == "now" else ""))
    return num(v) + (f", {signed(c)}%" if c is not None else "") + yoy_text(y)


def cover(r):
    """The months of imports the reserves would pay for (STYLE 7)."""
    from .indicators import grey, num
    return f"{num(r['cover'])} {grey('mo.' + (' est.' if r.get('cover_est') else ''))}" if r.get("cover") is not None else ""


def parts(d, r, col):
    """One country's figure as its columns (STYLE 5): [figure, change on the month, change on the year]."""
    from .indicators import grey, num, signed
    v = r.get(col)
    if v is None:
        return ["—", "", ""]
    c, y = {"first": (r.get("chg"), r.get("yoy")), "printed": (r.get("chg_printed"), None)}.get(
        col, (r.get("chg_now"), r.get("yoy_now")))
    unit = (d.get("now") or {}).get("unit") if col == "now" else r.get("unit")
    if d.get("kind") == "rate":
        return [f"{num(v, 2)}%", f"{signed(c, 2)} pt" if c else "", ""]
    if unit == "percent":
        nd = 2 if d.get("how") == "registered" else 1
        return [f"{num(v, nd)}%", f"{signed(round(c, nd), nd)} pt" if c is not None else "",
                f"{signed(round(y, nd), nd)} pt {grey('y/y')}" if y is not None else ""]
    if unit == "millions of dollars":
        return [f"${num(v / 1000, 2)}bn", f"{signed(round(c / 1000, 2), 2)}bn" if c is not None else "", cover(r)]
    return [num(v), f"{signed(c)}%" if c is not None else "", f"{signed(y)}% {grey('y/y')}" if y is not None else ""]


def heads(name):
    """The three columns' heads (STYLE 5)."""
    return f'<th>{name}</th><th>Change</th><th aria-label="On the year"></th>'


def _cells(d, r, col):
    """The three columns' cells, the source on hover of the figure."""
    from .indicators import esc
    f, c, y = parts(d, r, col)
    return f'<td class="abn"><span title="{esc(_tip(d, r, col))}">{f}</span></td><td class="abn">{c}</td><td class="abn">{y}</td>'


def _tip(d, r, col):
    from .indicators import exact
    now = d.get("now") or {}
    if col != "now":
        return "; ".join(x for x in (exact(r[col], r.get("unit")), r.get("source")) if x)
    return (f'{now.get("source", "")}: {exact(r["now"], now.get("unit"))}'
            + (f'; {r["count"]:,} registered' if r.get("count") else ""))


def _cell(d, r, col):
    from .indicators import esc
    t = figure(d, r, col)
    return f'<span title="{esc(_tip(d, r, col))}">{t}</span>' if t else "—"


def base(s, r):
    """The index's base, where the month's countries share one."""
    from .indicators import base_of
    b = {base_of((s["of"][c].get("now") or {}).get("unit")) for c, x in r["by"].items() if x.get("now") is not None}
    return b.pop() if len(b) == 1 else None


def _lines(s, r):
    """[(country, its series, its row)] of a month, those with a figure."""
    return [(c, s["of"][c], r["by"][c]) for c in LINE
            if c in r["by"] and any(r["by"][c].get(k) is not None for k in COLS)]


def rate_col(x):
    """The column a bank rate is taken from (STYLE 3)."""
    return next(k for k in COLS if x.get(k) is not None)


def table(rows, year, href, aid="", cap=""):
    """rows: [(sid, s, r)] of a section; href(sid): the measure's statement; aid, cap: the div's id attribute and caption."""
    from .indicators import date_label, esc, grey, period_label
    rows = [x for x in rows if _lines(x[1], x[2])]
    main, rate = [x for x in rows if x[0] != RATE], [x for x in rows if x[0] == RATE]
    if not rows:
        return ""

    def head(sid, s, r, span):
        b = base(s, r)
        return (f'<tr class="g"><th colspan="{span}"><a href="{esc(href(sid))}">{esc(MEASURE[sid[7:]])}</a>'
                f'{grey(f" {period_label(r["p"])}" + (f" ({b})" if b else " (and in months of imports)" if sid == "abroad-reserves" else ""))}</th></tr>')
    out = f'<div class="ind ind-sep ind-ab"{aid}>{cap}'
    if main:
        first = any(x.get("first") is not None for _, s, r in main for _, _, x in _lines(s, r))
        out += ('<table><thead><tr><th>Country</th>' + ("<th>As first reported</th><th>Released</th>" if first else "")
                + ("<th>Revised, today</th>" if first else heads("Revised, today")) + "</tr></thead><tbody>")
        for sid, s, r in main:
            out += head(sid, s, r, 4)
            for c, d, x in _lines(s, r):
                rel = esc(date_label(x["released"], year)) if x.get("released") else "—"
                out += (_row(sid, d, c, x, [k[0] for k in _lines(s, r)])
                        + (f'<td>{_cell(d, x, "first")}</td><td class="rel">{rel}</td>' if first else "")
                        + (f'<td>{_cell(d, x, "now")}</td>' if first else _cells(d, x, "now")) + "</tr>")
        out += "</tbody></table>"
    if rate:
        out += '<table><thead><tr><th>Rate</th>' + heads("Percent") + "</tr></thead><tbody>"
        for sid, s, r in rate:
            out += head(sid, s, r, 4)
            for c, d, x in _lines(s, r):
                out += (_row(sid, d, c, x, [k[0] for k in _lines(s, r)])
                        + f'{_cells(d, x, rate_col(x))}</tr>')
        out += "</tbody></table>"
    return out + "</div>"


def master(sid, s):
    """The Indicators page's table of a measure: a line a month, a column a country."""
    from .indicators import esc, period_label
    out = ('<div class="ind ind-full"><table><thead><tr><th>Period</th>'
           + "".join(f"<th>{esc(label(s['of'][c], c))}</th>" for c in LINE if c in s["of"]) + "</tr></thead><tbody>")
    for r in s["rows"]:
        out += f'<tr><td class="iname"><span class="per">{esc(period_label(r["p"]))}</span></td>'
        for c in LINE:
            if c in s["of"]:
                x = r["by"].get(c) or {}
                f, n = (figure(s["of"][c], x, k) for k in ("first", "now"))
                if sid == RATE:
                    f, n = "", figure(s["of"][c], x, rate_col(x)) if x else ""
                out += "<td>" + (f"{f} at first; {n or '—'} today" if f else n or "—") + "</td>"
        out += "</tr>"
    return out + "</tbody></table></div>"


def problems(data):
    """For ./bib check: a first figure without its issue, unit and source; a figure today in a series that names no source."""
    out = []
    for sid in SERIES:
        s = data.get(sid)
        for r in (s or {}).get("rows", []):
            for c, x in r["by"].items():
                if x.get("first") is not None and not (x.get("released") and x.get("unit") and x.get("source")):
                    out.append((sid, f"{r['p']}, {label(s['of'][c], c)}: first figure without its issue, unit or source"))
                if x.get("now") is not None and not (s["of"][c].get("now") or {}).get("source"):
                    out.append((sid, f"{r['p']}, {label(s['of'][c], c)}: a figure today and no source named"))
    return out
