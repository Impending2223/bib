"""A patch held to the rules before it is handed in (the owner's request, Oct. 30, 2026; notes/extensions/memos/volume.md,
§6): the reader runs it, so the patch arrives clean and the merger reads only the conflicts and a sample.

    ./bib patch-check inbox/<patch>.yaml      errors (the patch is refused) and warnings; exit 1 on an error

STYLE
 1. Every op a known kind (tools/bib/merge.py OPS, tools/bib/addops.py).
 2. `edit` and `delete`: patchaudit's refusals (no base; a base the tree and git do not know; an edit dropping what the
    note now holds; one entry edited twice). A base written unquoted, all digits (69735970), loads as a number: it
    is read back as the rev (merge._base), and accepted where it is one, with a warning to quote it. An `edit` that only adds to `n`, `src`, `tags` or `also` is a warning:
    write it as additive ops (addops), which need no base and do not collide.
 3. `add`: the entry's id, date, thread, `c` and `n`; not in the tree; claimed in the ledger (tools/bib/ledger.py) by
    this patch. Whether it tells an event already entered: 29.
 4. Additive ops: each tried on the entry as it stands (addops.FNS): an op the entry refuses is an error. An op on an id
    the tree lacks is an error, unless the ledger claims it (then deferred at the merge, addops STYLE 7).
 5. A patch written before the ledger (`--legacy`): an add the ledger does not claim is a warning, not an error.
 6. The claim maps: the patch applied in memory, `claims.problems` before and after; an error it adds is an error here.
 7. `add` of a thread (`cal.thread.<slug>`, th.yaml): not a dated entry, so neither date, `c`, `n` nor the ledger; its
    name (`s`), not in the tree, its `parent` a thread of the tree or added earlier in the patch, and its place
    (`section` the threads section, `after`); `check` [thread-order] holds the order once merged.
 8. The entries the patch adds, edits or adds to, as they stand after it (applied in memory, as in 6), held to
    `./bib check`'s rules for an entry, by its own functions, so a patch that passes here passes `check` once merged:
    check.entry_problems (`when` against `date`, check.when_matches_date; `thread`, `also` and `to` naming a thread's
    slug, not an alias; every `[[id]]` an entry, every `[[w.id]]` a card; the date within the section the entry lands
    in, January 1966's two sections among them), witnesses.problems (a `via x.` row's witness reached from an item of
    the note; a variant's unit and witness) and claims.problems (6: a `src` row naming what the note prints). An error
    the tree already had is not the patch's. Each message says the fix. A conflict the merge leaves is a warning.
 9. `add` of an entry of another list (a Part III name, `kja.who.<key>`; a work): not a calendar entry, so neither
    date, thread, `n` nor the ledger (the ledger claims a day and thread); its id, `s` or `c`, its `section`, not in
    the tree nor added twice; the rest is 8's (the entry as check holds it, once placed).
10. R25a, the fields (the owner, Nov. 19, 2026: "Could we fix that? Permanently?"): each calendar `add`, as the dry run
    leaves it, held to tools/bib/fields.py: a clock time or a part of the day without `time` or `time_range`
    [fields-time], a loose date's position merge cannot set without `at` [fields-at] (errors); an hour that recurs
    [fields-time-habitual] and a gazetteer place in `c` without `place` [fields-place] (warnings: a fifth of the
    place hits name a subject, not the scene), the place findings the first few and their count (`./bib fields
    --patch P` lists them all). Tags `ok:fields-time`, `ok:fields-at`, `ok:fields-place` silence each. Not on cites
    or edits.
11. `place:` set by an `add` or an `edit` (`set: {place: ...}`), as the dry run leaves the entry, held to check's
    [place] (places.entry_problems): every key in the gazetteer, sources/places.yaml, or added by the patch's own
    `place-key` ops (places.PENDING); a single key or a list (no cap: ruling 88 as amended). The `place` additive op holds its own
    (addops.place).
12. The day's order (dayorder.problems, check's day rules) on the calendar as the dry run leaves it: a `follows` naming
    nothing, itself, or an entry dated wholly after the follower (a link across days, months or loose dates is taken,
    whatever their `at:`: dayorder STYLE 2, 4), a time before the one it follows, a cycle; a `see_as` not a few plain
    words (dayorder STYLE 8). Held on the whole calendar, not the touched ids: a cycle is
    reported on whichever end the search meets last, and an entry following one the patch moves or deletes is not
    the patch's. An error the tree already had is not the patch's.
13. The calendar's `name:` tags as the dry run leaves it, held to check's lives rule (lives.problems): each the key
    of a person the series holds (lives.everyone, FRUS's persons among them, and the forms joined in another's
    entry, frus-alias). A tag the patch adds, and a tag the tree has that a patch changing or dropping a name entry
    leaves unheld; a tag the tree already left unheld is not the patch's. And the register row each tag the patch
    adds rests on, held to check's register rule (lives.register_problems) [register]: a reader adds the row before
    the tag (ruling 130), and a row that is a form of another source's person fails check, not the patch (Dec. 3,
    2026: 47 such errors reached the full check from the name-tag sweep). The lives cache is cleared before each
    build (the series has changed under it); who the series held before is built only for a patch with an op
    outside the calendar.
14. A person `c` names without his `name:` tag, on each calendar entry the patch adds or edits, as the dry run leaves
    it: check's [name-untagged] (tools/bib/nametags.py), a warning, its full forms and its titles and surnames alone
    (nametags STYLE 6-9); on an edited entry only what the edit brings (a finding the entry had before is the
    tree's). Fixed by the `names` op (a register row first for a person the series lacks), or silenced by
    `ok:name-untagged`.
15. The place tags (`polity:`, `state:`, `city:`, `province:`, `place:`) of each entry the patch adds or touches, as
    the dry run leaves it: a tag that names nothing is check's error (placepages.tag_errors, by check.entry_problems:
    8); a tag nothing else in the entry supports, check's [polity-tag], [state-tag] or [city-tag] (placepages.py,
    STYLE 8), a warning, where the patch brings it; and each place tag the patch adds is printed with what it names
    ("tag    cal.1961-04-29.x: polity:ch: Switzerland"; placepages.tag_name), so the auditor reads the code's
    meaning. Not counted as a warning.
16. Speed (Nov. 28, 2026: a run took two to four minutes, and 22 for a patch of stale bases): the same report, line for
    line, as the whole-series run (proved on every patch of Nov. 25-28 and those in the inbox). The bases of the
    patch's edits found in one walk of the history before the ops are read, and kept between runs
    (tools/bib/basefind.py). The claim maps and the witnesses (6, 8) held on the entries the dry run changes, and on
    the entries that share an id with theirs, before and after (Before): each finding of claims.problems and of
    witnesses.problems on an entry is the entry's own, from the entry, the witnesses' files and which cards there
    are; the findings not on an entry are the same before and after and cancel. Where the dry run changes the
    calendar's sections themselves, or which cards there are, every entry is held, as before.
17. "Made public:" by part (claims.py, STYLE 10): a map row tying it to parts is held by claims.problems (6): naming
    no sentence or item of the note, or more than one, or no part of the line, is an error. An entry the patch
    touches whose "Made public:" names a part (a label, or an act named before its year) and which no row ties,
    where the patch brings it, is a warning: its date would stand for the whole line. The fix: a `src` op, `row:
    'Made public (the label)'` (or `'Made public: the item's first words'`) with `on:` the part's words.
18. An `edit` with a key the merge does not read (EDIT_KEYS: id, base, set, unset, kind, settles, and note, a
    comment) is an error (Dec. 18, 2026: six held edits written with `replace: [{old, new}]` passed with 0 errors
    and merged as nothing, for merge.op_edit reads only set and unset).
19. The duplicate trials (Dec. 16, 2026: the owner's "dupes-forced agents"): where the worktree holds
    `inbox/.require-dupes` (dupes.FORCE_MARK), each calendar `add` whose id is not in the run log of `./bib dupes
    ID` (dupes STYLE 8) is an error: the reader runs `./bib dupes` on each new entry, alone, before handing in.
    A mark that names patches, one a line, holds only those (so that a patch's audit, in the same worktree, is not
    held while the next reader's patch is). Without the mark, nothing.
18. A document's form and number in a line (C9 [e0be]; tools/bib/docnumber.py, the owner, Dec. 18, 2026): each
    calendar entry the patch adds or edits, as the dry run leaves it, against its line before; a number the line did
    not hold is an error, [doc-number] (`./bib check` warns of the numbers already in). The tag ok:doc-number on the
    entry allows one.
20. The source of a *Cankao xiaoxi* item (C25; claims.py, STYLE 11): a cite of it among the note's sources that names
    no agency, paper or station in parentheses, after the page or after the item's title, is a warning,
    [cankao-source], where the patch brings the cite (an item the note did not hold as it stood). The cite is one item of the note,
    up to its semicolon or full stop. Not looked at: a cite behind "To check:" or in a "Check:", one named inside a
    parenthesis, one "cited by" another work. `./bib check` does not hold it: the older cites are not being filled
    in. The tag ok:cankao-source silences an entry.
21. Words that name their own source (C27): a unit of the line the patch adds or changes that names the author or the
    title of a work the claim map cites for that unit is a warning, [names-source], unless the entry holds the
    person's `name:` tag. An author is found by the whole name or, where the card gives it surname last, by the
    surname standing alone (not "White" in "White House"); a name in its own order (Vietnamese, or with characters)
    only whole; a corporate author not at all. A title is its main title, in italics or quotation
    marks as a line prints one (a life of him is no title where the line has "Robert Kennedy"). A periodical's title is
    none, since a paper of the time may be what the line tells of; a news digest's is (_DIGESTS). A name the line held
    before as often is not the patch's. The tag ok:names-source silences an entry.
22. A line the patch adds or changes that says other matters are "told apart" (check.POINTER) is refused: it speaks of
    our own division of the record, and the parts print under the entry (the owner, Dec. 29, 2026).
23. The threads the words of an added calendar entry call for, by the rules of tools/threads/by_words.py, where it has
    neither the thread nor one under it: a warning, [thread-words], and a suggestion only, for the reader to weigh: read over the calendar,
    a rule's rate of wrong threads ran from none in 30 to one in 20 (notes/toolkit-2026-12-30.md). Nothing is written, and an
    edited entry is not asked again.
24. A source tied to no sentence (the owner, Dec. 30, 2026; claims.py, STYLE 12): a patch after which an entry has some of
    its sources tied to a sentence and one more than before at `?` is refused, in an added entry too, until it names the
    words. Where the line was one sentence, the merge has tied the older sources itself (cuts.py, STYLE 13).
25. The sheet (S12; assign.patch_problem, tools/bib/assign.py, STYLE 5): a reader's patch whose `by:` line has no sheet's
    number, or another than `./bib assign` wrote for it in this tree, is refused [sheet].
26. The records behind a cite (C30; untied_notes): a cite the patch brings to a page on which the registry has a note, where
    nothing in the entry ties one of that page's records (a `via` row, the note cited by its number, "To check: ...
    (cited by ...)", or the record itself cited): the entries are listed in one warning, [notes-untied]. Not refused, for
    some notes give no record of the words cited. A shared tree's edges are read from notes/book-checks/<run>-edges.yaml.
27. The glosses and the drops (C16; gloss_lines): each gloss paragraph the patch brings, and the line of each calendar entry
    it deletes, are printed whole, in one warning each, [gloss-new] and [dropped], for the merger to put back in a line
    whatever was a fact.
28. The pages opened again (S11; tools/bib/reopened.py): of a reader's run made on this machine, the pages its log shows
    opened once and not again, [not-reopened], and, of a scan, the cited pages whose image was never looked at (C2),
    [image-not-seen], for the reader to check before the merge.
29. The likely repeats (proposal F, which the owner adopted on Dec. 31, 2026; dupes.py, STYLE 9): each calendar entry the
    patch adds that scores dupes.MARK or over with another, in the tree, the ledger, the inbox or the patch itself, is a
    warning, [repeat], with the likeliest (at most NEAREST of them) and their scores. The reader compares them: one
    unit, and the patch adds to the entry that is there; two, and the `add` says so beside `entry`, `distinct: ID` (one
    id or a list), which silences that pair here and at the merge. An id so named that nothing holds is an error.
    It takes the place of the warning that the day and thread held another entry ("one event?"), which was true of
    nearly every entry of a busy thread. Warned of, not refused, until the tally (`./bib dupes --tally`) shows a score
    at which half are true.
30. An entry dated by the year alone (C6; the owner, Dec. 31, 2026): each calendar `add` whose `date` is a year is a
    warning, [year-only], with the entries of that year nearest to it, for many of them repeat one that is dated. Where
    `when` too gives only the year, the `add` says beside `entry` why no closer date can be had, `year_only: 'the book
    gives none, and its note cites an undated interview'`; the warning then prints the reason, for the merger to judge.
    The merge reads neither key into the entry.
31. The records left behind (Jan. 1, 2027, when five cites went to other entries without the row that leads to the
    record, and the records left the pages; via_left): a `via w.CARD PAGE n.N` row the patch takes out of an entry (an
    edit, a delete, a combine), that stands in no entry of the calendar after it, while an entry the patch adds or
    touches cites the work at that page and has no row for the note, is refused, [via-left], with the op that carries
    it. Not where the first entry keeps its cite, the row alone taken out. Where the record is not the other entry's, the tag `ok:via-left` on that entry passes it.
"""
import collections
import os
import re

from . import store

EDIT_KEYS = frozenset(("id", "base", "set", "unset", "kind", "settles", "note"))


NEAREST = 3


def repeats(series, path, ops):
    """STYLE 29, 30: the warnings of the likely repeats and of the entries dated by the year alone."""
    from . import dupes
    adds = [op["add"] for op in ops if isinstance(op, dict) and isinstance(op.get("add"), dict)]
    adds = [b for b in adds if str((b.get("entry") or {}).get("id", "")).startswith("cal.") and b["entry"].get("date")
            and not str(b["entry"]["id"]).startswith("cal.thread.")]
    if not adds:
        return []
    items = [dupes.item(b["entry"], "this patch") for b in adds]
    everyone, out, kept, done = dupes.pool(series, items), [], [], set()
    tell = lambda g: f"{g[1]['id']} ({g[0]:.1f}{'' if g[1]['where'] == 'tree' else ', ' + g[1]['where']}) \"{g[1]['show']}\""
    for b, it in zip(adds, items):
        known = {str(i) for i in store.as_list(b.get("distinct"))}
        got = [g for g in dupes.rank(it, everyone) if g[1]["id"] not in known and not dupes.related(it, g[1])]
        likely = [g for g in got if g[0] >= dupes.MARK and (g[1]["id"], it["id"]) not in done]
        done |= {(it["id"], g[1]["id"]) for g in likely}
        kept += [(it["id"], g[1]["id"], g[0]) for g in likely]
        if likely:
            out.append(f"add {it['id']}: likely told already: {'; '.join(map(tell, likely[:NEAREST]))}"
                       + (f"; and {len(likely) - NEAREST} more" if len(likely) > NEAREST else "")
                       + ". Compare them: one unit, add to that entry; two, `distinct: ID` beside `entry` [repeat]")
        if it["year"]:
            why = str(b.get("year_only") or "").strip()
            bare = re.fullmatch(r"\d{4}", str(b["entry"].get("when") or it["year"]).strip())
            near = [g for g in got if g not in likely][:NEAREST]
            say = (f"because: {why}" if why else "give the closest date the source gives, states or implies (C6), or "
                   "say why there is none, `year_only: '...'` beside `entry`") if bare else "check C6's four steps"
            out.append(f"add {it['id']}: dated by the year{' alone' if bare else ''}; {say}"
                       + (f". Nearest in the year: {'; '.join(map(tell, near))}" if near else "") + " [year-only]")
    dupes.keep_marks(path, kept)
    return out


def check(series, path, legacy=False, tags=None):
    """(errors, warnings) for the patch at path; `tags`, a list, is given the place tags the patch adds, each with
    its name (STYLE 15)."""
    from . import addops, claims, ledger, merge, patchaudit, witnesses
    from . import check as chk
    errors, warnings = [], []
    try:
        d = store.load_yaml(path) or {}
    except Exception as x:                          # noqa: BLE001: a patch that does not load is the finding
        return [f"does not load: {x}"], []
    name = d.get("patch") or os.path.basename(path)
    claimed = {r["id"]: r for r in ledger.rows()}
    from . import dupes
    forced = dupes.logged_ids() if dupes.forced_for(path) else None
    from . import assign
    msg = assign.patch_problem(store.ROOT, path, d.get("by"))   # STYLE 25
    if msg:
        errors.append(msg)
    ops = d.get("ops") or []
    if not ops:                          # its ops under another key: the merge would apply nothing and archive it
        return [f"no ops: a patch's changes stand under 'ops:' (this one has {', '.join(map(str, d)) or 'nothing'})"], []
    for op in ops:                       # YAML reads a bare `on:` as true: read back as the key (addops STYLE 9)
        for body in op.values() if isinstance(op, dict) else []:
            if isinstance(body, dict) and True in body:
                body["on"] = body.pop(True)
    warnings += repeats(series, path, ops)               # STYLE 29, 30: on the tree as it stands, before the dry run
    added = set()
    new_ids = {str(((op.get("add") or {}).get("entry") or {}).get("id")) for op in ops if isinstance(op, dict)}
    lst = series.lists.get("cal")
    from . import places
    places.PENDING.clear()
    for op in ops:                       # the patch's gazetteer rows, for its place ops (places.py, STYLE 3)
        if isinstance(op, dict) and "place-key" in op:
            b = op["place-key"] or {}
            errs = places.row_problems({k: b.get(k) for k in ("key", "name", "zone")})
            cur = places.get(str(b.get("key")))
            if cur is not None and not b.get("fix") and any(cur.get(x) != b.get(x) for x in ("name", "zone") if b.get(x)):
                errs.append(f"{b.get('key')}: the gazetteer has it ({cur.get('name')}, {cur.get('zone')}); fix: true to change it")
            if not (b.get("st") or b.get("in")):
                errs.append(f"{b.get('key')}: give st (a U.S. State) or in (a polity)")
            errors += [f"place-key {m}" for m in errs]
            places.PENDING[str(b.get("key"))] = dict(b)
    prefetch_bases(series, ops)                          # STYLE 16: the stale bases found in one walk of the history
    for k, op in enumerate(ops):
        if not isinstance(op, dict) or len(op) != 1:
            errors.append(f"op {k}: one kind an op")
            continue
        (kind, body), = op.items()
        body = body or {}
        if kind not in merge.OPS:
            errors.append(f"op {k}: unknown kind {kind!r}")
            continue
        eid = body.get("id") or (body.get("entry") or {}).get("id")
        errors += [f"{kind} {i}: {m}" for i, m in merge.op_problems(kind, body)]   # bookkeeping fields (merge.py)
        if kind == "add" and lst and str(eid or "").startswith(f"{lst.key}.thread."):
            # a thread (th.yaml): its name, and its parent a thread the tree or the patch holds (STYLE 7)
            e = body.get("entry") or {}
            if not e.get("s"):
                errors.append(f"add {eid}: a thread takes s, its name")
            if series.get(eid):
                errors.append(f"add {eid}: the tree has it")
            par = e.get("parent")
            if par and par not in lst.threads() and f"{lst.key}.thread.{par}" not in added:
                errors.append(f"add {eid}: parent {par!r} is no thread of the tree or the patch")
            if body.get("section") != lst.data.get("threads_section", "th") or not body.get("after"):
                errors.append(f"add {eid}: a thread goes in the threads section, after the thread it follows")
            added.add(eid)
        elif kind == "add" and not (lst and str(eid or "").startswith(f"{lst.key}.")):
            # an entry of a list, not the calendar (a Part III name, a work): neither date, thread nor the ledger
            # (STYLE 9); its id, its `s` or `c`, its section, not in the tree; check.entry_problems holds the rest (8)
            e = body.get("entry") or {}
            if not e.get("id"):
                errors.append(f"add {eid}: no id")
            if not (e.get("s") or e.get("c")):
                errors.append(f"add {eid}: no s or c")
            if not body.get("section"):
                errors.append(f"add {eid}: no section")
            if series.get(eid) or eid in added:
                errors.append(f"add {eid}: the tree has it" if series.get(eid) else f"add {eid}: added twice")
            added.add(eid)
        elif kind == "add":
            e = body.get("entry") or {}
            miss = [f for f in ("id", "date", "thread", "c", "n") if not e.get(f)]
            if miss:
                errors.append(f"add {eid}: no {', '.join(miss)}")
            if series.get(eid):
                errors.append(f"add {eid}: the tree has it")
            if eid not in claimed:
                (warnings if legacy else errors).append(f"add {eid}: not claimed in the ledger (./bib ledger add ...)")
            elif claimed[eid]["patch"] not in (name, os.path.basename(path)):
                errors.append(f"add {eid}: claimed by {claimed[eid]['patch']}, not this patch")
            for i in store.as_list(body.get("distinct")):
                if not series.get(str(i)) and str(i) not in claimed and str(i) not in new_ids:
                    errors.append(f"add {eid}: distinct: {i}: no such entry in the tree, the ledger or the patch")
            if forced is not None and eid not in forced and str(eid).startswith("cal."):
                errors.append(f"add {eid}: `./bib dupes {eid}` not run on it (this worktree requires it: STYLE 17)")
            added.add(eid)
        elif kind in addops.FNS:
            hit = series.get(eid)
            if not hit:
                if eid not in claimed and eid not in added:
                    errors.append(f"{kind} {eid}: no such entry, and not in the ledger")
                continue
            _, err = addops.FNS[kind](hit[2], body)
            if err and not isinstance(err, addops.Anchor):   # words the patch itself adds are found in the dry run below
                errors.append(f"{kind} {eid}: {err}")
        if kind in ("edit", "delete") and body.get("base") is not None and not isinstance(body["base"], str):
            # YAML reads an all-digit rev as a number (STYLE 2): read back as the rev, merge._base; quote it
            warnings.append(f"{kind} {eid}: base {body['base']!r} loads as a number; quote it: base: "
                            f"'{merge._base(body['base'])}'")
        if kind == "edit" and str(eid).startswith("cal.") and isinstance((body.get("set") or {}).get("c"), str):
            from . import cuts                            # R22 from the difference (tools/bib/cuts.py, STYLE 11)
            hit = series.get(eid)
            old = (merge.find_base(series, eid, merge._base(body["base"])) if body.get("base") else None) or (hit[2] if hit else None)
            if old is not None:
                names = {str(t).split(":", 1)[1].split("-")[0].capitalize() for t in old.get("tags") or [] if str(t).startswith("name:")}
                errors += [f"edit {eid}: {m}" for m in cuts.edit_problems(old, body["set"]["c"], body, names)]
        if kind == "edit" and isinstance(body, dict):
            # A key the merge does not read (Dec. 18, 2026: six edits written with `replace:` passed with 0 errors and
            # merged as nothing; merge.op_edit reads only set and unset): an error, never a silent no-op.
            stray = sorted(set(body) - EDIT_KEYS)
            if stray:
                errors.append(f"edit {eid}: key(s) {', '.join(stray)} not read by the merge (an edit takes "
                              f"{', '.join(sorted(EDIT_KEYS))}): write the new text whole under set: (c, n)")
        if kind == "edit":
            sets = set((body.get("set") or {}).keys())
            if sets and sets <= {"n", "src", "tags", "also"} and not body.get("unset"):
                warnings.append(f"edit {eid}: sets only {', '.join(sorted(sets))}; if it only adds, write additive ops "
                                "(cite, to-check, check, src, names, also: tools/bib/addops.py)")
    for head, lines in patchaudit.audit(series, [path])[:1]:
        errors += lines
    # STYLE 6 and 8: the claim maps, the witnesses, and the entries the patch touches, before and after
    touched = []
    for op in ops:
        if isinstance(op, dict) and len(op) == 1:
            (kind, body), = op.items()
            eid = (body or {}).get("id") or ((body or {}).get("entry") or {}).get("id")
            if eid and kind not in ("delete", "combine") and eid not in touched:
                touched.append(eid)

    def entry_errs():
        out = set()
        for eid in touched:
            hit = series.get(eid)
            if hit:
                out |= {(eid, lvl, msg) for lvl, msg, _ in chk.entry_problems(series, *hit) if lvl == chk.ERROR}
                if lst is not None and hit[0] is lst:      # STYLE 11: the place keys an add or an edit sets
                    out |= {(eid, chk.ERROR, f"{m} [place]") for m in places.entry_problems(hit[2])}
        return out
    from . import docnumber                               # STYLE 18: the lines as they stand, for the numbers
    import copy
    kept = [str(b.get("keep")) for op in ops if isinstance(op, dict) for k, b in op.items() if k == "combine" and isinstance(b, dict)]
    dn_before = {eid: copy.deepcopy(series.get(eid)[2]) for eid in touched + kept if series.get(eid)}
    gbefore = {eid: gloss_paragraphs(series.get(eid)[2]) for eid in touched if series.get(eid)}   # STYLE 27
    dropped = [(b.get("id"), str(series.get(b.get("id"))[2].get("c") or "")) for op in ops if isinstance(op, dict)
               for k, b in op.items() if k == "delete" and isinstance(b, dict) and series.get(b.get("id"))
               and lst is not None and series.get(b.get("id"))[0] is lst]
    vbefore = [copy.deepcopy(series.get(i)[2]) for i in dict.fromkeys(     # STYLE 31
        touched + kept + [str(b.get("id") if k == "delete" else b.get("drop")) for op in ops if isinstance(op, dict)
                          for k, b in op.items() if k in ("delete", "combine") and isinstance(b, dict)]) if series.get(i)]
    held = Before(series)                                 # STYLE 16: the sections as they stand, for 6 and 8
    ebefore = entry_errs()

    from . import dayorder                                # STYLE 12: on the whole calendar (a cycle's other end; the
    dbefore = set(dayorder.problems(series))              # follower of an entry the patch moves or deletes)
    nbefore = name_tags(lst)                              # STYLE 13: the calendar's name tags, and who the series
    kbefore = person_keys(series) if people_ops(ops, lst) else None   # held where the patch may change it (Part III)
    ubefore = untagged_before(series, ops, lst)          # STYLE 14: the edited entries as they stood
    pbefore = place_tags(series, touched, lst)           # STYLE 15: the place tags and their findings, before
    sbefore = {eid: (series.get(eid)[2].get("c"), series.get(eid)[2].get("n")) for eid in touched if series.get(eid)}   # 20, 21
    mpbefore = {eid for eid in touched if series.get(eid) and claims.public_untied(series.get(eid)[2])}   # STYLE 17
    rep = merge.Report()
    merge.apply_patch(series, d, name, rep, dry=True)
    addops.join_clean(series, name, save=False)          # as the rolling merge will join them
    was, now = held.views(series)                         # STYLE 16: the changed entries, before and after
    before = {(i, m) for i, m in claims.problems(was)[0]}
    after = {(i, m) for i, m in claims.problems(now)[0]}
    errors += [f"claims {i}: {m}" for i, m in sorted(after - before)]
    for eid in touched:                                   # STYLE 17: "Made public:" naming a part, untied
        hit = series.get(eid)
        if hit and eid not in mpbefore and hit[0].kind == "calendar" and claims.public_untied(hit[2]):
            warnings.append(f"{eid}: \"Made public:\" names a part (a label, or an act named before its year) and "
                            "no map row ties it, so its date stands for the whole line: add a src op whose row is "
                            "Made public (the label), or Made public: and the item's first words, with on: the "
                            "part's words (claims.py, STYLE 10)")
    for eid in touched + [k for k in kept if k not in touched]:   # STYLE 24: a source left tied to no sentence
        hit = series.get(eid)
        msg = claims.untied_new(dn_before.get(eid), hit[2]) if hit and hit[0].kind == "calendar" else None
        if msg:
            errors.append(f"{eid}: {msg}")
    wbefore = set(witnesses.problems(was)[0])
    errors += [f"witnesses {i}: {m}" for i, m in sorted(set(witnesses.problems(now)[0]) - wbefore, key=str)]
    for eid, lvl, msg in sorted(entry_errs() - ebefore):
        if msg.startswith("unresolved merge conflict"):     # the merge's to settle, not the patch's to refuse
            cs = (series.get(eid)[2].get("conflict") or []) if series.get(eid) else []
            what = "; ".join(f"a duplicate of {', '.join(c.get('of') or [])}?" if c.get("kind") == "duplicate"
                             else f"a conflict on {c.get('field')}" for c in cs if isinstance(c, dict))
            warnings.append(f"{eid}: {what or 'a conflict'} at the merge (./bib resolve {eid} --take ...; keep, for a duplicate that is distinct)")
        else:
            errors.append(f"{eid}: {msg}")
    errors += [f"{w}: {m} [day-order]" for w, m in sorted(set(dayorder.problems(series)) - dbefore)]
    for eid in touched:                                   # STYLE 18: a number the patch puts in a line (C9)
        hit = series.get(eid)
        if hit and lst is not None and hit[0] is lst and not str(eid).startswith(f"{lst.key}.thread."):
            msg = docnumber.new_finding(dn_before.get(eid), hit[2])
            if msg:
                errors.append(f"{eid}: {msg} [{docnumber.RULE}]")
    for eid in touched:                                   # STYLE 22
        hit = series.get(eid)
        if hit and lst is not None and hit[0] is lst and hit[2].get("c") != sbefore.get(eid, (None,))[0] \
                and chk.POINTER.search(str(hit[2].get("c") or "")):
            errors.append(f"{eid}: its line says other matters are \"told apart\": take the words out, or name the "
                          "matters in plain words [told-apart]")
    errors += name_tag_errors(series, lst, nbefore, kbefore)  # STYLE 13
    warnings += untagged_warnings(series, ops, lst, ubefore)  # STYLE 14
    for eid in touched:                                   # STYLE 20, 21
        hit = series.get(eid)
        if hit and lst is not None and hit[0] is lst and not str(eid).startswith(f"{lst.key}.thread."):
            old_c, old_n = sbefore.get(eid, (None, None))
            warnings += [f"{eid}: {m}" for m in cankao_sources(hit[2], old_n) + names_source(series, hit[2], old_c)]
    warnings += thread_words(series, ops, lst)            # STYLE 23
    warnings += notes_untied(series, path, d.get("by"), touched, lst, sbefore)   # STYLE 26
    warnings += gloss_lines(series, touched, lst, gbefore, dropped)              # STYLE 27
    errors += via_left(series, vbefore, touched + kept)   # STYLE 31
    from . import reopened
    warnings += reopened.lines(store.ROOT, path, ops)     # STYLE 28
    pw, pn = place_tag_lines(series, touched, lst, pbefore)   # STYLE 15
    warnings += pw
    if tags is not None:
        tags += pn
    for l in rep.lines:
        if l.startswith("error"):
            msg = l.split(None, 1)[1]
            if not any(msg.split(": ", 1)[-1] in x for x in errors):
                errors.append(msg)
    se, sw = subentry_problems(series, ops)
    errors.extend(se)
    warnings.extend(sw)
    fe, fw = fields_problems(series, ops, path)
    errors.extend(fe)
    warnings.extend(fw)
    return errors, warnings


CANKAO = re.compile(r"\[\[w\.cankao-xiaoxi(?:\|[^\]]*)?\]\]|\bCankao xiaoxi\b")


def cankao_sources(e, old_n=None):
    """STYLE 20: the entry's *Cankao xiaoxi* cites that name no source and that the note old_n did not hold."""
    from . import claims
    if "ok:cankao-source" in store.as_list(e.get("tags")):
        return []
    had = set(claims.note_parts(old_n)[0])
    return [f"a *Cankao xiaoxi* cite names no source: {it if len(it) <= 160 else '... ' + it[-150:]!r}: after the page, "
            "in parentheses of its own, give the agency, paper (in italics) or station the item was taken from, "
            "\"(AFP)\", or \"(source not given)\"; what the cite is limited to follows in another (C25) [cankao-source]"
            for it in claims.note_parts(e.get("n"))[0]
            if it not in had and CANKAO.search(it) and claims.digest(it) and not claims.source_of(it)
            and "cited by " not in it]


# a corporate author the works' own test (works.ORG) takes for a person ("Military Assistance Command")
_CORPORATE = re.compile(r"\b(?:Command|Staff|Staffs|Party|Corps|Army|Navy|Government|Ministry|State|House|Senate|Congress|"
                        r"Group|Embassy|Company|News|Post|Times)\b")
_BEFORE = re.compile(r"(\S+) $")


def _named(text, spec):
    """How often a line names an author or a title (_own_names)."""
    whole, sur, first = spec
    n = len(whole.findall(text))
    if sur:
        text = whole.sub("", text)
        for m in re.finditer(rf"(?<![\w’'-]){re.escape(sur)}(?![\w-])(?! [A-Z])", text):
            b = _BEFORE.search(text[:m.start()])   # part of a longer name ("Justice White")?
            w = b.group(1).lstrip("(\"'*“") if b else ""
            if w[:1].isupper() and w[-1:] not in ";:,!?" and not re.search(r"[a-z]\.$", w) \
                    and w not in (first, "By", "As", "In", "To", "For", "But", "And", "So"):
                continue
            n += 1
    return n


_DIGESTS = {"w.keesings-contemporary-archives"}   # news digests: told plainly, as a book is (C27)


def _own_names(series, cid):
    """[(what to say, what _named looks for, the words a `name:` tag holds for that person, or None for a title)] of a card's
    authors and title (STYLE 21)."""
    from . import works
    f = series.works.fields(cid) or {}
    out = []
    for a in f.get("author") or []:
        if works.NOT_AUTHOR.match(a):
            continue
        a = re.sub(r"^with ", "", works.CJK.sub("", a)).strip()
        own, sur, _, _, bare = works.name_parts(a)
        if works.ORG.search(bare) or _CORPORATE.search(bare) or (own and not 2 <= len(bare.split()) <= 4) or not works.is_person(bare):
            continue
        whole = re.compile(rf"(?<!\w){re.escape(bare)}(?!\w)")
        if own:
            out.append((bare, (whole, None, None), set(store.fold(bare).split())))
        else:                                 # the surname alone, or after its own first name; no part of a longer name
            out.append((sur, (whole, sur, bare.split()[0]), set(store.fold(sur).split())))
    if f.get("kind") == "periodical" and cid not in _DIGESTS:
        return out                            # a paper of the time may be what the line tells of
    title = f.get("title") or ""
    if not title:
        m = re.search(r"\*([^*]+)\*", f.get("c") or f.get("short") or "")
        title = m.group(1) if m else ""
    title = re.sub(r"^(?:The|A|An) ", "", works.short_title(title.replace("*", ""))).strip(" .,")
    if title:
        t = re.escape(title)
        end = r"(?!\w)" if " " in title else r"[*:]"            # one word: *Brezhnev*, not "Brezhnev is ill"
        out.append((f"*{title}*", (re.compile(rf"[*\"](?:The |A |An )?{t}{end}"), None, None), None))
    return out


def names_source(series, e, old_c=None):
    """STYLE 21: the author or title of a cited work named in words the patch puts in the line and cites to it."""
    from . import claims, markup
    tags = [str(t) for t in store.as_list(e.get("tags"))]
    c = e.get("c")
    if not isinstance(c, str) or "ok:names-source" in tags:
        return []
    held = [set(store.fold(t[5:]).split()) for t in tags if t.startswith("name:")]
    plain = lambda s: markup.LINK_RE.sub(lambda m: m.group(1), s or "")
    had = set(claims.units(old_c))
    rows, said, out = claims.resolve(e), set(), []
    for i, unit in enumerate(claims.units(c)):
        if unit in had:
            continue
        for _, kind, key, _, _, u, item in rows:
            if kind is None or u is None or (u != "?" and claims.LETTERS[i] not in u):
                continue
            cards = [key] if kind in ("card", "via") else re.findall(r"\[\[(w\.[^\]|]+)", re.sub(r"\([^()]*\)", "", item or ""))
            for cid in cards:
                for what, spec, words in _own_names(series, cid):
                    if (cid, what) in said or not _named(plain(unit), spec):
                        continue
                    if words and any(words <= t for t in held):
                        continue
                    if _named(plain(c), spec) <= _named(plain(old_c), spec):
                        continue
                    said.add((cid, what))
                    out.append(f"the line names {what}, {'the author' if words else 'the title'} of the work cited for the "
                               f"words ({cid}): tell the fact plainly and leave the book to the note, unless the words "
                               "are what the writer did, saw or heard; then tag him (C27) [names-source]")
    return out


def prefetch_bases(series, ops):
    """STYLE 16: the bases of the patch's edits and deletes that the tree no longer holds, looked for in the history
    in one walk (basefind.prefetch); merge.find_base then finds each kept. Only a speed: find_base's answers are the
    same without it."""
    from . import basefind
    from .merge import _base
    pairs = []
    for op in ops:
        if isinstance(op, dict) and len(op) == 1:
            (kind, body), = op.items()
            if kind in ("edit", "delete") and isinstance(body, dict) and body.get("base") and isinstance(body.get("id"), str):
                rev = _base(body["base"])
                hit = series.get(body["id"])
                if not (hit and store.rev(hit[2]) == rev):
                    pairs.append((body["id"], rev))
    if pairs:
        basefind.prefetch(pairs)


class _Calendar:
    """A calendar list as claims.calendar reads it (its key, kind and sections), holding some sections' entries."""
    kind = "calendar"

    def __init__(self, key, sections):
        self.key = key
        self._sections = sections

    def walk(self):
        return iter(self._sections)


class _Section:
    def __init__(self, entries):
        self.entries = entries


class _Cards:
    """Which cards there were (ids and aliases), as claims.problems and witnesses.problems ask it: get, alias."""

    def __init__(self, ids, alias):
        self.ids, self.alias = ids, alias

    def get(self, cid):
        c = self.alias.get(cid, cid)
        return {"id": c} if c in self.ids else None


class _View:
    """The series as claims.problems and witnesses.problems read it: its calendar lists and its cards."""

    def __init__(self, lists, works):
        self.lists = lists
        self.works = works


def _differ(was, now):
    """(the entries of was no entry of now equals, those of now no entry of was equals, those of now one of was
    equals): equal as pickled, each matched once. Entries pickled alike are alike; two alike pickled otherwise (one
    string object twice, or two equal strings) are counted changed, which only holds one more entry."""
    import collections
    import pickle
    key = lambda e: pickle.dumps(e, protocol=pickle.HIGHEST_PROTOCOL)
    left = collections.Counter(key(e) for e in was)
    now_new, kept = [], []
    for e in now:
        k = key(e)
        if left[k] > 0:
            left[k] -= 1
            kept.append(e)
        else:
            now_new.append(e)
    was_new = []
    for e in was:
        k = key(e)
        if left[k] > 0:
            left[k] -= 1
            was_new.append(e)
    return was_new, now_new, kept


class Before:
    """STYLE 16: the calendar's sections as they stand before the dry run (each section's entries, pickled), and which
    cards there are. views() gives the series before and after the dry run as claims.problems and witnesses.problems
    read it, cut to what the dry run can change: the entries it changed (in the sections whose entries changed, those
    no entry of the other side equals), and the entries left as they were that share an id with theirs (a finding
    names its entry's id: one there both before and after cancels). Where the sections themselves or the cards
    changed, every entry is in both."""

    def __init__(self, series):
        import pickle
        self.lists = [(lst, [(sec, pickle.dumps(sec.entries, protocol=pickle.HIGHEST_PROTOCOL)) for sec in lst.walk()])
                      for lst in series.lists.values() if lst.kind == "calendar"]
        self.cards = (set(series.works.cards), dict(series.works.alias))

    def views(self, series):
        import pickle
        cals = [lst for lst in series.lists.values() if lst.kind == "calendar"]
        shape = [(id(lst), [id(s) for s in lst.walk()]) for lst in cals]
        whole = shape != [(id(lst), [id(s) for s, _ in secs]) for lst, secs in self.lists]
        cards = (set(series.works.cards), dict(series.works.alias))
        whole = whole or cards != self.cards
        was_lists, now_lists = {}, {}
        if whole:                                         # every section, before (as pickled) and after
            for lst, secs in self.lists:
                was_lists[lst.key] = _Calendar(lst.key, [_Section(pickle.loads(b)) for _, b in secs])
            for lst in cals:
                now_lists[lst.key] = _Calendar(lst.key, [_Section(s.entries) for s in lst.walk()])
        else:                                             # the entries the dry run changed, and those sharing their ids
            for lst, secs in self.lists:
                moved = [(sec, b) for sec, b in secs if pickle.dumps(sec.entries, protocol=pickle.HIGHEST_PROTOCOL) != b]
                was = [e for _, b in moved for e in pickle.loads(b)]
                now = [e for sec, _ in moved for e in sec.entries]
                was_new, now_new, kept = _differ(was, now)
                ids = {e.get("id") for e in now_new if isinstance(e, dict)}
                gone = {id(sec) for sec, _ in moved}
                same = [e for sec, _ in secs if id(sec) not in gone for e in sec.entries if e.get("id") in ids]
                same += [e for e in kept if e.get("id") in ids]
                was_lists[lst.key] = _Calendar(lst.key, [_Section(was_new + same)])
                now_lists[lst.key] = _Calendar(lst.key, [_Section(now_new + same)])
        was_cards = series.works if cards == self.cards else _Cards(*self.cards)
        return _View(was_lists, was_cards), _View(now_lists, series.works)


PLACE_NS = ("polity", "state", "city", "province", "place")


def place_tags(series, ids, lst):
    """STYLE 15: {id: (its place tags, its place-tag findings)} for the calendar entries ids name, as they stand."""
    from . import placepages
    out = {}
    for eid in ids:
        hit = series.get(eid) if lst is not None else None
        if hit and hit[0] is lst:
            e = hit[2]
            out[eid] = ([str(t) for t in store.as_list(e.get("tags")) if str(t).partition(":")[0] in PLACE_NS],
                        set(placepages.tag_findings(lst, e)))
    return out


def place_tag_lines(series, ids, lst, before):
    """STYLE 15: (warnings, names): each place-tag finding the patch brings to an entry it adds or changes (one the
    entry had before is the tree's), and each place tag it adds, with what it names ("polity:ch: Switzerland")."""
    from . import placepages
    after = place_tags(series, ids, lst)
    warns, names = [], []
    for eid, (tags, found) in after.items():
        old_tags, old_found = before.get(eid, ([], set()))
        warns += [f"{eid}: {m} [{r}]" for r, m in sorted(found - old_found)]
        for t in tags:
            if t not in old_tags:
                n = placepages.tag_name(t)
                names.append(f"{eid}: {t}: {n if n else 'names nothing'}")
    return warns, names


def name_tags(lst):
    """The (id, tag) pairs of the calendar's `name:` tags."""
    if lst is None:
        return set()
    return {(e["id"], str(tg)) for _, e in lst.entries() for tg in e.get("tags") or [] if str(tg).startswith("name:")}


def people_ops(ops, lst):
    """Whether an op may change whom the series holds (lives.people: the names of Part III): one on an entry
    outside the calendar."""
    pre = f"{lst.key}." if lst is not None else None
    for op in ops:
        if isinstance(op, dict) and len(op) == 1:
            (kind, body), = op.items()
            body = body if isinstance(body, dict) else {}
            ids = (body.get("id"), (body.get("entry") or {}).get("id"), body.get("keep"), body.get("drop"))
            if any(i and (pre is None or not str(i).startswith(pre)) for i in ids):
                return True
    return False


def person_keys(series):
    """check's keys (lives.problems): each person's, and each FRUS form joined in another's entry; built afresh (the
    lives cache cleared: the series has changed under it). None in a tree without the people's sources (a test's)."""
    from . import lives
    if not os.path.isdir(os.path.join(store.ROOT, "congress")):
        return None
    for k in ("people", "everyone", "frus-alias", "frus-union", "name-untagged", "name-untagged-chars",
              "name-untagged-wide"):
        lives._CACHE.pop(k, None)
    return {lives.key_of(p["name"]) for p in lives.everyone(series)} | set(lives._CACHE.get("frus-alias", {}))


def name_tag_errors(series, lst, before, kbefore=None):
    """STYLE 13: check's lives rule on the calendar as the dry run leaves it: each `name:` tag the key of a person
    the series holds. A tag the tree already left unheld is not the patch's; one the patch adds, or leaves unheld
    by changing a name entry, is."""
    after = name_tags(lst)
    if after <= before and kbefore is None:          # no tag added, no person changed
        return []
    keys = person_keys(series)
    if keys is None:
        return []
    kb = keys if kbefore is None else kbefore
    bad = {(i, t) for i, t in after if t[5:] not in keys} - {(i, t) for i, t in before if t[5:] not in kb}
    out = [f"{i}: tag {t} names no person (a name entry's key, or leave the person in c untagged) [name-tag]"
           for i, t in sorted(bad)]
    from . import lives
    added = {t[5:] for i, t in after - before}       # a register row a tag the patch adds rests on (Dec. 3, 2026)
    out += [f"sources/people.yaml: {m} [register]" for w, m in lives.register_problems(series)
            if str(m).split(":", 1)[0] in added]
    return out


def cal_ids(ops, lst, kinds=("add", "edit")):
    """The calendar entries (not threads) the patch adds or edits, by kind: {id: kind}."""
    out = {}
    if lst is None:
        return out
    for op in ops:
        if isinstance(op, dict) and len(op) == 1:
            (kind, body), = op.items()
            body = body if isinstance(body, dict) else {}
            eid = str(body.get("id") or (body.get("entry") or {}).get("id") or "")
            if kind in kinds and eid.startswith(f"{lst.key}.") and not eid.startswith(f"{lst.key}.thread."):
                out.setdefault(eid, kind)
    return out


def untagged_before(series, ops, lst):
    """STYLE 14: copies of the entries the patch edits, as they stand before it."""
    import copy
    out = {}
    for eid, kind in cal_ids(ops, lst).items():
        hit = series.get(eid) if kind == "edit" else None
        if hit:
            out[eid] = copy.deepcopy(hit[2])
    return out


def untagged_warnings(series, ops, lst, before):
    """STYLE 14: check's [name-untagged] on the calendar entries the patch adds or edits, as the dry run left them;
    an edited entry's findings it had before are not the patch's. None in a tree without the people's sources."""
    from . import nametags
    ids = cal_ids(ops, lst)
    ents = [series.get(i)[2] for i in ids if series.get(i)]
    if not ents or person_keys_ready(series) is None:
        return []
    _, names = nametags.table(series)
    old = {(i, k) for i, k, _ in nametags.findings(series, list(before.values()))}
    out = [f"{i}: {nametags.message(k, w, names)} [{nametags.RULE}]"
           for i, k, w in nametags.findings(series, ents) if (i, k) not in old]
    old = {(i, k) for i, k, _ in nametags.wide_findings(series, list(before.values()))}
    return out + [f"{i}: {m} [{nametags.RULE}]" for i, k, m in nametags.wide_findings(series, ents) if (i, k) not in old]


def thread_words(series, ops, lst):
    """STYLE 23."""
    ids = [i for i in cal_ids(ops, lst, ("add",)) if series.get(i)]
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "threads", "by_words.py")
    if not ids or not os.path.exists(path):
        return []
    import copy
    import importlib.util
    sp = importlib.util.spec_from_file_location("by_words", path)
    by_words = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(by_words)
    out = []
    for i in ids:
        e = series.get(i)[2]
        if not e.get("thread") or e["thread"] not in lst.threads():
            continue
        new = copy.deepcopy(e)
        by_words.entry(lst, new)
        was = {e["thread"], *(e.get("also") or [])}
        more = [t for t in [new["thread"], *(new.get("also") or [])] if t not in was and t in lst.threads()]
        if more:
            out.append(f"{i}: its words may call for the thread {' and '.join(more)}: add it if it fits, and leave it if not [thread-words]")
    return out


def person_keys_ready(series):
    """Whether the people's sources are in the tree (a test's may lack them): lives.everyone can be built."""
    return True if os.path.isdir(os.path.join(store.ROOT, "congress")) else None


def fields_problems(series, ops, path=None):
    """STYLE 10: R25a's fields on each calendar entry the patch adds, as the dry run left it (tools/bib/fields.py)."""
    from . import fields
    out, warn, place = [], [], []
    for op in ops:
        if not (isinstance(op, dict) and len(op) == 1 and "add" in op):
            continue
        eid = ((op["add"] or {}).get("entry") or {}).get("id")
        if not fields.is_cal(eid):
            continue
        hit = series.get(eid)
        e = hit[2] if hit else (op["add"] or {}).get("entry") or {}
        for rule, msg in fields.findings(e):
            (out if fields.LEVEL[rule] == "error" else place if rule == "fields-place" else warn).append(msg)
    warn += place[:fields.PLACE_SHOWN]
    if len(place) > fields.PLACE_SHOWN:
        warn.append(f"{len(place)} [fields-place] findings in all, the first {fields.PLACE_SHOWN} above: "
                    f"./bib fields --patch {path or 'PATCH'} lists them")
    return out, warn


def subentry_problems(series, ops):
    """check [subentry] (subentries.py STYLE 4) on the tree as the patch would leave it: each part's parent an entry
    of its date and no subentry itself; a part's `follows` only its siblings."""
    lst = series.lists.get("cal")
    if lst is None:
        return [], []
    ents = {e["id"]: dict(e) for _, e in lst.entries()}
    for op in ops:
        if not isinstance(op, dict) or len(op) != 1:
            continue
        (kind, body), = op.items()
        body = body or {}
        if kind == "add" and (body.get("entry") or {}).get("id"):
            ents[body["entry"]["id"]] = dict(body["entry"])
        elif kind == "edit" and body.get("id") in ents:
            e = ents[body["id"]]
            e.update(body.get("set") or {})
            for k in body.get("unset") or []:
                e.pop(k, None)
    kids = {}
    for e in ents.values():
        if e.get("part_of"):
            kids.setdefault(str(e["part_of"]), set()).add(e["id"])
    touched = set()
    for op in ops:
        if isinstance(op, dict) and len(op) == 1:
            (kind, body), = op.items()
            body = body or {}
            touched.add(body.get("id") or (body.get("entry") or {}).get("id"))
    out, warn = [], []
    for eid in touched:
        e = ents.get(eid)
        if not e:
            continue
        group = [e] + [ents[k] for k in kids.get(eid, set())]   # an edited parent's parts too
        for x in group:
            p = str(x.get("part_of") or "")
            if p:
                par = ents.get(p)
                if p == x["id"]:
                    out.append(f"{x['id']}: part_of names the entry itself [subentry]")
                elif par is None:
                    out.append(f"{x['id']}: part_of: {p} is no calendar entry [subentry]")
                else:
                    if str(par.get("date")) != str(x.get("date")):
                        out.append(f"{x['id']}: part_of: {p} is of another date [subentry]")
                    if par.get("part_of"):
                        out.append(f"{x['id']}: part_of: {p} is itself a subentry [subentry]")
                for f in store.as_list(x.get("follows")):
                    if f not in kids.get(p, set()):
                        out.append(f"{x['id']}: follows {f}, not a subentry of {p} [subentry]")
            else:
                for f in store.as_list(x.get("follows")):
                    if ents.get(f, {}).get("part_of"):
                        warn.append(f"{x['id']}: follows {f}, a subentry of {ents[f]['part_of']}: follow the parent?")
    return sorted(set(out)), sorted(set(warn))


def gloss_paragraphs(e):
    g = e.get("gloss")
    return [str(p) for p in store.as_list(g.get("text") if isinstance(g, dict) else g)]


def gloss_lines(series, touched, lst, before, dropped):
    """STYLE 27: the gloss paragraphs the patch brings, and the lines of the entries it drops."""
    new = []
    for eid in touched:
        hit = series.get(eid)
        if hit and lst is not None and hit[0] is lst:
            new += [(eid, p) for p in gloss_paragraphs(hit[2]) if p not in before.get(eid, [])]
    out = []
    for got, what, rule in ((new, "gloss paragraph", "gloss-new"), (dropped, "dropped entry", "dropped")):
        if got:
            many = {"gloss paragraph": "gloss paragraphs", "dropped entry": "dropped entries"}[what]
            out.append(f"{len(got)} {'new ' if rule == 'gloss-new' else ''}{what if len(got) == 1 else many}: whatever here "
                       f"someone did, said, felt or thought, or was so, belongs in a line (C16) [{rule}]\n"
                       + "\n".join(f"           {i}: {p}" for i, p in got))
    return out


def pin_pages(pin):
    """The pages a pinpoint names, as the registry writes them: "II, 20-22, 31" gives II, 20 to II, 22 and II, 31."""
    from . import footnotes
    vol, out = "", []
    for m in footnotes._PIN.finditer(re.sub(r"\([^()]*\)", "", str(pin or ""))):
        if m["vol"]:
            vol = m["vol"] + ", "
        elif m["page"]:
            a, _, b = re.sub(r"[–-]", "-", m[0]).partition("-")
            b = int(a[:max(0, len(a) - len(b))] + b) if b else int(a)
            out += [f"{vol}{p}" for p in range(int(a), min(b, int(a) + 30) + 1)] or [vol + a]
    return out


def notes_at(series, path, by):
    """{(card, volume and page): {number: what the note's records are}}, from the registry and a shared tree's edges."""
    from . import footnotes, witnesses
    canon = series.works.alias.get
    out = collections.defaultdict(lambda: collections.defaultdict(set))
    for c, es in footnotes._load(series)[1].items():
        for ed in es:
            m = witnesses.AT.match(str(ed.get("at") or ""))
            if m:
                out[(canon(c, c), m.group("page"))][m.group("note")].add(str(ed.get("of") or ""))
    run = re.sub(r"^\d{4}-\d\d-\d\d-|\.yaml$|-(?:sonnet|haiku|opus)\.yaml$", "", os.path.basename(path))
    cards = set(re.findall(r"\bw\.[\w-]+", str(by or "")))
    p = os.path.join(store.ROOT, "notes", "book-checks", run + "-edges.yaml")
    if len(cards) == 1 and os.path.exists(p):
        for r in store.load_yaml(p) or []:
            m = witnesses.AT.match(str(r.get("at") or "")) if isinstance(r, dict) else None
            if m:
                c = next(iter(cards))
                out[(canon(c, c), m.group("page"))][m.group("note")].add(str(r.get("of") or ""))
    return out


def untied_notes(series, e, old_n, notes):
    """STYLE 26: [(card, page, the note numbers)] of the cites the patch brings that rest on a registered note, no record of
    which the entry ties."""
    from . import claims, footnotes
    canon, n = series.works.alias.get, str(e.get("n") or "")
    had = set(claims.note_parts(old_n)[0]) if old_n else set()
    src = e.get("src") if isinstance(e.get("src"), dict) else {}
    via, records = set(), set()
    for r in src.get("rows") or []:
        p = claims.parse_row(r)
        if p and p[0] == "via":
            via.add((canon(p[1], p[1]), str(p[2])))
        elif p and p[0] == "witness":
            records.add(p[1])
    for m in re.finditer(r"cited by (?:the )?\[\[(w\.[^\]|]+)(?:\|[^\]]*)?\]\]([^();]*)", n):
        via |= {(canon(m[1], m[1]), p) for p in pin_pages(m[2])}
    cited = {canon(c, c) for c in re.findall(r"\[\[(w\.[^\]|]+)", n)}
    out = []
    for it in claims.note_parts(n)[0]:
        k = claims.item_key(it)
        if it in had or k[0] != "card" or not k[2] or footnotes.anchors(k[2]):
            continue
        c = canon(k[1], k[1])
        pages = [p for p in pin_pages(k[2]) if notes.get((c, p))]
        ids = {i for p in pages for rs in notes[(c, p)].values() for i in rs}
        if not pages or any((c, p) in via for p in pin_pages(k[2])) or ids & (records | cited - {c}):
            continue
        out += [(c, p, sorted(notes[(c, p)], key=lambda x: (len(x), x))) for p in pages]
    return out


def note_rows(series, e):
    """{(card, page, note): the row} of an entry's `via w.` rows."""
    from . import claims
    canon, out = series.works.alias.get, {}
    for r in (e.get("src") or {}).get("rows") or [] if isinstance(e.get("src"), dict) else []:
        p = claims.parse_row(r) if str(r).startswith("via w.") else None
        if p and p[0] == "via":
            out[(canon(p[1], p[1]), str(p[2]), str(p[3]))] = r
    return out


def via_left(series, before, touched):
    """STYLE 31: one error for each note whose row the patch takes out and carries to no entry."""
    from . import claims
    lost = {}
    for e in before:
        for k, r in note_rows(series, e).items():
            lost[k] = (e["id"], r)
    now = [hit[2] for hit in (series.get(i) for i in dict.fromkeys(touched)) if hit and hit[0].kind == "calendar"]
    for e in now:
        for k in note_rows(series, e):
            lost.pop(k, None)
    if not lost:
        return []
    for _, e in claims.calendar(series):
        for k in note_rows(series, e):
            lost.pop(k, None)
    canon, out = series.works.alias.get, []

    def cites(e, card, page):
        keys = (claims.item_key(it) for it in claims.note_parts(str(e.get("n") or ""))[0])
        return any(k[0] == "card" and k[2] and canon(k[1], k[1]) == card and page in pin_pages(k[2]) for k in keys)
    for (card, page, note), (eid, _) in sorted(lost.items()):
        old = next((e for e in now if e["id"] == eid), None)
        if old and cites(old, card, page):               # its cite stays: the row alone was taken out, by judgment
            continue
        for e in now:
            if e["id"] != eid and "ok:via-left" not in (e.get("tags") or []) and cites(e, card, page):
                out.append(f"{e['id']}: cites {card}, {page}, which {eid} cited with the record of its note {note}; the "
                           f"record stays behind: src: {{id: {e['id']}, row: 'via {card} {page} n.{note}', on: the words "
                           "it is for} [via-left]")
    return out


def notes_untied(series, path, by, touched, lst, before):
    """STYLE 26: one warning, the entries on lines of their own."""
    if lst is None:
        return []
    notes, lines = None, []
    for eid in touched:
        hit = series.get(eid)
        if not hit or hit[0] is not lst or str(eid).startswith(f"{lst.key}.thread."):
            continue
        notes = notes if notes is not None else notes_at(series, path, by)
        got = untied_notes(series, hit[2], before.get(eid, (None, None))[1], notes)
        if got:
            lines.append(f"           {eid}: " + "; ".join(
                f"{c} {p} n.{', '.join(ns[:6])}{' ...' if len(ns) > 6 else ''}" for c, p, ns in got[:4]))
    if not lines:
        return []
    return [f"{len(lines)} {'entry rests' if len(lines) == 1 else 'entries rest'} on a page with a registered note and "
            "no record tied: tie the note's record to the words it is for (src: {id, row: 'via CARD PAGE n.N', on: ...}), or "
            "say in the book-check file that the note gives none (C30) [notes-untied]\n" + "\n".join(lines)]


def report(series, path, legacy=False):
    tags = []
    errors, warnings = check(series, path, legacy, tags)
    out = [f"== {os.path.basename(path)}: {len(errors)} errors, {len(warnings)} warnings"]
    out += ["  error  " + x for x in errors] + ["  warn   " + x for x in warnings] + ["  tag    " + x for x in tags]
    return "\n".join(out), bool(errors)
