"""Economic indicators in the calendar, filed by the period they report on.

    indicators/<id>.yaml   one series: its definitions then and now, and one row per reporting
                           period (p: 1961-03, 1961Q2, FY1962, 1961) with the figure as first
                           reported, its release date and source, and the figure as revised today.
                           Made by tools/indicators/make_indicators.py; see that script.

Filing. Each calendar month section whose dates hold the last day of a period carries that
period's figures in a table under its heading: months in their month, quarters in the quarter's
last month, fiscal years (ending June 30) in June, calendar years in December. Periods that end
before the first dated section go to it. Concepts and sources (the owner's rule, Oct. 21, 2026): one master text,
indicators/concepts.yaml, tagged by series and by the periods each piece concerns (tools/bib/concepts.py); each
calendar page writes, after the month table where a series first appears on it, a servant: that page's series, only
what concerns the periods it files; each row's name links to its servant on the page, else to the master,
build/indicators.html, which also holds every series' full table.

STYLE (settled; keep it, and fix anything that drifts from it):
 1. Columns: Indicator | As first reported | Released | Revised, today (the Released cell in its figure's tint:
    tools/bib/indchart.py, STYLE 1). Gallup's approval (kind: poll) in a table
    of its own under it (and under Money and credit, Exchange rates and gold and Oil: 19), set off by a double gray rule, centered, three-quarters of the table's width (the last row above a rule has none)
    and its own caption ("Presidential approval, Gallup"; the first table's
    "Economic indicators"; the set's caption centered, the owner, Nov. 4, 2026; its divisions' headings, Money and credit, Exchange rates and gold, Oil, Presidential approval, left-aligned, Nov. 5, 2026: .ind-div), on the same plan: Reading (with the field dates) | As published | Released | Today. "Released" is the date the
    first-reported figure was published (or the Economic Report transmitted); its source shows on
    hover.
 2. Periods: "Mar. 1961", "Q1 1961", "FY1962" (July 1961-June 1962), "1961".
 3. Money in the Economist's style: "$499.8bn", "$17.3bn". One scale per group: every dollar figure
    in Output, Federal finance, and International is in $bn, one decimal. The YAML keeps the source's
    own unit and precision; the exact source figure shows on hover.
 4. People: "52.0m"; changes in persons, "+24,000". Rates: "6.9%"; changes in points, "+0.1 pt".
    Indexes: one decimal, the base after in grey, "127.5 (1947-49=100)".
 5. Changes, on the same basis in both value columns (CHANGE in the script): monthly series, percent
    from the prior month, not annualized; quarterly series, percent from the prior quarter at an
    annual rate, marked "ar". Positive changes carry "+"; minus is U+2212.
    CPI, WPI, industrial production and the GNP deflator add the change from the same month (quarter) a year
    earlier, in parentheses, "y/y" in grey: "+0.1% (+1.0% y/y)". Each column computes it in its own figures:
    the year-earlier figure in the same release or Report (the deflator's, nominal over real GNP of the year-earlier
    quarter in the same release, so its rebasing of Aug. 1965 does not cross it; every quarter's release carries it),
    and today's series. Not annualized
    monthly rates: the CPI and WPI are not seasonally adjusted, and one-decimal indexes make a
    monthly rate times twelve mostly rounding.
 6. Receipts / expenditures / balance: one line each, label left, figure right-aligned in tabular
    figures; estimates as further "Balance, est." lines. A negative balance is a deficit.
 7. "—" means no figure in this column by design (a different concept, or none published);
    "n.a." means the source marks the figure not available.
 8. Concepts that are not comparable never share a row. Give each its own row, with "—" in the
    other's column: a contemporary estimate fills "As first reported", a retrospective one
    "Revised, today" (the CEA and CBO output gaps).
 9. Exception to 3: a source given in whole billions keeps its precision ("$51bn", the CEA gap),
    and a shortfall stated as a positive amount says so ("below potential").
10. In Federal finance and International the group header carries "$bn" and cells carry bare
    figures; the gold stock alone has two decimals (its monthly changes run to tens of millions). A ratio there
    carries its own "%" and its denominator in grey, "54.7% of GNP" ("of GDP" today), its change in points; net
    interest to GNP has two decimals (its quarterly changes run to hundredths). A level with a change (the gold
    stock, the public debt) and a stacked balance with a change take a last "Change" line.
    Stacked figures sit in a fixed two-column grid (label 7.5em, figure 4.2em) so they align
    down the column.
11. Source qualifiers stay: "about $28bn", "some $30–40bn"; a note the source attaches to one
    figure (NOTE in the script) shows after it in grey: "(Q1–Q3, annual rate)".
12. Definitions (DEFS, from the master, indicators/concepts.yaml): what the figure was then, what it is today, and
    pointers, in the brief's register: compact, plain, no judgment of the figures. Written once, in the master, each
    piece tagged with the periods it concerns; the calendar's servants and the Indicators page are made from it
    (tools/bib/concepts.py, its STYLE). Never write a definition into a module or a page.
13. Money and credit: a division of its own, right after the indicators table (19), set off by the same rule, with its
    own caption; the rates first, in two columns, Rate | Percent: rates are not revised, so each has one figure.
    Interest rates in percent to two decimals, as the Bulletin and H.15 print them, "3.85%"; changes in
    points, "+0.33 pt". Market rates as FRED gives them (the source on hover). The discount rate is set, not
    measured: the rate in effect at the month's end; in a month it changed, the change and, in grey, the
    Board's announcement and the day it took effect, "4.00%, +0.50 pt (announced Nov. 23; effective Nov. 24)";
    in other months the day it took effect on hover. An administered rate (discount, prime) shows a change
    only in a month it changed.
14. A release known only by its issue (the Treasury Bulletin, monthly) has its month for a date ("released:
    1962-02"), shown "Feb. 1962".
15. Oil (oil-*): a table of its own, after Exchange rates and gold and before the approval table (19), without vacant
    columns; its cells in millions of barrels a day, with changes; STYLE in tools/bib/oil.py.
16. Southeast Asia (war-*, kind: war): not in the month's tables. A table of its own, "Southeast Asia, Jan. 1966", under
    the first Monday of the month its figures refer to, in the day layout, its caption and background these tables'
    (the owner's requests, Oct. 22 and Nov. 4, 2026; tools/bib/wartable.py, its STYLE); its cells in tools/bib/war.py.
17. Money, the foreign accounts and the debt's terms (tools/bib/finance.py, its STYLE; written by
    tools/indicators/make_finance.py): the yields and mortgage rates with the rates of Money and credit (13), the money
    stock and free reserves in its second block, "Money stock and reserves", after the real rates (19); reserve assets
    and the trade balances under International; the debt's holders and length under "Federal debt" (the public debt and
    its ratios with them), $bn in its header as Federal finance; the exchange rates (and the gold price, when read) in a
    table of their own (one figure), "Exchange rates and gold", after Money and credit (19).
18. The chevrons (the owner's requests and corrections, Nov. 4, 2026): the tables that recur, each a whole, its title
    between "〈〈 " and " 〉〉", links to the same kind's before and after in the calendar, on whatever page (a bare "#"
    link, routed by calsplit.route), in the thread line's style (build.thread_nav: .tnb, muted, not underlined), the
    target's date on hover, the year added where it differs; none at the first or the last. They are: the month's set
    (one pair, on its first caption, Economic indicators: tbl-ind-<section>; Money and credit, Exchange rates and gold,
    Oil and Presidential approval are its divisions, in that order (19), under ruled lines, and take none), the Southeast Asia table
    (tools/bib/wartable.py, STYLE 2), the budget (tools/bib/budgets.py, STYLE 7) and Armed Forces Day
    (tools/bib/afday.py, STYLE 5); not the one-off blocks (an election, a bill's course). A column headed "As first
    reported" only where another column holds a later figure: where none does (the exchange rates; Oil's one-figure
    rows, all first reported; a master table), the figure's column goes unheaded, or "Figure".
19. The month's set, in order (the owner's ruling, Nov. 10, 2026: "The real rates and yield spread block should follow
    the nominal rates block in the 'money and credit' subdivision of the economic indicators table. The 'money and
    credit' subdivision should come immediately after the headline prices, employment, and output indicator
    subdivision. Then 'Exchange rates and gold'. Then 'oil'."): the indicators table (Prices, Employment, Output,
    Federal finance, Federal debt, International); Money and credit, in two blocks: the nominal rates (13), then, in
    the indicators' four columns, as each has a figure then and today, "Real rates" (the real rates, the Taylor and r*
    gaps and the yield spread: tools/indicators/make_derived.py) and "Money stock and reserves" (the money stock and
    free reserves: tools/bib/finance.py, STYLE 1), each under its group's line (MC_BLOCK); Exchange rates and gold
    (17); Oil (15); Economic indicators abroad (the owner's choice, Dec. 30, 2026: tools/bib/abroad.py, its STYLE);
    Presidential approval (1). ORDER and GROUP follow it, so the servants of the concepts
    (tools/bib/concepts.py) and the master page take their groups in the same order; the tints and charts
    (tools/bib/indchart.py) go with the rows wherever they stand.
"""
import calendar
import datetime
import functools
import os
import re

from . import store
from .markup import to_html
from . import abroad
from . import oil
from . import war
from . import finance
from . import concepts
from . import indchart

DIR = os.path.join(store.ROOT, "indicators")
ORDER = ["cpi", "wpi", "deflator", "unemployment", "payrolls", "industrial-production", "gnp", "real-gnp",
         "gap-cea", "gap-cbo", "administrative-budget", "cash-budget", "unified-budget", "federal-national-accounts",
         "federal-primary-balance", "interest-gnp", "public-debt", "debt-gnp", "debt-gdp-omb",
         "balance-of-payments", "balance-of-payments-regular", "balance-of-payments-liquidity",
         "balance-of-payments-official", "gold-stock",
         # the month's divisions in the owner's order (Nov. 10, 2026; STYLE 19): Money and credit (the nominal rates,
         # then the real rates, then the money stock and reserves: _place below), Exchange rates and gold, Oil
         "discount-rate", "federal-funds", "prime-rate", "treasury-bill", "treasury-10-year",
         "oil-production", "oil-supplied", "oil-trade", "oil-trade-year", "oil-reserves",
         *abroad.SERIES,                      # abroad, after Oil (tools/bib/abroad.py)
         # Southeast Asia, forces above casualties (tools/bib/wartable.py, STYLE 5)
         "war-strength", "war-enemy-ob", "war-enemy-ob-old", "war-enemy-snie", "war-enemy-strength-q", "war-infiltration",
         "war-rvnaf-strength", "war-fwmaf-strength", "war-air-attack", "war-air-nvn-rp",
         "war-deaths", "war-enemy-kia", "war-rvnaf-kia",
         "approval"]
DERIVED = ["real-bill-cpi", "real-10-cpi", "real-bill", "real-10", "taylor-gap", "rstar-gap", "spread"]
# real rates (tools/indicators/make_derived.py): computed from the series above; percent or points
GROUP = {"cpi": "Prices", "wpi": "Prices", "deflator": "Prices",
         "unemployment": "Employment", "payrolls": "Employment",
         "industrial-production": "Output", "gnp": "Output", "real-gnp": "Output",
         "gap-cea": "Output", "gap-cbo": "Output",
         "discount-rate": "Money and credit", "federal-funds": "Money and credit", "prime-rate": "Money and credit",
         "treasury-bill": "Money and credit", "treasury-10-year": "Money and credit",
         "administrative-budget": "Federal finance", "cash-budget": "Federal finance", "unified-budget": "Federal finance",
         "federal-national-accounts": "Federal finance", "federal-primary-balance": "Federal finance",
         "interest-gnp": "Federal finance", "public-debt": "Federal finance", "debt-gnp": "Federal finance",
         "debt-gdp-omb": "Federal finance",
         "balance-of-payments": "International", "balance-of-payments-regular": "International",
         "balance-of-payments-liquidity": "International", "balance-of-payments-official": "International",
         "gold-stock": "International",
         "oil-production": "Oil", "oil-supplied": "Oil", "oil-trade": "Oil", "oil-trade-year": "Oil",
         "oil-reserves": "Oil",
         **{x: "Economic indicators abroad" for x in abroad.SERIES},
         "war-deaths": "The war", "war-strength": "The war",
         **{x: "The war" for x in ("war-enemy-ob", "war-enemy-ob-old", "war-enemy-snie", "war-enemy-strength-q", "war-infiltration", "war-enemy-kia", "war-rvnaf-kia", "war-rvnaf-strength", "war-fwmaf-strength", "war-air-attack", "war-air-nvn-rp")},
         "approval": "Opinion"}
def _place(after, ids):
    """Put ids into ORDER after `after` (the series tools/bib/finance.py renders, kept out of the lists above)."""
    i = ORDER.index(after) + 1
    ORDER[i:i] = [x for x in ids if x not in ORDER]


# Money, the foreign accounts, the debt's terms, unit labor costs (tools/bib/finance.py; tools/indicators/make_finance.py)
_place("payrolls", finance.COSTS)
_place("debt-gdp-omb", finance.DEBT)
_place("gold-stock", finance.INTL)
_place("treasury-10-year", finance.RATES + tuple(DERIVED) + finance.MONEY + finance.FX)
GROUP.update({x: "Employment" for x in finance.COSTS})
GROUP.update({x: "Federal debt" for x in ("interest-gnp", "public-debt", "debt-gnp", "debt-gdp-omb") + finance.DEBT})
GROUP.update({x: "International" for x in finance.INTL})
GROUP.update({x: "Exchange rates and gold" for x in finance.FX})
GROUP.update({x: "Money and credit" for x in finance.RATES})
GROUP.update({x: "Real rates" for x in DERIVED})
GROUP.update({x: "Money stock and reserves" for x in finance.MONEY})
# Money and credit's second block (STYLE 19): the series with a figure then and today, in the indicators' columns
MC_BLOCK = set(DERIVED) | set(finance.MONEY)
FIELD_LABEL = {"receipts": "Receipts", "expenditures": "Expenditures", "payments": "Payments", "outlays": "Outlays",
               "balance": "Balance", "interest": "Net interest", "primary": "Primary"}
MON = ["Jan.", "Feb.", "Mar.", "Apr.", "May", "June", "July", "Aug.", "Sept.", "Oct.", "Nov.", "Dec."]

RATES = {"discount-rate", "federal-funds", "prime-rate", "treasury-bill", "treasury-10-year"}
# Definitions: each series' concepts and sources, one text, the master's (indicators/concepts.yaml, read by
# tools/bib/concepts.py): the Indicators page prints it whole; each calendar page writes servants of it (STYLE 12).
DEFS = concepts.master_texts()


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def load():
    if not os.path.isdir(DIR):
        return {}
    out = {}
    for f in sorted(os.listdir(DIR)):
        if f.endswith(".yaml") and f != "concepts.yaml":      # concepts.yaml: the master text (tools/bib/concepts.py)
            d = store.load_yaml(os.path.join(DIR, f))
            out[d["id"]] = d
    out.update(abroad.load())
    return out


# ---------------------------------------------------------------- periods and dates

@functools.lru_cache(maxsize=None)
def period_end(p):
    p = str(p)
    if p.startswith("FY"):
        return datetime.date(int(p[2:]), 6, 30)
    if "Q" in p:
        y, q = p.split("Q")
        m = 3 * int(q)
        return datetime.date(int(y), m, calendar.monthrange(int(y), m)[1])
    if re.match(r"^\d{4}$", p):
        return datetime.date(int(p), 12, 31)
    y, m = int(p[:4]), int(p[5:7])
    return datetime.date(y, m, calendar.monthrange(y, m)[1])


def period_label(p):
    p = str(p)
    if p.startswith("FY"):
        return p
    if "Q" in p:
        y, q = p.split("Q")
        return f"Q{q} {y}"
    if re.match(r"^\d{4}$", p):
        return p
    return f"{MON[int(p[5:7]) - 1]} {p[:4]}"


def date_label(iso, year=None):
    if re.match(r"^\d{4}$", str(iso)):                # a volume known by its year (the Minerals Yearbook)
        return str(iso)
    if re.match(r"^\d{4}-\d{2}$", str(iso)):          # an issue month (STYLE 14)
        return f"{MON[int(str(iso)[5:7]) - 1]} {str(iso)[:4]}"
    d = datetime.date.fromisoformat(str(iso))
    s = f"{MON[d.month - 1]} {d.day}"
    return s if year == d.year else f"{s}, {d.year}"


# ---------------------------------------------------------------- numbers

MINUS = "−"


def num(v, nd=1, comma=True):
    if v is None:
        return "n.a."
    if isinstance(v, str):
        return v
    s = f"{abs(v):,.{nd}f}" if comma else f"{abs(v):.{nd}f}"
    return (MINUS if v < 0 else "") + s


def signed(v, nd=1):
    s = f"{abs(v):,.{nd}f}"
    return ("+" if v > 0 else MINUS if v < 0 else "±") + s


def to_bn(v, unit):
    """Dollar figures to $bn: the source unit is millions or billions of dollars."""
    if v is None or isinstance(v, str):
        return v
    return v / 1000 if unit and "millions of dollars" in unit else v


def grey(t):
    return f'<span class="u">{esc(t)}</span>' if t else ""


def base_of(unit):
    """The index base or price basis worth showing after a level, from the stored unit."""
    if not unit:
        return None
    m = re.search(r"(\d{4}(?:–\d{2})?=100)", unit)
    if m:
        return m.group(1)
    m = re.search(r"(\d{4}) dollars", unit)
    if m:
        return f"{m.group(1)} dollars" if "chained" not in unit else f"chained {m.group(1)} dollars"
    return None


def chg_text(kind, c):
    if c is None:
        return ""
    if kind == "pct":
        return f", {signed(c)}%"
    if kind == "pct_ar":
        return f", {signed(c)}% {grey('ar')}"
    if kind == "pts":
        return f", {signed(c)} pt"
    return ""


def yoy_text(y):
    return f" ({signed(y)}%\u00a0{grey('y/y')})" if y is not None else ""


def single(sid, v, unit, kind, c, q=None, yoy=None):
    """One figure in its series' form."""
    qual = f"{esc(q)} " if q else ""
    if v is None:
        return "n.a."
    if sid == "unemployment":
        return f"{num(v)}%" + chg_text(kind, c)
    if sid == "payrolls":
        out = f"{v / 1000:.1f}m"
        return out + (f", {signed(c * 1000, 0)}" if c is not None else "")
    if sid == "public-debt":
        lines = [("Debt", num(to_bn(v, unit)))]
        if c is not None:
            lines.append(("Change", signed(c / 1000)))
        return '<span class="kv">' + "".join(
            f'<span class="k">{esc(a)}</span><span class="v">{esc(b)}</span>' for a, b in lines) + "</span>"
    if sid in ("debt-gnp", "interest-gnp"):
        nd = 2 if sid == "interest-gnp" else 1
        out = f"{num(v, nd)}% " + grey("of GDP" if unit and "GDP" in unit else "of GNP")
        return out + (f", {signed(c, nd)} pt" if c is not None else "")
    if sid == "gold-stock":
        lines = [("Stock", num(to_bn(v, unit), 2))]
        if c is not None:
            lines.append(("Change", signed(c / 1000, 2)))
        return '<span class="kv">' + "".join(
            f'<span class="k">{esc(a)}</span><span class="v">{esc(b)}</span>' for a, b in lines) + "</span>"
    if sid == "gap-cea":
        out = f"{qual}${num(v, 0)}bn"
        b = base_of(unit)
        return out + " " + grey(f"below potential ({b})" if b else "below potential")
    if sid in ("gnp", "real-gnp"):
        out = f"{qual}${num(to_bn(v, unit))}bn"
        b = base_of(unit)
        if b:
            out += " " + grey(f"({b})")
        return out + chg_text(kind, c)
    if sid == "gap-cbo":
        return f"{num(v)}% {grey('of potential')}"
    if sid in RATES:
        return f"{num(v, 2)}%" + (f", {signed(c, 2)} pt" if c is not None else "")
    if sid in DERIVED:            # a real rate in percent; a gap or spread in points
        unit_txt = "%" if sid.startswith("real-") else "\u00a0pts"
        return f"{num(v, 2)}{unit_txt}" + (f", {signed(c, 2)} pt" if c is not None else "")
    b = base_of(unit)
    out = f"{qual}{num(v)}" + (" " + grey(f"({b})") if b else "") + chg_text(kind, c)
    if yoy is not None and c is None:
        return out + f", {signed(yoy)}%\u00a0{grey('y/y')}"
    return out + yoy_text(yoy)


def stacked(fields, v, unit, ests, year, field_names, chg=None):
    """Receipts / expenditures / balance, one line each, figures right-aligned, $bn; a change from the prior period
    in the series' last field, where one is kept (the primary balance), as a last line."""
    lines = []
    for k in fields:
        x = v.get(k) if v else None
        lines.append((FIELD_LABEL.get(k, k.capitalize()), num(to_bn(x, unit))))
    if chg is not None:
        lines.append(("Change", signed(to_bn(chg, unit))))
    for e in ests or []:
        bal = e["value"].get("balance")
        d = datetime.date.fromisoformat(str(e["as_of"]))
        lines.append((f"Est. {MON[d.month - 1]} {d.year}", num(to_bn(bal, unit))))
    return '<span class="kv">' + "".join(
        f'<span class="k">{esc(a)}</span><span class="v">{esc(b)}</span>' for a, b in lines) + "</span>"


def exact(v, unit):
    """The source figure as stored, for the hover title."""
    if isinstance(v, dict):
        return "; ".join(f"{k} {x}" for k, x in v.items()) + (f" ({unit})" if unit else "")
    return f"{v}" + (f" ({unit})" if unit else "")


# ---------------------------------------------------------------- the table

def rows_for(data, lo, hi, prev_to=None, next_from=None):
    """The rows a section files: periods ending within it, and those ending in the gap since the last dated section
    (all before it, in the first). A month the section
    ends within (Jan. 1965, the calendar ending Jan. 20) is filed there too, where no later section begins in it.
    Not across a gap of years: the primary seasons after the calendar's last month (Mar. 1972) take no figures that
    end after it (the estimates for fiscal 1969 and 1970 stay in the data, unshown)."""
    out = []
    far = prev_to is not None and (lo - prev_to).days > 92
    for sid in ORDER + [k for k in data if k not in ORDER]:
        s = data.get(sid)
        if not s or s.get("kind") == "war":    # Southeast Asia: a table of its own, on the first Monday (wartable.py)
            continue
        for r in s.get("rows", []):
            end = period_end(r["p"])
            part = (re.match(r"^\d{4}-\d{2}", str(r["p"])) and end.replace(day=1) <= hi < end
                    and (next_from is None or end < next_from))
            if lo <= end <= hi or (end < lo and not far and (prev_to is None or end > prev_to)) or part:
                out.append((sid, s, r))
    return out


def cell_first(sid, s, r, year):
    if sid in finance.SERIES:             # money, the foreign accounts, the debt's terms (tools/bib/finance.py)
        return finance.cell(sid, s, r, "first")
    if sid in oil.SERIES:                 # the Oil group (tools/bib/oil.py, its STYLE)
        return oil.first_cell(sid, s, r)
    if s.get("kind") == "war":            # The war (tools/bib/war.py, its STYLE)
        return war.cell(sid, s, r, "first")
    if "first" not in r and not r.get("est"):
        return "—"
    unit, kind = r.get("unit"), s.get("change")
    if s.get("fields"):
        out = stacked(s["fields"], r.get("first"), unit, r.get("est"), year, s["fields"], r.get("chg"))
        return out + (f'<br>{grey(r["note"])}' if r.get("note") else "")
    out = single(sid, r["first"], unit, kind, r.get("chg"), r.get("q"), r.get("yoy"))
    return out + (" " + grey(f"({r['note']})") if r.get("note") else "")


def cell_now(sid, s, r):
    if sid in finance.SERIES:
        return finance.cell(sid, s, r, "now")
    if sid in oil.SERIES:
        return oil.now_cell(sid, s, r)
    if s.get("kind") == "war":
        return war.cell(sid, s, r, "now")
    v = r.get("now")
    if v is None or (isinstance(v, dict) and not any(x is not None for x in v.values())):
        return "—"
    unit, kind = (s.get("now") or {}).get("unit"), s.get("change")
    if sid == "debt-gdp-omb":                # two ratios, each with its change in points
        def part(x, cx, what):
            return f"{num(x)}% {grey(what)}" + (f", {signed(cx)} pt" if cx is not None else "")
        return (part(v.get("public"), r.get("chg_now"), "held by the public") + "<br>"
                + part(v.get("gross"), r.get("chg_now_gross"), "gross"))
    if s.get("fields"):
        return stacked(s["fields"], v, unit, None, None, s["fields"], r.get("chg_now"))
    if sid in ("gnp", "real-gnp", "gold-stock"):
        unit = unit or ""
        if sid == "gold-stock":
            unit = "millions of dollars"
    return single(sid, v, unit, kind, r.get("chg_now"), yoy=r.get("yoy_now"))


def poll_row(sid, s, r, year):
    """A Gallup approval reading: (name, field dates, as published, released, today)."""
    def dates(a, b):
        da, db = datetime.date.fromisoformat(a), datetime.date.fromisoformat(b)
        if (da.year, da.month) == (db.year, db.month):
            return f"{MON[da.month - 1]} {da.day}–{db.day}"
        return f"{MON[da.month - 1]} {da.day}–{MON[db.month - 1]} {db.day}"
    def reading(v):
        if not v:
            return "—"
        parties = [f"{lab} {v[k]}" for k, lab in (("dem", "Dem."), ("ind", "Ind."), ("rep", "Rep.")) if v.get(k) is not None]
        return (f"{v['approve']}% approve, {v['disapprove']}% disapprove"
                + (" " + grey("(" + ", ".join(parties) + ")") if parties else ""))
    name = f"Approval of {r['president']}"
    first = reading(r.get("first"))
    if r.get("first"):
        first = f'<span title="The Gallup Poll, III, {r["page"]}">{first}</span>'
    rel = (f'<span title="The Gallup Poll, III, {r["page"]}">{esc(date_label(r["published"], year))}</span>'
           if r.get("published") else "—")
    now = reading(r.get("today"))
    if r.get("today"):
        now = f'<span title="{esc((s.get("now") or {}).get("source", ""))}">{now}</span>'
    return name, dates(r["from"], r["to"]), first, rel, now


def def_href(sid):
    """A row name's link where no servant plan is given: the master (tools/bib/concepts.py)."""
    return f"{concepts.MASTER}#{sid}"


def name_cell(sid, s, r, href=None, text=None):
    """A row's name, linked to its concepts and sources (its servant on the page, else the master), and its period."""
    return (f'<a href="{esc((href or def_href)(sid))}">{esc(text or s["name"])}</a> '
            f'<span class="per" onclick="">{esc(period_label(r["p"]))}</span>')


def _tattr(t, own=""):
    """A value cell's tint (tools/bib/indchart.py, STYLE 1) as attributes; own: the cell's own class."""
    cls, style = t
    cls = " ".join(x for x in (own, cls) if x)
    return (f' class="{cls}"' if cls else "") + (f' style="{style}"' if t[0] else "")


def rate_row(sid, s, r, year, href=None, label=None, chart=False):
    """A rate (STYLE 13): its name and month, then the one figure: the discount rate as the Board set it (its change,
    the day announced and the day it took effect, in a month it changed), a market rate as FRED gives it today.
    label: the first cell's text in place of the name (the Indicators page's tables, by month)."""
    name = f'<span class="per" onclick="">{esc(label)}</span>' if label else name_cell(sid, s, r, href)
    if "first" in r:
        rr = dict(r)
        if r.get("released") and sid not in finance.SERIES:   # "(announced Nov. 23; effective Nov. 24)"
            ann = f"announced {date_label(r['released'], year)}"
            rr["note"] = f"{ann}; {r['note']}" if r.get("note") else ann
        val = cell_first(sid, s, rr, year)
        tip = exact(r["first"], r.get("unit"))
        if r.get("since"):
            tip += f"; in effect from {date_label(r['since'])}"
        tip += f"; {r.get('source', '')}" if r.get("source") else ""
    else:
        val = cell_now(sid, s, r)
        now = s.get("now") or {}
        tip = now.get("source", "") + (": " + exact(r["now"], now.get("unit")) if r.get("now") is not None else "")
    t = indchart.tint(sid, s, r, "first" if "first" in r else "now") if chart else ("", "")
    btn = indchart.button(sid) if chart and indchart.chartable_id(sid, s) else ""
    nc = indchart.CELL if btn else "iname"
    return f'<tr><td class="{nc}">{btn}{name}</td><td{_tattr(t)}><span title="{esc(tip)}">{val}</span></td></tr>'


def cells(sid, s, r, year):
    """A row's three value cells, as first reported (the source figure on hover), released (its source on hover),
    and today (today's source on hover)."""
    then, now = s.get("then") or {}, s.get("now") or {}
    first = cell_first(sid, s, r, year)
    if "first" in r:
        tip = exact(r["first"], r.get("unit"))
        if r.get("since"):          # a standing rate (STYLE 13): when it took effect, and where it is printed
            tip += f'; in effect from {date_label(r["since"])}; {r.get("source", "")}'
        first = f'<span title="{esc(tip)}">{first}</span>'
    rel = "—"
    if r.get("released"):
        src = r.get("source") or (then.get("source") and f'{then["source"]}, released {r["released"]}')
        rel = f'<span title="{esc(src or "")}">{esc(date_label(r["released"], year))}</span>'
    nowv = cell_now(sid, s, r)
    if nowv != "—" and now.get("source"):
        nowv = f'<span title="{esc(now["source"] + (": " + exact(r["now"], now.get("unit")) if r.get("now") is not None else ""))}">{nowv}</span>'
    return first, rel, nowv


# The standard tables (STYLE 18): the month's tables, each kind with its caption, in the order block sets them.
TABLES = {"econ": "Economic indicators", "rates": "Money and credit", "fx": "Exchange rates and gold", "oil": "Oil",
          "abroad": abroad.TITLE, "approval": "Presidential approval, Gallup"}


def table_of(sid, s):
    """The month table (division) a series' rows go in (a key of TABLES): Money and credit holds the rates (kind:
    rate) and, after them, the real rates and the money stock and reserves (MC_BLOCK; STYLE 19)."""
    if sid in oil.SERIES:
        return "oil"
    if sid in abroad.SERIES:
        return "abroad"
    if sid in finance.FX:
        return "fx"
    if s.get("kind") == "poll":
        return "approval"
    if s.get("kind") == "rate" or sid in MC_BLOCK:
        return "rates"
    return "econ"


def econ_row(sid, s, r, year, href):
    """A row in the indicators' four columns, tinted, its chart's button (tools/bib/indchart.py): the indicators table's,
    and Money and credit's second block (STYLE 19)."""
    name = name_cell(sid, s, r, href)
    first, rel, nowv = cells(sid, s, r, year)
    btn = indchart.button(sid) if indchart.chartable_id(sid, s) else ""
    ta, tb = indchart.tint(sid, s, r, "first"), indchart.tint(sid, s, r, "now")
    rel_t = ta if rel != "—" else ("", "")          # Released shares its figure's tint (indchart STYLE 1)
    return (f'<tr><td class="{indchart.CELL if btn else "iname"}">{btn}{name}</td><td{_tattr(ta)}>{first}</td>'
            f'<td{_tattr(rel_t, "rel")}>{rel}</td><td{_tattr(tb)}>{nowv}</td></tr>')


def group_row(g):
    """A group's line across the four columns, "$bn" after the dollar groups (STYLE 10)."""
    unit_note = " $bn" if g in ("Federal finance", "Federal debt", "International") else ""
    return f'<tr class="g"><th colspan="4">{esc(g)}{grey(unit_note)}</th></tr>'


def anchor(sec_id):
    """The month's set of tables (STYLE 18), on its first table."""
    return f"tbl-ind-{sec_id}"


def nav_link(href, title, mark):
    """A table's ⟨⟨ or ⟩⟩: the thread line's (build.thread_nav) class and form, the target's date on hover."""
    return f'<a class="tnb" href="{esc(href)}" title="{esc(title)}">{mark}</a>'


def caption(text, prev=None, nxt=None, cls="ind-cap"):
    """A standard table's caption, "〈〈 Economic indicators 〉〉" (STYLE 18): prev, nxt: (href, title) or None."""
    a = nav_link(*prev, "〈〈") + " " if prev else ""
    b = " " + nav_link(*nxt, "〉〉") if nxt else ""
    return f'<p class="{cls}">{a}{esc(text)}{b}</p>'


def block(data, sec_from, sec_to, prev_to, year, next_from=None, href=None, sec_id=None, nav=None):
    """The month's tables. href(sid): where a row's name links (its servant on the page; tools/bib/concepts.py).
    sec_id: the section, for the set's anchor; nav: ((href, title) or None, (href, title) or None), the month sets
    before and after in the calendar, on the set's first caption (STYLE 18)."""
    lo, hi = datetime.date.fromisoformat(sec_from), datetime.date.fromisoformat(sec_to)
    rows = rows_for(data, lo, hi, prev_to and datetime.date.fromisoformat(prev_to),
                    next_from and datetime.date.fromisoformat(next_from))
    if not rows:
        return ""
    href = href or def_href

    capped = []                          # the set's first table takes its anchor and the chevrons

    def cap(kind):
        p, n = (nav or (None, None)) if not capped else (None, None)
        div = bool(capped)               # a division of the set: its heading left-aligned (STYLE 18; Nov. 5, 2026)
        capped.append(kind)
        return caption(TABLES[kind], p, n, "ind-cap ind-div" if div else "ind-cap")

    def aid(kind):
        return f' id="{anchor(sec_id)}"' if sec_id and capped == [kind] else ""
    trs, shown, polls, rates, mcs, oils, fxs, abr = [], set(), [], [], [], [], [], []
    for sid, s, r in rows:
        kind = table_of(sid, s)
        if kind == "oil":                # Oil apart, in a table of its own (STYLE 15; tools/bib/oil.py)
            oils.append((sid, s, r))
            continue
        if kind == "abroad":             # the six countries, in a table of their own (tools/bib/abroad.py)
            abr.append((sid, s, r))
            continue
        if kind == "fx":                 # exchange rates and gold apart, one figure (STYLE 17; tools/bib/finance.py)
            fxs.append((sid, s, r))
            continue
        if kind == "approval":
            pname, per, first, rel, now = poll_row(sid, s, r, year)
            polls.append(f'<tr><td class="{indchart.CELL}">{indchart.button(sid, r["from"])}<a href="{esc(href(sid))}">{esc(pname)}</a> '
                         f'<span class="per">{esc(per)}</span></td><td>{first}</td><td class="rel">{rel}</td><td>{now}</td></tr>')
            continue
        if kind == "rates" and s.get("kind") == "rate":
            rates.append(rate_row(sid, s, r, year, href, chart=True))
            continue
        out_ = mcs if kind == "rates" else trs           # Money and credit's second block (STYLE 19), or the table
        g = GROUP.get(sid)
        if g and g not in shown:
            shown.add(g)
            out_.append(group_row(g))
        out_.append(econ_row(sid, s, r, year, href))
    out = ""
    if trs:
        c = cap("econ")
        out += (f'<div class="ind"{aid("econ")}>{c}<table><thead><tr><th>Indicator</th><th>As first reported</th>'
                '<th>Released</th><th>Revised, today</th></tr></thead><tbody>'
                + "".join(trs) + "</tbody></table>" + indchart.KEY + "</div>")
    if rates or mcs:                     # Money and credit: the rates, one figure (STYLE 13), then the real rates and
        c = cap("rates")                 # the money stock and reserves in the indicators' columns (STYLE 19)
        out += f'<div class="ind ind-sep ind-rt"{aid("rates")}>{c}'
        if rates:
            out += ('<table><thead><tr><th>Rate</th><th>Percent</th></tr></thead><tbody>' + "".join(rates)
                    + "</tbody></table>")
        if mcs:
            out += ('<table class="ind-mc"><thead><tr><th>Indicator</th><th>As first reported</th><th>Released</th>'
                    '<th>Revised, today</th></tr></thead><tbody>' + "".join(mcs) + "</tbody></table>")
        out += "</div>"
    if fxs:                              # exchange rates and gold: not revised, one figure (STYLE 17)
        c = cap("fx")
        out += finance.fx_table(fxs, year, lambda sid, s, r: indchart.name_td(sid, s, name_cell(sid, s, r, href)), cells, aid("fx"), c)
    if oils:                             # Oil apart: no vacant columns (STYLE 15; tools/bib/oil.py)
        c = cap("oil")
        out += oil.table(oils, year, lambda sid, s, r: indchart.name_td(sid, s, name_cell(sid, s, r, href)), cells, aid("oil"), c)
    if abr:                              # the six countries (tools/bib/abroad.py)
        c = cap("abroad")
        out += abroad.table(abr, year, href, aid("abroad"), c)
    if polls:                            # opinion apart: a reading has its field dates and no revision
        c = cap("approval")
        out += (f'<div class="ind ind-sep ind-op"{aid("approval")}>{c}<table><thead><tr><th>Reading</th><th>As published</th>'
                '<th>Released</th><th>Today</th></tr></thead><tbody>' + "".join(polls) + "</tbody></table></div>")
    return out


def has_set(data, sec_from, sec_to, prev_to, next_from=None):
    """Whether a section's block sets any table, as block files them."""
    lo, hi = datetime.date.fromisoformat(sec_from), datetime.date.fromisoformat(sec_to)
    return bool(rows_for(data, lo, hi, prev_to and datetime.date.fromisoformat(prev_to),
                         next_from and datetime.date.fromisoformat(next_from)))


def month_title(iso, year):
    """A month table's date on hover: its section's month, the year added where it differs (build.thread_nav's rule)."""
    y, m = int(str(iso)[:4]), int(str(iso)[5:7])
    return MON[m - 1] if y == year else f"{MON[m - 1]} {y}"


STYLE = """<style>
/* class names here are prefixed or scoped: the page's own .n (entry notes) once made the first cell a block */
div.ind{margin:.4rem 0 1.1rem;overflow-x:auto}
div.ind table{border-collapse:collapse;font-family:var(--sans);font-size:.8rem;line-height:1.35;color:var(--ink);min-width:100%;font-variant-numeric:tabular-nums}
div.ind th,div.ind td{display:table-cell;text-align:left;vertical-align:top;padding:.2rem .6rem .2rem 0;border-bottom:1px solid var(--rule)}
div.ind thead th{color:var(--muted);font-weight:600}
div.ind th:last-child,div.ind td:last-child{padding-right:0}
@media (max-width:480px){div.ind th,div.ind td{padding-right:.3rem}}
div.ind tr.g th{padding-top:.55rem;color:var(--muted);font-weight:600;font-size:.75rem;text-transform:uppercase;letter-spacing:.04em;border-bottom:0}
div.ind tr.g th .u{text-transform:none;letter-spacing:0}
div.ind .per,div.ind .u,div.ind td.rel{color:var(--muted)}
div.ind td.iname a{color:inherit;text-decoration-color:var(--rule)}
div.ind .kv{display:inline-grid;grid-template-columns:minmax(3.5em,7.5em) auto;column-gap:.4rem}
div.ind .kv .v{text-align:right}
div.ind .ind-cap{margin:0 0 .15rem;font-family:var(--sans);font-size:.72rem;font-weight:600;color:var(--muted);text-transform:uppercase;letter-spacing:.06em;text-align:center}
div.ind .ind-cap.ind-div{text-align:left}
div.ind .ind-cap a.tnb,div.ind .ind-cap a.tnb:hover{color:var(--muted);text-decoration:none}
div.ind:has(+ div.ind) tbody tr:last-child td{border-bottom:0}
div.ind.ind-sep{margin-top:1.1rem}
div.ind.ind-sep::before{content:"";display:block;width:75%;margin:0 auto .7rem;border-top:3px double var(--muted)}
div.ind.ind-rt td.iname{width:42%}
div.ind.ind-rt table + table{margin-top:.6rem}
div.ind.ind-ab table + table{margin-top:.6rem}
div.ind.ind-ab td.iname{width:34%}
div.ind.ind-ab tr.on td{border-bottom:0}
div.ind.ind-ab td.abn{width:22%;text-align:right;white-space:nowrap}
div.ind.ind-ab thead th:has(~ th[aria-label]):not(:first-child){text-align:right}
div.ind.ind-ab tr.g a{color:inherit;text-decoration-color:var(--rule)}
div.ind.ind-op td.rel,div.ind.ind-op .per{white-space:nowrap}
div.ind-defs{font-family:var(--sans);font-size:.85rem;line-height:1.45;margin:1rem 0 1.5rem}
div.ind-defs dt{font-weight:600;margin-top:.6rem}
div.ind-defs dd{margin:.1rem 0 0 0;color:var(--ink)}
</style>"""


def inject(page, series, mode):
    """Put each calendar month's indicators under its heading and, where a series first appears on the page, its
    servant statement of concepts and sources after the table (tools/bib/concepts.py); rows link to their servants."""
    data = load()
    if not data:
        return page
    from . import calsplit
    plan = concepts.plan(series, data)
    here = calsplit.CUR.get("half") if mode == "list" else None
    done = False
    for lst in series.lists.values():
        if lst.kind != "calendar":
            continue
        dated = [s for s in lst.sections if s.extra.get("from") and s.extra.get("to")]
        nb = lambda i: (str(dated[i - 1].extra["to"]) if i else None,
                        str(dated[i + 1].extra["from"]) if i + 1 < len(dated) else None)
        seq = store.kept(("months with a set", id(lst)), lambda: [      # in order (STYLE 18)
            sec for i, sec in enumerate(dated)
            if has_set(data, str(sec.extra["from"]), str(sec.extra["to"]), *nb(i))], lst)
        for i, sec in enumerate(dated):
            if here and plan.part_of(sec) not in (None, here):
                continue                           # another part's page
            year = int(str(sec.extra["to"])[:4])
            hid = f"{lst.key}--{sec.id}" if mode == "series" else sec.id
            prv, nxt = nb(i)

            j = seq.index(sec) if sec in seq else -1      # the sets before and after; routed to their pages
            nav = tuple((f"#{anchor(seq[k].id)}", month_title(seq[k].extra["from"], year))
                        if j >= 0 and 0 <= k < len(seq) else None for k in (j - 1, j + 1))
            blk = block(data, str(sec.extra["from"]), str(sec.extra["to"]), prv, year, nxt, plan.href(sec), sec.id, nav)
            if not blk:
                continue
            blk += plan.servant(sec)
            pat = re.compile(r'(<h\d id="' + re.escape(hid) + r'"[^>]*>.*?</h\d>(?:\s*<p class="logic">.*?</p>)*)', re.S)
            page, n = pat.subn(lambda m: m.group(1) + "\n" + blk, page, count=1)
            done = done or bool(n)
    if done:
        head, tail = indchart.head_and_tail(data)          # the tints and charts (tools/bib/indchart.py)
        page = page.replace("</head>", STYLE + "\n" + concepts.STYLE + "\n" + head + "\n</head>", 1)
        page = page.replace("</body>", tail + "\n</body>", 1)
        page = concepts.link_logic(page)
    return page


def problems():
    """For ./bib check: malformed periods, rows without a source, unknown series, missing definitions."""
    out = list(indchart.problems()) + abroad.problems(load())
    for sid, s in load().items():
        if sid not in ORDER:
            out.append((sid, f"indicator series {sid!r} not in ORDER (tools/bib/indicators.py)"))
        if sid not in DEFS:
            out.append((sid, f"indicator series {sid!r} has no definition in DEFS (tools/bib/indicators.py)"))
        for r in s.get("rows", []):
            try:
                period_end(r["p"])
            except Exception:
                out.append((sid, f"bad period {r.get('p')!r}"))
            if "first" in r and not r.get("released" if s.get("kind") != "poll" else "published") and not r.get("since"):
                out.append((sid, f"{r['p']}: first-reported figure without a release date"))
            if "first" in r and s.get("manual") and not r.get("source"):
                out.append((sid, f"{r['p']}: transcribed figure without a source"))
    return out
