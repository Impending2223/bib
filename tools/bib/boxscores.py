"""CQ's legislative box scores ("Congressional Boxscore: Major Legislation"), one table for each printed:
congress/boxscores/<key>.yaml, kept by hand from the page image; <key> the date it is given as of.

    boxscore:<key>         a calendar entry so tagged carries that table under it

The kind is registered in contents.KINDS ("boxscore"), so the contents' "Tables and maps" and the entry's thread list it.
The owner's words are in rules/owner-words/2026-12.md (Dec. 23, 2026); what a reader hands in, notes/guide/cq-weekly.md.

    congress: 86
    date: '1960-07-01'                     # as of
    card: w.cq-weekly-report
    issue: '1960-07-01'
    page: ii
    parties: {Senate: [65, 35, 0], House: [280, 152, 5]}      # Democrats, Republicans, vacant
    rows:                                  # in CQ's order
      - name: Depressed areas              # CQ's name for the bill, its abbreviations written out
        bills: [S. 722]
        house: [{what: Reported, date: '1959-05-14'}, {what: Passed, date: '1960-05-04', entry: cal.1960-05-04.jobs-and-wages}]
        senate: [{what: Reported, date: '1959-03-18'}, {what: Passed, date: '1959-03-23'}]
        status: {what: Vetoed, date: '1960-05-13', entry: cal.1960-05-13.jobs-and-wages}
    note: 'What the source says of the whole table, or errs in.'

A President's requests ("Presidential Boxscore"), congress/boxscores/<date>-requests.yaml, tag boxscore:<date>-requests:

    congress: 86
    date: '1960-09-01'
    card: w.cq-weekly-report
    issue: '1960-09-09'
    page: 1549–54
    president: Eisenhower
    total: [183, 56]                       # requests and approved, as CQ gives them; the check holds the rows to it
    messages:                              # CQ's key of the sources, by its letter
      D: {name: Farm message, date: '1960-02-09', entry: cal.1960-02-09.farm}
    subjects:                              # in CQ's order
      - name: Agriculture
        requests:                          # in CQ's order, numbered as it numbers them; `again` its asterisk
          - {ask: 'Extend the Conservation Reserve three years', again: true, from: B, acts: 'xx.x.'}
          - {ask: 'Extend the Sugar Act past Dec. 31, 1960', again: true, from: I, acts: 'yyyyy', pl: 86-592}
      - name: Education and welfare
        requests:
          - {under: Education, ask: '...', from: I, acts: 'xxxx.'}      # `under`, CQ's subhead, on its first request
    # acts: House committee, House floor, Senate committee, Senate floor, outcome: y favorable, x unfavorable,
    # h hearings, . blank.  inaction: true, CQ's "#": the request was that Congress not act.  from: a letter,
    # a treaty's date sent ('1959-01-20'), or a list of them ([B, M]); left out where CQ gives none.

A table by State, congress/boxscores/<date>-states.yaml, tag boxscore:<date>-states:

    congress: 86, date, card, issue, page, note: as above
    name: Medical care for the aged, the first year by State
    unit: thousands of dollars
    groups: [{name: Old-age assistance, columns: [New federal, ...]}, ...]     # CQ's columns, in its order
    total: [null, 121714, ...]             # CQ's totals, a figure a column; null for none
    over: {9: 75}                          # a column (from 0) whose rows come to this much more than CQ's total; say it in `note`
    averages: [0, 2]                       # columns whose figure for the whole is an average: not summed
    last: United States                    # the last row's name, where it is not "All"
    states: {Alabama: [80, 4155, 0, ...], ...}                                  # a figure, or words in quotation marks

STYLE (the owner, Dec. 23, 2026, on the mock-up of July 1, 1960; the look is a bill's course, bills.py):
 1. A row a bill, its numbers under its name; House and Senate, two steps each, and Status, ruled off from one another.
    A step is its word, muted, over its date; the date goes to our entry where the row names one.
 2. A chamber's one step without a date ("Hearings completed", "No House action needed") runs across both its columns.
 3. The dates' year is given only where it is not the box score's own; the source line says so.
 4. Shown open, never folded ("Don't fold them shut."). The party totals stand in the entry's line, not in the table.
 5. On a narrow screen the table scrolls within itself, the bills' names staying in place.
 6. The President's requests (the owner, Dec. 23, 2026: "I do want to see all 183 line item requests."): first the
    totals, a row a subject (requests, approved, the percentage to a tenth), counted from the list, each subject a link
    to its place in it; then the list, open, a row a request under its subject, the message that asked it beneath. A circle for
    favorable action, a cross for unfavorable (the owner, Dec. 23, 2026: "circles 〇 and crosses rather than
    checkmarks"; then "use ╳."): ◯ (U+25EF) and ╳ (U+2573), of one size and weight in Noto Sans JP, whose two
    glyphs the style carries (SIL Open Font License), so that they look the same on every device and copy as text.
 7. A table by State: a row a State, the columns under their groups' heads, a nought shown as a dash; the totals last,
    the source's own.
"""
import os
import re

from . import bills, contents, store
from .congress import esc, fmt_date

DIR = os.path.join(store.ROOT, "congress", "boxscores")
KEY = r"\d{4}-\d{2}-\d{2}"
REQ = "-requests"
STATES = "-states"
STYLE_BLOCK = """<style id="bxstyle">
.bl .bxt td{padding-right:.5rem}
.bl .bxt .bxs{border-left:1px solid var(--rule);padding-left:.5rem}
.bl .bxt td.bxb{font-weight:600;min-width:8.5rem}
.bl .bxn{display:block;font-weight:400;color:var(--muted);font-size:.72rem}
.bl .bxw{display:block;color:var(--muted);font-size:.72rem}
.bl table.bxr{width:auto}
.bl .bxr th+th,.bl .bxr td+td{text-align:right;padding-left:1.1rem}
.bl .bxr tr.bxsum td{font-weight:600}
.bl .bxr+p,.bl .blw+.bln{margin-top:1.1rem}
.bl .bxp td.bxa,.bl .bxp th+th,.bl .bxp tr+tr th{text-align:center;padding-left:.3rem;padding-right:.3rem}
.bl .bxp td.bxa{font-weight:600;width:2.4rem}
.bl .bxp td.bxax,.bl .bxp td.bxah{color:var(--muted);font-weight:400}
.bl .bxp td.bxl{white-space:nowrap;padding-left:.4rem}
.bl .bxp tbody tr.bxsub th{text-align:left;font-size:.84rem;font-weight:700;color:var(--ink);padding:1rem 0 .3rem}
.bl .bxp tbody tr.bxund th{text-align:left;font-weight:600;color:var(--muted);padding:.5rem 0 .2rem}
.bl .bxz td+td{text-align:right;font-variant-numeric:tabular-nums}
.bl .bxz thead tr+tr th{text-align:right;vertical-align:bottom;font-weight:400;padding-left:.25rem;position:static;width:auto;min-width:0;max-width:none}
.bl .bxz thead tr:first-child .bxs{text-align:center}
.bl .bxz td.bxb{font-weight:400;min-width:0}
.bl .bxz td{padding-right:.35rem}
.bl .bxz tr.bxsum td{font-weight:600;border-top:1px solid var(--rule)}
.bl .bxi{color:var(--muted)}
@font-face{font-family:"bx marks";src:url(data:font/woff2;base64,d09GMgABAAAAAAPcABIAAAAAB7wAAAN7AAEAAAAAAAAAAAAAAAAAAAAAAAAAAAAAGYFeGx4cQAZgP1NUQVQuAEQRCAqCGIF6CwoAATYCJAMOBCAFhGoHIAwHFyQYChtWBsgEHv7teu+bN7uO/DEfYGDOygFR8vS/zEkl9d7dCdj9LsTcc++4JZBP4a80G9c1x6JJHMja1oviTOKMUpBdC/QjjQg+FMEN+8k7qFgnTJqxgHbv1nUxSoPr/FFKQ3oiTHtUT+i0x/QNCUqxknJkdTmF7CCvwFHcA+k9WrlgC1LeIoFKZtmekZ3VlApDcA6lP2i0gjCPIOUkshfNy4Aa9gY8YW9gQ9jnT65LxhMECSc55ICZ1WVHHcRsmmOxDd5RjFoTcSWvVFBKs0N996vyhTiDBZRjyhJGMz2QEatoFBMjikvBVGlI7q98O6K3pB6YvTF2wrjZjEEr+SBT5hGqTT0itDVWYdugO1953R6t94L2FWJ/ryUHZXMwtEEkbgUJpyLOcNobZ4NUQH+G7eFUqRfcduzVaa1kfcmHdcujjPn+xekX47LmKoEwTXrt0ord4EzRbiNgK9FC+s8VVUope/fvv9DWxxoJ9vT7bVt6BQLW4NaAzymCAeHyB134/Gzfk06nncey2azYaxiG63gmkwkcS6fT7MlkMq7jhmGIvdls1ru5W+s+nTPy7I6Vd0eebay4v3zHyLMr7zaOPMuIO1sMwzBycgzDMHJyvJ9ihL5jzeSuPXu6Jq9Z0zV5z57JXWuyP/R47rKL4zZvHndx2bJxFzdvvjhuGaXY/X1QhPVy7peDq3uN+GaXsptK8epSYX5w6O1B74S/A/90u1K2m0TrmTI9vlSP/H8Hrit/B/577kqdJ2vSY6R9vIOxsLApryp2Fsw40nQ5WHeHRtXBeC+KFYlYMFhMECv0FK1iyRi+0z9S+wBiCxF8YivFjBH1pBm3WYi/f2wxfsIECbHBKd5Aik7q+H3r8bKOMCk2MFCrkXg2Ri1J1hGkjtlMYgazSLIB785HJ8F6pjGHGubhJ8hGYuisYxF+ge77epIEGo3UUk89zdQwhUaGExoBvU2wSeA1FNfSQAPtSMbRiTI0QXUAP1vwa9CC/lZaaKWeppXoNQE1gUgbM/v6xzKBccxm+G5GZCaaEcpprFgj1IOeh46gUWjXGIuPJJ49TCs/ddxs+WvRm7H2XI7HqaOCajQ2E74rdk+4/myTm/Dj43HSCXI2pGehEx99XxnzSbKRdXgBZYxGvjmjuZ8eZz66IsyDl9STiN6Ir//dz1totv5bPvLJgoAJWaUuBAAAAA==) format("woff2")}
.bl .bxm{font-family:"bx marks","Noto Sans JP","Hiragino Sans","Yu Gothic",sans-serif;font-weight:400}
@media (max-width:600px){.bl .bxt td.bxb,.bl .bxt th:first-child{position:sticky;left:0;background:var(--bg);width:7.2rem;min-width:7.2rem;max-width:7.2rem}
.bl .bxp td.bxa{width:1.5rem}.bl .bxp td.bxq{min-width:7.6rem}.bl .bxp td.bxa,.bl .bxp th+th,.bl .bxp tr+tr th{padding-left:.15rem;padding-right:.15rem}}
</style>"""
_C = {}


def load():
    """{key: the data} from congress/boxscores/."""
    if "d" not in _C:
        _C["d"] = {f[:-5]: store.load_yaml(os.path.join(DIR, f))
                   for f in (sorted(os.listdir(DIR)) if os.path.isdir(DIR) else []) if f.endswith(".yaml")}
    return _C["d"]


def title(key):
    if key.endswith(REQ):
        D = load().get(key) or {}
        return f"{D.get('president') or 'The President'}’s requests of {key[:4]}: CQ’s box score"
    if key.endswith(STATES):
        return str((load().get(key) or {}).get("name") or "By State")
    return f"CQ’s box score, {fmt_date(key)}"


def tagged(series):
    """{key: the id of the calendar entry tagged boxscore:<key>}."""
    out = {}
    for lst in series.lists.values():
        if lst.kind == "calendar":
            for _, e in store.for_tables(lst):
                for t in e.get("tags") or []:
                    if t.startswith("boxscore:"):
                        out[t[9:]] = e["id"]
    return out


def _tie(t):
    """A number held to its letters: "H.R. 10128", "Pub. L. 86-449"."""
    return esc(t).replace(". ", ".&nbsp;").replace("-", "‑")


def _step(s, year):
    from .smart import smarten
    if not s:
        return ""
    if not s.get("date"):
        return esc(smarten(s["what"]))
    d = bills.date(str(s["date"]))
    d = (d[:-6] if str(s["date"])[:4] == year else d).replace(" ", "&nbsp;").replace(",&nbsp;", ", ")
    if s.get("entry"):
        d = f'<a href="#{esc(s["entry"])}">{d}</a>'
    return f'<span class="bxw">{_tie(smarten(s["what"]))}</span> {d}'


def _chamber(steps, year):
    steps = steps or []
    if len(steps) == 1 and not steps[0].get("date"):            # STYLE 2
        return f'<td class="bxs" colspan="2">{_step(steps[0], year)}</td>'
    a, b = (list(steps) + [None, None])[:2]
    return f'<td class="bxs">{_step(a, year)}</td><td>{_step(b, year)}</td>'


def _mark(ch, name):
    """◯ or ╳, in the two glyphs of Noto Sans JP that the style carries, so that no device's font redraws them (STYLE 6)."""
    return f'<span class="bxm" role="img" aria-label="{name}">{ch}</span>'


CIRCLE = _mark("◯", "favorable action")
CROSS = _mark("╳", "unfavorable action")
ACTS = {"y": (CIRCLE, "favorable action"), "x": (CROSS, "unfavorable action"), "h": ("H", "hearings held or under way"),
        ".": ("", "")}


def _law(pl):
    """A public law's number, linked to it in the Statutes at Large (publaw.py)."""
    from . import publaw
    m = re.match(r"\[([^\]]+)\]\((.*)\)$", publaw.stat(str(pl)) or "")
    return f'<a href="{esc(m[2])}" title="{esc(m[1])}">{_tie(pl)}</a>' if m else _tie(pl)


def counts(D):
    """[(subject, requests, approved)] of a President's requests, counted from the list."""
    return [(s["name"], len(s["requests"]), sum(r["acts"][4:5] == "y" for r in s["requests"])) for s in D["subjects"]]


def _source(D, f):
    """The message a request came in, dated and linked; a treaty's date sent."""
    if not f:
        return ""
    m = (D.get("messages") or {}).get(str(f))
    if not m:
        return f"Sent {fmt_date(str(f))}"
    d = bills.date(str(m["date"]))
    d = (d[:-6] if str(m["date"])[:4] == str(D["date"])[:4] else d).replace(" ", "&nbsp;")
    return f'{esc(m["name"])}, ' + (f'<a href="#{esc(m["entry"])}">{d}</a>' if m.get("entry") else d)


def _requests(key, D):
    """The President's requests: the totals by subject, then each request (STYLE 6)."""
    from .smart import smarten

    def total(name, n, ok, cls=""):
        return f'<tr{cls}><td>{name}</td><td>{n}</td><td>{ok}</td><td>{100 * ok / n:.1f}</td></tr>'
    cs = counts(D)
    tops = "".join(total(f'<a href="#bx{key}-{k + 1}">{esc(smarten(c[0]))}</a>', *c[1:]) for k, c in enumerate(cs))
    tops += total("All", sum(c[1] for c in cs), sum(c[2] for c in cs), ' class="bxsum"')
    rows = []
    for k, s in enumerate(D["subjects"]):
        rows.append(f'<tr class="bxsub" id="bx{key}-{k + 1}"><th colspan="7"><span>{esc(smarten(s["name"]))}</span></th></tr>')
        for i, r in enumerate(s["requests"]):
            if r.get("under"):
                rows.append(f'<tr class="bxund"><th colspan="7"><span>{esc(smarten(r["under"]))}</span></th></tr>')
            f = r.get("from")
            src = "; ".join(_source(D, x) for x in (f if isinstance(f, list) else [f]) if x)
            acts = "".join(f'<td class="bxa bxa{a if a in "yxh" else ""}"' + (f' title="{ACTS[a][1]}"' if a != "." else "")
                           + f'>{ACTS[a][0]}</td>' for a in r["acts"])
            rows.append(f'<tr><td class="bxq"><span class="bxi">{i + 1}.</span> {esc(smarten(r["ask"]))}{"*" if r.get("again") else ""}{"#" if r.get("inaction") else ""}'
                        + (f'<span class="bxn">{src}</span>' if src else "") + f'</td>{acts}'
                        f'<td class="bxl">{_law(r["pl"]) if r.get("pl") else ""}</td></tr>')
    note = f'<p class="bln">{esc(smarten(D["note"].rstrip()))}</p>' if D.get("note") else ""
    return ('<div class="bl"><div class="blw"><table class="bxr"><thead><tr><th>Subject</th><th>Requests</th><th>Approved</th>'
            f'<th>Percent</th></tr></thead><tbody>{tops}</tbody></table></div>'
            f'<p class="bln">{CIRCLE} favorable action; {CROSS} unfavorable; H hearings held or under way; '
            '* asked before and denied; # asks that Congress not act.</p>'
            '<div class="blw"><table class="bxp"><thead><tr><th rowspan="2">Request</th><th colspan="2">House</th>'
            '<th colspan="2">Senate</th><th rowspan="2">Out­come</th><th rowspan="2">Pub. L.</th></tr>'
            '<tr><th>Com.</th><th>Floor</th><th>Com.</th><th>Floor</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div>{note}<p class="blsrc"><i>CQ Weekly Report</i>, '
            f'{fmt_date(str(D["issue"]))}, {esc(str(D["page"]))}.</p></div>')


def _states(D):
    """A table by State (STYLE 7)."""
    from .smart import smarten
    n = [len(g["columns"]) for g in D["groups"]]
    first = {sum(n[:k]) for k in range(len(n))}
    cell = lambda k, v: (f'<td class="{"bxs" if k in first else ""}">'
                         + ("" if v is None else esc(v) if isinstance(v, str) else "–" if not v else f"{v:,}") + "</td>")
    row = lambda name, vs, cls="": f'<tr{cls}><td class="bxb">{esc(name)}</td>{"".join(cell(k, v) for k, v in enumerate(vs))}</tr>'
    head = "".join(f'<th colspan="{len(g["columns"])}" class="bxs">{esc(smarten(g["name"]))}</th>' for g in D["groups"])
    cols = [c for g in D["groups"] for c in g["columns"]]
    sub = "".join(f'<th{" class=bxs" if k in first else ""}>{esc(smarten(c))}</th>' for k, c in enumerate(cols))
    rows = "".join(row(s, v) for s, v in D["states"].items()) + row(D.get("last") or "All", D["total"], ' class="bxsum"')
    note = f'<p class="bln">{esc(smarten(D["note"].rstrip()))}</p>' if D.get("note") else ""
    return (f'<div class="bl"><div class="blw"><table class="bxt bxz"><thead><tr><th rowspan="2">State</th>{head}</tr><tr>{sub}</tr></thead>'
            f'<tbody>{rows}</tbody></table></div>{note}<p class="blsrc"><i>CQ Weekly Report</i>, {fmt_date(str(D["issue"]))}, '
            f'{esc(str(D["page"]))}. {esc(smarten(D["unit"] if D["unit"][:1].isupper() else "In " + D["unit"]))}.</p></div>')


def block(key):
    from .smart import smarten
    D = load().get(key)
    if not D:
        return ""
    if key.endswith(REQ):
        return _requests(key, D)
    if key.endswith(STATES):
        return _states(D)
    year, rows = key[:4], []
    for r in D["rows"]:
        nums = f' <span class="bxn">{", ".join(_tie(b) for b in r["bills"])}</span>' if r.get("bills") else ""
        rows.append(f'<tr><td class="bxb">{esc(smarten(r["name"]))}{nums}</td>{_chamber(r.get("house"), year)}'
                    f'{_chamber(r.get("senate"), year)}<td class="bxs">{_step(r.get("status"), year)}</td></tr>')
    other = any(str(s.get("date") or year)[:4] != year for r in D["rows"]
                for s in [*(r.get("house") or []), *(r.get("senate") or []), r.get("status") or {}])
    src = f'<i>CQ Weekly Report</i>, {fmt_date(str(D["issue"]))}, {esc(str(D["page"]))}.'
    if other:                                                    # STYLE 3
        src += f" Dates are of {year} but where the year is given."
    note = f'<p class="bln">{esc(smarten(D["note"].rstrip()))}</p>' if D.get("note") else ""
    return ('<div class="bl"><div class="blw"><table class="bxt"><thead><tr><th>Bill</th><th colspan="2" class="bxs">House</th>'
            '<th colspan="2" class="bxs">Senate</th><th class="bxs">Status</th></tr></thead>'
            f'<tbody>{"".join(rows)}</tbody></table></div>{note}<p class="blsrc">{src}</p></div>')


def inject(page, series):
    """Each table under its entry (contents.put), with a bill's course's style and its own."""
    used = False
    for key, eid in tagged(series).items():
        if contents.holds(page, eid):
            page, n = contents.put(page, eid, block(key), "boxscore", key)
            used = used or bool(n)
    if used:
        for mark, css in (("blstyle", bills.STYLE), ("bxstyle", STYLE_BLOCK)):
            if f'id="{mark}"' not in page:
                page = page.replace("</head>", css + "\n</head>", 1)
    return page


def problems(series=None):
    """For ./bib check: every field there, dates well formed and none after the box score's, no more than two steps a
    chamber, the entries named found, a table for each tag and a tag for each table."""
    out = []
    ids = None
    if series is not None:
        ids = {e["id"] for lst in series.lists.values() if lst.kind == "calendar" for _, e in lst.entries()}
    for key, D in load().items():
        where = f"congress/boxscores/{key}.yaml"
        req, by = key.endswith(REQ), key.endswith(STATES)
        if key.removesuffix(REQ).removesuffix(STATES) != str(D.get("date")) or not re.fullmatch(KEY, str(D.get("date"))):
            out.append((where, "the file's name is not its date"))
        missing = [k for k in ("congress", "date", "card", "issue", "page",
                               *(("president", "subjects", "total") if req else ("name", "unit", "groups", "total", "states") if by else ("parties", "rows"))) if not D.get(k)]
        if missing:
            out.append((where, "no " + ", ".join(missing)))
            continue
        if req:
            for u in D["subjects"]:
                for k, r in enumerate(u.get("requests") or [], 1):
                    who = f"{u.get('name')} {k}"
                    if not r.get("ask"):
                        out.append((where, f"{who}: no request"))
                    if not re.fullmatch(r"[yxh.]{5}", str(r.get("acts"))):
                        out.append((where, f"{who}: acts is five marks, y x h or ."))
                    f = r.get("from") or []                        # CQ gives a few no source
                    for x in map(str, f if isinstance(f, list) else [f]):
                        if x not in (D.get("messages") or {}) and not re.fullmatch(KEY, x):
                            out.append((where, f"{who}: from is a letter of `messages`, or a treaty's date"))
            for k, m in (D.get("messages") or {}).items():
                if not m.get("name") or not re.fullmatch(KEY, str(m.get("date"))):
                    out.append((where, f"message {k}: its name and date wanted"))
                if ids is not None and m.get("entry") and m["entry"] not in ids:
                    out.append((where, f"message {k}: no calendar entry {m['entry']}"))
            cs = counts(dict(D, subjects=[dict(u, requests=[dict(r, acts=str(r.get("acts"))) for r in u.get("requests") or []])
                                          for u in D["subjects"]]))
            got = [sum(c[k] for c in cs) for k in (1, 2)]
            if got != list(D["total"]):
                out.append((where, f"the rows come to {got[0]} and {got[1]}, the total is {D['total'][0]} and {D['total'][1]}"))
            continue
        if by:
            n = sum(len(g.get("columns") or []) for g in D["groups"])
            for s, v in [*D["states"].items(), ("total", D["total"])]:
                if len(v) != n:
                    out.append((where, f"{s}: {len(v)} figures for {n} columns"))
            for k, t in enumerate(D["total"]):
                if k in (D.get("averages") or []) or t is None:
                    continue
                got = sum(v[k] or 0 for v in D["states"].values() if len(v) > k)
                if got - t != {int(c): x for c, x in (D.get("over") or {}).items()}.get(k, 0):
                    out.append((where, f"column {k + 1}: the rows come to {got:,}, the total is {t:,}"))
            continue
        for ch in ("Senate", "House"):
            v = D["parties"].get(ch)
            if not (isinstance(v, list) and len(v) == 3 and all(isinstance(x, int) for x in v)):
                out.append((where, f"parties: {ch}: three figures wanted, Democrats, Republicans, vacant"))
        for r in D["rows"]:
            who = r.get("name") or "a row without a name"
            if not r.get("name"):
                out.append((where, who))
            for ch in ("house", "senate"):
                if len(r.get(ch) or []) > 2:
                    out.append((where, f"{who}: more than two steps in the {ch.capitalize()}"))
            for s in [*(r.get("house") or []), *(r.get("senate") or []), *([r["status"]] if r.get("status") else [])]:
                d = str(s.get("date") or "")
                if not s.get("what"):
                    out.append((where, f"{who}: a step without its word"))
                if d and not re.fullmatch(KEY, d):
                    out.append((where, f"{who}: a malformed date {d}"))
                elif d > key:
                    out.append((where, f"{who}: {d} is after the box score"))
                if s.get("entry") and not d:
                    out.append((where, f"{who}: an entry named on a step without a date"))
                if ids is not None and s.get("entry") and s["entry"] not in ids:
                    out.append((where, f"{who}: no calendar entry {s['entry']}"))
    if series is not None:
        tags = tagged(series)
        out += [(eid, f"boxscore:{k}: no congress/boxscores/{k}.yaml") for k, eid in tags.items() if k not in load()]
        out += [(f"congress/boxscores/{k}.yaml", f"no calendar entry is tagged boxscore:{k}") for k in load() if k not in tags]
    return out
