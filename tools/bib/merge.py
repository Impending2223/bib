"""Merging changes from several hands without losing any of them.

Three ways changes arrive, one set of rules for all of them:

1. Patch files (inbox/*.yaml), written by an instance that may never have seen
   the repo. `./bib merge inbox/x.yaml` applies them.
2. Git branches. The merge driver (`./bib setup`) merges section files entry by
   entry instead of line by line.
3. Two entries found to be the same thing. `./bib combine KEEP DROP`.

The rules, field by field (three-way: base = what the editor started from):
    unchanged on one side      -> take the other side's change
    same change on both sides  -> take it
    tags / also / aliases      -> set merge: keep both sides' additions, honor removals
    cut_from                   -> goes with the cuts: a conflict wherever they are one (cuts.py, STYLE 4)
    different text changes     -> CONFLICT: ours stays in place; both versions are
                                  recorded in the entry's `conflict:` list
A conflict never blocks the merge. It is data: `./bib conflicts` lists them,
`./bib check` fails on them, `./bib resolve` or a hand edit clears them.
"""
import contextlib
import datetime
import difflib
import os
import re
import subprocess
import sys

from . import nouns, store
from . import perhaps as _perhaps
from .markup import plain, REF_RE
from .refs import Refs

SET_FIELDS = ("tags", "also", "aliases", "perhaps")
SKIP = ("id", "conflict")


# ---------------------------------------------------------------- entry-level three-way

def _set_merge(b, o, t):
    b, o, t = store.as_list(b), store.as_list(o), store.as_list(t)
    keep = [x for x in o if x in t or x not in b]
    keep += [x for x in t if x not in keep and x not in b]
    return keep


def three_way(base, ours, theirs, source):
    """Merge one entry. base may be None (unknown). Returns the merged entry."""
    out = {"id": ours.get("id") or theirs.get("id")}
    conflicts = list(ours.get("conflict", [])) + [c for c in theirs.get("conflict", []) if c not in ours.get("conflict", [])]
    had = len(conflicts)
    fields = [f for f in store.ENTRY_FIELDS if f not in SKIP]
    fields += [f for f in list(ours) + list(theirs) if f not in fields and f not in SKIP]
    for f in fields:
        b = base.get(f) if base else None
        o, t = ours.get(f), theirs.get(f)
        if o == t:
            v = o
        elif f == "cut_from" and any(c.get("field") == "cuts" for c in conflicts[had:]):
            v = o                   # ours, with our cuts: theirs alone would say a number of our line had been cut
            conflicts.append({"field": f, "ours": o, "theirs": t, "base": b, "from": source})
        elif f in SET_FIELDS:
            v = _set_merge(b if base else [], o, t) or None
        elif base is not None and b == o:
            v = t
        elif base is not None and b == t:
            v = o
        elif o is None and base is None:
            v = t  # a field only one side has, with no base to say it was removed
        elif t is None and base is None:
            v = o
        else:
            v = o
            conflicts.append({"field": f, "ours": o, "theirs": t, "base": b, "from": source})
        if v is not None and v != []:
            out[f] = v
    if conflicts:
        out["conflict"] = conflicts
    return store.normalize_entry(out)


def merge_entry_lists(base, ours, theirs, source):
    """Three-way merge of a section's entries (git driver). Keeps our order and
    places entries only they added after their nearest predecessor."""
    B = {e["id"]: e for e in base}
    O = {e["id"]: e for e in ours}
    T = {e["id"]: e for e in theirs}
    out = []
    for e in ours:
        i = e["id"]
        if i in T:
            out.append(three_way(B.get(i), e, T[i], source))
        elif i in B:  # they deleted it
            if e == B[i]:
                continue
            x = dict(e)
            x.setdefault("conflict", []).append({"kind": "deleted-by-theirs", "from": source})
            out.append(store.normalize_entry(x))
        else:
            out.append(e)
    pos = {e["id"]: n for n, e in enumerate(out)}
    for n, e in enumerate(theirs):
        i = e["id"]
        if i in O:
            continue
        if i in B:  # we deleted it
            if e == B[i]:
                continue
            e = dict(e)
            e.setdefault("conflict", []).append({"kind": "deleted-by-ours", "from": source})
        at = 0
        for prev in reversed(theirs[:n]):
            if prev["id"] in pos:
                at = pos[prev["id"]] + 1
                break
        out.insert(at, store.normalize_entry(e))
        pos = {x["id"]: k for k, x in enumerate(out)}
    return out


# ---------------------------------------------------------------- finding the base an editor saw

def git(*args, cwd=store.ROOT):
    return subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)


def find_base(series, eid, rev):
    """The version of entry `eid` whose rev is `rev`, from the store or git history (the history read once and kept:
    tools/bib/basefind.py, the same answer as _find_base_slow)."""
    hit = series.get(eid)
    if hit and store.rev(hit[2]) == rev:
        return hit[2]
    from . import basefind
    return basefind.history_base(eid, rev)


def _find_base_slow(series, eid, rev):
    """find_base as it was before Nov. 28, 2026: each commit grepped, each file it names parsed (tests compare)."""
    hit = series.get(eid)
    if hit and store.rev(hit[2]) == rev:
        return hit[2]
    key = eid.split(".", 1)[0]
    log = git("log", "--format=%H", "--", f"lists/{key}")
    for commit in log.stdout.split():
        files = git("grep", "-l", f"id: {eid}$", commit, "--", f"lists/{key}")
        for line in files.stdout.splitlines():
            path = line.split(":", 1)[1]
            text = git("show", f"{commit}:{path}").stdout
            doc = store.yaml.load(text, Loader=store._Loader) or {}
            for e in doc.get("entries") or []:
                e = store.normalize_entry(e)
                if e.get("id") == eid and store.rev(e) == rev:
                    return e
    return None


# ---------------------------------------------------------------- placing a new entry

YEAR_RE = re.compile(r"\((?:[^()]*?,\s*)?(\d{4})(?:[–-]\d{2,4})?\)")


def pub_year(e):
    m = YEAR_RE.search(plain(store.as_list(e.get("c"))[0] if e.get("c") else ""))
    return int(m.group(1)) if m else None


def section_for_date(lst, date):
    for s in lst.walk():
        lo, hi = s.extra.get("from"), s.extra.get("to")
        if lo and hi and lo[:len(date)] <= date <= hi[:len(date)]:
            return s
    return None


def auto_position(sec, e):
    """Index where a new entry belongs, following the section's own order:
    calendars by date; 'Alphabetical' sections by subject; others by year."""
    ents = sec.entries
    if "date" in e:
        d = e["date"]
        at = len(ents)
        for n, x in enumerate(ents):
            xd = x.get("date", "")
            if len(xd) == 10 and len(d) == 10 and xd > d:
                return n
        return at
    logic = " ".join(sec.logic + (sec.parent.logic if sec.parent else []))
    if re.search(r"alphabetical", logic, re.I) and e.get("s"):
        key = store.fold(plain(e["s"]))
        for n, x in enumerate(ents):
            if x.get("s") and store.fold(plain(x["s"])) > key:
                return n
        return len(ents)
    y = pub_year(e)
    if y:
        for n, x in enumerate(ents):
            xy = pub_year(x)
            if xy and xy > y:
                return n
    return len(ents)


def similar(a, b):
    return difflib.SequenceMatcher(None, store.fold(a), store.fold(b)).ratio()


_PARTS = set()   # {(subentry id, parent id)} the patch being applied sets (subentries.py): a parent is no duplicate of its parts


def patch_parts(ops):
    """The (subentry, parent) pairs a patch's add and edit ops set by part_of."""
    out = set()
    for op in ops or []:
        if not isinstance(op, dict) or len(op) != 1:
            continue
        (kind, body), = op.items()
        body = body or {}
        if kind == "add":
            e = body.get("entry") or {}
            if e.get("part_of"):
                out.add((e.get("id"), str(e["part_of"])))
        elif kind == "edit" and (body.get("set") or {}).get("part_of"):
            out.add((body.get("id"), str(body["set"]["part_of"])))
    return out


def find_duplicates(series, lst, e):
    """Entries in the same list that look like the same event, work, or person."""
    out = []
    refs = None
    eid = e.get("id")
    dated = lst.kind == "calendar" and "date" in e
    day = e.get("date")
    pool = (x for _, x in lst.entries())
    if dated:                            # another day's entry is never a duplicate: most of the list, left out first
        pool = [x for _, x in lst.entries() if x.get("date", day) == day]
    for x in pool:
        if x["id"] == eid:
            continue
        if (x["id"], e.get("id")) in _PARTS or (e.get("id"), x["id"]) in _PARTS \
                or str(x.get("part_of") or "") == e.get("id") or str(e.get("part_of") or "") == x["id"] \
                or _perhaps.linked(x, e):     # a pair already marked as perhaps one unit (perhaps.py, STYLE 4)
            continue
        if lst.kind == "calendar" and "date" in e and "date" in x:
            # The same date and the same matter: half the proper nouns shared, or a number (nouns.py STYLE 3; the
            # owner, Dec. 16, 2026; notes/workflow-trial.md). Nearly the same words always share their names.
            if x["date"] == e["date"] and nouns.same_matter(x, e):
                out.append(x["id"])
            continue
        th = f"{lst.key}.thread."
        if lst.kind == "calendar" and str(e.get("id", "")).startswith(th) and x["id"].startswith(th):
            # threads: one name under one parent ("Chicago" of 1960 is not of 1968), not a person's or a work's key
            if store.fold(plain(x.get("s", ""))) == store.fold(plain(e.get("s", ""))) and x.get("parent") == e.get("parent"):
                out.append(x["id"])
            continue
        refs = refs or Refs(series)
        wk = set(refs.work_keys(e)) & set(refs.work_keys(x))
        nk = e.get("s") and x.get("s") and refs.name_key(e) and refs.name_key(e) == refs.name_key(x)
        if wk or nk:
            out.append(x["id"])
    return out


# ---------------------------------------------------------------- patches

class Report:
    def __init__(self):
        self.lines = []
        self.conflicts = 0
        self.errors = 0

    def add(self, status, eid, msg=""):
        if status == "conflict":
            self.conflicts += 1
        if status == "error":
            self.errors += 1
        self.lines.append(f"{status:9} {eid}{': ' + msg if msg else ''}")


def _prefetch_bases(series, ops):
    """The versions the patch's `base:` revs name, found together before any op runs: the entry as it stands where the rev is
    its own (a later op of the same patch may change it first), else one walk of the history for all of them. find_base
    gives the same answers as one search for each."""
    from . import basefind
    pairs = []
    for op in ops:
        for body in op.values() if isinstance(op, dict) else []:
            eid, rev = (body.get("id"), body.get("base")) if isinstance(body, dict) else (None, None)
            if not (isinstance(eid, str) and rev):
                continue
            rev = _base(rev)
            hit = series.get(eid)
            if hit and store.rev(hit[2]) == rev:
                basefind.keep(eid, rev, hit[2])
            else:
                pairs.append((eid, rev))
    if pairs:
        basefind.prefetch(pairs)


def apply_patch(series, patch, source, report, dry=False):
    """The patch's ops applied to the series in memory, then written: all or nothing. If any op errors, no file is
    written (no section, no deferred op), so the patch can be fixed and merged again as if never tried. Returns the
    sections touched (written only when no op errored)."""
    touched = set()
    ops = patch.get("ops") or []
    for op in ops:                           # YAML reads a bare `on:` as true: read back as the key (addops STYLE 9)
        for body in op.values() if isinstance(op, dict) else []:
            if isinstance(body, dict) and True in body:
                body["on"] = body.pop(True)
    ops = [o for o in ops if "add" in o] + [o for o in ops if "add" not in o]   # adds first (tools/bib/addops.py)
    ops = [o for o in ops if "place-key" in o] + [o for o in ops if "place-key" not in o]   # the gazetteer's rows first
    from . import places as _places
    _places.PENDING.clear()
    _places.DIRTY = False
    _PARTS.clear()
    _PARTS.update(patch_parts(ops))
    _addops.DRY = dry
    _addops.PENDING = []                     # ops deferred by this patch, written with its sections
    _addops.START.clear()                    # each entry the patch names, as the patch finds it (addops STYLE 8)
    _addops.OWN_C.clear()
    from . import claims as _claims
    for op in ops:
        (kind, body), = op.items()
        hit = series.get((body or {}).get("id")) if isinstance(body, dict) else None
        if hit and hit[2].get("id") not in _addops.START:
            _addops.START[hit[2]["id"]] = (store.rev(hit[2]), _claims.chash(hit[2].get("c")))
    _prefetch_bases(series, ops)
    errors = report.errors
    for op in ops:
        (kind, body), = op.items()
        fn = OPS.get(kind)
        if not fn:
            report.add("error", "-", f"unknown op {kind!r}")
            continue
        refused = op_problems(kind, body or {})
        for eid, msg in refused:
            report.add("error", eid, msg)
        if refused:
            continue
        changed = set()                      # the sections this op changes (every op names those it changes)
        fn(series, body or {}, source, report, changed)
        touched |= changed
        if changed:
            series.reindex(changed)          # the index re-read from those sections alone (PERF 5)
    pending, _addops.PENDING = _addops.PENDING, None
    if report.errors == errors:
        place_loose(touched, report)
    if not dry and report.errors == errors:
        for sec in touched:
            series.save_section(sec)
        _addops.defer_rows(pending)
        if _places.DIRTY:
            _places.write()
    elif _places.DIRTY:
        _places.reset()                      # the refused patch's gazetteer rows dropped from memory
    _places.DIRTY = False
    return touched


@contextlib.contextmanager
def lock(wait=True):
    """One merge at a time in this clone: an exclusive lock (fcntl) on .cache/merge.lock for the whole of `./bib
    merge` (and --auto). A second merge waits for the first, saying so; with wait=False it raises DataError instead.
    Yields whether it waited (the caller then reloads what it read before)."""
    import fcntl
    import sys
    path = os.path.join(store.ROOT, ".cache", "merge.lock")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    f = open(path, "a+")
    waited = False
    try:
        try:
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            f.seek(0)
            who = f.read().strip() or "another process"
            if not wait:
                raise store.DataError(f"another merge is running ({who}); merges run one at a time")
            print(f"another merge is running ({who}); waiting for it to finish", file=sys.stderr)
            fcntl.flock(f, fcntl.LOCK_EX)
            waited = True
        f.seek(0)
        f.truncate()
        f.write(f"pid {os.getpid()}, since {datetime.datetime.now().isoformat(timespec='seconds')}\n")
        f.flush()
        yield waited
    finally:
        try:
            fcntl.flock(f, fcntl.LOCK_UN)
        finally:
            f.close()


BOOKKEEPING = ("id", "aliases", "conflict")   # and any key beginning "_": changed by combine, resolve or a hand edit


def op_problems(kind, body):
    """An op that would change an entry's bookkeeping, refused (here, by apply_patch, and by patchcheck): an edit that
    sets or unsets `id`, `aliases`, `conflict` or a key beginning "_"; an add whose id is not of the list it names.
    [(id, message)]."""
    out = []
    if kind == "edit":
        eid = body.get("id") or "?"
        for how in ("set", "unset"):
            keys = body.get(how) or []
            keys = list(keys) if isinstance(keys, (dict, list, tuple)) else [keys]
            for k in keys:
                if str(k) in BOOKKEEPING or str(k).startswith("_"):
                    out.append((eid, f"an edit may not {how} {str(k)!r} (id, aliases, conflict and _ fields change "
                                     "by ./bib combine, ./bib resolve, or by hand)"))
    elif kind == "add":
        e = body.get("entry") or {}
        eid, key = str(e.get("id") or ""), body.get("list")
        if eid and key and not eid.startswith(f"{key}."):
            out.append((eid, f"add to list {key!r}: the id is not of that list (its ids begin {key}.)"))
    return out


def _locate(series, eid, report):
    hit = series.get(eid)
    if not hit:
        report.add("error", eid, "no such entry")
    return hit


def op_add(series, body, source, report, touched):
    e = store.normalize_entry(dict(body.get("entry") or {}))
    eid = e.get("id")
    lst = series.lists.get(body.get("list") or (eid or "").split(".", 1)[0])
    if not eid or not lst:
        report.add("error", eid or "?", "add needs entry.id and a list")
        return
    hit = series.get(eid)
    if hit:  # already here: treat as an edit with no known base
        cur = hit[2]
        merged = three_way(None, cur, e, source)
        if merged == cur:
            report.add("same", eid)
            return
        _replace(hit[1], cur, merged)
        touched.add(hit[1])
        report.add("conflict" if merged.get("conflict") else "updated", eid, "id existed; merged without a base")
        return
    sec = None
    if body.get("section"):
        sec = lst.section(body["section"])
    elif "date" in e:
        sec = section_for_date(lst, e["date"])
    if body.get("after"):
        ah = series.get(body["after"])
        if ah and (sec is None or ah[1] is sec):
            sec = ah[1]
    if sec is None:
        report.add("error", eid, "say which section (section: II.D, or a date in range)")
        return
    known = {str(i) for i in store.as_list(body.get("distinct"))}     # the reader compared them (patchcheck STYLE 29)
    dups = [i for i in find_duplicates(series, lst, e) if i not in known]
    if dups:
        e.setdefault("conflict", []).append({"kind": "duplicate", "of": dups, "from": source})
    if body.get("after") and series.get(body["after"]) and series.get(body["after"])[1] is sec:
        at = [x["id"] for x in sec.entries].index(body["after"]) + 1
    else:
        at = auto_position(sec, e)
    if isinstance(e.get("src"), dict):           # the map an `add` brings was made on its own line (cuts.py, STYLE 12)
        from . import cuts as _cuts
        _cuts.renew(e)
    sec.entries.insert(at, e)
    touched.add(sec)
    report.add("conflict" if dups else "added", eid, f"possible duplicate of {', '.join(dups)}" if dups else f"{lst.abbr} {sec.code or sec.id}")


def _replace(sec, old, new):
    i = next(n for n, x in enumerate(sec.entries) if x is old)
    sec.entries[i] = new


def op_edit(series, body, source, report, touched):
    eid = body.get("id")
    hit = _locate(series, eid, report)
    if not hit:
        return
    lst, sec, cur = hit
    theirs = dict(cur)
    for k, v in (body.get("set") or {}).items():
        theirs[k] = v
    for k in body.get("unset") or []:
        theirs.pop(k, None)
    theirs = store.normalize_entry(theirs)
    if theirs.get("cuts"):                    # an edit's new line keeps the entry's cuts (tools/bib/cuts.py, STYLE 6)
        from . import cuts as _cuts
        if "c" in (body.get("set") or {}) and "{" not in str(body["set"]["c"]) and theirs["c"] != cur.get("c"):
            placed, lost = _cuts.carry(cur.get("c") or "", cur.get("cuts") or [], theirs["c"])
            if lost:                          # a line written without its marks: each goes after the same words
                report.add("error", eid, f"the edit's line has no cut marks, and part {', '.join(lost)} cannot be "
                                         f"placed (its last sentence changed): copy the line from ./bib show {eid}, "
                                         "marks included, and leave each mark after its words")
                return
            _cuts.set_line(theirs, theirs["c"], placed)
        bad = _cuts.problems(theirs.get("c") or "", theirs["cuts"])
        if bad:
            report.add("error", eid, "the edit's line does not keep the entry's cut marks ({1}, {2} ...): copy the "
                                     f"line from ./bib show {eid}, marks included, and leave each after its words "
                                     f"({'; '.join(bad)})")
            return
    named = list((body.get("set") or {}).keys()) + list(body.get("unset") or [])
    if not body.get("base"):
        # No base: the editor did not say which version they changed. Apply,
        # and say so; use a base whenever two hands may be at work.
        from . import cuts as _cuts
        merged = _cuts.drop_live(theirs)      # its line may have a number since cut in two (cuts.py, STYLE 4)
        note = "applied without a base (last writer wins)"
    else:
        base = find_base(series, eid, _base(body["base"]))
        note = ""
        if base is None:
            # The version they edited is unknown: any named field that differs
            # from the current text is a conflict.
            base = dict(cur)
            for k in named:
                base[k] = "\x00unknown"
            note = f"base {_base(body['base'])} not found"
        from . import citeform                 # a form the save sets is no change of either side's (citeform.py, STYLE 2)
        base, theirs = citeform.in_form(base), citeform.in_form(theirs)
        merged = three_way(base, cur, theirs, source)
        for c in merged.get("conflict", []):
            if c.get("base") == "\x00unknown":
                c["base"] = None
    if "c" in (body.get("set") or {}) and merged.get("c") == theirs.get("c"):
        _addops.OWN_C[merged.get("id")] = merged.get("c")     # the patch's own line (addops STYLE 8)
    if merged == cur:
        report.add("same", eid)
        return
    if merged.get("c") != cur.get("c") and "src" not in named and isinstance(cur.get("src"), dict) \
            and not merged.get("conflict"):
        from . import claims as _cl, cuts as _cuts
        if _cl.current(cur["src"], cur.get("c")):    # the map was good before the edit: its numbers hold
            _cuts.renew(merged)                               # (cuts.py, STYLE 12)
    if merged.get("c") != cur.get("c") and not merged.get("conflict"):
        from . import cuts as _cuts                           # the older sources stay with the older sentence (STYLE 13)
        merged = _cuts.settle(cur, merged, whole="src" not in named)
    _replace(sec, cur, merged)
    touched.add(sec)
    if lst.kind == "calendar" and str(merged.get("date")) != str(cur.get("date")) and not merged.get("conflict"):
        # a calendar entry re-dated into another month moves to that month's section, in date order
        dest = section_for_date(lst, merged["date"])
        if dest is not None and dest is not sec:
            sec.entries.remove(merged)
            dest.entries.insert(auto_position(dest, merged), merged)
            touched.add(dest)
            note = (note + "; " if note else "") + f"moved to {dest.code or dest.id}"
        elif dest is sec:
            sec.entries.remove(merged)
            sec.entries.insert(auto_position(sec, merged), merged)
    report.add("conflict" if len(merged.get("conflict", [])) > len(cur.get("conflict", [])) else "edited", eid, note)


def op_tag(series, body, source, report, touched):
    eid = body.get("id")
    hit = _locate(series, eid, report)
    if not hit:
        return
    lst, sec, cur = hit
    canon = store.polity_canon() or str           # a tag removed by a polity's old id is its new one's (ruling 67)
    remove = {canon(t) for t in body.get("remove") or []}
    tags = [t for t in cur.get("tags", []) if canon(t) not in remove]
    tags += [t for t in body.get("add") or [] if t not in tags]
    new = dict(cur)
    if tags:
        new["tags"] = tags
    else:
        new.pop("tags", None)
    new = store.normalize_entry(new)
    if new != cur:
        _replace(sec, cur, new)
        touched.add(sec)
        report.add("tagged", eid, " ".join(tags))
    else:
        report.add("same", eid)


def op_move(series, body, source, report, touched):
    eid = body.get("id")
    hit = _locate(series, eid, report)
    if not hit:
        return
    lst, sec, cur = hit
    dest = series.lists[body.get("list", lst.key)].section(body["section"]) if body.get("section") else sec
    if dest is None:
        report.add("error", eid, f"no section {body.get('section')!r}")
        return
    sec.entries.remove(cur)
    touched.add(sec)
    if body.get("after") and body["after"] in [x["id"] for x in dest.entries]:
        dest.entries.insert([x["id"] for x in dest.entries].index(body["after"]) + 1, cur)
    else:
        dest.entries.insert(auto_position(dest, cur), cur)
    touched.add(dest)
    report.add("moved", eid, f"to {dest.lst.abbr} {dest.code or dest.id}")


def _base(v):
    """A patch's `base`, as the eight hex digits store.rev gives. Unquoted, YAML reads an all-digit rev as a number:
    decimal, or octal where it begins with 0 ('01234567' loads as 342391). Put it back."""
    if isinstance(v, bool) or v is None:
        return v
    if isinstance(v, int):
        s = str(v)
        return s if len(s) == 8 else format(v, "o").zfill(8)
    return str(v)


def op_delete(series, body, source, report, touched):
    eid = body.get("id")
    hit = _locate(series, eid, report)
    if not hit:
        return
    lst, sec, cur = hit
    if body.get("base") and store.rev(cur) != _base(body["base"]):
        x = dict(cur)
        x.setdefault("conflict", []).append({"kind": "delete-of-changed-entry", "from": source,
                                             "note": "the patch deletes a version that has since changed"})
        _replace(sec, cur, store.normalize_entry(x))
        touched.add(sec)
        report.add("conflict", eid, "deleting an entry that changed since the patch's base")
        return
    users = backlinks(series, eid)
    if users:
        report.add("note", eid, f"still referenced by {', '.join(users[:5])}; those [[links]] will fail check")
    sec.entries.remove(cur)
    touched.add(sec)
    report.add("deleted", eid)


def op_combine(series, body, source, report, touched):
    combine(series, body["keep"], body["drop"], source, report, touched)


def op_place_key(series, body, source, report, touched):
    """A gazetteer row (tools/bib/places.py, STYLE 3); on a dry run kept pending for the patch's place ops."""
    from . import places
    if _addops.DRY:
        err = places.row_problems({k: body.get(k) for k in ("key", "name", "zone")})
        if not err:
            places.PENDING[str(body.get("key"))] = dict(body)
        report.add("error" if err else "place-key", str(body.get("key")), "; ".join(err))
        return
    err = places.add_row(body, save=False)     # written with the patch's sections, all or nothing (apply_patch)
    if not err:
        places.DIRTY = True
    report.add("error" if err else "place-key", str(body.get("key")), err or "")


OPS = {"add": op_add, "edit": op_edit, "tag": op_tag, "move": op_move, "delete": op_delete, "combine": op_combine,
       "place-key": op_place_key}
# the additive ops: no base, applied to the entry as it stands (tools/bib/addops.py)
from . import addops as _addops  # noqa: E402
OPS.update({k: _addops.make_op(k) for k in _addops.FNS})


# ---------------------------------------------------------------- combining duplicates

def backlinks(series, eid):
    out = []
    for lst in series.lists.values():
        for s, e in lst.entries():
            for f in ("s", "r", "n", "c"):
                for t in store.as_list(e.get(f)):
                    if any(m.group(1) == eid for m in REF_RE.finditer(t or "")):
                        out.append(e["id"])
    return sorted(set(out))


LINE_FIELDS = ("c", "cuts", "cut_from", "src", "variants")   # a calendar line and what names its parts (cuts.py)
PART_TAG = re.compile(r"^vis:.*@\d+(?:\.\d+)*$")              # a ruling on some parts (cuts.rename)


def _combine_line(keep, drop, new, whence):
    """A calendar entry's line, its cuts and what names its parts (map, variants, a `vis:...@3` tag) go together
    (cuts.py, STYLE 6): never KEEP's line with DROP's cuts. Sets them on `new` (whose tags are already the union);
    returns the conflicts. KEEP's set stands, and where DROP's differs, each field of DROP's set is a conflict's
    `theirs`, so that --take theirs on them all gives DROP's line whole. DROP's set is taken where it is all
    KEEP lacks: KEEP has no line, or the same plain line with nothing naming its parts. DROP's line folded into
    KEEP's, with nothing naming its parts, is no conflict."""
    kg = {f: keep.get(f) for f in LINE_FIELDS}
    dg = {f: drop.get(f) for f in LINE_FIELDS}
    kt = [t for t in store.as_list(keep.get("tags")) if PART_TAG.match(str(t))]
    dt = [t for t in store.as_list(drop.get("tags")) if PART_TAG.match(str(t))]
    k_names = any(kg[f] for f in LINE_FIELDS[1:]) or kt
    d_names = any(dg[f] for f in LINE_FIELDS[1:]) or dt
    kc, dc = store.as_list(kg["c"]), store.as_list(dg["c"])
    if not dc or (kg == dg and set(kt) == set(dt)):
        new["tags"] = [t for t in new.get("tags", []) if not PART_TAG.match(str(t)) or t in kt]
        return []
    if (not kc or kc == dc) and not k_names:
        new.update({f: v for f, v in dg.items() if v is not None})
        return []
    tags = new.get("tags", [])
    new["tags"] = [t for t in tags if not PART_TAG.match(str(t)) or t in kt]
    if not d_names and kc and store.fold(plain(dc[0])) in store.fold(plain(kc[0])):
        return []
    out = [{"field": f, "ours": kg[f], "theirs": dg[f], "base": None, "from": whence}
           for f in LINE_FIELDS if kg[f] != dg[f]]
    theirs = [t for t in tags if not PART_TAG.match(str(t)) or t in dt]
    if set(theirs) != set(new["tags"]):
        out.append({"field": "tags", "ours": new["tags"], "theirs": theirs, "base": None, "from": whence})
    return out


def combine(series, keep_id, drop_id, source, report, touched):
    """Fold entry DROP into KEEP. Lists are unioned, DROP's id becomes an alias of
    KEEP so old links still resolve, [[DROP]] links are rewritten, and any text
    the two disagree on becomes a conflict on KEEP. A calendar line is set with its
    cuts and what names its parts, KEEP's or DROP's, never one side's line with the
    other's cuts (_combine_line). An entry stored_form would refuse is refused here,
    before anything changes, so no file is half written."""
    hk, hd = series.get(keep_id), series.get(drop_id)
    if not hk or not hd:
        report.add("error", keep_id if not hk else drop_id, "no such entry")
        return
    (lk, sk, keep), (ld, sd, drop) = hk, hd
    new = dict(keep)
    conflicts = list(keep.get("conflict", []))
    for f in SET_FIELDS:
        v = _set_merge([], keep.get(f), drop.get(f))
        if v:
            new[f] = v
    new["aliases"] = [a for a in new.get("aliases", []) if a != keep_id] + [drop_id] + \
        [a for a in drop.get("aliases", []) if a not in new.get("aliases", [])]
    if new.get("perhaps"):              # a perhaps link between the two is settled by the fold (perhaps.py, STYLE 1)
        new["perhaps"] = [x for x in new["perhaps"] if x not in (keep_id, drop_id)]
        if not new["perhaps"]:
            del new["perhaps"]
    kc, dc = store.as_list(keep.get("c")), store.as_list(drop.get("c"))
    whence = f"{source}: combined {drop_id}"
    if lk.kind == "calendar":
        conflicts += _combine_line(keep, drop, new, whence)
    elif dc and kc != dc:
        extra = [c for c in dc if store.fold(plain(c)) not in {store.fold(plain(x)) for x in kc}]
        new["c"] = kc + extra
    line = LINE_FIELDS if lk.kind == "calendar" else ("c",)
    rest = [f for f in drop if not str(f).startswith("_") and f not in store.ENTRY_FIELDS]
    for f in list(store.ENTRY_FIELDS) + rest:          # a field the list of fields lacks (time_zone) is not lost
        if f in SKIP or f in SET_FIELDS or f in line:
            continue
        a, b = keep.get(f), drop.get(f)
        if b is None or a == b or (f == "part_of" and str(b) == keep_id):      # a part folded into its own whole
            continue
        if f == "at" and keep.get("date") != drop.get("date"):        # a place within DROP's year or month, not KEEP's
            continue
        if f == "us_laws":                                # the laws the line kept names (publaw.py, STYLE 7)
            from . import publaw
            lines = " ".join([str(new.get("c") or "")] + [str(x["theirs"]) for x in conflicts if x.get("field") == "c"])
            both = {**{pl: w for pl, w in b.items() if publaw.stands(w, lines)}, **(a or {})}
            if both:
                new[f] = both
        elif a is None:
            new[f] = b
        elif f == "n" and store.fold(plain(b)) in store.fold(plain(a)):
            continue
        elif f == "n" and store.fold(plain(a)) in store.fold(plain(b)):
            new[f] = b
        else:
            conflicts.append({"field": f, "ours": a, "theirs": b, "base": None, "from": whence})
    conflicts = [c for c in conflicts if not (c.get("kind") == "duplicate")]
    if conflicts:
        new["conflict"] = conflicts
    else:
        new.pop("conflict", None)
    new = store.normalize_entry(new)
    try:
        store.stored_form(new)                         # refused here, before anything changes, not mid-write
    except ValueError as x:
        report.add("error", keep_id, f"not combined with {drop_id}: {x}")
        return
    _replace(sk, keep, new)
    sd.entries.remove(drop)
    touched.update({sk, sd})
    # rewrite links
    for lst in series.lists.values():
        for s, e in lst.entries():
            changed = False
            for f in ("s", "r", "n"):
                if e.get(f) and f"[[{drop_id}" in e[f]:
                    e[f] = e[f].replace(f"[[{drop_id}]]", f"[[{keep_id}]]").replace(f"[[{drop_id}|", f"[[{keep_id}|")
                    changed = True
            if e.get("part_of") == drop_id:             # a part of DROP is a part of KEEP, or of KEEP's own whole
                whole = new.get("part_of") or keep_id
                if e["id"] in (keep_id, whole):
                    del e["part_of"]
                else:
                    e["part_of"] = whole
                changed = True
            if drop_id in [str(x) for x in store.as_list(e.get("follows"))]:
                fs = [keep_id if str(x) == drop_id else str(x) for x in store.as_list(e["follows"])]
                fs = [x for i, x in enumerate(fs) if x != e.get("id") and x not in fs[:i]]
                if fs:
                    e["follows"] = fs
                else:
                    del e["follows"]
                changed = True
            if drop_id in [str(x) for x in store.as_list(e.get("perhaps"))]:    # perhaps.py, STYLE 1
                ps = [keep_id if str(x) == drop_id else str(x) for x in store.as_list(e["perhaps"])]
                ps = [x for i, x in enumerate(ps) if x != e.get("id") and x not in ps[:i]]
                if ps:
                    e["perhaps"] = ps
                else:
                    del e["perhaps"]
                changed = True
            if changed:
                touched.add(s)
    report.add("conflict" if conflicts else "combined", keep_id, f"absorbed {drop_id}")


# ---------------------------------------------------------------- resolving

def resolve(series, eid, take, field=None):
    """take: ours | theirs | base | both (text joined) | keep (accept as is)."""
    hit = series.get(eid)
    if not hit:
        raise SystemExit(f"no entry {eid}")
    lst, sec, cur = hit
    new = dict(cur)
    left = []
    for c in cur.get("conflict", []):
        if field and c.get("field") != field:
            left.append(c)
            continue
        if "field" in c:
            if take in ("ours", "keep"):
                v = c["ours"]
            elif take == "theirs":
                v = c["theirs"]
            elif take == "base":
                v = c["base"]
            elif take == "both":
                v = " ".join(x for x in (c["ours"], c["theirs"]) if x) if isinstance(c["ours"], str) else c["ours"]
            else:
                raise SystemExit(f"--take must be ours, theirs, base, both, or keep")
            if v is None:
                new.pop(c["field"], None)
            else:
                new[c["field"]] = v
        elif c.get("kind") == "deleted-by-theirs" and take == "theirs" or c.get("kind") == "deleted-by-ours" and take == "ours":
            sec.entries.remove(cur)
            series.save_section(sec)
            return "deleted"
        # duplicate / delete conflicts with any other answer: keep the entry
    if left:
        new["conflict"] = left
    else:
        new.pop("conflict", None)
    new = store.normalize_entry(new)
    if not any(c.get("field") in LINE_FIELDS[:3] for c in left):
        from . import cuts as _cuts
        _cuts.drop_live(new)                  # the line taken may have a number the other side cut (cuts.py, STYLE 4)
    if new.get("c") != cur.get("c"):
        # The line settled to another text: renew the map's hash where its parts are all still in the line, as
        # op_edit does on a clean merge (cuts.py, STYLE 12; Dec. 18, 2026: 41 maps left stale by tools/threeway.py).
        from . import cuts as _cuts
        _cuts.renew(new)
    _replace(sec, cur, new)
    series.save_section(sec)
    return "resolved" if not left else f"{len(left)} left"


# ---------------------------------------------------------------- git merge driver

def _merge_witnesses(base_path, ours_path, theirs_path):
    """A witness file, row by row (witmerge.py): 1 where a row is left between conflict marks."""
    from . import witmerge
    texts = []
    for p in (base_path, ours_path, theirs_path):
        with open(p, encoding="utf-8") as f:
            texts.append(f.read())
    try:
        text, left = witmerge.merge(*texts)
    except witmerge.Unreadable as x:
        print(f"witnesses: {x}: merged by lines, read the result", file=sys.stderr)
        subprocess.run(["git", "merge-file", "-L", "ours", "-L", "base", "-L", "theirs", ours_path, base_path, theirs_path])
        return 1
    with open(ours_path, "w", encoding="utf-8") as f:
        f.write(text)
    return 1 if left else 0


def git_merge_driver(base_path, ours_path, theirs_path, name=""):
    """Called by git as: bib git-merge %O %A %B %P. Writes the result to %A."""
    if name.startswith("sources/witnesses/"):
        return _merge_witnesses(base_path, ours_path, theirs_path)

    def load(p):
        try:
            return store.load_yaml(p) or {}
        except Exception:
            return None
    O, A, B = load(base_path), load(ours_path), load(theirs_path)
    key = "cards" if isinstance(A, dict) and "cards" in A else "entries"      # a works/ file, or a list's section
    if not all(isinstance(x, dict) and key in x for x in (A, B)) or O is None:
        r = subprocess.run(["git", "merge-file", "-L", "ours", "-L", "base", "-L", "theirs",
                            ours_path, base_path, theirs_path])
        return 1 if r.returncode else 0
    from . import works
    norm = works.order if key == "cards" else store.normalize_entry
    base = [norm(e) for e in (O.get(key) or [])]
    ours = [norm(e) for e in (A.get(key) or [])]
    theirs = [norm(e) for e in (B.get(key) or [])]
    merged = merge_entry_lists(base, ours, theirs, f"git merge {name}".strip())
    doc = dict(A)
    doc[key] = merged if key == "cards" else store.file_form(merged)      # a line's cuts back in the line
    header = []
    with open(ours_path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("#"):
                header.append(line[2:].rstrip("\n"))
            else:
                break
    store.dump_yaml(doc, ours_path, header=header or None)
    return 0  # conflicts live in the data; ./bib check reports them


# ---------------------------------------------------------------- patch files

def new_patch_path(name):
    d = os.path.join(store.ROOT, "inbox")
    os.makedirs(d, exist_ok=True)
    stamp = datetime.date.today().isoformat()
    return os.path.join(d, f"{stamp}-{store.slug(name, 8)}.yaml")


def place_loose(touched, report):
    """A loose date's intercalary day, set where the entry's own `when` gives one and `at` is missing (loose.at_for;
    loose.py, STYLE 3a), on the entries of the sections the patch touched: written with them, or not at all."""
    from . import loose
    for sec in sorted(touched, key=lambda s: str(s.id)):
        if getattr(sec.lst, "kind", None) != "calendar":     # the calendar's entries only
            continue
        for e in sec.entries:
            if "ok:loose-at" in (e.get("tags") or []):        # a reader's own day, kept on purpose
                continue
            a = loose.at_for(e)
            if a and not loose.at_problems(dict(e, at=a)):
                e["at"] = a
                report.add("placed", e["id"], f"at: {a} (when {e['when']!r})")
