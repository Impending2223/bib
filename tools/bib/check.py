"""Consistency checks. Errors stop a build; warnings are things to look at.

Each problem is (level, where, rule, message), where `where` is an entry id or a
file. A warning that is deliberate can be silenced on its entry with the tag
`ok:<rule>`, e.g. `tags: [ok:thread-first]`.
"""
import functools
import glob
import os
import re

from . import loose, markup, store
from .markup import refs as markup_refs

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
                     r"(?<!be )\btold (?:apart|separately|in (?:a |the )?parts?)(?=[.;])|"
                     # "The letter apart.", "Parts: the terms; the close.", "Those present.", "with his answer, in a part."
                     r"(?:^|(?<=[.;!?”\"}]) )(?:(?:The|Its|His|Her|Their|Other)\b(?![^.;:]*\b(?:far|poles|yards|miles|fall\w*|fell|"
                     r"gr[eo]w\w*|drift\w*|c[ao]m\w+|sta(?:y|nd)\w*|keeps?|kept|pull\w*|t[eo]r[en]\w*)\b)[^.;:]{2,90}?,? apart\.|Parts: |"
                     r"Those present\.|[^.;:]{2,100}(?:, in a part|set out in the parts|\b(?:is|are) in (?:a|the|its|their) "
                     r"(?:own )?(?:parts?|entry|entries))[.;])|"
                     # "Told apart: cotton; wheat.", "In parts: the terms.", "(in part: the reply)", "The parts give the rest."
                     # (the owner, Dec. 31, 2026); "says, in part: ..." before words quoted is no pointer
                     r"\b[Tt]old apart\b|\b[Tt]old (?:separately|in (?:a |the )?parts?):|\b[Ii]n parts: |(?:(?<=[.!?”\"}]) |^)In part: |"
                     r"\(in part: |\b[Tt]he parts give\b")


def text_findings(lst, e):
    """What entry_problems reads in the entry alone, its words and tags, the dear part (sheets.py keeps it): (the short
    words left capitalized in its titles, its place tags that name nothing; for a dated entry, those nothing in it
    supports, docnumber's finding, and the fields not in citeform's stored forms). None where there is nothing, as
    mostly."""
    from . import citeform, docnumber, placepages
    dated = lst.kind == "calendar" and not e.get("id", "?").startswith(f"{lst.key}.thread.")
    got = (title_case_left(e), placepages.tag_errors(e), placepages.tag_findings(lst, e) if dated else [],
           docnumber.finding(e) if dated else None, [f for f, _ in citeform.problems(e)] if dated else [])
    return got if any(got) else None


def entry_problems(series, lst, sec, e, idx=None, threads=None, text=False):
    """(level, message, rule) for one entry, as `run` holds every entry; tools/bib/patchcheck.py holds the entries a
    patch adds or edits to the same rules, by this function. The order of a section's dates is `run`'s alone. text:
    text_findings(lst, e), where the caller has it."""
    idx = series.index() if idx is None else idx
    threads = lst.threads() if threads is None else threads
    eid = e.get("id", "?")
    titled, tag_errs, tag_finds, number, unformed = (text_findings(lst, e) if text is False else text) or \
        ([], [], [], None, [])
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
    for f, word in titled:                        # Bluebook 8(a): "from" in lower case inside a title
        out.append((WARN, f"{f}: {word!r} inside a title, in lower case by the Bluebook's rule 8(a) "
                          "(python3 -I tools/cites/title_case.py --write)", "title-case"))
    is_thread =lst.kind == "calendar" and eid.startswith(f"{lst.key}.thread.")
    if not is_thread and not e.get("c") and not (e.get("s") and (e.get("r") or e.get("n"))):
        out.append((ERROR, "needs a 'c' line (or, for a person, 's' with 'r' or 'n')", "general"))
    # place tags that name nothing: a State's postal code, a polity of the register (placepages.py, STYLE 8)
    for msg in tag_errs:
        out.append((ERROR, msg, "place-tags"))
    if lst.kind != "calendar" or is_thread:
        return out
    # place tags nothing else in the entry supports (placepages.py, STYLE 8): warnings, ok:<rule> where right
    for rule, msg in tag_finds:
        out.append((WARN, msg, rule))
    for f in ("when", "date", "thread"):
        if not e.get(f):
            out.append((ERROR, f"calendar entry needs '{f}'", "general"))
    if e.get("s"):
        out.append((WARN, "calendar entries take no 's'; it is built from when + thread", "cal-s"))
    from . import docnumber                        # C9: a document's form and number go in the cite (docnumber.py)
    if number:
        out.append((WARN, number, docnumber.RULE))
    from . import documents                        # what the template needs of a cited document (documents.py, STYLE 1)
    for key, what in documents.lacking(series, e):
        out.append((WARN, f"{key}: its row lacks {' and '.join(what)} (notes/guide/documents.md; put right in "
                          "sources/printed-docs/rows-fixed.tsv)", "doc-row"))
    if unformed:                                   # page ranges, day spans, "H.R. 5" (citeform.py, STYLE 2)
        out.append((WARN, "its " + " and ".join({"c": "line", "n": "note"}[f] for f in unformed)
                          + " not in the stored forms (page ranges, day spans, bill numbers, title case): "
                          "python3 -I tools/calforms.py", "cite-form"))
    if POINTER.search(e.get("c") or ""):           # the line speaks of our division of it, not of the event
        out.append((WARN, "its line says that other matters are \"told apart\": the entries under it say so already; name "
                          "the matters in a plain sentence (where a source sets two things apart: \"distinguished\")", "told-apart"))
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

def run(series, only=None, context=None):
    """Every problem, (level, where, rule, message), in the steps' order (steps()), whatever process found it and
    whether read now or kept. The list files' sheets (sheets.py) are read or made, and the steps that need none of them
    run, over the machine's processors (par.py); then the steps that read the whole calendar. context:
    runstate.context(), taken before the series was read: without it nothing is kept between runs."""
    tags = {e["id"]: set(e.get("tags", [])) for l in series.lists.values() for _, e in l.entries() if "id" in e}
    todo = steps(series, only)
    got = {}
    shown = markup.WORKS                       # a card's short form, made once for the whole check: nothing changes here
    markup.WORKS = shown and functools.lru_cache(maxsize=None)(shown)
    try:
        for names, probs in Work(series, only, context).all(todo):
            got.update(zip(names, probs))
    finally:
        markup.WORKS = shown
    out = []
    for name, _, _ in todo:
        for lvl, where, rule, msg in got[name]:
            if not (lvl == WARN and f"ok:{rule}" in tags.get(where, ())):
                out.append((lvl, where, rule, msg))
    return out


class Work:
    """One check's work, shared out: all() gives ([names of steps], [their problems]) as they are done."""

    def __init__(self, series, only, context):
        from . import lives, nametags, runstate, sheets, vis, witnesses
        from .build import Linker
        self.series, self.only, self.context = series, only, context
        self.around = sheets.surroundings(series, context)
        if self.around and runstate.context() != context:       # a file changed while the series was read (sheets, 3)
            self.around = None
        if self.around:
            lives.KEPT = sheets.People(self.around)
        self.files = [(lst, sec) for lst in series.lists.values() for sec in lst.walk() if sec.entries]
        self.with_vis = vis._cache.get("ec_keep") is not series
        # made here, before the workers start, so that each has them (par.py, STYLE 1)
        self.idx = series.index()
        self.linker = Linker(series)
        self.linker._tag_names(), self.linker._named_index()
        nametags.table(series), lives.named_as(series)
        vis.registry(), vis.polities(), witnesses.register(series)

    def all(self, todo):
        from . import par
        alone, after = {}, {}
        for name, group, fn in todo:
            (after if group == LAST else alone).setdefault(group, []).append((name, fn))
        jobs = [("steps", alone[g]) for g in sorted(alone, key=lambda g: FIRST.index(g) if g in FIRST else len(FIRST))]
        n = len(jobs)
        order = sorted(range(len(self.files)), key=lambda i: -len(self.files[i][1].entries))     # the long ones first
        jobs += [("file", i) for i in order]
        self.sheets = [None] * len(self.files)
        for k, got in enumerate(joined(par.each(apart(self.job), jobs, renew=None))):
            if k < n:
                yield [name for name, _ in jobs[k][1]], got
            else:
                self.sheets[jobs[k][1]] = got
        self.wide()
        for name, fn in after.get(LAST, []):
            yield [name], [list(fn(self))]

    def job(self, job):
        kind, x = job
        if kind == "steps":
            return [list(fn(self)) for _, fn in x]
        return self.file(*self.files[x])

    def file(self, lst, sec):
        """A list file's sheets, kept or made, and its entries held to the rules (entry_problems)."""
        from . import sheets
        out = {}
        for kind in ("text", "vis") if lst.kind == "calendar" and self.with_vis else ("text",):
            k = sheets.key(self.around, lst, sec)
            got = sheets.kept(lst, sec, kind, k)
            if got is None:
                got = sheets.vis_sheet(self.series, lst, sec) if kind == "vis" else \
                    sheets.text_sheet(self.series, self.linker, lst, sec)
                if not isinstance(got, str):           # (an error of the visibility pass is not kept)
                    sheets.keep(lst, sec, kind, k, got)
            out[kind] = got
        words = out["text"].pop("words")
        out["problems"] = [] if self.only and lst.key != self.only else self.entries(lst, sec, words)
        return out

    def entries(self, lst, sec, words):
        out, prev, threads = [], None, lst.threads()
        for e, text in zip(sec.entries, words):
            eid = e.get("id", "?")
            out += [(lvl, eid, rule, msg) for lvl, msg, rule in
                    entry_problems(self.series, lst, sec, e, self.idx, threads, text)]
            if lst.kind == "calendar" and not eid.startswith(f"{lst.key}.thread."):
                d = e.get("date") or ""
                if len(d) == 10:
                    if prev and d < prev:
                        out.append((WARN, eid, "order", f"out of date order in {sec.file} (after {prev})"))
                    prev = d
        return out

    def text(self, part):
        """[(list, section, the part of its sheet)] for the files whose sheet has it, in the series' order."""
        return [(lst, sec, s["text"][part]) for (lst, sec), s in zip(self.files, self.sheets) if part in s["text"]]

    def wide(self):
        """The third kind of sheet, which needs the whole calendar's words and names (sheets.py, STYLE 2)."""
        from . import nametags, notesub, par, sheets
        lower, polls, tags = set(), set(), {}
        for _, _, p in self.text("tags"):
            lower |= p["words"]
            polls |= p["polls"]
            for th, ks in p["tags"].items():
                tags.setdefault(th, set()).update(ks)
        sur = notesub.surnames(self.series)
        more = sheets.wide_key((lower, polls, tags), sur)
        ks = [sheets.key(self.around, lst, sec, more) if lst.kind == "calendar" else None for lst, sec in self.files]
        got = [sheets.kept(lst, sec, "wide", k) for (lst, sec), k in zip(self.files, ks)]
        todo = [i for i, (lst, _) in enumerate(self.files) if lst.kind == "calendar" and got[i] is None]
        if todo:
            nametags.wide_table(self.series, (lower, polls, tags))

            def make(i):
                sheet = sheets.wide_sheet(self.series, *self.files[i])
                sheets.keep(*self.files[i], "wide", ks[i], sheet)
                return sheet
            todo.sort(key=lambda i: -len(self.files[i][1].entries))
            for i, sheet in zip(todo, joined(par.each(apart(make), todo, renew=None))):
                got[i] = sheet
        self.wides = [s for s in got if s]


def apart(fn):
    """fn for a worker (par.py): fn(x), the faults it recorded (faults.py) and what it printed, for joined()."""
    import contextlib
    import io
    from . import faults

    def one(x):
        n, said, err = len(faults.FAULTS), io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(said), contextlib.redirect_stderr(err):
            got = fn(x)
        told = faults.FAULTS[n:], said.getvalue(), err.getvalue()
        del faults.FAULTS[n:]                       # in this process itself where there are no workers: joined adds them
        return got, told
    return one


def joined(results):
    """The results of apart()'s workers, one at a time, their faults and what they printed given here."""
    import sys
    from . import faults
    for got, (fs, said, err) in results:
        faults.FAULTS.extend(fs)
        sys.stdout.write(said)
        sys.stderr.write(err)
        yield got


# ---------------------------------------------------------------- the steps, in the order their problems are given

LAST = "last"                                       # a step that reads the files' sheets: after them, in this process
FIRST = ("elections", "works", "sources", "people", "zh", "threads", "indicators")        # the longest groups, begun first


def M(name):
    import importlib
    return importlib.import_module("." + name, __package__)


def tool(*path):
    """A script of tools/ as a module."""
    import importlib.util
    sp = importlib.util.spec_from_file_location("_" + path[-1][:-3], os.path.join(TOOLS, *path))
    m = importlib.util.module_from_spec(sp)
    sp.loader.exec_module(m)
    return m


def errors(rule, get, at="{}"):
    """A step's function: every (where, message) that get() gives, an error of the rule."""
    return lambda w: [(ERROR, at.format(where), rule, msg) for where, msg in get()]


def warns(rule, get, at="{}"):
    return lambda w: [(WARN, at.format(where), rule, msg) for where, msg in get()]


def either(rule, get):
    """The same for (level, where, message)."""
    return lambda w: [(ERROR if level == "error" else WARN, where, rule, msg) for level, where, msg in get()]


def both(rule, get):
    """The same for (errors, warnings), each [(where, message)]."""
    def fn(w):
        errs, wrns = get()
        return [(ERROR, where, rule, msg) for where, msg in errs] + [(WARN, where, rule, msg) for where, msg in wrns]
    return fn


def steps(series, only=None):
    """[(name, group, fn)]: the check's steps in the order their problems are given. fn(work) gives a step's problems,
    [(level, where, rule, message)]. The steps of a group run one after another in one process, for the files they
    read together; those of LAST once the sheets are ready. A new step: a line here, in the group whose files it
    reads."""
    s = series
    cal = not only or s.lists.get(only) is not None and s.lists[only].kind == "calendar"
    out = [
        ("ids", "ids", ids),
        ("entries", LAST, entries_step),
        # a Names page that shows a namesake's entries (tools/bib/lives.py, joined_problems; the owner, Dec. 9, 2026)
        not only and ("joined", LAST, namesakes),
        # the calendar's 'Names:' lines: names alone, each settled by the entry's name: tags and the name index
        ("names-lines", LAST, lambda w: [(WARN, i, rule, msg) for lst, _, rows in w.text("lines")
                                         if not only or lst.key == only for i, msg, rule in rows]),
        # section references that point nowhere, and works cited under the wrong section
        ("cited", LAST, cited_step),
        # the place and the gazetteer (tools/bib/places.py)
        ("place", "days", errors("place", lambda: M("places").problems(s))),
        # the day's order and the time of day (tools/bib/dayorder.py)
        ("day-order", "days", errors("day-order", lambda: M("dayorder").problems(s))),
        # subentries: one event, several matters (tools/bib/subentries.py)
        ("subentry", "days", errors("subentry", lambda: M("subentries").problems(s))),
        # perhaps: two entries that may tell one unit (tools/bib/perhaps.py, STYLE 3)
        ("perhaps", "days", errors("perhaps", lambda: M("perhaps").problems(s))),
        # the works catalogue (works/*.yaml); a card's title, as an entry's (title_case_left)
        ("works", "works", either("works", lambda: M("works").problems(s))),
        ("card-titles", "works", card_titles),
        # economic indicators (indicators/*.yaml)
        ("indicators", "indicators", errors("indicators", lambda: M("indicators").problems(), "indicators/{}.yaml")),
        # the war's rows (indicators/war-*.yaml) and the dead by home State (sources/war-dead-states.yaml)
        ("war", "indicators", errors("war", lambda: M("war").problems(), "indicators/{}.yaml")),
        ("war-dead", "indicators", errors("war", lambda: M("wardead").problems(s))),
        ("war-air", "indicators", errors("war-air", lambda: M("warair").problems(), "indicators/{}.yaml")),
        # the war table and Armed Forces Day, under their days (tools/bib/wartable.py, dayblocks.py)
        ("war-table", "indicators", either("war-table", lambda: M("wartable").problems(s))),
        # the world's oil a year and the posted prices (sources/oil-world.yaml; tools/bib/oilworld.py)
        ("oilworld", "indicators", errors("oilworld", lambda: M("oilworld").problems(s))),
        # a Congress's maps and rosters, printed at the entry tagged congress:<NN> (congress.py): one entry a Congress
        # (Dec. 24, 2026: 32 entries of January 1961 so tagged made a page of 62 MB)
        ("congress-tag", "tables", errors("congress-tag", lambda: [
            (cid, f"tagged {tag}, as {first} is: the tag prints that Congress's whole roster at the entry, so one entry "
             "has it") for cid, tag, first in M("congress").tagged_twice(s)])),
        # the Members' religion (congress/religion-<year>.yaml; tools/bib/religion.py)
        ("religion", "tables", errors("religion", lambda: M("religion").problems(s))),
        # CQ's scores of the Members (congress/scores/; tools/bib/scores.py)
        ("scores", "tables", errors("scores", lambda: M("scores").problems(s))),
        # CQ's legislative box scores (congress/boxscores/; tools/bib/boxscores.py)
        ("boxscore", "tables", errors("boxscore", lambda: M("boxscores").problems(s))),
        ("oil", "indicators", errors("indicators", lambda: M("oil").problems(M("indicators").load()),
                                     "indicators/{}.yaml")),
        # money, the foreign accounts, the debt's terms (indicators/<id>.yaml; tools/bib/finance.py)
        ("finance", "indicators", errors("indicators", lambda: M("finance").problems(M("indicators").load()),
                                         "indicators/{}.yaml")),
        # the thread statements, written once: spans, years, the conversion's progress (tools/bib/statements.py)
        ("statements", "threads", either("statements", lambda: M("statements").problems(s))),
        # the indicators' master statement and the calendar's servants (indicators/concepts.yaml; tools/bib/concepts.py)
        ("concepts", "threads", either("indicator-servant", lambda: M("concepts").problems(s))),
        # election returns (elections/*.yaml)
        ("elections", "elections", errors("elections", lambda: M("elections").problems())),
        # the presidential vote by district and the districts' PVI (elections/readings/districts/; tools/bib/pvi.py)
        ("pvi", "elections", either("pvi", lambda: M("pvi").problems(s))),
        # Jacobson's district file against the series' returns (sources/jacobson/; tools/elections/jacobson.py)
        ("jacobson", "elections", either("jacobson", lambda: tool("elections", "jacobson.py").problems())),
        # special elections and party switches (congress/specials.yaml, congress/switches.yaml)
        ("specials", "elections", errors("specials", lambda: M("specials").problems(s))),
        # presidential primaries (elections/pres-primaries.yaml)
        ("primaries", "elections", errors("primaries", lambda: M("primaries").problems(s))),
        # the national conventions (elections/conventions.yaml)
        ("conventions", "elections", errors("conventions", lambda: M("conventions").problems(s))),
        # the general elections for governor (elections/governors.yaml)
        ("governors", "elections", errors("governors", lambda: M("governors").problems(s))),
        # the State legislatures by session (elections/legislatures.yaml)
        ("legislatures", "elections", errors("legislatures", lambda: M("legislatures").problems(s))),
        # the States' finances by fiscal year (statefin/states.yaml)
        ("statefin", "tables", errors("statefin", lambda: M("statefin").problems(s))),
        # the federal budgets and the debt limit (budgets/; tools/bib/budgets.py)
        ("budgets", "tables", errors("budgets", lambda: M("budgets").problems(s))),
        # the armed forces a year (forces/; tools/bib/forces.py)
        ("forces", "tables", errors("forces", lambda: M("forces").problems(s))),
        # the bills' courses (congress/bills.yaml; tools/bib/bills.py)
        ("bills", "tables", errors("bills", lambda: M("bills").problems(s))),
        # each session's appropriation bills (congress/appropriations.yaml; tools/bib/appropriations.py)
        ("appropriations", "tables", errors("appropriations", lambda: M("appropriations").problems(s))),
        # the tables and maps the contents list (tools/bib/contents.py)
        ("contents", "indicators", warns("contents", lambda: M("contents").problems(s))),
        # titles: title case and en dashes in spans of years (tools/bib/titles.py)
        ("titles", "works", warns("titles", lambda: M("titles").problems(s))),
        # election results in the calendar's text, in one form (tools/bib/resultform.py)
        ("result-form", LAST, lambda w: [(WARN, i, "result-form", msg) for _, _, p in w.text("result") for i, msg in p]),
        # the calendar's places in Indochina (place: and province: tags; sources/vn-provinces-1966)
        ("vnmap", "days", errors("places", lambda: M("vnmap").problems(s))),
        # the map of China's files, and the gazetteer's places in China it does not hold yet (sources/china)
        ("cnmap", "days", errors("places", lambda: M("cnmap").problems(s))),
        ("cnmap-gazetteer", "days", warns("places", lambda: M("cnmap").warnings(s))),
        # races settled by hand for the lives (sources/race-matches.yaml)
        ("lives", "people", errors("lives", lambda: M("lives").problems(s))),
        # the names table: characters only for true CJK names; a line writes the series' form of a person it tags
        # (tools/bib/nameforms.py, STYLE 4; sources/name-table.tsv; the owner, Dec. 16, 2026)
        not only and ("nameforms", "people", errors(M("nameforms").RULE, lambda: M("nameforms").problems(s))),
        # a person the calendar's `c` names without his name: tag (tools/bib/nametags.py; the owner, Nov. 21, 2026)
        cal and ("nametags", LAST, untagged),
        # "As X has it:" / "As X reports it:" only on a paper's report (tools/bib/standing.py, STYLE 3; the owner, Nov. 21, 2026)
        cal and ("standing", "days", warns(M("standing").RULE, lambda: M("standing").problems(s))),
        # the register of State election sources (sources/states.yaml); the listings made from the registers
        # (notes/state-*.md)
        ("states", "tables", errors("sources", lambda: M("sources").problems())),
        ("state-sources", "tables", warns("state-sources", lambda: M("sources").warnings())),
        # the register of the States' laws and constitutions (sources/state-law.yaml; tools/bib/state_law.py)
        ("state-law", "tables", errors("state-law", lambda: M("state_law").problems())),
        # the polls' hours and daylight time (sources/poll-hours.yaml, sources/daylight-time.yaml; tools/bib/pollhours.py)
        ("poll-hours", "tables", errors("poll-hours", lambda: M("pollhours").problems())),
        # the witnesses: what each claim rests on, to its roots (sources/witnesses/; tools/bib/witnesses.py)
        ("witnesses", "sources", both("witnesses", lambda: M("witnesses").problems(s))),
        # each calendar entry's claims and the sources for each (src; tools/bib/claims.py)
        ("claims", LAST, lambda w: both("claims", lambda: M("claims").tally(p for _, _, p in w.text("claims")))(w)),
        # substance left in the note: what an entry's citations hold that its line lacks (tools/bib/notesub.py; R33a)
        ("note-substance", LAST, lambda w: [(WARN, where, "note-substance", msg) for where, msg in
                                            M("notesub").problems(s, [r for p in w.wides for r in p["notes"]])]),
        # a calendar line's cuts: the stored numbers of its parts (tools/bib/cuts.py, STYLE 1-3)
        ("cuts", "days", cuts_step),
        # each claim's visibility: whose record, who knew, from when (sources/provenance.yaml, sources/polities.yaml;
        # tools/bib/vis.py): warnings only, never an error, so the site still deploys (the spec, §9.1)
        ("vis", LAST, visibility),
        # the Executive Branch (executive/*.yaml)
        ("executive", "executive", errors("executive", lambda: M("executive").problems(s))),
        # the Senate's roll calls on nominations (sources/vote-matches.yaml)
        ("votes", "executive", errors("votes", lambda: M("votes").problems(s))),
        ("executive-sources", "executive", unlinked),
        # the day's executive documents (daybook/*.yaml)
        ("daybook", "daybook", lambda w: [(ERROR, "daybook/", "daybook", f"{where}: {msg}")
                                          for where, msg in M("daybook").problems()]),
        # the FRUS text extract the ebooks are bound from (sources/frus-text/)
        ("ebooks", "daybook", both("ebooks", lambda: M("ebooks").problems())),
        # the Public Papers' texts and matches (sources/ppp-text/, ppp-matches.json); a Papers link's item, for its APP
        # document (ppp.py, STYLE 5)
        ("ppp", "daybook", both("ppp", lambda: M("ppp").problems())),
        ("ppp-app", "daybook", warns("ppp-app", lambda: M("ppp").app_problems())),
        # the President's Daily Diary (daybook/diary.yaml, tools/daybook/make_daily_diary.py; tools/bib/diary.py)
        ("diary", "daybook", errors("diary", lambda: M("diary").problems(s))),
        # the opinions of the Attorney General and OLC (daybook/opinions.yaml; tools/bib/opinions.py)
        ("opinions", "daybook", either("opinions", lambda: M("opinions").problems(s))),
        # the Bulletin's items (daybook/bulletin/, tools/daybook/make_bulletin.py)
        ("bulletin", "daybook", lambda w: [(ERROR, "daybook/bulletin/", "bulletin", f"{where}: {msg}")
                                           for where, msg in M("bulletin").problems()]),
        # the committees' meetings (daybook/committees/, tools/daybook/make_committees.py)
        ("committees", "daybook", lambda w: [(ERROR, "daybook/committees/", "committees", f"{where}: {msg}")
                                             for where, msg in M("committees").problems()]),
        # the printed nomination hearings (sources/nomination-hearings.yaml; tools/bib/hearings.py)
        ("hearings", "executive", either("hearings", lambda: M("hearings").problems(s))),
        # the leaders and the standing committees at each Congress (congress/committees.yaml, tools/bib/committee_rosters.py)
        ("committee-rosters", "executive", either("committee-rosters", lambda: [
            (level, "congress/committees.yaml", msg) for level, msg in M("committee_rosters").problems(s)])),
        # the select, special and joint committees and the subcommittees (tools/bib/committee_more.py)
        ("committee-more", "executive", either("committee-more", lambda: [
            (level, "congress/committees-cdir.yaml", msg) for level, msg in M("committee_more").problems(s)])),
        # the calendar's threads in alphabetical order of their names (THREAD_SORT_AS: a name sorted under another word)
        ("thread-order", "ids", thread_order),
        # Vietnamese names with their diacritics, but where a quotation, a title or a byline prints none
        ("diacritics", LAST, lambda w: [(WARN, where, "diacritics", f"{bare!r} without its diacritics "
                                         "(sources/name-forms.yaml, VIET_PLACES)") for _, _, p in w.text("plain")
                                        for where, bare in p]),
        # the hand-kept files keep the keyboard's quotation marks; the build curls them (smart.py)
        ("straight-quotes", "texts", warns("straight-quotes", lambda: [
            (path, f"{n} curly quotation mark{'s' if n > 1 else ''}; write ' and \" (the build curls them)")
            for path, n in curly_files()])),
        # ranges with an en dash, not a hyphen (the owner, Nov. 5, 2026; tools/works/endash.py fixes them)
        ("en-dash", "dashes", en_dashes),
        # the Chinese periodicals' items in the long form of L7 (tools/bib/zhcite.py, STYLE 4; tools/works/zh_cites.py)
        ("zh-cite", "zh", lambda w: [
            (ERROR if level == "error" else WARN, where, "zh-cite", msg + (
                " (notes/cjk/zh-cites-for-reader.tsv)" if level == "warn"
                else " (python3 tools/works/zh_cites.py --write)"))
            for level, where, msg in M("zhcite").problems(s)]),
        ("zh-authors", "zh", lambda w: [
            (WARN, cid, "zh-cite", f"{name!r}: a corporate author in another language takes its English in square "
             "brackets (L2; notes/cjk/corporate-authors-for-reader.tsv)") for cid, name in M("zhcite").card_problems(s)]),
        # a card in another script short of its parts (zhcite.py, STYLE 6)
        ("script-card", "zh", warns("script-card", lambda: M("zhcite").script_card_problems(s))),
        # Russian and the other Cyrillic languages (L9 to L11)
        ("cyrillic-card", "zh", warns("script-card", lambda: M("cyrillic").card_problems(s))),
        ("cyrillic-form", LAST, warns_from("cyrillic-form", lambda w: M("cyrillic").line_messages(
            r for _, _, p in w.text("cyrillic") for r in p))),
        # a reading's Passed over lists every dated event a row (CLAUDE.md, "Military matters": the owner, Oct. 30, 2026)
        ("passed-over", "texts", passed_over)]
    return [x for x in out if x]


def warns_from(rule, get):
    return lambda w: [(WARN, where, rule, msg) for where, msg in get(w)]


def ids(w):
    out, seen, whole = [], {}, set()
    for lst in w.series.lists.values():
        for sec, e in lst.entries():
            eid = e.get("id")
            if not eid:
                out.append((ERROR, f"lists/{lst.key}/{sec.file}", "general", f"entry without id: {str(e)[:80]}"))
                continue
            if not eid.startswith(lst.key + "."):
                out.append((ERROR, eid, "general", f"id must start with '{lst.key}.'"))
            if not re.match(r"^[a-z0-9][a-z0-9.\-]*$", eid):
                out.append((ERROR, eid, "general", "id may hold only a-z, 0-9, '.', '-'"))
            if eid in whole:                  # Dec. 30, 2026: one id stood on two entries from Dec. 24, unseen
                out.append((ERROR, eid, "general", "the id stands on two entries: give one another id, or combine them"))
            whole.add(eid)
            for k in [eid] + e.get("aliases", []):
                if k in seen and seen[k] != eid:
                    out.append((ERROR, eid, "general", f"id or alias {k!r} also used by {seen[k]}"))
                seen[k] = eid
    return out


def entries_step(w):
    """Each list: its page's text, its entries (Work.entries), and, of a calendar, its threads."""
    out = []
    for lst in w.series.lists.values():
        if w.only and lst.key != w.only:
            continue
        # page text: a paragraph with an unquoted ': ' loads as a mapping, not a string
        for where, paras in [(f"lists/{lst.key}/list.yaml", [lst.data.get("lede")] + store.as_list(lst.data.get("logic")))] + \
                [(f"lists/{lst.key}/list.yaml ({s.id})", s.logic) for s in lst.walk()]:
            for p in paras:
                if p is not None and not isinstance(p, str):
                    out.append((ERROR, where, "general", "paragraph is not plain text (quote it if it holds ': '): "
                                                         f"{str(p)[:60]}"))
        for (l, _), sheet in zip(w.files, w.sheets):
            if l is lst:
                out += sheet["problems"]
        if lst.kind == "calendar":
            out += thread_problems(lst)
    return out


def thread_problems(lst):
    out = []

    def add(lvl, where, msg, rule="general"):
        out.append((lvl, where, rule, msg))
    threads = lst.threads()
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
    return out


def namesakes(w):
    """[names-joined]: the entries' 'Names:' lines as their sheets read them, for congress.Pointers."""
    from . import lives
    w.linker._named_known = {id(sec.entries[i]): [w.idx[x][2] for x in hit]
                             for _, sec, named in w.text("named") for i, hit in named.items()}
    return [(WARN, where, lives.JOINED, msg) for where, msg in lives.joined_problems(w.series, w.linker)]


def cited_step(w):
    out = []
    for lst, _, rows in w.text("cited"):
        if w.only and lst.key != w.only:
            continue
        for eid, what, shown in rows:
            if shown is None:
                out.append((WARN, eid, "section-ref", what))
                continue
            # not in the cited section: is it elsewhere in the series?
            where = []
            for k2 in w.series.lists:
                x = w.linker.find_title(what, k2, None)
                if x:
                    l2, s2, _ = w.series.get(x["id"])
                    where.append(f"{l2.abbr} {s2.code}")
            if where:
                out.append((WARN, eid, "cited-section",
                            f"*{what}* cited as {shown} but found in {', '.join(where[:3])}"))
    return out


def card_titles(w):
    cat = w.series.works
    return [(WARN, cid, "title-case", f"works/{cat.file_of.get(cid)}: {f}: {word!r} inside a title, in lower case by "
             "the Bluebook's rule 8(a) (python3 -I tools/cites/title_case.py --write)")
            for cid, card in cat.cards.items() for f, word in title_case_left(card)]


def untagged(w):
    from . import nametags
    return [(WARN, where, nametags.RULE, msg) for where, msg in
            nametags.messages(w.series, [p for _, _, p in w.text("tags")])] + \
           [(WARN, where, nametags.RULE, msg) for p in w.wides for where, msg in p["tags"]]


def visibility(w):
    from . import vis
    if not w.with_vis:                              # a build: its claims made once, for the pages too
        return [(WARN, where, "vis", msg) for where, msg in vis.problems(w.series)]
    parts = [s["vis"] for s in w.sheets if "vis" in s]
    return [(WARN, where, "vis", msg) for where, msg in vis.problems(w.series, parts)]


def cuts_step(w):
    from . import claims, cuts
    out = []
    for _, e in claims.calendar(w.series):
        ks = e.get("cuts")
        if ks is not None and not (isinstance(ks, list) and all(isinstance(x, (list, tuple)) and len(x) == 2 for x in ks)):
            out.append((ERROR, e["id"], "cuts", "cuts: not a field to write; a cut is a mark in the line, {3}"))
        elif ks or "{" in e["c"] or "}" in e["c"]:
            for msg in cuts.problems(e["c"], ks or []):
                out.append((ERROR, e["id"], "cuts", f"cuts: {msg}"))
        cf = e.get("cut_from")
        if cf is not None and (not isinstance(cf, dict) or not e.get("cuts") or
                               any(not re.fullmatch(r"\d+", str(k)) or not re.fullmatch(r"\d+", str(v)) for k, v in cf.items())):
            out.append((ERROR, e["id"], "cuts", "cut_from: {new number: the number it was cut from}, on a line with cuts"))
        else:
            for new, old in cuts.live_olds(e):
                out.append((ERROR, e["id"], "cuts", f"cut_from: {new} is said to be cut from {old}, and {old} is still in "
                            "the line, so a row that names it takes in both: take the cut_from line out, once each such "
                            "row names the numbers of its own words (cuts.py, STYLE 4)"))
    return out


def unlinked(w):
    from . import executive, executive_sources
    un = executive_sources.unlinked(executive.load())
    return [(WARN, "executive/", "executive-sources",
             f"{len(un)} holder sources not linked; ./bib executive sources lists them")] if un else []


def thread_order(w):
    out = []
    for lst in w.series.lists.values():
        if lst.kind != "calendar":
            continue
        from .build import thread_name
        names = [thread_name(lst, s) for s in lst.threads()]
        keys = [thread_key(lst, s) for s in lst.threads()]
        if keys != sorted(keys):
            bad = next(n for n, k, x in zip(names, keys, sorted(keys)) if k != x)
            out.append((WARN, f"lists/{lst.key}/th.yaml", "thread-order", f"threads out of alphabetical order at {bad!r}"))
    return out


def en_dashes(w):
    ed, out = tool("works", "endash.py"), []
    for lst in w.series.lists.values():
        for sec in lst.walk():
            k = sum(ed.fix_text(str(e.get(f) or ""))[1] for e in sec.entries for f in ("c", "n", "r"))
            if k:
                out.append((WARN, f"lists/{lst.key}/{sec.file}", "en-dash", f"{k} range{'s' if k > 1 else ''} with a "
                            "hyphen; an en dash (python3 -I tools/works/endash.py FILE)"))
    return out


def passed_over(w):
    out = []
    for path in sorted(glob.glob(os.path.join(store.ROOT, "notes", "book-checks", "*.md"))):
        text = open(path, encoding="utf-8").read()
        if BLANKET.search(text):
            out.append((WARN, os.path.relpath(path, store.ROOT), "passed-over", "a blanket exclusion (\"minor "
                        "throughout\", \"not listed event by event\"): each dated event not entered is its own row in "
                        "Passed over"))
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


@functools.lru_cache(maxsize=1)
def _plain_forms():
    """The pattern of the Vietnamese names without their diacritics."""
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
    return rx


def plain_part(lst, sec, people):
    """(id, plain form) for each Vietnamese name the series' own prose writes without its diacritics (the calendar, the
    notes and roles of every list, the subject lines of persons: `people`), outside
    a quotation, an italic title, a link, and the byline of a work whose title has none (Ky, *Twenty Years*), in one
    section."""
    rx = _plain_forms()
    prot = re.compile(r"\*[^*]+\*|\"[^\"]*\"|\[[^\]]*\]\([^)]*\)|https?://\S+"
                      # a document's title as the Public Papers print it, before its cite (tools/ppp/relink.py)
                      r"|(?:^|(?<=; )|(?<=\. ))[^;]{0,400}?, \[\d{4}(?:–\d\d)? Pub\. Papers [^\]]*\]\([^)]*\)")
    byline = re.compile(r"(?:\s*(?:&|and)\s*[^,;*()\[\]]{2,60}?)?(?: et al\.)?, \*([^*]+)\*")
    out = []
    for e in sec.entries:
        for f in ("c", "c2", "c3", "n", "r", "s"):
            if f in ("c", "c2", "c3") and lst.kind != "calendar" or f == "s" and not people:
                continue                    # a citation: its bylines and titles as printed
            for text in store.as_list(e.get(f)):
                if not isinstance(text, str):
                    continue
                spans = None                # (the protected spans, read only where a name is found: most texts have none)
                for m in rx.finditer(text):
                    if spans is None:
                        spans = [x.span() for x in prot.finditer(text)]
                    if any(a <= m.start() < b for a, b in spans):
                        continue
                    if m.group(1) == "Ky" and text[m.end():m.end() + 1] == ".":
                        continue            # Kentucky
                    b = byline.match(text, m.end())
                    if b and not any(c in VIET for c in b.group(1)):
                        continue
                    out.append((e["id"], m.group(1)))
    return out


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
