"""Consistency checks. Errors stop a build; warnings are things to look at.

Each problem is (level, where, rule, message), where `where` is an entry id or a
file. A warning that is deliberate can be silenced on its entry with the tag
`ok:<rule>`, e.g. `tags: [ok:thread-first]`.
"""
import glob
import os
import re

from . import loose, store
from .markup import refs as markup_refs, plain, ITAL_RE
from .refs import Refs

TOOLS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # tools/: the scripts check loads (not the data's root)

ERROR, WARN = "error", "warn"
THREAD_SIZE = 150     # [thread-size]: a thread's own entries in one part of the calendar, before a warning
MONTHS = {"Jan.": 1, "Feb.": 2, "Mar.": 3, "Apr.": 4, "May": 5, "June": 6, "July": 7,
          "Aug.": 8, "Sept.": 9, "Oct.": 10, "Nov.": 11, "Dec.": 12}


def when_matches_date(when, date):
    when = re.sub(r"^By ", "", when or "")      # dated by its report: 'By July 2' (the reader's brief, R15a)
    if re.match(r"^\d{4}$", date or ""):          # a year alone: when opens with the year ('1962', '1962, spring')
        return re.match(rf"^{date}(?!\d)", when or "") is not None
    m = re.match(r"^(Jan\.|Feb\.|Mar\.|Apr\.|May|June|July|Aug\.|Sept\.|Oct\.|Nov\.|Dec\.)\s*(\d+)?", when or "")
    if not m or not re.match(r"^\d{4}-\d{2}(-\d{2})?$", date or ""):
        return False
    mo = int(date[5:7])
    if MONTHS[m.group(1)] != mo:
        return False
    return (m.group(2) is None) == (len(date) == 7) and (m.group(2) is None or int(m.group(2)) == int(date[8:10]))



ABBR = {v: k for k, v in MONTHS.items()}


def when_for_date(date):
    """The `when` a date takes: its month as the series writes it, and its day where it has one ('Apr.', 'July 28');
    a year alone, the year ('1962')."""
    if re.match(r"^\d{4}$", date or ""):
        return date
    if not re.match(r"^\d{4}-\d{2}(-\d{2})?$", date or "") or not 1 <= int(date[5:7]) <= 12:
        return None
    mo = ABBR[int(date[5:7])]
    return mo if len(date) == 7 else f"{mo} {int(date[8:10])}"


def thread_fix(lst, slug):
    """For an unknown thread: the thread it is an alias of, said as the fix, or ''."""
    for t, te in lst.threads().items():
        if f"{lst.key}.thread.{slug}" in te.get("aliases", []):
            return f": {lst.key}.thread.{slug} is an alias of {lst.key}.thread.{t}; write {t!r}"
    return ""


def ref_fix(r, idx):
    """For a [[ref]] naming no entry: the id meant, where a doubled suffix ('-5-5') or a near spelling gives one."""
    import difflib
    m = re.match(r"^(.*?)((-\d+)\3+)$", r)
    if m and m.group(1) + m.group(3) in idx:
        return f" (a doubled suffix: [[{m.group(1) + m.group(3)}]]?)"
    head = r.rsplit(".", 1)[0] + "."
    near = difflib.get_close_matches(r, [k for k in idx if k.startswith(head)], n=1, cutoff=0.8)
    return f" ([[{near[0]}]]?)" if near else ""


def first_section(lst, d):
    """The first section (in the list's order) whose span holds the date: a year alone, the year's January."""
    for s in lst.walk():
        lo, hi = s.extra.get("from"), s.extra.get("to")
        if lo and hi and lo[:len(d)] <= d <= hi[:len(d)]:
            return s
    return None


def section_fix(lst, d):
    """For an entry outside its section: the section its date belongs in."""
    s = first_section(lst, d)
    if s is not None:
        return f": its date belongs in section {s.id} (section: {s.id}, or no section and the merge places it by date)"
    return ": no section holds that date"


def title_case_left(d, path=""):
    """[(field, word)]: each short word (title_case.SHORT) left capitalized inside a title, in any text field of an
    entry or a card (never an id, an address, a tag, the claim map or a conflict's record) [title-case]."""
    from .markup import title_case_module
    tc = title_case_module()
    out = []
    if isinstance(d, dict):
        for k, v in d.items():
            if k in tc.SKIP_KEYS or k in ("src", "conflict"):
                continue
            out += title_case_left(v, f"{path}.{k}" if path else str(k))
    elif isinstance(d, list):
        for v in d:
            out += title_case_left(v, path)
    elif isinstance(d, str):
        out += [(path, w) for _, w in tc.places(d)]
    return out


# "The risks are told apart.": words on where our own entries tell a thing (the owner, Dec. 29, 2026; told_apart.py)
POINTER = re.compile(r"\b(?:is|are|each) told (?:apart|separately|in (?:a |the )?parts?)\b|"
                     r"(?<!be )\btold (?:apart|separately|in (?:a |the )?parts?)(?=[.;])")


def entry_problems(series, lst, sec, e, idx=None, threads=None):
    """(level, message, rule) for one entry, as `run` holds every entry; tools/bib/patchcheck.py holds the entries a
    patch adds or edits to the same rules, by this function. The order of a section's dates is `run`'s alone."""
    idx = series.index() if idx is None else idx
    threads = lst.threads() if threads is None else threads
    eid = e.get("id", "?")
    out = []
    if e.get("conflict"):
        out.append((ERROR, "unresolved merge conflict (./bib conflicts)", "general"))
    texts = [e.get("s"), e.get("r"), e.get("n")] + store.as_list(e.get("c")) + store.as_list(e.get("c2")) + store.as_list(e.get("c3"))
    for t in texts:
        for r in markup_refs(t or ""):
            if r.startswith("w."):
                if series.works.get(r) is None:
                    out.append((ERROR, f"[[{r}]] points to no card in works/ (make the card first: works/, or ./bib works adopt)", "general"))
            elif r not in idx:
                out.append((ERROR, f"[[{r}]] points to no entry{ref_fix(r, idx)}", "general"))
        if t and t.count("*") % 2:
            out.append((WARN, "odd number of '*': an italic span is not closed", "italics"))
    for f, word in title_case_left(e):            # Bluebook 8(a): "from" in lower case inside a title
        out.append((WARN, f"{f}: {word!r} inside a title, in lower case by the Bluebook's rule 8(a) "
                          "(python3 -I tools/cites/title_case.py --write)", "title-case"))
    is_thread =lst.kind == "calendar" and eid.startswith(f"{lst.key}.thread.")
    if not is_thread and not e.get("c") and not (e.get("s") and (e.get("r") or e.get("n"))):
        out.append((ERROR, "needs a 'c' line (or, for a person, 's' with 'r' or 'n')", "general"))
    # place tags that name nothing: a State's postal code, a polity of the register (placepages.py, STYLE 8)
    from . import placepages
    for msg in placepages.tag_errors(e):
        out.append((ERROR, msg, "place-tags"))
    if lst.kind != "calendar" or is_thread:
        return out
    # place tags nothing else in the entry supports (placepages.py, STYLE 8): warnings, ok:<rule> where right
    for rule, msg in placepages.tag_findings(lst, e):
        out.append((WARN, msg, rule))
    for f in ("when", "date", "thread"):
        if not e.get(f):
            out.append((ERROR, f"calendar entry needs '{f}'", "general"))
    if e.get("s"):
        out.append((WARN, "calendar entries take no 's'; it is built from when + thread", "cal-s"))
    from . import docnumber                        # C9: a document's form and number go in the cite (docnumber.py)
    msg = docnumber.finding(e)
    if msg:
        out.append((WARN, msg, docnumber.RULE))
    from . import documents                        # what the template needs of a cited document (documents.py, STYLE 1)
    for key, what in documents.lacking(series, e):
        out.append((WARN, f"{key}: its row lacks {' and '.join(what)} (notes/guide/documents.md; put right in "
                          "sources/printed-docs/rows-fixed.tsv)", "doc-row"))
    from . import citeform                         # page ranges, day spans, "H.R. 5" (citeform.py, STYLE 2)
    if citeform.problems(e):
        out.append((WARN, "its " + " and ".join({"c": "line", "n": "note"}[f] for f, _ in citeform.problems(e))
                          + " not in the stored forms (page ranges, day spans, bill numbers, title case): "
                          "python3 -I tools/calforms.py", "cite-form"))
    if POINTER.search(e.get("c") or ""):           # the line speaks of our division of it, not of the event
        out.append((WARN, "its line says that other matters are \"told apart\": the entries under it say so already "
                          "(python3 -I tools/told_apart.py --write)", "told-apart"))
    if e.get("thread") and e["thread"] not in threads:
        out.append((ERROR, f"unknown thread {e['thread']!r} (threads live in {lst.key}/{lst.data.get('threads_section')})"
                           f"{thread_fix(lst, e['thread'])}", "general"))
    for t in e.get("also", []):
        if t not in threads:
            out.append((ERROR, f"unknown thread {t!r} in 'also'{thread_fix(lst, t)}", "general"))
    # to: the threads an address sets going (build.py, program_links), each resolving to a later entry
    for item in e.get("to") or []:
        slug, tid = (next(iter(item.items())) if isinstance(item, dict) else (item, None))
        if slug not in threads:
            out.append((ERROR, f"unknown thread {slug!r} in 'to'{thread_fix(lst, slug)}", "general"))
        elif tid is not None:
            hit = series.get(tid)
            te = hit[2] if hit else None
            if not te or slug not in [s for x in [te.get("thread")] + te.get("also", []) for s in lst.thread_line(x)]:
                out.append((ERROR, f"to: {tid} is not an entry of thread {slug!r}", "general"))
            elif str(te.get("date", "")) <= str(e.get("date", "")):
                out.append((ERROR, f"to: {tid} is not after this entry", "general"))
    if e.get("to") and not e.get("short"):
        out.append((ERROR, "an entry with 'to' needs 'short', its name for the From line ('State of the Union')", "general"))
    if e.get("when") and e.get("date") and not when_matches_date(e["when"], e["date"]):
        want = when_for_date(str(e["date"]))
        m = re.match(r"^(Jan\.|Feb\.|Mar\.|Apr\.|May|June|July|Aug\.|Sept\.|Oct\.|Nov\.|Dec\.)\s*(\d+)", e["when"])
        first = (f"{str(e['date'])[:4]}-{MONTHS[m.group(1)]:02d}-{int(m.group(2)):02d}" if m else None)
        out.append((ERROR, f"when {e['when']!r} and date {e['date']!r} disagree: when opens with date's month as the "
                           "series writes it (a year alone, with the year) and, where date has a day, that day; "
                           "a span's date is its first day"
                           + (f": when {want!r} (or {want}–… for a span)" if want else ": date is YYYY-MM-DD, YYYY-MM or YYYY")
                           + (f", or date '{first}'" if first and first != str(e["date"]) else "")
                           + "; a qualifier follows the month ('July, late') or goes in c ('Early', 'Late', 'By')", "general"))
    lo, hi = sec.extra.get("from"), sec.extra.get("to")
    d = str(e.get("date") or "")
    if lo and hi and d and not (lo[:len(d)] <= d <= hi[:len(d)]):
        out.append((ERROR, f"dated {d}, outside section {sec.id} ({lo} to {hi}){section_fix(lst, d)}", "general"))
    elif len(d) == 4 and lo and first_section(lst, d) is not sec:
        out.append((ERROR, f"dated to the year {d}: filed in the year's first section{section_fix(lst, d)}", "general"))
    # at: the intercalary day a loose date sits on (loose.py)
    for rule, msg in loose.at_findings(e):     # [loose-at-month]: before the date, silenced by ok:loose-at
        out.append((ERROR, msg, rule))
    want = loose.at_for(e) if lst.kind == "calendar" else None     # the ghost day its own `when` gives (loose.py, 3a)
    if want and not loose.at_problems(dict(e, at=want)):
        out.append((WARN, f"when {e.get('when')!r} places it on an intercalary day: at: {want} "
                          "(./bib loose-dates --apply, or merge, sets it)", "loose-at"))
    # an at its when no longer gives (a third, a season a day off): set it again, or keep a reader's own day with
    # the tag ok:loose-at (the lead's audit, Nov. 19, 2026)
    own = loose.at_for({k: v for k, v in e.items() if k != "at"}) if lst.kind == "calendar" and e.get("at") else None
    if own and str(e["at"]) != own and "ok:loose-at" not in (e.get("tags") or []):
        out.append((WARN, f"when {e.get('when')!r} gives at: {own}, not {e['at']} (set it, or keep a reader's own "
                          "day with the tag ok:loose-at)", "loose-at-differs"))
    return out

def run(series, only=None):
    out = []
    tags = {e["id"]: set(e.get("tags", [])) for l in series.lists.values() for _, e in l.entries() if "id" in e}

    def add(lvl, where, msg, rule="general"):
        if lvl == WARN and f"ok:{rule}" in tags.get(where, ()):
            return
        out.append((lvl, where, rule, msg))
    refs = Refs(series)

    # ids
    seen = {}
    for lst in series.lists.values():
        for sec, e in lst.entries():
            eid = e.get("id")
            if not eid:
                add(ERROR, f"lists/{lst.key}/{sec.file}", f"entry without id: {str(e)[:80]}")
                continue
            if not eid.startswith(lst.key + "."):
                add(ERROR, eid, f"id must start with '{lst.key}.'")
            if not re.match(r"^[a-z0-9][a-z0-9.\-]*$", eid):
                add(ERROR, eid, "id may hold only a-z, 0-9, '.', '-'")
            for k in [eid] + e.get("aliases", []):
                if k in seen and seen[k] != eid:
                    add(ERROR, eid, f"id or alias {k!r} also used by {seen[k]}")
                seen[k] = eid
    idx = series.index()

    for lst in series.lists.values():
        if only and lst.key != only:
            continue
        # page text: a paragraph with an unquoted ': ' loads as a mapping, not a string
        for where, paras in [(f"lists/{lst.key}/list.yaml", [lst.data.get("lede")] + store.as_list(lst.data.get("logic")))] + \
                [(f"lists/{lst.key}/list.yaml ({s.id})", s.logic) for s in lst.walk()]:
            for p in paras:
                if p is not None and not isinstance(p, str):
                    add(ERROR, where, f"paragraph is not plain text (quote it if it holds ': '): {str(p)[:60]}")
        threads = lst.threads()
        prev_date = {}
        for sec, e in lst.entries():
            eid = e.get("id", "?")
            for lvl, msg, rule in entry_problems(series, lst, sec, e, idx, threads):
                add(lvl, eid, msg, rule)
            if lst.kind == "calendar" and not eid.startswith(f"{lst.key}.thread."):
                d = e.get("date") or ""
                if len(d) == 10:
                    p = prev_date.get(sec.id)
                    if p and d < p:
                        add(WARN, eid, f"out of date order in {sec.file} (after {p})", "order")
                    prev_date[sec.id] = d
        if lst.kind == "calendar":
            # the first entry of a thread carries its bibliography
            first = {}
            for sec, e in lst.entries():
                if "thread" in e and e["thread"] not in first:
                    first[e["thread"]] = e
            for t, e in first.items():
                if lst.thread_parent(t):          # a subthread's first entry may point back to its parent's event
                    continue
                if (e.get("n") or "").startswith("See "):
                    add(WARN, e["id"], f"first entry of thread {t!r} only points elsewhere; it should carry the bibliography", "thread-first")
            members = {s for sec, e in lst.entries() if "thread" in e for t in [e["thread"]] + e.get("also", [])
                       for s in lst.thread_line(t)}
            for t, te in threads.items():           # an old name (`see:`) points to a thread, and no entry takes it
                if te.get("see"):
                    for to in store.as_list(te["see"]):   # one thread, or several ("Legislatures")
                        if to not in threads or threads[to].get("see"):
                            add(ERROR, f"{lst.key}.thread.{t}", f"see: {to!r} is not a thread")
                    if t in members:
                        add(ERROR, f"{lst.key}.thread.{t}", "an old name (see:) is taken as a thread by an entry")
                for to in store.as_list(te.get("see_also")):  # a statement's See also line (calsplit.py, STYLE 11)
                    if to not in threads or threads[to].get("see") or to == t:
                        add(ERROR, f"{lst.key}.thread.{t}", f"see_also: {to!r} is not another thread")
                for to in store.as_list(te.get("inherits")):  # a thread of every country's (threads.py, STYLE 11)
                    if to not in threads or threads[to].get("see") or t in lst.thread_line(to):
                        add(ERROR, f"{lst.key}.thread.{t}", f"inherits: {to!r} is not another thread")
            for t, te in threads.items():           # a subthread names a thread that exists, and not itself
                par = te.get("parent")
                if par and (par not in threads or t in lst.thread_line(par)):
                    add(ERROR, f"{lst.key}.thread.{t}", f"parent {par!r} is not a thread (or comes round to itself)")
            for t in threads:
                if t not in members and not threads[t].get("see") and not threads[t].get("inherits"):
                    add(WARN, f"{lst.key}.thread.{t}", "thread has no entries", "thread-empty")
            # a thread with more than THREAD_SIZE entries of its own (`thread:` it, not its subthreads') in one part
            # of the calendar (a `split:` part, a year's page): a prompt to split it, never a rule (volume.md, section 2)
            from . import calsplit
            if calsplit.cfg(lst):
                own = {}
                for sec, e in lst.entries():
                    if e.get("thread") and e.get("date"):
                        k = (e["thread"], calsplit.half_of_date(lst, loose.place_iso(e)))
                        own[k] = own.get(k, 0) + 1
                for (t, half), n in sorted(own.items(), key=lambda x: (x[0][0], x[0][1] or 0)):
                    if n > THREAD_SIZE and half and "ok:thread-size" not in (threads.get(t, {}).get("tags") or []):
                        add(WARN, f"{lst.key}.thread.{t}",
                            f"{n} entries of its own in {calsplit.page_key(lst, half)} (over {THREAD_SIZE}): split it into subthreads?",
                            "thread-size")

    # section references that point nowhere, and works cited under the wrong section
    from .build import Linker, names_line, names_tokens
    linker = Linker(series)

    # a Names page that shows a namesake's entries (tools/bib/lives.py, joined_problems; the owner, Dec. 9, 2026)
    if not only:
        from . import lives as _lives
        for where, msg in _lives.joined_problems(series, linker):
            add(WARN, where, msg, _lives.JOINED)

    # the calendar's 'Names:' lines: names alone, each settled by the entry's name: tags and the name index
    for lst in series.lists.values():
        if lst.kind != "calendar" or only and lst.key != only:
            continue
        for sec, e in lst.entries():
            parts = names_line(plain(e.get("n") or ""))
            if not parts:
                continue
            body = parts[1]
            if "(" in body:
                add(WARN, e["id"], "a 'Names:' line writes no list or section: the name alone", "names-section")
            ntags = {str(t)[5:] for t in e.get("tags") or [] if str(t).startswith("name:")}
            toks = [t for t, _ in names_tokens(body)]
            for t, h in zip(toks, linker.names_resolved(toks, ntags)):
                if not h and linker._named_hits(t):
                    add(WARN, e["id"], f"'Names: {t}' fits several persons: tag the one meant (name:<key>)",
                        "names-ambiguous")
                elif not h:
                    add(WARN, e["id"], f"'Names: {t}' fits no person with a name entry", "names-unknown")
    for lst in series.lists.values():
        if only and lst.key != only:
            continue
        for sec, e in lst.entries():
            for t in [e.get("n")] + store.as_list(e.get("c")) + store.as_list(e.get("c2")) + store.as_list(e.get("c3")):
                if not t:
                    continue
                txt = plain(t)
                for a, b, key, code in refs.scan(txt, lst.key):
                    if code and not refs.section_for(key, code):
                        add(WARN, e["id"], f"{txt[a:b]!r}: no such section", "section-ref")
                for m in ITAL_RE.finditer(t):
                    tail = t[m.end():m.end() + 200]
                    for a, b, key, code in refs.scan(plain(tail), lst.key):
                        if re.search(r"\*|;|[a-z]\.\s", plain(tail)[:a]):
                            break
                        if not code or not refs.section_for(key, code):
                            break
                        cited = refs.section_for(key, code)
                        if linker.find_title(m.group(1), key, code) is not None:
                            break
                        # not in the cited section: is it elsewhere in the series?
                        where = []
                        for k2 in series.lists:
                            x = linker.find_title(m.group(1), k2, None)
                            if x:
                                l2, s2, _ = series.get(x["id"])
                                where.append(f"{l2.abbr} {s2.code}")
                        if where:
                            add(WARN, e["id"], f"*{m.group(1)}* cited as {plain(tail)[a:b]} but found in {', '.join(where[:3])}", "cited-section")
                        break

    # the place and the gazetteer (tools/bib/places.py)
    from . import places as _places
    for where, msg in _places.problems(series):
        add(ERROR, where, msg, "place")
    # the day's order and the time of day (tools/bib/dayorder.py)
    from . import dayorder
    for where, msg in dayorder.problems(series):
        add(ERROR, where, msg, "day-order")
    # subentries: one event, several matters (tools/bib/subentries.py)
    from . import subentries
    for where, msg in subentries.problems(series):
        add(ERROR, where, msg, "subentry")
    # perhaps: two entries that may tell one unit (tools/bib/perhaps.py, STYLE 3)
    from . import perhaps
    for where, msg in perhaps.problems(series):
        add(ERROR, where, msg, "perhaps")
    # the works catalogue (works/*.yaml)
    from . import works
    for level, where, msg in works.problems(series):
        add(ERROR if level == "error" else WARN, where, msg, "works")
    for cid, card in series.works.cards.items():      # a card's title, as an entry's (title_case_left)
        for f, word in title_case_left(card):
            add(WARN, cid, f"works/{series.works.file_of.get(cid)}: {f}: {word!r} inside a title, in lower case by "
                "the Bluebook's rule 8(a) (python3 -I tools/cites/title_case.py --write)", "title-case")
    # economic indicators (indicators/*.yaml)
    from . import indicators
    for where, msg in indicators.problems():
        add(ERROR, f"indicators/{where}.yaml", msg, "indicators")
    # the war's rows (indicators/war-*.yaml) and the dead by home State (sources/war-dead-states.yaml)
    from . import war, wardead
    for where, msg in war.problems():
        add(ERROR, f"indicators/{where}.yaml", msg, "war")
    for where, msg in wardead.problems(series):
        add(ERROR, where, msg, "war")
    from . import warair
    for where, msg in warair.problems():
        add(ERROR, f"indicators/{where}.yaml", msg, "war-air")
    # the war table and Armed Forces Day, under their days (tools/bib/wartable.py, dayblocks.py)
    from . import wartable
    for level, where, msg in wartable.problems(series):
        add(ERROR if level == "error" else WARN, where, msg, "war-table")
    # the world's oil a year and the posted prices (sources/oil-world.yaml; tools/bib/oilworld.py)
    from . import oilworld
    for where, msg in oilworld.problems(series):
        add(ERROR, where, msg, "oilworld")
    # a Congress's maps and rosters, printed at the entry tagged congress:<NN> (congress.py): one entry a Congress
    # (Dec. 24, 2026: 32 entries of January 1961 so tagged made a page of 62 MB)
    from . import congress
    for cid, tag, first in congress.tagged_twice(series):
        add(ERROR, cid, f"tagged {tag}, as {first} is: the tag prints that Congress's whole roster at the entry, so one "
                        "entry has it", "congress-tag")
    # the Members' religion (congress/religion-<year>.yaml; tools/bib/religion.py)
    from . import religion
    for where, msg in religion.problems(series):
        add(ERROR, where, msg, "religion")
    # CQ's scores of the Members (congress/scores/; tools/bib/scores.py)
    from . import scores
    for where, msg in scores.problems(series):
        add(ERROR, where, msg, "scores")
    # CQ's legislative box scores (congress/boxscores/; tools/bib/boxscores.py)
    from . import boxscores
    for where, msg in boxscores.problems(series):
        add(ERROR, where, msg, "boxscore")
    from . import oil
    for where, msg in oil.problems(indicators.load()):
        add(ERROR, f"indicators/{where}.yaml", msg, "indicators")
    # money, the foreign accounts, the debt's terms (indicators/<id>.yaml; tools/bib/finance.py)
    from . import finance
    for where, msg in finance.problems(indicators.load()):
        add(ERROR, f"indicators/{where}.yaml", msg, "indicators")
    # the thread statements, written once: spans, years, the conversion's progress (tools/bib/statements.py)
    from . import statements
    for level, where, msg in statements.problems(series):
        add(ERROR if level == "error" else WARN, where, msg, "statements")
    # the indicators' master statement and the calendar's servants (indicators/concepts.yaml; tools/bib/concepts.py)
    from . import concepts
    for level, where, msg in concepts.problems(series):
        add(ERROR if level == "error" else WARN, where, msg, "indicator-servant")
    # election returns (elections/*.yaml)
    from . import elections
    for where, msg in elections.problems():
        add(ERROR, where, msg, "elections")
    # the presidential vote by district and the districts' PVI (elections/readings/districts/; tools/bib/pvi.py)
    from . import pvi
    for level, where, msg in pvi.problems(series):
        add(ERROR if level == "error" else WARN, where, msg, "pvi")
    # Jacobson's district file against the series' returns (sources/jacobson/; tools/elections/jacobson.py)
    import importlib.util as _ilu
    _sp = _ilu.spec_from_file_location("_jacobson", os.path.join(TOOLS, "elections", "jacobson.py"))
    _jac = _ilu.module_from_spec(_sp)
    _sp.loader.exec_module(_jac)
    for level, where, msg in _jac.problems():
        add(ERROR if level == "error" else WARN, where, msg, "jacobson")
    # special elections and party switches (congress/specials.yaml, congress/switches.yaml)
    from . import specials
    for where, msg in specials.problems(series):
        add(ERROR, where, msg, "specials")
    # presidential primaries (elections/pres-primaries.yaml)
    from . import primaries
    for where, msg in primaries.problems(series):
        add(ERROR, where, msg, "primaries")
    # the national conventions (elections/conventions.yaml)
    from . import conventions
    for where, msg in conventions.problems(series):
        add(ERROR, where, msg, "conventions")
    # the general elections for governor (elections/governors.yaml)
    from . import governors
    for where, msg in governors.problems(series):
        add(ERROR, where, msg, "governors")
    # the State legislatures by session (elections/legislatures.yaml)
    from . import legislatures
    for where, msg in legislatures.problems(series):
        add(ERROR, where, msg, "legislatures")
    # the States' finances by fiscal year (statefin/states.yaml)
    from . import statefin
    for where, msg in statefin.problems(series):
        add(ERROR, where, msg, "statefin")
    # the federal budgets and the debt limit (budgets/; tools/bib/budgets.py)
    from . import budgets
    for where, msg in budgets.problems(series):
        add(ERROR, where, msg, "budgets")
    # the armed forces a year (forces/; tools/bib/forces.py)
    from . import forces
    for where, msg in forces.problems(series):
        add(ERROR, where, msg, "forces")
    # the bills' courses (congress/bills.yaml; tools/bib/bills.py)
    from . import bills
    for where, msg in bills.problems(series):
        add(ERROR, where, msg, "bills")
    # each session's appropriation bills (congress/appropriations.yaml; tools/bib/appropriations.py)
    from . import appropriations
    for where, msg in appropriations.problems(series):
        add(ERROR, where, msg, "appropriations")
    # the tables and maps the contents list (tools/bib/contents.py)
    from . import contents
    for where, msg in contents.problems(series):
        add(WARN, where, msg, "contents")
    # titles: title case and en dashes in spans of years (tools/bib/titles.py)
    from . import titles
    for where, msg in titles.problems(series):
        add(WARN, where, msg, "titles")
    # election results in the calendar's text, in one form (tools/bib/resultform.py)
    from . import resultform
    for where, msg in resultform.problems(series):
        add(WARN, where, msg, "result-form")
    # the calendar's places in Indochina (place: and province: tags; sources/vn-provinces-1966)
    from . import vnmap
    for where, msg in vnmap.problems(series):
        add(ERROR, where, msg, "places")
    # the map of China's files, and the gazetteer's places in China it does not hold yet (sources/china)
    from . import cnmap
    for where, msg in cnmap.problems(series):
        add(ERROR, where, msg, "places")
    for where, msg in cnmap.warnings(series):
        add(WARN, where, msg, "places")
    # races settled by hand for the lives (sources/race-matches.yaml)
    from . import lives
    for where, msg in lives.problems(series):
        add(ERROR, where, msg, "lives")
    # the names table: characters only for true CJK names; a line writes the series' form of a person it tags
    # (tools/bib/nameforms.py, STYLE 4; sources/name-table.tsv; the owner, Dec. 16, 2026)
    if not only:
        from . import nameforms
        for where, msg in nameforms.problems(series):
            add(ERROR, where, msg, nameforms.RULE)
    # a person the calendar's `c` names without his name: tag (tools/bib/nametags.py; the owner, Nov. 21, 2026)
    if not only or series.lists.get(only) is not None and series.lists[only].kind == "calendar":
        from . import nametags
        for where, msg in nametags.problems(series):
            add(WARN, where, msg, nametags.RULE)
    # "As X has it:" / "As X reports it:" only on a paper's report (tools/bib/standing.py, STYLE 3; the owner, Nov. 21, 2026)
    if not only or series.lists.get(only) is not None and series.lists[only].kind == "calendar":
        from . import standing
        for where, msg in standing.problems(series):
            add(WARN, where, msg, standing.RULE)
    # the register of State election sources (sources/states.yaml)
    from . import sources
    for where, msg in sources.problems():
        add(ERROR, where, msg, "sources")
    for where, msg in sources.warnings():         # the listings made from the registers (notes/state-*.md)
        add(WARN, where, msg, "state-sources")
    # the register of the States' laws and constitutions (sources/state-law.yaml; tools/bib/state_law.py)
    from . import state_law
    for where, msg in state_law.problems():
        add(ERROR, where, msg, "state-law")
    # the polls' hours and daylight time (sources/poll-hours.yaml, sources/daylight-time.yaml; tools/bib/pollhours.py)
    from . import pollhours
    for where, msg in pollhours.problems():
        add(ERROR, where, msg, "poll-hours")
    # the witnesses: what each claim rests on, to its roots (sources/witnesses/; tools/bib/witnesses.py)
    from . import witnesses
    werrs, wwarns = witnesses.problems(series)
    for where, msg in werrs:
        add(ERROR, where, msg, "witnesses")
    for where, msg in wwarns:
        add(WARN, where, msg, "witnesses")
    # each calendar entry's claims and the sources for each (src; tools/bib/claims.py)
    from . import claims
    errs, warns = claims.problems(series)
    for where, msg in errs:
        add(ERROR, where, msg, "claims")
    for where, msg in warns:
        add(WARN, where, msg, "claims")
    # substance left in the note: what an entry's citations hold that its line lacks (tools/bib/notesub.py; R33a)
    from . import notesub
    for where, msg in notesub.problems(series):
        add(WARN, where, msg, "note-substance")
    # a calendar line's cuts: the stored numbers of its parts (tools/bib/cuts.py, STYLE 1-3)
    from . import cuts
    for _, e in claims.calendar(series):
        ks = e.get("cuts")
        if ks is not None and not (isinstance(ks, list) and all(isinstance(x, (list, tuple)) and len(x) == 2 for x in ks)):
            add(ERROR, e["id"], "cuts: not a field to write; a cut is a mark in the line, {3}", "cuts")
        elif ks or "{" in e["c"] or "}" in e["c"]:
            for msg in cuts.problems(e["c"], ks or []):
                add(ERROR, e["id"], f"cuts: {msg}", "cuts")
        cf = e.get("cut_from")
        if cf is not None and (not isinstance(cf, dict) or not e.get("cuts") or
                               any(not re.fullmatch(r"\d+", str(k)) or not re.fullmatch(r"\d+", str(v)) for k, v in cf.items())):
            add(ERROR, e["id"], "cut_from: {new number: the number it was cut from}, on a line with cuts", "cuts")
    # each claim's visibility: whose record, who knew, from when (sources/provenance.yaml, sources/polities.yaml;
    # tools/bib/vis.py): warnings only, never an error, so the site still deploys (the spec, §9.1)
    from . import vis
    for where, msg in vis.problems(series):
        add(WARN, where, msg, "vis")
    # the Executive Branch (executive/*.yaml)
    from . import executive
    for where, msg in executive.problems(series):
        add(ERROR, where, msg, "executive")
    from . import votes                  # the Senate's roll calls on nominations (sources/vote-matches.yaml)
    for where, msg in votes.problems(series):
        add(ERROR, where, msg, "votes")
    from . import executive_sources
    un = executive_sources.unlinked(executive.load())
    if un:
        add(WARN, "executive/", f"{len(un)} holder sources not linked; ./bib executive sources lists them",
            "executive-sources")
    # the day's executive documents (daybook/*.yaml)
    from . import daybook
    for where, msg in daybook.problems():
        add(ERROR, "daybook/", f"{where}: {msg}", "daybook")
    from . import ebooks                 # the FRUS text extract the ebooks are bound from (sources/frus-text/)
    errs, warns = ebooks.problems()
    for where, msg in errs:
        add(ERROR, where, msg, "ebooks")
    for where, msg in warns:
        add(WARN, where, msg, "ebooks")
    from . import ppp                    # the Public Papers' texts and matches (sources/ppp-text/, ppp-matches.json)
    errs, warns = ppp.problems()
    for where, msg in errs:
        add(ERROR, where, msg, "ppp")
    for where, msg in warns:
        add(WARN, where, msg, "ppp")
    for where, msg in ppp.app_problems():  # a Papers link's item, for its APP document (ppp.py, STYLE 5)
        add(WARN, where, msg, "ppp-app")
    # the President's Daily Diary (daybook/diary.yaml, tools/daybook/make_daily_diary.py; tools/bib/diary.py)
    from . import diary
    for where, msg in diary.problems(series):
        add(ERROR, where, msg, "diary")
    # the opinions of the Attorney General and OLC (daybook/opinions.yaml; tools/bib/opinions.py)
    from . import opinions
    for level, where, msg in opinions.problems(series):
        add(ERROR if level == "error" else WARN, where, msg, "opinions")
    # the Bulletin's items (daybook/bulletin/, tools/daybook/make_bulletin.py)
    from . import bulletin
    for where, msg in bulletin.problems():
        add(ERROR, "daybook/bulletin/", f"{where}: {msg}", "bulletin")
    # the committees' meetings (daybook/committees/, tools/daybook/make_committees.py)
    from . import committees
    for where, msg in committees.problems():
        add(ERROR, "daybook/committees/", f"{where}: {msg}", "committees")
    # the printed nomination hearings (sources/nomination-hearings.yaml; tools/bib/hearings.py)
    from . import hearings
    for level, where, msg in hearings.problems(series):
        add(ERROR if level == "error" else WARN, where, msg, "hearings")
    # the leaders and the standing committees at each Congress (congress/committees.yaml, tools/bib/committee_rosters.py)
    from . import committee_rosters
    for level, msg in committee_rosters.problems(series):
        add(ERROR if level == "error" else WARN, "congress/committees.yaml", msg, "committee-rosters")
    # the select, special and joint committees and the subcommittees (tools/bib/committee_more.py)
    from . import committee_more
    for level, msg in committee_more.problems(series):
        add(ERROR if level == "error" else WARN, "congress/committees-cdir.yaml", msg, "committee-more")
    # the calendar's threads in alphabetical order of their names (THREAD_SORT_AS: a name sorted under another word)
    for lst in series.lists.values():
        if lst.kind != "calendar":
            continue
        from .build import thread_name
        names = [thread_name(lst, s) for s in lst.threads()]
        keys = [thread_key(lst, s) for s in lst.threads()]
        if keys != sorted(keys):
            bad = next(n for n, k, w in zip(names, keys, sorted(keys)) if k != w)
            add(WARN, f"lists/{lst.key}/th.yaml", f"threads out of alphabetical order at {bad!r}", "thread-order")
    # Vietnamese names with their diacritics, but where a quotation, a title or a byline prints none
    for where, bare in plain_vietnamese(series):
        add(WARN, where, f"{bare!r} without its diacritics (sources/name-forms.yaml, VIET_PLACES)", "diacritics")
    # the hand-kept files keep the keyboard's quotation marks; the build curls them (smart.py)
    for path, n in curly_files():
        add(WARN, path, f"{n} curly quotation mark{'s' if n > 1 else ''}; write ' and \" (the build curls them)",
            "straight-quotes")
    # ranges with an en dash, not a hyphen (the owner, Nov. 5, 2026; tools/works/endash.py fixes them)
    import importlib.util as _ilu
    _sp = _ilu.spec_from_file_location("endash", os.path.join(TOOLS, "works", "endash.py"))
    _ed = _ilu.module_from_spec(_sp); _sp.loader.exec_module(_ed)
    for lst in series.lists.values():
        for sec in lst.walk():
            k = sum(_ed.fix_text(str(e.get(f) or ""))[1] for e in sec.entries for f in ("c", "n", "r"))
            if k:
                add(WARN, f"lists/{lst.key}/{sec.file}", f"{k} range{'s' if k > 1 else ''} with a hyphen; an en dash "
                    "(python3 -I tools/works/endash.py FILE)", "en-dash")
    # the Chinese periodicals' items in the long form of L7 (tools/bib/zhcite.py, STYLE 4; tools/works/zh_cites.py)
    from . import zhcite
    for level, where, msg in zhcite.problems(series):
        add(ERROR if level == "error" else WARN, where, msg + " (notes/cjk/zh-cites-for-reader.tsv)"
            if level == "warn" else msg + " (python3 tools/works/zh_cites.py --write)", "zh-cite")
    for cid, name in zhcite.card_problems(series):
        add(WARN, cid, f"{name!r}: a corporate author in another language takes its English in square brackets "
            "(L2; notes/cjk/corporate-authors-for-reader.tsv)", "zh-cite")
    for cid, msg in zhcite.script_card_problems(series):     # a card in another script short of its parts (STYLE 6)
        add(WARN, cid, msg, "script-card")
    from . import cyrillic                                   # Russian and the other Cyrillic languages (L9 to L11)
    for cid, msg in cyrillic.card_problems(series):
        add(WARN, cid, msg, "script-card")
    for eid, msg in cyrillic.line_problems(series):
        add(WARN, eid, msg, "cyrillic-form")
    # a reading's Passed over lists every dated event a row (CLAUDE.md, "Military matters": the owner, Oct. 30, 2026)
    for path in sorted(glob.glob(os.path.join(store.ROOT, "notes", "book-checks", "*.md"))):
        text = open(path, encoding="utf-8").read()
        if BLANKET.search(text):
            add(WARN, os.path.relpath(path, store.ROOT), "a blanket exclusion (\"minor throughout\", \"not listed event "
                "by event\"): each dated event not entered is its own row in Passed over", "passed-over")
    return out


BLANKET = re.compile(r"(minor|passed over)[^.\n]{0,40}\bthroughout\b|not listed event by event", re.I)


THREAD_SORT_AS = {"War on poverty": "poverty", "Bobby Baker": "Baker", "Robert Kennedy": "Kennedy",
                  "John Kennedy": "Kennedy, John"}


def thread_key(lst, slug):
    """A thread's place in th.yaml: its hidden `sort:` where it has one ("1960 elections" sorts as "Elections of
    1960", "Special elections" as "Elections, special"); a subthread under its parent's key; else its name's."""
    e = lst.threads()[slug]
    if e.get("sort"):
        return e["sort"].lower()
    if e.get("parent") in lst.threads():
        return thread_key(lst, e["parent"]) + ": " + (e.get("s") or "").lower()
    from .build import thread_name
    return thread_sort_key(thread_name(lst, slug))


def thread_sort_key(name):
    """A thread's sort key; a subthread ("Robert Kennedy: Around the world") sorts under its parent's."""
    head, sep, rest = name.partition(": ")
    return (THREAD_SORT_AS.get(name) or THREAD_SORT_AS.get(head, head) + sep + rest).lower()

HAND = ["lists/**/*.yaml", "executive/*.yaml", "daybook/abstracts.yaml", "elections/facts.yaml",
        "elections/pres-primaries.yaml", "elections/conventions.yaml", "elections/renominations.yaml", "elections/primaries.yaml", "elections/cq.yaml", "elections/term-limits.yaml",
        "elections/readings/*.yaml", "congress/specials-state.yaml", "congress/specials-cq.yaml",
        "congress/switches.yaml", "sources/gallup-approval.yaml", "sources/states.yaml",
        "sources/executive-sources.yaml"]


# Places in Vietnam the series writes with their diacritics; the English names stay (Saigon, Hanoi, Haiphong, Cholon,
# Dalat, Vietnam, Tonkin, the Mekong, the Ho Chi Minh Trail). Persons: the keys of sources/name-forms.yaml.
VIET_PLACES = ["Ấp Bắc", "Bến Cát", "Biên Hòa", "Bình Dương", "Bình Giã", "Cẩm Nê", "Chánh Hòa", "Chấp Lễ", "Đà Nẵng",
               "Đồng Hới", "Hòn Mê", "Hòn Ngư", "Huế", "Qui Nhơn", "An Khê", "Quảng Khê", "Vạn Tường", "Vũng Tàu",
               "Xóm Bàng", "Điện Biên Phủ", "Mỹ Lai", "Bến Tre", "Nam Định", "Định Tường", "Trảng Bàng", "An Hòa",
               "Tây Ninh", "Đồng Xoài", "Bình Định", "Quảng Ngãi", "Quảng Trị", "Kon Tum", "Ban Mê Thuột"]
VIET = set("ăâđêôơưĂÂĐÊÔƠƯạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ")


def plain_vietnamese(series):
    """(id, plain form) for each Vietnamese name the series' own prose writes without its diacritics (the calendar, the
    notes and roles of every list, the subject lines of persons), outside
    a quotation, an italic title, a link, and the byline of a work whose title has none (Ky, *Twenty Years*)."""
    import os
    forms = store.load_yaml(os.path.join(store.ROOT, "sources", "name-forms.yaml")) or {}
    marked = [k for k in forms if any(c in VIET for c in k)] + VIET_PLACES
    plain = {}
    for k in marked:
        p = store.fold(k)
        if p == k.lower():                          # a name with no marks to lose (Kon Tum)
            continue
        plain.setdefault(p, k)
        w, pw = k.split()[-1], p.split()[-1]
        titled = [f for f in forms.get(k) or [] if "," not in f and store.fold(f).split()[-1:] == [pw]
                  and not set(store.fold(f).split()[:-1]) & set(p.split())]
        if store.fold(w) != w.lower() and titled:
            plain.setdefault(pw, w)                 # the name he went by, as a title form gives it: President Diem
    rx = re.compile(r"(?<![\w-])(" + "|".join(sorted((re.escape(" ".join(w.capitalize() for w in p.split()))
                                                       for p in plain), key=len, reverse=True)) + r")(?![\w-])")
    prot = re.compile(r"\*[^*]+\*|\"[^\"]*\"|\[[^\]]*\]\([^)]*\)|https?://\S+"
                      # a document's title as the Public Papers print it, before its cite (tools/ppp/relink.py)
                      r"|(?:^|(?<=; )|(?<=\. ))[^;]{0,400}?, \[\d{4}(?:–\d\d)? Pub\. Papers [^\]]*\]\([^)]*\)")
    byline = re.compile(r"(?:\s*(?:&|and)\s*[^,;*()\[\]]{2,60}?)?(?: et al\.)?, \*([^*]+)\*")
    out = []
    for lst in series.lists.values():
        for sec, e in lst.entries():
            people = refs_people(sec)
            for f in ("c", "c2", "c3", "n", "r", "s"):
                if f in ("c", "c2", "c3") and lst.kind != "calendar" or f == "s" and not people:
                    continue                # a citation: its bylines and titles as printed
                for text in store.as_list(e.get(f)):
                    if not isinstance(text, str):
                        continue
                    spans = [m.span() for m in prot.finditer(text)]
                    for m in rx.finditer(text):
                        if any(a <= m.start() < b for a, b in spans):
                            continue
                        if m.group(1) == "Ky" and text[m.end():m.end() + 1] == ".":
                            continue                # Kentucky
                        b = byline.match(text, m.end())
                        if b and not any(c in VIET for c in b.group(1)):
                            continue
                        out.append((e["id"], m.group(1)))
    return out


def refs_people(sec):
    """Part III, or a section of memoirs and biographies, whose subject lines are persons."""
    from .refs import Refs
    return Refs.is_people_section(sec)


def curly_files():
    """The hand-kept files that hold a curly quotation mark (‘ ’ “ ”), with the count. Matching files (name-forms,
    frus-joins, app-matches and the like) keep the forms the sources print and are not among them."""
    import glob
    import os
    out = []
    for pat in HAND:
        for p in sorted(glob.glob(os.path.join(store.ROOT, pat), recursive=True)):
            t = open(p, encoding="utf-8").read()
            n = sum(t.count(c) for c in "\u2018\u2019\u201c\u201d")
            if n:
                out.append((os.path.relpath(p, store.ROOT), n))
    return out


def report(problems, limit=None):
    errs = [p for p in problems if p[0] == ERROR]
    warns = [p for p in problems if p[0] == WARN]
    lines = []
    for lvl, where, rule, msg in (errs + warns)[: limit or None]:
        lines.append(f"{lvl:5}  {where}: {msg}" + (f"  [{rule}]" if lvl == WARN else ""))
    lines.append(f"{len(errs)} errors, {len(warns)} warnings")
    return "\n".join(lines), len(errs)
