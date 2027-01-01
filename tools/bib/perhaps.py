"""`perhaps:`, two calendar entries that may tell one unit (C8; the owner, Dec. 17, 2026: "put perhaps: on the pages").

STYLE
1. `perhaps: [<id>, ...]` on a calendar entry names entries that may tell the same unit as it, where the source in hand
   does not settle it (a bare notice of a talk that may be one the calendar has). Written on one side only; it holds
   both ways. Never a fault: it is written instead of a guess. Whoever reads the other entry's source settles it:
   joins the two (`./bib combine`), links them by `follows:` or `part_of`, or takes the link out.
2. The pages print it both ways, in the note's own run (the owner, Dec. 31, 2026: "keep the "Perhaps" links with the main
   body of the block, without the line break between them"): "Perhaps Mar. 4." (the other entry's label, as `[[id]]`
   shows it; two or more joined by "and"), after "Check:" where the note has one ("Check: the month. Perhaps Oct. 7."),
   else before "Names:", else last; the whole note where there is no other. The thread pages and statements do not.
3. check [perhaps], an error: a `perhaps` id naming no calendar entry, the entry itself, or an entry it is also linked
   to by `follows:` or `part_of` (the link is settled: take `perhaps` out).
4. A pair so linked is left alone by `./bib dupes` (dupes.py) and by the merge's duplicate flag (merge.py): it is
   known, and waits on a reader of the other source. `./bib find -t perhaps` finds every entry on either side.
5. The op: `perhaps: {id, add: [<id>, ...]}` or `{id, remove: [<id>, ...]}`, additive, no base (addops.py).
"""
import weakref

from . import store

_CACHE = weakref.WeakKeyDictionary()   # the list object -> {id: [linked ids, both ways]}


def stored(e):
    """The ids the entry's own `perhaps` names, in order, without itself or repeats."""
    out = []
    for x in store.as_list(e.get("perhaps")):
        x = str(x)
        if x and x != e.get("id") and x not in out:
            out.append(x)
    return out


def links(lst):
    """{id: [ids linked to it by perhaps, either side]} for a calendar list."""
    if lst not in _CACHE:
        out = {}
        for sec, e in lst.entries():
            for x in stored(e):
                for a, b in ((e["id"], x), (x, e["id"])):
                    got = out.setdefault(a, [])
                    if b not in got:
                        got.append(b)
        _CACHE[lst] = out
    return _CACHE[lst]


def linked(a, b):
    """Whether two entries (dicts) are linked by perhaps, from either side."""
    return str(b.get("id")) in stored(a) or str(a.get("id")) in stored(b)


def line(lst, e):
    """STYLE 2: "Perhaps [[a]]." or "Perhaps [[a]] and [[b]].", or "" where the entry has no such link."""
    ids = links(lst).get(e.get("id"), []) if lst.kind == "calendar" else []
    if not ids:
        return ""
    names = [f"[[{x}]]" for x in ids]
    joined = names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]
    return f"Perhaps {joined}."


def with_line(lst, e, text):
    """STYLE 2: the note with its "Perhaps" sentence; as it was where there is none."""
    maybe = line(lst, e)
    if not maybe:
        return text
    from .notemerge import sentences
    ss = sentences(text) if text else []
    after = max((i + 1 for i, x in enumerate(ss) if x.startswith("Check: ")), default=0)
    k = next((i for i in range(after, len(ss)) if ss[i].startswith("Names: ")), len(ss))
    return " ".join(ss[:k] + [maybe] + ss[k:])


def problems(series):
    """(where, message) for check [perhaps] (STYLE 3)."""
    out = []
    for lst in series.lists.values():
        if lst.kind != "calendar":
            continue
        by_id = {e["id"]: e for sec, e in lst.entries()}
        for sec, e in lst.entries():
            if not e.get("perhaps"):
                continue
            for x in store.as_list(e.get("perhaps")):
                x = str(x)
                other = by_id.get(x)
                if x == e["id"]:
                    out.append((e["id"], "perhaps names the entry itself"))
                elif other is None:
                    out.append((e["id"], f"perhaps: {x} is no calendar entry"))
                elif x in map(str, store.as_list(e.get("follows"))) or e["id"] in map(str, store.as_list(other.get("follows"))):
                    out.append((e["id"], f"perhaps: {x} is also linked by follows; the link is settled: take perhaps out"))
                elif str(e.get("part_of") or "") == x or str(other.get("part_of") or "") == e["id"]:
                    out.append((e["id"], f"perhaps: {x} is also linked by part_of; the link is settled: take perhaps out"))
    return out


def op(e, body):
    """STYLE 5: the entry with `perhaps` ids added or removed; (new entry, error)."""
    new = dict(e)
    have = stored(e)
    rm = [str(x) for x in store.as_list(body.get("remove"))]
    gone = [x for x in rm if x not in have]
    if gone:
        return None, f"perhaps: the entry has no perhaps link to {', '.join(gone)}"
    have = [x for x in have if x not in rm]
    for x in store.as_list(body.get("add")):
        x = str(x)
        if x == e.get("id"):
            return None, "perhaps: an entry cannot name itself"
        if x not in have:
            have.append(x)
    if not rm and not body.get("add"):
        return None, "perhaps: needs add: or remove: (a list of entry ids)"
    if have:
        new["perhaps"] = have
    else:
        new.pop("perhaps", None)
    return new, None
