"""CQ's scores of the Members of Congress (Conservative Coalition, Federal role, presidential support, party unity,
participation ...), one table an issue: congress/scores/<key>.yaml, kept by hand; <key> the issue's date, with "-2" for
a second feature of the issue.

    scores:<key>           a calendar entry so tagged carries that table under it

The kind is registered in contents.KINDS ("scores"), so the contents' "Tables and maps" and the entry's thread list it.
The owner's word is in rules/owner-words/2026-12.md (Dec. 23, 2026: CQ's scores as tables under their entries).

    congress: 86
    issue: '1960-09-30'
    card: w.cq-weekly-report
    pages: 1601–1610
    name: Conservative Coalition                # the feature, for the contents
    cols:                                       # in the source's order
      - {k: cc60, head: '1960', group: Support, means: 'the share of roll calls ...'}
    rows:                                       # d: the district, 0 at large, s a Senator
      - {st: AL, d: s, party: D, name: 'Hill, Lister', v: [70, 12]}
      - {st: AL, d: 1, party: D, name: 'Boykin, Frank W.', v: [null, 5], n: 'Absent through illness.'}
    note: 'What the source says of the whole table.'

STYLE (as religion.py, whose look it takes):
 1. What each column means, first, a line a column; then two rosters by State, folded: Senate, House. The House has a
    first column, the district, "AL" at large; the Senate has none.
 2. The figures as printed, right-aligned; null is a dash in the muted color.
 3. The source under the table, in the calendar's citation form.
"""
import os
import re
from collections import Counter, defaultdict

from . import contents, namelinks, religion, store
from .congress import STATE, esc, fmt_date

DIR = os.path.join(store.ROOT, "congress", "scores")
KEY = r"\d{4}-\d{2}-\d{2}(?:-\d)?"
STYLE_BLOCK = """<style id="scstyle">
.rl table.sct th.v,.rl table.sct td.v{text-align:right;font-variant-numeric:tabular-nums;padding-left:.5rem}
.rl .scw{overflow-x:auto}
.rl details.rlm table.sct{table-layout:auto}
</style>"""
_C = {}


def load():
    """{key: the data} from congress/scores/."""
    if "d" not in _C:
        _C["d"] = {f[:-5]: store.load_yaml(os.path.join(DIR, f))
                   for f in (sorted(os.listdir(DIR)) if os.path.isdir(DIR) else []) if f.endswith(".yaml")}
    return _C["d"]


def title(key):
    D = load().get(key)
    return f"{D['name']}: Members' scores" if D else f"Members' scores, {key}"


def tagged(series):
    """{key: the id of the calendar entry tagged scores:<key>}."""
    out = {}
    for lst in series.lists.values():
        if lst.kind == "calendar":
            for _, e in store.for_tables(lst):
                for t in e.get("tags") or []:
                    if t.startswith("scores:"):
                        out[t[7:]] = e["id"]
    return out


def _roster(key, D, senate, series):
    from .smart import smarten
    rows = [r for r in D["rows"] if (r["d"] == "s") == senate]
    if not rows:
        return ""
    cols, span = D["cols"], len(D["cols"]) + (2 if senate else 3)
    lead = '<th colspan="2"></th>' if senate else '<th colspan="3"></th>'
    top = ""
    if any(c.get("group") for c in cols):
        runs = []
        for c in cols:
            g = c.get("group") or ""
            if runs and runs[-1][0] == g:
                runs[-1][1] += 1
            else:
                runs.append([g, 1])
        top = f"<tr>{lead}" + "".join(f'<th class="v" colspan="{n}">{esc(smarten(g))}</th>' for g, n in runs) + "</tr>"
    out = [f'<details class="cgr rlm{"" if senate else " rlh"}"><summary>{"Senate" if senate else "House"} members, '
           f'{len(rows)}, by state</summary><div class="scw"><table class="sct"><thead>{top}<tr>'
           + ("" if senate else "<th></th>") + "<th>Member</th><th>Party</th>"
           + "".join(f'<th class="v">{esc(smarten(str(c["head"])))}</th>' for c in cols) + "</tr></thead><tbody>"]
    bystate = defaultdict(list)
    for r in rows:
        bystate[r["st"]].append(r)
    for st in sorted(bystate, key=lambda s: STATE[s]):
        out.append(f'<tr class="st"><th colspan="{span}">{STATE[st]}</th></tr>')
        for i, r in enumerate(bystate[st]):
            seat = "" if senate else f'<td>{"AL" if r["d"] == 0 else r["d"]}</td>'
            who = namelinks.a(series, r["name"], esc(smarten(r["name"])))
            note = f'<span class="cgn">{esc(smarten(r["n"]))}</span>' if r.get("n") else ""
            vals = "".join('<td class="v rlo">–</td>' if v is None else f'<td class="v">{esc(str(v))}</td>'
                           for v in r["v"])
            out.append(f'<tr id="sc{key}-{"s" if senate else "h"}-{st}-{i + 1}">{seat}<td>{who}{note}</td>'
                       f'<td class="rlp rl{r["party"]}">{r["party"]}</td>{vals}</tr>')
    out.append("</tbody></table></div></details>")
    return "".join(out)


def block(key, series):
    from .smart import smarten
    D = load().get(key)
    if not D:
        return ""
    means = "".join(f'<p class="rln"><b>{esc(smarten(((c["group"] + ", ") if c.get("group") else "") + str(c["head"])))}'
                    f'</b>: {esc(smarten(c["means"]))}</p>' for c in D["cols"] if c.get("means"))
    note = esc(smarten(D["note"].rstrip())) + " " if D.get("note") else ""
    src = f'{note}<i>CQ Weekly Report</i>, {fmt_date(str(D["issue"]))}, {esc(str(D["pages"]))}.'
    return (f'<div class="rl">{means}{_roster(key, D, True, series)}{_roster(key, D, False, series)}'
            f'<p class="rln">{src}</p></div>')


def inject(page, series):
    """Each table under its entry (contents.put), with the rosters' shared style."""
    used = False
    for key, eid in tagged(series).items():
        if contents.holds(page, eid):
            page, n = contents.put(page, eid, block(key, series), "scores", key)
            used = used or bool(n)
    if used:
        from . import roster
        page = roster.ensure(page)
        for mark, css in (("rlstyle", religion.STYLE_BLOCK), ("scstyle", STYLE_BLOCK)):
            if f'id="{mark}"' not in page:
                page = page.replace("</head>", css + "\n</head>", 1)
    return page


def problems(series=None):
    """For ./bib check: a figure for every column, no seat twice (save where a note tells why: a Member who left and the successor), known States and parties, a table for each tag and a
    tag for each table."""
    out = []
    for key, D in load().items():
        where = f"congress/scores/{key}.yaml"
        if not re.fullmatch(KEY, key) or key[:10] != str(D.get("issue")):
            out.append((where, "the file's name is not its issue's date"))
        missing = [k for k in ("congress", "card", "pages", "name", "cols", "rows") if not D.get(k)]
        if missing:
            out.append((where, "no " + ", ".join(missing)))
            continue
        for r in D["rows"]:
            who = f"{r.get('st')} {r.get('d')} {r.get('name')}"
            if len(r.get("v") or []) != len(D["cols"]):
                out.append((where, f"{who}: {len(r.get('v') or [])} figures, {len(D['cols'])} columns"))
            if r.get("st") not in STATE or not r.get("name") or r.get("party") not in ("D", "R"):
                out.append((where, f"{who}: an unknown State, or no name or party"))
            if not (r.get("d") == "s" or isinstance(r.get("d"), int)):
                out.append((where, f"{who}: d is a district's number, 0 at large, or s"))
        seats = Counter((r.get("st"), r.get("d"), r.get("name") if r.get("d") in (0, "s") else None) for r in D["rows"] if not r.get("n"))
        out += [(where, f"{s} twice") for s, n in seats.items() if n > 1]
    if series is not None:
        tags = tagged(series)
        out += [(eid, f"scores:{k}: no congress/scores/{k}.yaml") for k, eid in tags.items() if k not in load()]
        out += [(f"congress/scores/{k}.yaml", f"no calendar entry is tagged scores:{k}") for k in load() if k not in tags]
    return out
