"""What an entry prints differently at its first on a page, and which of it is first there (the owner, Dec. 22, 2026:
the build's design, step 4).

STYLE
 1. Nine kinds: a work's long citation (works.py, FIRST CITE), a person's
    characters (cjk.py, STYLE 3), a term's (cjk.py, STYLE 8b), a Chinese paper's item (zhcite.py, STYLE 3),
    a person's full name in "Names:" (nametip.py, STYLE 4), a printed document and an archive (documents.py, STYLE 3, 7), a
    set of initials in the lines and in the citation blocks (initials.py). Each module says what of its kind an entry holds (its
    `_held`); keys() keeps the answer, which depends on the entry and not on the page.
 2. A page's firsts: its entries in their order (cjk.page_rows; a thread's or a place's page, cjk.as_page), each key
    first where no entry before it has it: a walk over the kept keys. {(entry id, key)}, by kind. A key "?K" has nothing
    of its own: it asks whether K has come yet, and is in the table while it has not (initials.py, STYLE 3).
 3. signature(): the entry's keys that are first on the page being built. Two pages on which it has the same print the
    same entry, so the build makes it once for both (build.entry_html).
"""
import contextlib

KINDS = ("_first_cites", "_first_cjk", "_first_terms", "_first_zh", "_first_full", "_first_docs",
         "_first_archives", "_first_ini_c", "_first_ini_n")


def _holders():
    from . import cjk, documents, initials, nametip, works, zhcite
    return {"_first_cites": works.held, "_first_cjk": cjk.held_names,
            "_first_terms": cjk.held_terms, "_first_zh": zhcite.held, "_first_full": nametip.persons,
            "_first_docs": documents.held, "_first_archives": documents.held_archives,
            "_first_ini_c": initials.held_line, "_first_ini_n": initials.held_block}


def keys(series, e):
    """The entry's keys, a tuple a kind in KINDS' order, each key once (STYLE 1)."""
    kept = series.__dict__.setdefault("_held_keys", {})
    got = kept.get(e["id"])
    if got is None or got[0] is not e:
        by = _holders()
        got = kept[e["id"]] = (e, tuple(tuple(dict.fromkeys(by[k](series, e))) for k in KINDS))
    return got[1]


def warm(series):
    """Every calendar entry's keys, worked out over the processors (par.py), and its characters' plan with them."""
    from . import cjk, par
    kept = series.__dict__.setdefault("_held_keys", {})
    plans = series.__dict__.setdefault("_cjk_plan", {})
    rows = [e for lst in series.lists.values() if lst.kind == "calendar" for _, e in cjk.page_rows(series, lst)]
    rows = [e for e in {e["id"]: e for e in rows}.values() if e["id"] not in kept]
    if not rows:
        return
    keys(series, rows[0])                    # what they all read, made before the workers start
    for e, (ks, plan) in zip(rows, par.spread(lambda e: (keys(series, e), plans[e["id"]][1]), rows, 500)):
        kept[e["id"]] = (e, ks)
        plans[e["id"]] = (e, plan)


def table(series, kind):
    """{(entry id, key)} of the kind, the firsts of the page or pages being built (STYLE 2)."""
    got = getattr(series, kind, None)
    if got is None:
        from . import cjk
        i, got = KINDS.index(kind), set()
        for lst in series.lists.values():
            if lst.kind != "calendar":
                continue
            seen = set()
            for h, e in cjk.page_rows(series, lst):
                for x in keys(series, e)[i]:
                    asks = isinstance(x, str) and x.startswith("?")
                    if (h, x[1:] if asks else x) not in seen:
                        if not asks:
                            seen.add((h, x))
                        got.add((e["id"], x))
        setattr(series, kind, got)
    return got


def signature(series, e):
    eid = e["id"]
    return tuple(tuple(x for x in xs if (eid, x) in table(series, k)) if xs else ()
                 for k, xs in zip(KINDS, keys(series, e)))


@contextlib.contextmanager
def answering(series, e, sig):
    """The tables answering as on a page where the entry's signature is `sig` (build.warm)."""
    held = {k: getattr(series, k, None) for k in KINDS}
    try:
        for k, xs in zip(KINDS, sig):
            setattr(series, k, {(e["id"], x) for x in xs})
        yield
    finally:
        for k, v in held.items():
            setattr(series, k, v)
