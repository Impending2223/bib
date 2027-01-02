"""The religion of each Member of Congress, by State, with the totals: congress/religion-<year>.yaml (kept by hand; its
header has the schema and the source).

    religion:<NN>          a calendar entry so tagged carries the table of the <NN>th Congress (the 86th: CQ's feature in
                           the issue of Jan. 8, 1960)

The kind is registered in contents.KINDS ("religion"), so the contents' "Tables and maps" and the entry's thread list it.
The owner's request, Dec. 23, 2026: "Use CQ's 1960 list of each member's religion to populate a table modeled on the
Congress roster and tie it to a calendar entry on the CQ feature dated to the issue. Give it a link in our tables links";
"Put the table immediately beneath the entry on the CQ feature."

STYLE (settled; keep it):
 1. The totals first, open: Religion | Senate | House | Total. The Protestant churches by number of Members, largest
    first, then their sum, then the rest in the source's order (each in bold, as the sum is). The figures are the source's, as printed; what it later
    corrected is said under the table, not worked into them.
 2. Then two rosters by State as the Congress roster's (congress.py: details.cgr, summary "House members, 437, by
    state"), folded as those are: District | Member | Party | Religion for the House, by district, "AL" at large; the
    Senate has no first column (the source gives no class). The name links to its name entry (namelinks.py).
 3. The religion written out, not the source's symbol; "Not given" and "Vacant" in the muted color.
 4. A corrected Member shows the corrected religion, with a note under the name (span.cgn).
 5. The source under the table, in the calendar's citation form.
"""
import os
import re
from collections import Counter, defaultdict

from . import contents, namelinks, store
from .congress import STATE, esc, fmt_date, ordinal

DIR = os.path.join(store.ROOT, "congress")
STYLE_BLOCK = """<style id="rlstyle">
.rl{margin:1rem 0 .5rem;font-family:var(--sans)}
.rl table.rlt{border-collapse:collapse;width:100%;font-size:.82rem;line-height:1.35;font-variant-numeric:tabular-nums}
.rl .rlt th,.rl .rlt td{text-align:right;padding:.18rem 0 .18rem .6rem;border-bottom:1px solid var(--rule)}
.rl .rlt th:first-child,.rl .rlt td:first-child{text-align:left;padding-left:0}
.rl .rlt thead th{font-weight:600;color:var(--muted);font-size:.74rem}
.rl .rlt tr.rls td{font-weight:700}
.rl .rlo,.rl tr.rlo td{color:var(--muted)}
.rl details.rlm col.c1{width:2.4rem}.rl details.rlm col.c3{width:2.8rem}.rl details.rlm col.c4{width:42%}
.rl details.rlm.rlh td:first-child{color:var(--muted)}
.rl td.rlp{font-weight:700}
.rl .rln{font-size:.78rem;line-height:1.45;color:var(--muted);margin:.3rem 0}
.rl{--rlD:#1375B7;--rlR:#C93135}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) .rl{--rlD:#0090C9;--rlR:#E23743}}
:root[data-theme="dark"] .rl{--rlD:#0090C9;--rlR:#E23743}
.rl td.rlD{color:var(--rlD)}.rl td.rlR{color:var(--rlR)}
</style>"""
_C = {}


def load():
    """{congress: the data} from congress/religion-<year>.yaml."""
    if "d" not in _C:
        out = {}
        for f in sorted(os.listdir(DIR)) if os.path.isdir(DIR) else []:
            if re.match(r"^religion-\d{4}\.yaml$", f):
                d = store.load_yaml(os.path.join(DIR, f))
                out[int(d["congress"])] = d
        _C["d"] = out
    return _C["d"]


def tagged(series):
    """{congress: the id of the calendar entry tagged religion:<congress>}."""
    out = {}
    for lst in series.lists.values():
        if lst.kind != "calendar":
            continue
        for sec, e in store.for_tables(lst):
            for t in e.get("tags") or []:
                m = re.match(r"^religion:(\d+)$", t)
                if m:
                    out[int(m.group(1))] = e["id"]
    return out


def _totals(D):
    row = lambda k, cls="": (f'<tr{cls}><td>{esc(k["name"])}</td><td>{k["s"]}</td><td>{k["h"]}</td>'
                             f'<td>{k["s"] + k["h"]}</td></tr>')
    prot = [k for k in D["key"] if k.get("prot")]
    out = [row(k) for k in sorted(prot, key=lambda k: (-(k["s"] + k["h"]), k["name"]))]
    out.append(row({"name": "Protestants in all", "s": sum(k["s"] for k in prot), "h": sum(k["h"] for k in prot)},
                   ' class="rls"'))
    for k in D["key"]:
        if not k.get("prot"):
            out.append(row(k, ' class="rlo"' if k["k"] in ("--", "V") else ' class="rls"'))
    return ('<table class="rlt"><thead><tr><th>Religion</th><th>Senate</th><th>House</th><th>Total</th></tr></thead>'
            "<tbody>" + "".join(out) + "</tbody></table>")


def _roster(c, D, ch, series):
    from .smart import smarten
    house, rows = ch == "h", D["house" if ch == "h" else "senate"]
    names = {k["k"]: k["name"] for k in D["key"]}
    out = [f'<details class="cgr rlm{" rlh" if house else ""}"><summary>{"House" if house else "Senate"} members, '
           f'{len(rows)}, by state</summary><table><colgroup>' + ('<col class="c1">' if house else "")
           + '<col class="c2"><col class="c3"><col class="c4"></colgroup><thead><tr>' + ("<th></th>" if house else "")
           + "<th>Member</th><th>Party</th><th>Religion</th></tr></thead><tbody>"]
    bystate = defaultdict(list)
    for r in rows:
        bystate[r["st"]].append(r)
    for st in sorted(bystate, key=lambda s: STATE[s]):
        out.append(f'<tr class="st"><th colspan="{4 if house else 3}">{STATE[st]}</th></tr>')
        for i, r in enumerate(bystate[st]):
            seat = f'<td>{"AL" if r["d"] == 0 else r["d"]}</td>' if house else ""
            rid = f'rl{c}-{ch}-{st}-{i + 1}'
            if r["faith"] == "V":
                out.append(f'<tr id="{rid}">{seat}<td><i>Vacant</i></td><td></td><td></td></tr>')
                continue
            who = namelinks.a(series, r["name"], esc(smarten(r["name"])))
            note = f'<span class="cgn">{esc(smarten(r["n"]))}</span>' if r.get("n") else ""
            cls = ' class="rlo"' if r["faith"] == "--" else ""
            out.append(f'<tr id="{rid}">{seat}<td>{who}{note}</td><td class="rlp rl{r["party"]}">{r["party"]}</td>'
                       f'<td{cls}>{esc(names[r["faith"]])}</td></tr>')
    out.append("</tbody></table></details>")
    return "".join(out)


def corrected(D):
    return [r for r in D["house"] + D["senate"] if r.get("printed")]


def block(c, series):
    from .smart import smarten
    D = load().get(int(c))
    if not D:
        return ""
    note = ("The totals as CQ printed them, before its correction of "
            + ", ".join(r["name"].split(",")[0] for r in corrected(D)) + ". ") if corrected(D) else ""
    src = (f'{esc(note)}<i>CQ Weekly Report</i>, {fmt_date(D["issue"])}, {esc(D["pages"])}, from the Library of Congress, '
           "Legislative Reference Service. Full names from the series\' rosters and returns.")
    return (f'<div class="rl">{_totals(D)}{_roster(int(c), D, "s", series)}{_roster(int(c), D, "h", series)}'
            f'<p class="rln">{smarten(src)}</p></div>')


def inject(page, series):
    """The table under its entry (contents.put), with the rosters' shared style."""
    used = False
    for c, eid in tagged(series).items():
        if contents.holds(page, eid):
            page, n = contents.put(page, eid, block(c, series), "religion", c)
            used = used or bool(n)
    if used:
        from . import roster
        page = roster.ensure(page)
        if 'id="rlstyle"' not in page:
            page = page.replace("</head>", STYLE_BLOCK + "\n</head>", 1)
    return page


def problems(series=None):
    """For ./bib check: every row's symbol in the key, the rows of each chamber adding to the totals printed (a corrected
    Member counted as printed), no seat twice, a tag that answers."""
    out = []
    for c, D in load().items():
        where = f"congress/religion-{str(D['issue'])[:4]}.yaml"
        key = {k["k"]: k for k in D["key"]}
        for ch, part in (("h", "house"), ("s", "senate")):
            got = Counter(r.get("printed") or r["faith"] for r in D[part])
            for k in sorted(set(got) | set(key)):
                if k not in key:
                    out.append((where, f"{part}: {k!r} is not in the key"))
                elif got[k] != key[k][ch]:
                    out.append((where, f"{part}: {got[k]} rows {key[k]['name']}, {key[k][ch]} in the totals"))
            for r in D[part]:
                if r["faith"] not in key or r["st"] not in STATE:
                    out.append((where, f"{part}: {r['st']} {r.get('name')}: an unknown State or religion"))
                if r["faith"] != "V" and (not r.get("name") or r.get("party") not in ("D", "R")):
                    out.append((where, f"{part}: {r['st']} {r.get('name')}: no name or party"))
            seats = Counter((r["st"], r.get("d"), None if r.get("d") else r.get("name")) for r in D[part])
            out += [(where, f"{part}: {s} twice") for s, n in seats.items() if n > 1]
    if series is not None:
        for c, eid in tagged(series).items():
            if c not in load():
                out.append((eid, f"religion:{c}: no congress/religion-<year>.yaml for that Congress"))
    return out
