"""The month tables' tints and charts (the owner's choice from the chart gallery, Oct. 28, 2026: the heatmap, "the
'hot/inflationary/bullish/high-demand'-sign readings in green and 'cold/deflationary/bearish/weak-demand'-sign readings
in brown"; the FRED-alike, "just the level and year-over-year, and default every chart to year-over-year except the UE
rate and the instrument rates"; both to fit a phone). The prototype: claude.ai artifact "Month Indicators Prototype".

STYLE (settled; keep it):
 1. The tint. A value cell of the economic indicators table and of Money and credit (both its blocks: the rates, and the real
    rates and money stock after them, indicators STYLE 19) is tinted by its period's move:
    green on the hot side (prices, output, jobs, money, debt or nominal interest rates rising, unemployment falling;
    a real rate falling; a gap below zero), brown on the cold. HOT gives each series' sign; a series not in it is not
    tinted. The move: the change from the period before (chg, chg_now: each column its own); for the gaps (LEVEL),
    the level itself; for the price indexes, the CPI, the WPI and the deflator (YOY), the change from a year earlier
    (the owner's request, Nov. 4, 2026), as 4 reads it, each column its own: the figure the cell prints, "(+1.9% y/y)"
    (the deflator's, the same quarter a year earlier in the same release: tools/indicators/make_indicators.py). The depth: the move against the
    series' usual move over the calendar's span, column by column: |move| / (2.2 sd), the sd a change's standard
    deviation, a level's or a year-over-year change's root mean square, capped at 1, mixed from nothing at 10
    percent to 72 at the cap, so a pale cell is an ordinary month and a deep one a rare month. A move of exactly
    zero takes no tint. The Released cell takes its first-reported figure's tint (the owner's request, Nov. 4, 2026).
 2. The key: one muted line under the indicators table names the tint ("Tint: green, the hot side ...; brown, the
    cold"), once a table.
 3. The chart. A tap or click in a charted row's name cell (CELL, the pointer a hand) opens a row beneath it, but on
    the name's own link, which goes to its statement of concepts as any link does (the owner, Nov. 4, 2026: "Make that
    change"). The period beside the name carries an empty onclick: a phone's touch adjustment otherwise snaps a tap
    on it to the nearby link (indicators.py, name_cell) (the owner's request, Nov. 4, 2026: "Clicking on the cells containing the
    name of a graphed indicator should expand the graph"); the small button before the name (▸, "Chart" to screen
    readers) stays, the keyboard's way in. The opened row is the table's width: the series over the calendar's span, as first
    reported (solid, the accent) and today (dashed, muted), a band at the row's period; a switch Level | Year over
    year, the default year over year but where the series is a rate or ratio in percent (unemployment, the interest
    rates, the real rates and gaps, the ratios to GNP: LEVEL_DEFAULT, every series whose change is in points); a
    line under it reads the period the pointer is at (the row's own at first). Tapped again, closed.
 4. Year over year: the release's own figure where it printed one (yoy, yoy_now); else, in each column's own figures,
    the change from twelve months (four quarters, a year) before: percent for a level, points for a rate; a first-
    reported figure whose base or unit differs from the year before's (an index rebased) gives none.
 5. Nothing heavy in the page: the figures (one JSON file for all the charted series, build/ind/charts-<hash>.json)
    and uPlot (vendored, sources/vendor/uplot-1.6.30/, MIT; build/ind/) load at the first tap. Opened as a file, not
    through a server, no chart draws.
 6. Charted: every row of the month's tables (the owner, Jan. 1, 2027: "give them each a chart!"), the war's excepted. A
    row that stacks several figures (the budgets, the debt's owners, the reserves, oil trade, approval: `lines`) has one
    chart and a switch before Level | Year over year, its labels the row's own, so each figure is drawn by the same chart;
    it opens on the row's balance, or its total. Abroad, a chart a country (abroad-cpi.uk). Dollars in $bn, oil in
    m b/d, as the cells. A figure that crosses zero (SIGNED) changes by a difference, never a percent; a poll has no
    year over year, its readings falling on no fixed dates. A line of fewer than 30 figures shows its points. A row with
    one of the two columns alone draws and names only that one, solid. A figure
    noted as a misprint is left out of the line.
"""
import calendar
import datetime
import hashlib
import json
import math
import os
import shutil

from . import store

VENDOR = os.path.join(store.ROOT, "sources", "vendor", "uplot-1.6.30")
OUT = os.path.join(store.ROOT, "build", "ind")

HOT = {"cpi": 1, "wpi": 1, "deflator": 1, "unemployment": -1, "payrolls": 1, "industrial-production": 1, "gnp": 1,
       "real-gnp": 1, "public-debt": 1, "debt-gnp": 1, "money-m1": 1, "money-m1-time": 1, "money-m2": 1,
       "discount-rate": 1, "federal-funds": 1, "prime-rate": 1, "treasury-bill": 1, "treasury-10-year": 1,
       "corporate-aaa": 1, "corporate-baa": 1, "mortgage-fha": 1, "mortgage-conventional": 1,
       "mortgage-conventional-eff": 1, "unit-labor-cost": 1, "compensation-hour": 1,
       "real-bill-cpi": -1, "real-10-cpi": -1, "real-bill": -1, "real-10": -1, "taylor-gap": -1, "rstar-gap": -1,
       "spread": 1}
LEVEL = {"taylor-gap", "rstar-gap"}
YOY = {"cpi", "wpi", "deflator"}          # the price indexes: tinted by the change from a year earlier (STYLE 1)
SIGNED = {"balance", "primary", "merchandise", "goods_services", "net", "free-reserves", "cover"}     # may cross zero (STYLE 6)
SPAN = ("1960-01-01", "1968-12-31")              # the tint's usual move (STYLE 1)
CHART_SPAN = ("1960-01-01", "1970-12-31")


def _end(p):
    from .indicators import period_end
    return period_end(p)


def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool)


_YY = {}


def _yoys(s, which):
    """{period: change from a year earlier} in a column's own figures (STYLE 4), for YOY's tint: the figure the cell
    prints (yoy, yoy_now)."""
    k = (s["id"], which)
    if k not in _YY:
        rows = sorted(s.get("rows", []), key=lambda r: _end(r["p"]))
        _YY[k] = {str(r["p"]): _yoy(s, rows, i, which) for i, r in enumerate(rows)}
    return _YY[k]


def _move(s, r, which):
    """A row's move for the tint: its change from the period before, the level for LEVEL, the change from a year
    earlier for YOY."""
    if s["id"] in YOY:
        return _yoys(s, which).get(str(r["p"]))
    return r.get(which if s["id"] in LEVEL else {"first": "chg", "now": "chg_now"}[which])


def _moves(s, which):
    """The tint's moves over the span."""
    return [m for r in s.get("rows", []) if SPAN[0] <= str(_end(r["p"])) <= SPAN[1] and _num(m := _move(s, r, which))]


_SD = {}


def _sd(s, which):
    """The usual move: a change's standard deviation; a level's or a year-over-year change's root mean square (they
    are not about zero)."""
    k = (s["id"], which)
    if k not in _SD:
        xs = _moves(s, which)
        if len(xs) < 4:
            _SD[k] = None
        elif s["id"] in LEVEL or s["id"] in YOY:
            _SD[k] = math.sqrt(sum(x * x for x in xs) / len(xs)) or None
        else:
            m = sum(xs) / len(xs)
            _SD[k] = math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1)) or None
    return _SD[k]


def tint(sid, s, r, which):
    """(class, style) for a value cell: STYLE 1. Empty where the series has no sign or the move is missing."""
    sign = HOT.get(sid)
    if not sign or not s:
        return "", ""
    sd = _sd(s, which)
    v = _move(s, r, which)
    if sd is None or not _num(v) or v == 0:
        return "", ""
    z = min(abs(v) / sd / 2.2, 1.0)
    cls = "tH" if (v > 0) == (sign > 0) else "tC"
    return cls, f"--tz:{round(10 + 62 * z)}%"


def _view(s, key, rows, unit, **kw):
    """One figure of a row as a series of its own: rows [{p, first, now}]."""
    return {"id": key, "freq": s.get("freq"), "rows": rows, "now": {"unit": unit}, **{"name": s.get("name", ""), **kw}}


def _scaled(v, unit):
    if not _num(v):
        return None
    return round(v / 1000, 4) if "millions" in (unit or "") else v


def _stack(s, keys):
    """[(label, view)] of a row that stacks several figures, in $bn."""
    now_u, then_u = (s.get("now") or {}).get("unit"), (s.get("then") or {}).get("unit")

    def part(r, col, k):
        v = r.get(col)
        return _scaled(v.get(k), (r.get("unit") or then_u) if col == "first" else now_u) if isinstance(v, dict) else None
    return [(lab, _view(s, k, [{"p": r["p"], "first": part(r, "first", k), "now": part(r, "now", k)} for r in s["rows"]],
                        "$bn")) for k, lab in keys]


def _misprint(r):
    """A figure the row's note calls a misprint: a gap in the line, not a fall (STYLE 6)."""
    return "as printed" in (r.get("note") or "")


def _oil(sid, s):
    from . import oil
    if sid == "oil-trade":
        def first(r, kind):
            v = r.get("first") or {}
            return sum(oil._bbl(v.get(f"{x}_{kind}"), r.get("unit")) for x in ("crude", "product")) / oil._days(r["p"]) / 1e6
        out = []
        for k, lab in (("imports", "Imports"), ("exports", "Exports"), ("net", "Net")):
            out.append((lab, _view(s, k, [{"p": r["p"], "noted": bool(r.get("note")), "first": None if not r.get("first") or _misprint(r) else
                                           round(first(r, "imports") - first(r, "exports") if k == "net" else first(r, k), 3)}
                                          for r in s["rows"]], "m b/d")))
        return out
    if sid == "oil-trade-year":
        return [(lab, _view(s, k, [{"p": r["p"], "now": _num((r.get("now") or {}).get(k)) and r["now"][k] / 1000}
                                   for r in s["rows"]], "m b/d"))
                for k, lab in (("imports", "Imports"), ("exports", "Exports"), ("net", "Net"))]

    def level(r, col):
        if col == "first" and _misprint(r):
            return None
        v = oil._level(sid, {k: x for k, x in r.items() if k != "note"}, col)
        return None if v is None else round(v, 3)
    return [("", _view(s, sid, [{"p": r["p"], "first": level(r, "first"), "now": level(r, "now"), "noted": bool(r.get("note"))}
                                for r in s["rows"]], "bn bbl" if sid == "oil-reserves" else "m b/d"))]


def lines(sid, s):
    """[(key, [(label, view)], the one it opens on)]: a row's chart, its figures each a series (STYLE 6)."""
    from . import abroad, finance, oil
    from .indicators import FIELD_LABEL
    kind = s.get("kind")
    if kind == "war" or not s.get("rows"):
        return []
    if kind == "abroad":
        out = []
        for c, d in s["of"].items():
            rows = [{**r["by"][c], "first": r["by"][c].get("first", r["by"][c].get("printed"))} for r in s["rows"] if c in r["by"]]
            if d.get("freq") == "A":                     # one figure a year, whatever month's line it stands in
                rows = list({r["p"]: r for r in rows}.values())
            if any(_num(r.get("cover")) for r in rows):           # reserves: the figure, and the months of imports it pays for
                name = f'{s["name"]}: {abroad.label(d, c)}'
                out.append((f"{sid}.{c}", [
                    ("Reserves", _view(d, sid[7:], [{"p": r["p"], "now": _scaled(r.get("now"), "millions")} for r in rows], "$bn", name=name)),
                    ("Months of imports", _view(d, "cover", [{"p": r["p"], "now": r.get("cover")} for r in rows], "months", name=name))], 0))
                continue
            out.append((f"{sid}.{c}", [("", {**d, "id": sid[7:], "name": f'{s["name"]}: {abroad.label(d, c)}', "rows": rows})], 0))
        return out
    if kind == "poll":
        keys = (("approve", "Approve"), ("disapprove", "Disapprove"), ("dem", "Dem."), ("ind", "Ind."), ("rep", "Rep."))
        rows = [r for r in s["rows"] if r.get("from")]
        return [(sid, [(lab, _view(s, k, [{"p": str(r["from"]), "d": str(r["to"]), "first": (r.get("first") or {}).get(k),
                                           "now": (r.get("today") or {}).get(k)} for r in rows], "percent", kind="poll"))
                       for k, lab in keys], 0)]
    if sid in oil.SERIES:
        v = _oil(sid, s)
        return [(sid, v, len(v) - 1)]
    if sid == "debt-gdp-omb":
        v = _stack(s, (("public", "Held by the public"), ("gross", "Gross")))
        for _, x in v:
            x.update(change="pts", now={"unit": "percent"})
        return [(sid, v, 0)]
    if s.get("fields"):
        lab = dict(finance.OWN + finance.RES + finance.GS)
        v = _stack(s, [(k, lab.get(k) or FIELD_LABEL.get(k, k.capitalize())) for k in s["fields"]])
        if sid == "reserve-assets":          # today's figure is the IMF's, without the gold: beside the same then
            u = (s.get("now") or {}).get("unit")
            less = [{"p": r["p"], "now": _scaled(r.get("now"), u), "first": None if not isinstance(r.get("first"), dict)
                     or not _num(r["first"].get("total")) or not _num(r["first"].get("gold")) else
                     _scaled(r["first"]["total"] - r["first"]["gold"], r.get("unit") or (s.get("then") or {}).get("unit"))}
                    for r in s["rows"]]
            v.append(("Excl. gold", _view(s, "less-gold", less, "$bn")))
        v = [x for x in v if _some(x[1])]
        ids = [x["id"] for _, x in v]
        return [(sid, v, next((ids.index(k) for k in ("primary", "balance", "total", "goods_services") if k in ids), 0))]
    return [(sid, [("", s)], 0)]


def _some(s):
    """Whether a column has the two figures a line needs."""
    return any(sum(_num(r.get(c)) for r in s.get("rows", [])) > 1 for c in ("first", "now"))


def chartable(sid, s):
    return bool(s) and any(_some(v) for _, vs, _ in lines(sid, s) for _, v in vs)


def level_default(sid, s):
    return (sid in SIGNED or sid in ("unemployment", "discount-rate") or s.get("kind") in ("rate", "derived", "fx", "poll")
            or s.get("change") == "pts")


def _back(s):
    return {"M": 12, "Q": 4}.get(s.get("freq"), 1)


def _year_before(s, rows, i):
    """The index of the row a year earlier: by its date, so a month the source leaves out shifts nothing."""
    d = _date(rows[i])
    for k in range(min(i, _back(s)), 0, -1):
        e = _date(rows[i - k])
        if (e.year, e.month) == (d.year - 1, d.month):
            return i - k
    return None


def _yoy(s, rows, i, field):
    r = rows[i]
    own = r.get("yoy" if field == "first" else "yoy_now")
    if _num(own):
        return own
    k = _year_before(s, rows, i)
    if k is None or not _num(r.get(field)) or not _num(rows[k].get(field)):
        return None
    if field == "first" and (rows[k].get("unit") != r.get("unit") or r.get("noted") or rows[k].get("noted")):
        return None
    a, b = r[field], rows[k][field]
    if s.get("kind") == "poll":
        return None
    if s["id"] in SIGNED:
        return round(a - b, 2)
    if s.get("change") == "pts" or s.get("kind") in ("rate", "derived"):
        return round(a - b, 2)
    return round((a / b - 1) * 100, 2) if b else None


def payload(data):
    """{key: a chart's figures}; a row of several figures {key: {m: [figures, each with its label l], d: the first shown}}."""
    out = {}
    for sid, s in data.items():
        for key, vs, d in lines(sid, s):
            ms = [(lab, _figures(v)) for lab, v in vs]
            if len(ms) == 1:
                if ms[0][1]:
                    out[key] = ms[0][1]
            elif any(f for _, f in ms):
                out[key] = {"m": [{"l": lab, **(f or {"t": []})} for lab, f in ms], "d": d}
    return out


def _date(r):
    return datetime.date.fromisoformat(r["d"]) if r.get("d") else _end(r["p"])


def _figures(s):
    """One line's figures over the span; None where it has none."""
    if not _some(s):
        return None
    sid = s["id"]
    rows = sorted((r for r in s["rows"] if CHART_SPAN[0] <= str(_date(r)) <= CHART_SPAN[1]), key=_date)
    if not rows:
        return None
    ts = [calendar.timegm(_date(r).timetuple()) for r in rows]
    num = lambda v: v if _num(v) else None
    unit = (s.get("now") or {}).get("unit") or next((r.get("unit") for r in rows if r.get("unit")), "")
    return {"n": s["name"], "t": ts, "p": [str(r["p"]) for r in rows],
            "a": [num(r.get("first")) for r in rows], "b": [num(r.get("now")) for r in rows],
            "ya": [_yoy(s, rows, i, "first") for i in range(len(rows))],
            "yb": [_yoy(s, rows, i, "now") for i in range(len(rows))],
            "u": unit, "lv": level_default(sid, s),
            "yy": "diff" if sid in SIGNED else
                  "pts" if (s.get("change") == "pts" or s.get("kind") in ("rate", "derived")) else "pct"}


def _put(rel, data):
    path = os.path.join(store.ROOT, "build", rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not os.path.exists(path):          # whole or not at all: a killed build leaves no part file under the name
        tmp = f"{path}.{os.getpid()}.tmp"
        with open(tmp, "wb") as f:
            f.write(data)
        os.replace(tmp, path)
    return rel


def assets(data):
    """Write the charts' figures and uPlot beside the pages (STYLE 5); their paths from a page."""
    body = json.dumps(payload(data), separators=(",", ":")).encode()
    js = open(os.path.join(VENDOR, "uPlot.iife.min.js"), "rb").read()
    return (_put(f"ind/charts-{hashlib.sha1(body).hexdigest()[:10]}.json", body),
            _put("ind/uPlot-1.6.30.iife.min.js", js))


CELL = "iname ichc"      # the name cell of a charted row: the whole cell opens and closes the chart (STYLE 3)


def name_td(sid, s, name):
    """A row's name cell, its chart's button before the name where the row has one."""
    btn = button(sid) if chartable_id(sid, s) else ""
    return f'<td class="{CELL if btn else "iname"}">{btn}{name}</td>'


_CH = {}


def chartable_id(sid, s):
    """chartable, worked out once a series (it reads every row)."""
    hit = _CH.get(sid)
    if hit is None or hit[0] is not s:
        hit = _CH[sid] = (s, chartable(sid, s))
    return hit[1]


def button(sid, p=None):
    """p: the row's period, where the row does not print it beside the name (a country's, a poll's)."""
    at = f' data-p="{p}"' if p else ""
    return f'<button type="button" class="ich" data-s="{sid}"{at} aria-expanded="false" aria-label="Chart">▸</button>'


KEY = ('<p class="ind-key"><span class="sw tH" style="--tz:60%"></span> the hot side (prices, output, jobs, money, '
       'debt or rates rising; unemployment falling; a real rate falling) · <span class="sw tC" style="--tz:60%"></span> '
       'the cold; deeper, a rarer move. A tap beside a row\'s name, or on ▸, opens its chart.</p>')


def css():
    up = open(os.path.join(VENDOR, "uPlot.min.css"), encoding="utf-8").read()
    return """<style>
:root{--ind-hot:#2E7D4F;--ind-cold:#8A5A2B}
@media (prefers-color-scheme: dark){:root:not([data-theme="light"]){--ind-hot:#5DBB86;--ind-cold:#C9955E}}
:root[data-theme="dark"]{--ind-hot:#5DBB86;--ind-cold:#C9955E}
div.ind td.tH{background:color-mix(in srgb,var(--ind-hot) var(--tz),transparent)}
div.ind td.tC{background:color-mix(in srgb,var(--ind-cold) var(--tz),transparent)}
div.ind .ind-key{margin:.25rem 0 0;font-family:var(--sans);font-size:.72rem;color:var(--muted)}
div.ind .ind-key .sw{display:inline-block;width:1.6em;height:.8em;vertical-align:-.05em;border:1px solid var(--rule)}
div.ind .ind-key .sw.tH{background:color-mix(in srgb,var(--ind-hot) var(--tz),transparent)}
div.ind .ind-key .sw.tC{background:color-mix(in srgb,var(--ind-cold) var(--tz),transparent)}
div.ind button.ich{all:unset;cursor:pointer;color:var(--muted);font-size:.8em;padding:0 .3em 0 0;display:inline-block;transition:transform .15s}
div.ind button.ich[aria-expanded="true"]{transform:rotate(90deg)}
div.ind button.ich:focus-visible{outline:2px solid var(--accent);outline-offset:1px}
div.ind td.ichc{cursor:pointer;-webkit-tap-highlight-color:transparent}
div.ind tr.ichd>td{padding:.4rem 0 .8rem;white-space:normal}
div.ind .ich-tools{display:flex;flex-wrap:wrap;gap:.3rem .8rem;align-items:center;font-size:.75rem;color:var(--muted);margin-bottom:.3rem}
div.ind .ich-seg{display:inline-flex;border:1px solid var(--rule);border-radius:5px;overflow:hidden}
div.ind .ich-seg button{all:unset;cursor:pointer;padding:.15rem .55rem;color:var(--ink)}
div.ind .ich-seg[hidden]{display:none}
div.ind .ich-seg button+button{border-left:1px solid var(--rule)}
div.ind .ich-seg button[aria-pressed="true"]{background:var(--ink);color:var(--bg)}
div.ind .ich-key i{display:inline-block;width:16px;border-top:2px solid var(--accent);vertical-align:middle;margin:0 .3em 0 .6em}
div.ind .ich-key i.d{border-top:2px dashed var(--muted)}
div.ind .ich-box{width:100%;min-height:190px}
div.ind .ich-ro{font-size:.75rem;color:var(--ink);margin-top:.2rem;min-height:1.2em}
""" + up + "\n</style>"


SCRIPT = r"""<script>
(function(){
var DATA=null,LIB=null;
function load(cfg){
  if(!LIB)LIB=new Promise(function(ok,no){var s=document.createElement("script");s.src=cfg.lib;s.onload=ok;s.onerror=no;document.head.appendChild(s);});
  if(!DATA)DATA=fetch(cfg.data).then(function(r){return r.json();});
  return Promise.all([LIB,DATA]).then(function(x){return x[1];});
}
function tok(n){return getComputedStyle(document.documentElement).getPropertyValue(n).trim()||"#888";}
var MON=["Jan.","Feb.","Mar.","Apr.","May","June","July","Aug.","Sept.","Oct.","Nov.","Dec."];
function plab(p){var d=/^(\d{4})-(\d{2})-(\d{2})$/.exec(p);if(d)return MON[+d[2]-1]+" "+(+d[3])+", "+d[1];if(/^\d{4}-\d{2}$/.test(p))return MON[+p.slice(5,7)-1]+" "+p.slice(0,4);var m=/^(\d{4})Q(\d)$/.exec(p);return m?"Q"+m[2]+" "+m[1]:p;}
function fmt(v,yoy,S){if(v==null)return "—";var s=(Math.abs(v)<10?v.toFixed(2):Math.abs(v)<1000?v.toFixed(1):Math.round(v).toLocaleString());if(yoy)return (v>0?"+":"")+s+(S.yy=="pct"?"%":S.yy=="pts"?" pt":"");return s+(S.lv&&/percent|pts|points/.test(S.u||"percent")?"%":"");}
function open(btn,cfg){
  var tr=btn.closest("tr"),nx=tr.nextElementSibling;
  if(nx&&nx.classList.contains("ichd")){nx.remove();btn.setAttribute("aria-expanded","false");return;}
  btn.setAttribute("aria-expanded","true");
  var d=document.createElement("tr");d.className="ichd";var td=document.createElement("td");td.colSpan=tr.children.length;d.appendChild(td);tr.after(d);
  td.innerHTML='<div class="ich-tools"><span class="ich-seg"><button type="button" data-m="level">Level</button><button type="button" data-m="yoy">Year over year</button></span><span class="ich-key"></span></div><div class="ich-box"></div><div class="ich-ro">Loading…</div>';
  var sid=btn.dataset.s,per=(tr.querySelector(".per")||{}).textContent||"";
  load(cfg).then(function(all){
    var S=all[sid];if(!S){td.querySelector(".ich-ro").textContent="No figures to chart.";return;}
    var M=S.m,L=M&&M[S.d];if(M)S=L;
    var mode=S.lv?"level":"yoy",u=null,box=td.querySelector(".ich-box"),ro=td.querySelector(".ich-ro");
    var at=btn.dataset.p,here,A,B,sw=td.querySelectorAll(".ich-seg button[data-m]");
    function pick(){here=at?S.p.indexOf(at):S.p.map(plab).indexOf(per.trim());
      var some=function(x){return x.some(function(v){return v!=null;});};sw[0].parentNode.hidden=!(some(S.ya)||some(S.yb));A=some(S.a);B=some(S.b);
      td.querySelector(".ich-key").innerHTML=(A?"<i></i>as first reported":"")+(B?(A?'<i class="d"></i>':"<i></i>")+"today":"");}
    if(M){var sg=document.createElement("span");sg.className="ich-seg";M.forEach(function(x){if(!x.t.length)return;
      var b=document.createElement("button");b.type="button";b.textContent=x.l;b.setAttribute("aria-pressed",String(x==S));
      b.addEventListener("click",function(){S=x;mode=S.lv?"level":"yoy";[].forEach.call(sg.children,function(y){y.setAttribute("aria-pressed",String(y==b));});pick();draw();});
      sg.appendChild(b);});td.querySelector(".ich-tools").prepend(sg);}
    pick();
    function say(i){if(i==null||i<0){ro.textContent="";return;}var y=mode=="yoy";ro.textContent=plab(S.p[i])+": "+[A&&"as first reported "+fmt((y?S.ya:S.a)[i],y,S),B&&"today "+fmt((y?S.yb:S.b)[i],y,S)].filter(Boolean).join("; ")+(y?" from a year before":"");}
    function draw(){
      var y=mode=="yoy",a=y?S.ya:S.a,b=y?S.yb:S.b;
      sw.forEach(function(x){x.setAttribute("aria-pressed",String(x.dataset.m==mode));});
      if(u){u.destroy();u=null;}
      var w=Math.max(260,box.clientWidth||td.clientWidth||320),pt=function(z){return {show:z.filter(function(v){return v!=null;}).length<30,size:4};};
      var opts={width:w,height:190,legend:{show:false},cursor:{y:false,points:{size:6}},scales:{x:{time:true}},
        axes:[{stroke:tok("--muted"),grid:{stroke:tok("--rule"),width:1},ticks:{stroke:tok("--rule")},font:"11px sans-serif"},
              {stroke:tok("--muted"),grid:{stroke:tok("--rule"),width:1},ticks:{stroke:tok("--rule")},size:46,font:"11px sans-serif"}],
        series:[{},{stroke:tok("--accent"),width:1.6,spanGaps:false,points:pt(a)},{stroke:tok(A?"--muted":"--accent"),width:A?1.4:1.6,dash:A?[4,3]:[],spanGaps:false,points:pt(b)}],
        hooks:{setCursor:[function(uu){say(uu.cursor.idx==null?here:uu.cursor.idx);}],
               drawClear:[function(uu){if(here<0)return;var ctx=uu.ctx,x=uu.valToPos(S.t[here],"x",true),x2=here+1<S.t.length?uu.valToPos(S.t[here+1],"x",true):x+4;var x1=here>0?uu.valToPos(S.t[here-1],"x",true):x-4;ctx.save();ctx.fillStyle=tok("--rule");ctx.globalAlpha=.55;ctx.fillRect((x1+x)/2,uu.bbox.top,Math.max(3,(x2-x1)/2),uu.bbox.height);ctx.restore();}]}};
      u=new uPlot(opts,[S.t,a,b],box);say(here);
    }
    sw.forEach(function(x){x.addEventListener("click",function(){mode=x.dataset.m;draw();});});
    draw();
    var ro2=new ResizeObserver(function(){if(u){var w=Math.max(260,box.clientWidth);if(Math.abs(w-u.width)>8)u.setSize({width:w,height:190});}});ro2.observe(box);
  }).catch(function(){td.querySelector(".ich-ro").textContent="The chart could not be loaded (opened as a file? serve the pages).";});
}
document.addEventListener("click",function(e){
  if(!e.target.closest||e.button>0)return;
  var b=e.target.closest("button.ich");
  if(!b){var c=e.target.closest("td.ichc");if(!c||e.target.closest("a[href]"))return;b=c.querySelector("button.ich");if(!b)return;}
  e.preventDefault();e.stopPropagation();open(b,window.ICH);},true);   /* capture: before the reader's link handler (STYLE 3) */
})();
</script>"""


def head_and_tail(data):
    """The page's additions: styles in the head; the chart's paths and script before the body's end."""
    dpath, lpath = assets(data)
    tail = (f'<script>window.ICH={{data:{json.dumps(dpath)},lib:{json.dumps(lpath)}}};</script>' + SCRIPT)
    return css(), tail


def problems():
    out = []
    for f in ("uPlot.iife.min.js", "uPlot.min.css", "LICENSE"):
        if not os.path.exists(os.path.join(VENDOR, f)):
            out.append(("indchart", f"sources/vendor/uplot-1.6.30/{f}: missing"))
    return out
