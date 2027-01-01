"""Witnesses: the tree of what each claim rests on (the owner, Oct. 30, 2026: "a trace/map of *all* the *ultimate*, or
*root*, materials that bear on a fact or event"; "Don't drop the first rule"). The memo: notes/extensions/memos/
witnesses.md (the terms §2, the record that is the act §2a, the readers' rules §3, the data §4).

    sources/witnesses/<YYYY>.yaml       the registry: one witness a row, filed by the year of its date
    sources/witnesses/undated.yaml      those with no date
    sources/witnesses/by-work/<card>.yaml   a work's edges: [{at: '251 n.14', of: x.…, kind: citation}], its page and
                                        note pointing to the witness its text rests on (the card is the work's node)
    sources/witnesses/by-work/frus1961-63v13.yaml   a FRUS volume's edges, which has no card: [{at: 'd326 n.4', of: x.…}],
                                        the document and the note of it, as printed (the source note is n.0 in the volumes
                                        of 1961-63, n.1 in those of 1964-68); `d326` alone where the document's own text
                                        names the record (an editorial note's, as a rule)

A witness:

    - id: x.1965-02-07.bundy-to-johnson         # permanent; never reused: x.<its date or 'undated'>.<a slug>
      what: Bundy to Johnson, Feb. 7, 1965      # as the citing witness gives it: author to recipient, or the title
      kind: memorandum                          # KINDS
      date: '1965-02-07'                        # YYYY-MM-DD, YYYY-MM, YYYY, or null
      where: NSF, Memos to the President, Bundy, vol. 8, box 2, LBJ Library   # repository and file, as cited
      agent: [name:bundy-mcgeorge]              # whose account it is: name tags, else the name as written
      made: contemporaneous                     # MADE; `made_on` for a later one's date
      form: original                            # FORMS
      from: [{of: x.…, kind: recollection}]     # upstream edges (EDGES); none: a root, which says why in `open`
      open: closed archive                      # OPEN: why the branch ends here
      copies: [FRUS 1964–68, II, doc. 84]       # a copy the series can read (FRUS, the Papers, a recording, a scan)
      doc: telegram                             # what the citation prints it as, where `kind` is too broad (the template,
      no: '1108'                                # notes/guide/documents.md, "The row"; tools/bib/documents.py, STYLE 9): its
      by: [name:grewe-wilhelm]                  # number, writers, recipients (`name:` tags, or the words: "the Department
      to: [the Foreign Office]                  # of State"), the two sides of a conversation, a meeting's body, the
      parties: [name:rusk-dean, U Thant]        # document's own title and its English, the post it was sent from, and
      body: National Security Council           # whether it bears no date. With none of these, `what` is printed as it
      title: ...                                # stands, or as tools/witnesses/parts.py reads it
      translation: ...
      post: Washington
      undated: true
      read: false                               # read and cited as an entry's primary record
      local: prc                                # a printing that circulated in that polity only (R27: a Red Guard
                                                # tabloid, poster, leaflet, faction's compilation): public there alone
      base: true                                # a work's whole source base, never joined to a claim (footnotes.py)

Readers at work together write their new witnesses to `inbox/witnesses/<patch name>.yaml` (the same rows), never to the
year files, so no two write one file; check reads them with the registry, and the merger folds them in
(`python3 -I tools/witnesses/fold.py`: each row to its year's file, a repeated id refused). A work's edges go in its own
by-work file, which only its reader writes.

Amending a registered witness (fill `agent`, `open`, `made`, `form`, set `read`, add a `from` edge or a copy): a row in
the reader's pending file `{amend: x.…, set: {field: value}, add_from: [{of, kind}], add_copies: [...], why: ...}`;
check applies it with the registry, fold writes it in. Joining two witnesses that are one record: `{amend: x.keep,
absorbs: x.drop, why: ...}`: the drop's edges and copies go to the keep, its id is left out and never reused.

A passage of a study that quotes or reports a document is a row of its own, `part_of` the study's witness (or `w.`
card) and `pin` its page, carrying its own `from`: so a study's sources tie to the passage, not the whole book. An edge
may name a card (`of: w.zhai-china-and-the-vietnam`, with `at:` its page): one work resting on another.

STYLE
1. Every witness met that bears on a claim is registered, however well attested the claim (memo §3, rule 1). A copy of
   one registered (the same text, nothing added) is its `copy`, `print` or `edition` edge: kept, never counted as
   support.
2. Studies, memoirs and documentary collections are witnesses: a work in the catalogue is its card (no row here), its
   edges in by-work/; a study the series does not hold is a row, its source `open` where the reader cannot follow it.
3. The claim map's `via` rows name a witness: `via x.1965-02-07.bundy-to-johnson: B`, or, as written before the
   registry, `via w.dallek-flawed-giant 251 n.14: B` (the work's edge at that page and note leads to it). Both resolve.
4. The record that is the act (memo §2a): a map row to a linked dispositive record (DISPOSITIVE: the statute, the
   session law, the treaty, the order, the proclamation, the regulation, the decision, the canvass, the release, the
   journal) closes its units; `stemma` says so and asks no root of them. Not built into the rows yet: shown by stemma
   from the link's address (STATUTE, the Federal Register, the U.S. Reports, govinfo's PPP for a proclamation).
5. Independence is counted by roots and agents, never by works (memo §2).
5a. A witness that disputes a unit is no support for it: it goes in the entry's `variants`, never in a `via` row.
5b. `where` is the repository and file, never who cites the record: a FRUS note that cites it is an edge of the volume.
    Check stops a new row (inbox/witnesses/) that writes "cited by FRUS …, doc. 326 n.4", "cited by w.…" or "not held"
    there. So with "published", "repository not given in the note", "as cited": where the note names no place, `where: not
    given`, which no citation prints.
6. check [witnesses]: an error on an id malformed or repeated, a kind, form, edge kind or `made` outside its list, an
   edge to nothing, to itself, or round in a cycle, a by-work file naming no card and no FRUS volume, a `via` to a witness no item of the
   note leads to, a variant's unit not in `c` or its witness unknown; a warning (one line, a count) on the roots that
   do not say why (`open` blank: the conversion left them so, memo §5).
"""
import collections
import glob
import os
import re

from . import store

DIR = os.path.join(store.ROOT, "sources", "witnesses")
PENDING = os.path.join(store.ROOT, "inbox", "witnesses")    # a reader's new witnesses, a file a reader, until folded
BYWORK = os.path.join(DIR, "by-work")
KINDS = {"memorandum", "letter", "telegram", "minutes", "notes", "diary", "recording", "transcript", "interview",
         "oral history", "file", "report", "hearing", "speech", "statement", "press", "manuscript", "study", "memoir",
         "collection", "other"}
EDGES = {"copy", "print", "edition", "transcription", "translation", "quotation", "citation", "recollection", "report"}
FORMS = {"original", "copy", "print", "translation", "transcription", "account", "study"}
MADE = {"contemporaneous", "later"}
OPEN = {"closed archive", "not found", "not held", "not deposited", "none known", "not recorded"}
DISPOSITIVE = {"statute", "session law", "treaty", "order", "proclamation", "regulation", "decision", "canvass",
               "release", "journal"}
ID = re.compile(r"^x\.(\d{4}(-\d\d(-\d\d)?)?|undated)\.[a-z0-9][a-z0-9-]*$")
DATE = re.compile(r"^\d{4}(-\d\d(-\d\d)?)?$")
AT = re.compile(r"^(?P<page>(?:[IVXL]+, )?\S+) n\.(?P<note>\S+)$")
VOLUME = re.compile(r"^frus\d{4}-\d\dv\d\d(p\d|(-\d\d)?mSupp)?$")     # a by-work file of a FRUS volume, by its id at history.state.gov
TOLD = re.compile(r"\b(?:cited|quoted) (?:by|in|at) (?:\[\[)?w\.[a-z]|(?:^|; )not (?:held|read)(?=;|$)", re.I)
BY_FRUS = re.compile(r"\b(?:cited|quoted|described|mentioned|named) (?:by|in) (?:the )?FRUS,? [^();]*?\bdocs?\. ?\d")
NOT_GIVEN = "not given"      # the one value of `where` that prints nothing: the citing note names no place
# Words on the row and not on where the record is (STYLE 5b; tools/witnesses/own_words.py takes them out): its form, that no
# place is named, that it is given as cited.
OWN_FORM = re.compile(r"(?:published|printed|(?:the )?newspaper(?: or magazine named)?|original not seen|"
                      r"printed in the work cited|year not given|article)$", re.I)
OWN_NONE = re.compile(r"(?:no )?(?:repository |file |place )?(?:not|none) (?:given|named|stated)"
                      r"(?: (?:by|in) (?:the (?:source )?(?:note|volume|text)|FRUS))?$|no repository given$|given as ibid$|no note$", re.I)
OWN_CITED = re.compile(r"as (?:the )?(?:FRUS |source |author's |volume'?s? )?(?:note |volume )?cite[sd](?: (?:it|them))?"
                       r"(?: \([^()]*\d n\.\w+\))?$|as cited$", re.I)
_cache = {}


def files():
    return sorted(glob.glob(os.path.join(DIR, "*.yaml")))


def pending_files():
    return sorted(glob.glob(os.path.join(PENDING, "*.yaml")))


def work_files():
    return sorted(glob.glob(os.path.join(BYWORK, "*.yaml")))


def file_for(wid):
    y = wid.split(".")[1][:4]
    return os.path.join(DIR, ("undated" if not y.isdigit() else y) + ".yaml")


def load():
    """(witnesses {id: row}, edges {card: [edge]}, where {id: file}), parsed once a run."""
    key = tuple((p, os.path.getmtime(p)) for p in files() + pending_files() + work_files())
    if _cache.get("key") == key:
        return _cache["val"]
    rows, where, edges = {}, {}, {}
    amends = []
    for p in files() + pending_files():
        for r in store.load_yaml(p) or []:
            if isinstance(r, dict) and r.get("amend"):
                amends.append((os.path.relpath(p, store.ROOT), r))
            elif isinstance(r, dict) and r.get("id"):
                if r["id"] in rows:
                    where.setdefault("_dup", []).append(r["id"])
                rows[r["id"]] = r
                where[r["id"]] = os.path.relpath(p, store.ROOT)
    absorbed = {}
    for at, a in amends:
        w = rows.get(a["amend"])
        if w is None:
            where.setdefault("_bad", []).append((at, f"amend {a['amend']}: no such witness"))
            continue
        apply_amend(w, a, rows, absorbed)
    for p in work_files():
        es = store.load_yaml(p) or []
        for ed in es:
            if isinstance(ed, dict) and ed.get("of") in absorbed:
                ed["of"] = absorbed[ed["of"]]
        edges["w." + os.path.basename(p)[:-5]] = es
    for w in rows.values():
        for f in w.get("from") or []:
            if f.get("of") in absorbed:
                f["of"] = absorbed[f["of"]]
    where["_absorbed"] = absorbed
    _cache.update(key=key, val=(rows, edges, where))
    return rows, edges, where


def apply_amend(w, a, rows, absorbed):
    """An amendment row applied to its witness (in memory at load; on disk by fold)."""
    for k, v in (a.get("set") or {}).items():
        w[k] = v
    for f in a.get("add_from") or []:
        if f not in (w.get("from") or []):
            w.setdefault("from", []).append(f)
    for c in a.get("add_copies") or []:
        if c not in (w.get("copies") or []):
            w.setdefault("copies", []).append(c)
    d = a.get("absorbs")
    if d and d in rows and d != w["id"]:
        x = rows.pop(d)
        for c in x.get("copies") or []:
            if c not in (w.get("copies") or []):
                w.setdefault("copies", []).append(c)
        if x.get("what") != w.get("what") and x.get("what") not in (w.get("also_as") or []):
            w.setdefault("also_as", []).append(x["what"])
        w["read"] = bool(w.get("read") or x.get("read"))
        absorbed[d] = w["id"]


# A row's `where` may say whether the series holds the record ("not held", "held by the author"). That is the
# registry's own business: a citation shows where the record is, never whether the series holds it (the owner,
# Nov. 21, 2026: "could we remove all the 'held'/'not held' notices from the citations?").
_HELD_SEG = re.compile(r"^(?:(?:the |an? )?[\w'’-]+(?: [\w'’-]+){0,2} )?(?:is |are )?(?:not (?:otherwise )?)?held"
                       r"(?: by\b[^.;]*| privately\b[^.;]*| in the series\b[^.;]*)?(?: \(no card[^)]*\))?\s*(?:\.\s*)?", re.I)
_HELD_TAIL = re.compile(r",\s*(?:the [\w-]+ )?(?:is )?not (?:otherwise )?held\b[^;]*$", re.I)


def _split_top(s):
    """`s` split at the semicolons outside parentheses and brackets."""
    out, depth, cur = [], 0, ""
    for ch in s:
        if ch in "([":
            depth += 1
        elif ch in ")]":
            depth = max(0, depth - 1)
        if ch == ";" and depth == 0:
            out.append(cur)
            cur = ""
        else:
            cur += ch
    out.append(cur)
    return [x.strip() for x in out]


def cite_where(where):
    """`where` as a citation shows it: its clauses on the series' holding and "not given" struck, the rest kept as written."""
    keep = []
    for seg in _split_top(str(where or "")):
        m = _HELD_SEG.match(seg)
        if m and re.search(r"\bheld\b", m.group(0), re.I):
            seg = seg[m.end():].strip()
        seg = _HELD_TAIL.sub("", seg).strip()
        if seg and seg != NOT_GIVEN:
            keep.append(seg)
    return "; ".join(keep)


def register(series=None):
    """{(card, page, note): witness} through the works' edges, for the claim maps' `via w.card PAGE n.NOTE` rows. Each
    witness carries `record` (its `what`) for the renderers written before the registry."""
    rows, edges, _ = load()
    if _cache.get("register_of") is rows:            # built once per load (the footnotes ask for it per entry)
        return _cache["register"]
    out = {}
    for card, es in edges.items():
        for ed in es:
            m = AT.match(str(ed.get("at", "")))
            w = rows.get(ed.get("of"))
            if m and w:
                out.setdefault((card, m.group("page"), m.group("note")), dict(w, record=w.get("what")))
    _cache["register_of"], _cache["register"] = rows, out
    return out


def upstream(wid, rows, seen=None):
    """The witnesses above one, itself included, each once (cycles are check's)."""
    seen = seen if seen is not None else []
    if wid in seen or wid not in rows:
        return seen
    seen.append(wid)
    for f in rows[wid].get("from") or []:
        upstream(f.get("of"), rows, seen)
    return seen


def reachable(cards, rows, edges, parts=None, above=None):
    """parts: {part_of: [wid]} (made from rows when not given; check passes it once for every entry). above: a
    mapping check passes for every entry, to keep each witness's upstream in."""
    out = set()
    above = {} if above is None else above

    def up(wid):
        if wid not in above:
            above[wid] = tuple(upstream(wid, rows, []))
        return above[wid]
    for c in cards:
        for ed in edges.get(c) or []:
            out.update(up(ed.get("of")))
    if parts is None:
        parts = {}
        for wid, r in rows.items():
            if r.get("part_of"):
                parts.setdefault(r["part_of"], []).append(wid)
    more = {m for k in out | set(cards) for m in parts.get(k, ())}
    for m in more:
        out.update(up(m))
    return out


def roots(wid, rows):
    return [w for w in upstream(wid, rows, []) if not rows[w].get("from")]


def problems(series):
    """(errors, warnings): (where, message)."""
    from . import claims
    rows, edges, where = load()
    errors, warns = [], []
    from . import vis
    pols = (set(vis.polities()["polities"]) | set(vis.aliases())) if os.path.exists(vis.POL) else None  # `local:` (R27);
                                                                               # an old id too (ruling 67)
    for at, msg in where.get("_bad", []):
        errors.append((at, msg))
    for d in where.get("_dup", []):
        errors.append((where.get(d, "sources/witnesses"), f"{d}: id repeated"))
    blank = 0
    for wid, r in rows.items():
        at = f"{where.get(wid)}: {wid}"
        if not ID.match(wid):
            errors.append((at, "id: x.<date or undated>.<slug>, a-z 0-9 -"))
        elif where.get(wid) != os.path.relpath(file_for(wid), store.ROOT) and not where.get(wid, "").startswith("inbox/"):
            errors.append((at, f"filed in {where.get(wid)}, its year's file is {os.path.relpath(file_for(wid), store.ROOT)}"))
        if not r.get("what"):
            errors.append((at, "no `what`"))
        if where.get(wid, "").startswith("inbox/") and BY_FRUS.search(str(r.get("where") or "")):
            errors.append((at, "`where` says which FRUS note cites it: that is an edge, {at: 'd326 n.4', of: "
                               f"{wid}, kind: citation}}, in by-work/frus<years>v<volume>.yaml; `where` keeps the "
                               "repository and file"))
        elif where.get(wid, "").startswith("inbox/") and TOLD.search(str(r.get("where") or "")):
            errors.append((at, "`where` says who cites the record, or that it is not held or read: the edge, `open` and "
                               "`read` say it; python3 tools/witnesses/where_words.py --write takes the words out"))
        elif where.get(wid, "").startswith("inbox/") and any(
                x != NOT_GIVEN and (OWN_FORM.match(x) or OWN_NONE.match(x) or OWN_CITED.match(x))
                for x in _split_top(str(r.get("where") or ""))):
            errors.append((at, f"`where` {r['where']!r}: the repository and file, or for a print the publication; "
                               "`where: not given` where the note names no place, nothing where `what` names the print; "
                               "python3 tools/witnesses/own_words.py --write takes the words out"))
        if r.get("kind") not in KINDS:
            errors.append((at, f"kind {r.get('kind')!r} not in KINDS"))
        if r.get("date") is not None and not DATE.match(str(r["date"])):
            errors.append((at, f"date {r['date']!r}: YYYY-MM-DD, YYYY-MM, YYYY or null"))
        for k, allowed in (("form", FORMS), ("made", MADE), ("open", OPEN)):
            if r.get(k) is not None and r[k] not in allowed:
                errors.append((at, f"{k} {r[k]!r} not in {sorted(allowed)}"))
        for k in ("by", "to", "parties"):          # the template's fields (documents.py, STYLE 9)
            for x in store.as_list(r.get(k) or []):
                if not isinstance(x, str) or x.startswith("name:") and not re.match(r"name:[a-z0-9-]+$", x):
                    errors.append((at, f"{k} {x!r}: a `name:` tag, or the words"))
        for f in r.get("from") or []:
            if f.get("kind") not in EDGES:
                errors.append((at, f"edge kind {f.get('kind')!r} not in EDGES"))
            if f.get("of") == wid:
                errors.append((at, "an edge to itself"))
            elif str(f.get("of", "")).startswith("w."):
                if series.works.get(f["of"]) is None:
                    errors.append((at, f"an edge to no card: {f['of']}"))
            elif f.get("of") not in rows:
                errors.append((at, f"an edge to nothing: {f.get('of')}"))
        if r.get("local") is not None and (pols is None or str(r["local"]) not in pols):
            errors.append((at, f"local {r['local']!r}: not a polity of sources/polities.yaml"))
        if r.get("circulated") is not None and (pols is None or str(r["circulated"]) not in pols):
            errors.append((at, f"circulated {r['circulated']!r}: not a polity of sources/polities.yaml"))
        if r.get("base") is not None and not isinstance(r["base"], bool):
            errors.append((at, f"base {r['base']!r}: true or false"))
        po = r.get("part_of")
        if po and po not in rows and not (str(po).startswith("w.") and series.works.get(po) is not None):
            errors.append((at, f"part_of {po!r}: no such witness or card"))
        if not r.get("from") and not r.get("open"):
            blank += 1
    state = {}

    def visit(n, path):
        state[n] = 1
        for f in rows[n].get("from") or []:
            m = f.get("of")
            if m in rows and m != n:
                if state.get(m) == 1:
                    errors.append((where.get(n), f"a cycle: {' -> '.join(path + [m])}"))
                elif not state.get(m):
                    visit(m, path + [m])
        state[n] = 2
    for n in rows:
        if not state.get(n):
            visit(n, [n])
    for card, es in edges.items():
        w = f"sources/witnesses/by-work/{card[2:]}.yaml"
        if series.works.get(card) is None and not VOLUME.match(card[2:]):
            errors.append((w, f"names no card: {card}"))
        for i, ed in enumerate(es):
            if not isinstance(ed, dict) or not (AT.match(str(ed.get("at", ""))) or VOLUME.match(card[2:])
                                                and re.fullmatch(r"d\d+[a-z]?", str(ed.get("at", "")))):
                errors.append((f"{w}[{i}]", "at: 'PAGE n.NOTE'"))
            elif ed.get("of") not in rows and not (str(ed.get("of", "")).startswith("w.") and series.works.get(ed["of"])):
                errors.append((f"{w}[{i}]", f"of {ed.get('of')!r}: no such witness or card"))
            elif ed.get("kind") not in EDGES:
                errors.append((f"{w}[{i}]", f"kind {ed.get('kind')!r} not in EDGES"))
    parts, above = {}, {}
    for wid, r in rows.items():
        if r.get("part_of"):
            parts.setdefault(r["part_of"], []).append(wid)
    for _, e in claims.calendar(series):
        cards = None
        reach = None
        for r in (e.get("src") or {}).get("rows") or []:
            m = re.match(r"^via (x\.\S+):", r)
            if not m:
                continue
            if m.group(1) not in rows:
                errors.append((e["id"], f"via {m.group(1)}: no such witness"))
                continue
            if cards is None:
                cards = set(re.findall(r"\[\[(w\.[^\]|]+)", str(e.get("n") or "")))
                cards |= {series.works.alias.get(c, c) for c in cards}
            if reach is None:
                reach = reachable(cards, rows, edges, parts, above)
            if m.group(1) not in reach:
                errors.append((e["id"], f"via {m.group(1)}: no item of the note leads to it (cite in "
                                        "the note the work whose edge reaches it, sources/witnesses/by-work/<card>.yaml, "
                                        "or give that work the edge; else drop the row and put the record behind "
                                        "\"To check:\")"))
        if e.get("variants"):
            n_units = len(claims.units(e.get("c") or ""))
            for v in e["variants"]:
                if isinstance(v, dict) and v.get("field") and not v.get("unit"):   # a field's variant (35g, 2)
                    if v["field"] not in claims.FIELDS or not claims.has_field(e, v["field"]) or v.get("value") in (None, ""):
                        errors.append((e["id"], f"variant's field {v['field']!r}: date, time or place, one the entry "
                                                "has, with value: the reading in the field's form"))
                    elif v.get("witness") not in rows and not str(v.get("witness", "")).startswith("w."):
                        errors.append((e["id"], f"variant's witness {v.get('witness')!r} unknown"))
                    continue
                if not isinstance(v, dict) or v.get("unit") is None or claims.named_letters(e, v["unit"]) is None:
                    errors.append((e["id"], f"variant's unit {v.get('unit') if isinstance(v, dict) else v!r} not in c"))
                elif v.get("witness") not in rows and not str(v.get("witness", "")).startswith("w."):
                    errors.append((e["id"], f"variant's witness {v.get('witness')!r} unknown"))
    if blank:
        warns.append(("sources/witnesses", f"{blank:,} roots do not say why (`open` blank): each reader fills them for "
                                           "the entries it touches (memo §5)"))
    return errors, warns


DISP_LINK = [(re.compile(r"govinfo\.gov/[^)\s]*STATUTE|/statute/|Stat\.\]"), "statute"),
             (re.compile(r"federalregister|FR-\d{4}"), "regulation"),
             (re.compile(r"/us/\d+/|supreme\.justia|U\.S\. \d+"), "decision")]


def stemma(series, eid, unit=None):
    """Lines: each unit's tree, from the note's items to the roots; the roots and agents counted; copies marked."""
    from . import claims
    rows, edges, _ = load()
    hit = series.get(eid)
    if not hit:
        return [f"# {eid}: no such entry"]
    e = hit[2]
    us = claims.units(e.get("c") or "")
    reg = register(series)
    out = [f"# {eid}"]
    for i, u in enumerate(us):
        L = claims.LETTERS[i]
        if unit and L != unit:
            continue
        out.append(f"{L}  {u}")
        found_roots, agents = set(), set()
        for r, kind, key, pin, note, uu, item in claims.resolve(e):
            if uu is None or (uu != "?" and L not in uu):
                continue
            if kind == "card":            # the work read; what its page rests on only by the map's via rows
                out.append(f"   {key} {pin or ''}".rstrip())
            elif kind == "via":
                w = reg.get((key, str(pin), str(note)))
                out.append(f"   {key} {pin} n.{note}")
                if w:
                    out.extend(_tree(w["id"], rows, 2, found_roots, agents))
                else:
                    out.append("      (no witness registered at that note)")
            elif kind == "url":
                disp = next((k for rx, k in DISP_LINK if rx.search(item or key or "")), None)
                out.append(f"   {key}" + (f"   [dispositive: {disp}; closes the units it constitutes]" if disp else ""))
                fk = frus_key_of_url(key)
                for wid in (frus_index(rows).get(fk) or []) if fk else []:
                    out.extend(_tree(wid, rows, 2, found_roots, agents))
            elif kind == "witness":
                out.extend(_tree(key, rows, 1, found_roots, agents))
            else:
                out.append(f"   {r}")
        for v in e.get("variants") or []:
            if v.get("unit") is not None and L in (claims.named_letters(e, v["unit"]) or ()):
                out.append(f"   variant: {v.get('witness')} reads {v.get('reads')!r} ({v.get('at', '')})")
        out.append(f"   roots {len(found_roots)}, agents {len(agents)}")
    return out


FRUS_COPY = re.compile(r"FRUS (\d{4})[–-](\d{2}),\s*([IVXL]+)(?:,\s*(pt\. \d|microfiche supp\.))?,\s*doc\.\s*(\d+)", re.I)
ROMAN = {"I": 1, "V": 5, "X": 10, "L": 50}


def _roman(r):
    n = 0
    for a, b in zip(r, r[1:] + " "):
        n += -ROMAN[a] if ROMAN.get(b, 0) > ROMAN[a] else ROMAN[a]
    return n


def frus_key_of_copy(c):
    m = FRUS_COPY.search(str(c))
    return m and (m.group(1), m.group(2), _roman(m.group(3).upper()), m.group(5))


def frus_key_of_url(u):
    m = re.search(r"frus(\d{4})-(\d{2})v(\d{2})(?:p\d|m\w+)?/d(\d+)", str(u))
    return m and (m.group(1), m.group(2), int(m.group(3)), m.group(4))


def frus_index(rows):
    """{FRUS key: [witness ids whose copies name that document]}: a linked FRUS document is the print of these."""
    if _cache.get("frus_for") is not rows:
        idx = collections.defaultdict(list)
        for wid, r in rows.items():
            for c in r.get("copies") or []:
                k = frus_key_of_copy(c)
                if k and wid not in idx[k]:
                    idx[k].append(wid)
        _cache["frus_idx"], _cache["frus_for"] = idx, rows
    return _cache["frus_idx"]


def _tree(wid, rows, depth, found_roots, agents, seen=None):
    seen = seen if seen is not None else set()
    r = rows.get(wid)
    pad = "   " * depth
    if not r and str(wid).startswith("w."):
        return [f"{pad}{wid} (a work in the catalogue)"]
    if not r:
        return [f"{pad}{wid} (no such witness)"]
    if wid in seen:
        return [f"{pad}{wid} (above)"]
    seen.add(wid)
    for a in r.get("agent") or []:
        agents.add(a)
    tag = []
    if r.get("copies"):
        tag.append("held: " + "; ".join(map(str, r["copies"])))   # a copy the series can read, not "a copy" (Chen 11)
    if not r.get("from"):
        found_roots.add(wid)
        tag.append("ROOT" + (f", open: {r['open']}" if r.get("open") else ""))
    out = [f"{pad}{wid}  {r.get('what')}" + (f"  [{'; '.join(tag)}]" if tag else "")]
    for f in r.get("from") or []:
        out.append(f"{pad}   <-{f.get('kind')}-")
        out.extend(_tree(f.get("of"), rows, depth + 1, found_roots, agents, seen))
    return out


def leads():
    rows, _, _ = load()
    return sorted((r.get("open") or "not recorded", wid, r.get("what"), r.get("where"))
                  for wid, r in rows.items() if not r.get("from") and r.get("open") not in (None, "none known")
                  and not r.get("read"))
