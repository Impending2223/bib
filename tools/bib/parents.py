"""The places' dated parents (T1 to T4, rules/territory.md; the owner, Dec. 20-21, 2026: "Places are parented to their de facto sovereign";
notes/guide/places.md, "Parents"): the spans of sources/polities.yaml, under `places:`, read for a date.

STYLE
 1. A row: the place's key and its spans, in the order of time:

        ke:
          - {polity: uk}
          - {polity: ke, from: '1963-12-12', src: 'Kenya Independence Act 1963, c. 54, s. 1 (https://...)'}

    The key has no namespace: a nation by its polity's id (`ke`), any other place by its gazetteer key (`zanzibar`),
    a place that has neither by a key of its own, its first span then giving its name (`rhodesia-and-nyasaland`).
    The keys with a namespace in the same block (`place:saigon`, `state:*`) are the visibility register's
    (tools/bib/vis.py, place_polities, which looks up a whole tag and so never finds a row of this module's): these
    spans change no entry's visibility.
 2. A span: `polity`, the parent, a key like the row's own (a nation, or a place such as a federation); the row's own
    key, the place on its own; `none`, no parent (the United Nations has no territory); a list, the place contested,
    each contestant's. `from`, the day it begins (none on the first: since before the calendar's first day); it runs
    to the next span's day. `until`, on the last span alone, the day the place ended, with no successor. `name`, the
    place's name from that day on, kept until a later span gives another. `src`, the source of the span's dates;
    `unsourced`, in its stead, what was looked for and not found: a date with neither is an error.
 3. Read by placepages.py alone (the "Places:" line and the places' pages). on(key, date): the span of a date.
 4. problems: each row's form, held by `./bib check` (places.problems).
"""
import datetime
import re

from . import store

ISO = re.compile(r"^\d{4}-\d\d-\d\d$")
FIELDS = {"polity", "from", "until", "name", "src", "unsourced"}
NONE = "none"


def rows():
    """{key: [span]}: the rows of the register's `places:` whose key has no namespace (STYLE 1)."""
    from . import vis
    return {str(k): v for k, v in (vis.polities().get("places") or {}).items() if ":" not in str(k)}


def spans(key):
    from . import vis
    v = (vis.polities().get("places") or {}).get(key) if ":" not in str(key) else None
    return v if isinstance(v, list) else []


def on(key, date):
    """The span of a place on a date (an ISO date; a month or a year, its first day), or None where it has no row or
    has ended by then."""
    d, got = str(date or "")[:10], None
    for s in spans(key):
        if s.get("from") and d < str(s["from"]):
            break
        got = s
    return None if got is None or (got.get("until") and d >= str(got["until"])) else got


def of(key, date):
    """A place's parents on a date: None where it has no row (or has ended); else the parents' keys, [] where it is on
    its own; contested, each contestant's but its own."""
    s = on(key, date)
    if s is None:
        return None
    return [str(p) for p in store.as_list(s.get("polity")) if str(p) not in (str(key), NONE)]


def alone(key, date):
    """True where a place with a row is its own on a date, in whole or as one of its contestants (STYLE 2)."""
    s = on(key, date)
    return s is not None and any(str(p) in (str(key), NONE) for p in store.as_list(s.get("polity")))


def ever(key):
    """Every parent a place has at some date."""
    return {str(p) for s in spans(key) for p in store.as_list(s.get("polity"))} - {str(key), NONE}


def name(key, date=None):
    """A place's name on a date by its spans, or None where they give none; no date, its last name."""
    d, got = str(date or "9999")[:10], None
    for s in spans(key):
        if s.get("from") and d < str(s["from"]):
            break
        got = s.get("name") or got
    return got


def names(key):
    """[(the day it begins or None, name)]: the names a place's spans give it, in order."""
    return [(s.get("from"), str(s["name"])) for s in spans(key) if s.get("name")]


def federations():
    """{key: name}: the places that are a parent of others and neither a nation of the register nor a place of the
    gazetteer (Rhodesia and Nyasaland, the West Indies, South Arabia): each has a page as a nation has."""
    from . import places, vis
    known = vis.polities().get("polities") or {}
    held = {p for k in rows() for p in ever(k)}
    return {k: name(k) or k for k in rows() if k in held and k not in known and places.get(k) is None}


def _day(v):
    try:
        return bool(ISO.match(str(v))) and bool(datetime.date.fromisoformat(str(v)))
    except ValueError:
        return False


def problems():
    """[message]: what is wrong with the rows' form (STYLE 1, 2)."""
    from . import places, vis
    reg = vis.polities().get("polities") or {}
    R, out = rows(), []

    def known(k):
        return k in reg or k in R or places.get(k) is not None
    for key, v in R.items():
        def bad(msg, k=key):
            out.append(f"places: {k}: {msg}")
        if not isinstance(v, list) or not v or not all(isinstance(s, dict) for s in v):
            bad("a list of spans, each {polity, from}")
            continue
        if key not in reg:
            if vis.canon(key) != key:
                bad(f"a nation goes by its polity's id: {vis.canon(key)}")
            elif places.get(key) is None and not v[0].get("name"):
                bad("neither a polity nor a gazetteer key: its first span gives its name")
        last = None
        for i, s in enumerate(v):
            extra = set(s) - FIELDS
            if extra:
                bad(f"span {i + 1}: no such field: {', '.join(sorted(map(str, extra)))}")
            ps = [str(p) for p in store.as_list(s.get("polity")) if p is not None]
            if not ps:
                bad(f"span {i + 1}: no polity (its parent; its own key; or none)")
            if len(ps) > 1 and (NONE in ps or len(set(ps)) < len(ps)):
                bad(f"span {i + 1}: a contested span lists each contestant once")
            for p in ps:
                if p == NONE:
                    continue
                if (reg.get(p) or {}).get("org"):
                    bad(f"span {i + 1}: {p} is an organization, and has no territory")
                elif p not in reg and vis.canon(p) != p:
                    bad(f"span {i + 1}: polity {p}: write {vis.canon(p)}")
                elif not known(p):
                    bad(f"span {i + 1}: polity {p}: no polity, gazetteer key or row of this name")
            for f in ("from", "until"):
                if s.get(f) is not None and not _day(s[f]):
                    bad(f"span {i + 1}: {f} {s[f]!r}: a day, YYYY-MM-DD")
            fr, un = s.get("from"), s.get("until")
            if i and not fr:
                bad(f"span {i + 1}: only the first span has no `from`")
            if fr and last and str(fr) <= last:
                bad(f"span {i + 1}: begins {fr}, not after the span before it")
            last = str(fr) if fr else last
            if un and i + 1 < len(v):
                bad(f"span {i + 1}: only the last span has an `until`")
            if un and fr and str(un) <= str(fr):
                bad(f"span {i + 1}: ends {un}, not after it begins")
            if (fr or un) and bool(s.get("src")) == bool(s.get("unsourced")):
                bad(f"span {i + 1}: a date has its source (`src`), or `unsourced` and what was looked for")
        for d in sorted({str(s.get("from") or "0001-01-01") for s in v if isinstance(s, dict)}):
            up, at = {key}, key
            todo = list(of(key, d) or [])
            while todo:
                at = todo.pop()
                if at == key:
                    bad(f"on {d} it is its own parent's parent")
                    break
                if at not in up:
                    up.add(at)
                    todo += of(at, d) or []
    return out
