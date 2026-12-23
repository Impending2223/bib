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
the totals by subject, counted from CQ's list of the requests (its "final outcome" column), not the list itself:

    congress: 86
    date: '1960-09-01'
    card: w.cq-weekly-report
    issue: '1960-09-09'
    page: 1549–54
    president: Eisenhower
    subjects:                              # in CQ's order: the subject, requests, approved
      - [Agriculture, 20, 2]
    total: [183, 56]                       # as CQ gives it; the check holds the subjects to it

STYLE (the owner, Dec. 23, 2026, on the mock-up of July 1, 1960; the look is a bill's course, bills.py):
 1. A row a bill, its numbers under its name; House and Senate, two steps each, and Status, ruled off from one another.
    A step is its word, muted, over its date; the date goes to our entry where the row names one.
 2. A chamber's one step without a date ("Hearings completed", "No House action needed") runs across both its columns.
 3. The dates' year is given only where it is not the box score's own; the source line says so.
 4. Shown open, never folded ("Don't fold them shut."). The party totals stand in the entry's line, not in the table.
 5. On a narrow screen the table scrolls within itself, the bills' names staying in place.
 6. The President's requests: a row a subject, requests, approved and the percentage (reckoned here, to a tenth), the
    total last (the owner, Dec. 23, 2026: "Totals by subject, as you recommend.").
"""
import os
import re

from . import bills, contents, store
from .congress import esc, fmt_date

DIR = os.path.join(store.ROOT, "congress", "boxscores")
KEY = r"\d{4}-\d{2}-\d{2}"
REQ = "-requests"
STYLE_BLOCK = """<style id="bxstyle">
.bl .bxt td{padding-right:.5rem}
.bl .bxt .bxs{border-left:1px solid var(--rule);padding-left:.5rem}
.bl .bxt td.bxb{font-weight:600;min-width:8.5rem}
.bl .bxn{display:block;font-weight:400;color:var(--muted);font-size:.72rem}
.bl .bxw{display:block;color:var(--muted);font-size:.72rem}
.bl table.bxr{width:auto}
.bl .bxr th+th,.bl .bxr td+td{text-align:right;padding-left:1.1rem}
.bl .bxr tr.bxsum td{font-weight:600}
@media (max-width:600px){.bl .bxt td.bxb,.bl .bxt th:first-child{position:sticky;left:0;background:var(--bg);width:7.2rem;min-width:7.2rem;max-width:7.2rem}}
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
    return f"CQ’s box score, {fmt_date(key)}"


def tagged(series):
    """{key: the id of the calendar entry tagged boxscore:<key>}."""
    out = {}
    for lst in series.lists.values():
        if lst.kind == "calendar":
            for _, e in lst.entries():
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


def _requests(D):
    """The President's requests by subject (STYLE 6)."""
    from .smart import smarten

    def row(name, n, ok, cls=""):
        return f'<tr{cls}><td>{esc(smarten(name))}</td><td>{n}</td><td>{ok}</td><td>{100 * ok / n:.1f}</td></tr>'
    rows = "".join(row(*s) for s in D["subjects"]) + row("All", *D["total"], ' class="bxsum"')
    note = f'<p class="bln">{esc(smarten(D["note"].rstrip()))}</p>' if D.get("note") else ""
    return ('<div class="bl"><div class="blw"><table class="bxr"><thead><tr><th>Subject</th><th>Requests</th><th>Approved</th>'
            f'<th>Percent</th></tr></thead><tbody>{rows}</tbody></table></div>{note}<p class="blsrc"><i>CQ Weekly Report</i>, '
            f'{fmt_date(str(D["issue"]))}, {esc(str(D["page"]))}.</p></div>')


def block(key):
    from .smart import smarten
    D = load().get(key)
    if not D:
        return ""
    if key.endswith(REQ):
        return _requests(D)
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
        req = key.endswith(REQ)
        if not re.fullmatch(KEY, key.removesuffix(REQ)) or key.removesuffix(REQ) != str(D.get("date")):
            out.append((where, "the file's name is not its date"))
        missing = [k for k in ("congress", "date", "card", "issue", "page",
                               *(("president", "subjects", "total") if req else ("parties", "rows"))) if not D.get(k)]
        if missing:
            out.append((where, "no " + ", ".join(missing)))
            continue
        if req:
            bad = [s for s in [["All", *D["total"]], *D["subjects"]]
                   if not (len(s) == 3 and all(isinstance(x, int) for x in s[1:]) and 0 <= s[2] <= s[1] and s[1])]
            out += [(where, f"{s[0]}: a subject, its requests and those approved wanted") for s in bad]
            if not bad:
                got = [sum(s[k] for s in D["subjects"]) for k in (1, 2)]
                if got != list(D["total"]):
                    out.append((where, f"the subjects come to {got[0]} and {got[1]}, the total is {D['total'][0]} and {D['total'][1]}"))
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
