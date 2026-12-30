"""What `./bib check` reads of each list file by itself, kept between runs (the owner's queue, "Faster checks", Dec. 2026).

Most of the check's time goes on reading each entry's text: its claims and their visibility, its names, its places, its
results. What is found in one entry does not change when another is edited, so it is kept a file at a time (a "sheet"),
and a run makes only the sheets whose file, or whose surroundings, changed. check.py makes the messages from the sheets.

    .cache/check/<file>.<kind>.pickle     git-ignored; safe to delete: the next run makes them again
    .cache/check/<name>.people.pickle     the persons with a name entry (STYLE 6)

STYLE
 1. A sheet is kept under a key (key()) that stands for all it may depend on: the file's own bytes; every other file of
    lists/ but the calendar's dated ones; series.yaml; every file outside lists/ that the code may read, and the code
    itself (runstate.context: all but the records of the work, runstate.ASIDE). Any of them changed, and the sheet is
    made again. So what goes into a sheet may read the entry, its file, the threads, the other lists and the sources,
    and never another calendar file (tests/unit/test_sheets.py holds it to that: a sheet made with the rest of the
    calendar empty is the same).
 2. Three kinds. `text`: what the entry's words give (text_sheet). `vis`: its claims' visibility (vis.part), left out
    where a build keeps the claims for its pages (vis.keep) and so works them out itself. `wide`: the two checks that do
    read the whole calendar, by the names it tags and the words it uses (nametags.wide_findings, notesub): their key
    holds those names and words too (wide_key).
 3. The key is worked out before the series is read (cli._run) and again when the sheets are made: where the two differ, a
    file changed meanwhile, and nothing is kept.
 4. Each file is written whole or not at all under a name of the process's own, then put in place (os.replace), and holds
    its key. Runs at the same time cannot spoil each other's: the last to finish leaves its own, and a run that finds
    another key makes the sheet again. A file that will not read is no sheet.
 5. An error raised while a sheet is made is raised by the check, as before (vis.py's becomes its one warning).
 6. The persons with a name entry are made from the lists, the rosters and the sources, never from the calendar, so they
    are kept too, under the surroundings alone (People). check and `./bib patch-check` use them (cli.keep_people: not for
    a patch that changes an entry outside the calendar, which may change who they are).
"""
import hashlib
import os
import pickle
import re
import sys

from . import store
from .markup import plain, ITAL_RE

FORMAT = 1                          # the sheets' form: another number, and the old are not read


def folder():
    return os.path.join(store.ROOT, ".cache", "check")


def dated(lst, sec):
    """Whether the section is one of the calendar's dated files (not its threads)."""
    return lst.kind == "calendar" and lst.section(lst.data.get("threads_section", "")) is not sec


def surroundings(series, context):
    """STYLE 1: what every sheet depends on besides its own file, as one hash; None (nothing kept) without a context, or
    where a file's bytes are not known."""
    if not context:
        return None
    h = hashlib.sha1(f"sheets {FORMAT} {sys.version_info[:3]} {context}\n".encode())
    paths = [os.path.join(series.root, "series.yaml")]
    for lst in series.lists.values():
        paths.append(os.path.join(lst.dir, "list.yaml"))
        paths += [os.path.join(lst.dir, s.file) for s in lst.walk() if s.file and not dated(lst, s)]
    for p in paths:
        got = store._PARSED.get(p)
        if got is None:
            return None
        h.update(f"{os.path.relpath(p, series.root)} {got[0]}\n".encode())
    return h.hexdigest()


def key(around, lst, sec, more=""):
    disk = getattr(sec, "_disk", None)
    if not around or not disk:
        return None
    return hashlib.sha1(f"{around} {lst.key}/{sec.file} {disk[0]} {more}".encode()).hexdigest()


def _path(lst, sec, kind):
    return os.path.join(folder(), f"{lst.key}.{sec.file.replace(os.sep, '_')}.{kind}.pickle")


def kept(lst, sec, kind, k):
    """The sheet kept under this key, or None."""
    return _read(_path(lst, sec, kind), k) if k else None


def keep(lst, sec, kind, k, sheet):
    if k:
        _write(_path(lst, sec, kind), k, sheet)


def _read(path, k):
    try:
        with open(path, "rb") as f:
            if f.read(40) != k.encode():
                return None
            return pickle.loads(f.read())
    except Exception:                      # noqa: BLE001: a file that will not read is no sheet
        return None


def _write(path, k, what):
    tmp = f"{path}.{os.getpid()}.tmp"
    try:
        os.makedirs(folder(), exist_ok=True)
        with open(tmp, "wb") as f:
            f.write(k.encode() + pickle.dumps(what, protocol=pickle.HIGHEST_PROTOCOL))
        os.replace(tmp, path)
    except OSError:                        # no room, no leave to write: the run goes on without
        try:
            os.remove(tmp)
        except OSError:
            pass


class People:
    """STYLE 6: the persons with a name entry (lives.everyone) and the table of their names (nametags.table), kept between
    runs for lives.cached."""
    GROUPS = {"everyone": ("people", "everyone", "frus-alias", "frus-union"), "name-untagged": ("name-untagged",)}

    def __init__(self, around):
        self.around = around

    def _path(self, group):
        return os.path.join(folder(), f"{group}.people.pickle")

    def load(self, name, cache):
        group = next((g for g, ks in self.GROUPS.items() if name in ks), None)
        got = _read(self._path(group), self.around) if group and self.around else None
        if got is not None:
            cache.update(got)
        return got is not None

    def save(self, name, cache):
        if name in self.GROUPS and self.around:
            _write(self._path(name), self.around, {k: cache[k] for k in self.GROUPS[name]})


# ---------------------------------------------------------------- what the sheets hold

def told(lst, sec):
    """The section's calendar entries (not a thread's own) whose line is a text: claims.calendar's."""
    return [e for e in sec.entries if not e["id"].startswith(f"{lst.key}.thread.") and isinstance(e.get("c"), str)]


def text_sheet(series, linker, lst, sec):
    """STYLE 2, `text`: {part of the check: what it finds in the section's entries}."""
    from . import check, claims, cyrillic, nametags, resultform
    from .refs import Refs
    out = {"words": [check.text_findings(lst, e) for e in sec.entries],
           "cited": cited(series, linker, lst, sec),
           "plain": check.plain_part(lst, sec, Refs.is_people_section(sec))}
    if lst.kind == "calendar":
        out["lines"], out["named"] = names_lines(linker, lst, sec)
        out["result"] = resultform.part(sec.entries)
        out["claims"] = claims.part(series, told(lst, sec))
        out["tags"] = nametags.part(series, [e for e in sec.entries
                                             if not str(e.get("id", "")).startswith(f"{lst.key}.thread.")])
        if lst.key == "cal":
            out["cyrillic"] = cyrillic.line_part(sec.entries)
    return out


def names_lines(linker, lst, sec):
    """([(id, message, rule)] on the 'Names:' lines, {the entry's place in the section: the ids of the person entries its
    line names, congress.Pointers.named})."""
    from .build import names_line, names_tokens
    from .congress import Pointers
    warns, named = [], {}
    ptrs = Pointers.__new__(Pointers)              # `named` alone, without the calendar read for the rest
    ptrs.linker = linker
    for i, e in enumerate(sec.entries):
        if "Names: " not in plain(e.get("n") or ""):
            continue
        hit = ptrs.named(lst, e)
        if hit:
            named[i] = [x["id"] for x in hit]
        parts = names_line(plain(e.get("n") or ""))
        if not parts:
            continue
        body = parts[1]
        if "(" in body:
            warns.append((e["id"], "a 'Names:' line writes no list or section: the name alone", "names-section"))
        ntags = {str(t)[5:] for t in e.get("tags") or [] if str(t).startswith("name:")}
        toks = [t for t, _ in names_tokens(body)]
        for t, h in zip(toks, linker.names_resolved(toks, ntags)):
            if not h and linker._named_hits(t):
                warns.append((e["id"], f"'Names: {t}' fits several persons: tag the one meant (name:<key>)",
                              "names-ambiguous"))
            elif not h:
                warns.append((e["id"], f"'Names: {t}' fits no person with a name entry", "names-unknown"))
    return warns, named


def cited(series, linker, lst, sec):
    """The section references in the entries' text: [(id, message, None)] for one that points nowhere; [(id, the title,
    as cited)] for a title the section cited does not hold (check.py looks for it in the other lists, the calendar
    too)."""
    refs, out = linker.refs, []
    for e in sec.entries:
        for t in [e.get("n")] + store.as_list(e.get("c")) + store.as_list(e.get("c2")) + store.as_list(e.get("c3")):
            if not t:
                continue
            txt = plain(t)
            for a, b, k, code in refs.scan(txt, lst.key):
                if code and not refs.section_for(k, code):
                    out.append((e["id"], f"{txt[a:b]!r}: no such section", None))
            for m in ITAL_RE.finditer(t):
                tail = plain(t[m.end():m.end() + 200])
                for a, b, k, code in refs.scan(tail, lst.key):
                    if re.search(r"\*|;|[a-z]\.\s", tail[:a]):
                        break
                    if not code or not refs.section_for(k, code):
                        break
                    if linker.find_title(m.group(1), k, code) is None:
                        out.append((e["id"], m.group(1), tail[a:b]))
                    break
    return out


def vis_sheet(series, lst, sec):
    """STYLE 2, `vis`: vis.part for the section's entries, or the error (a text) that stopped it."""
    from . import vis
    try:
        with vis.held():
            return vis.part([(lst, e, vis.compute(series, lst, e)) for e in told(lst, sec)])
    except Exception as x:                 # noqa: BLE001: vis.problems' own way: a warning, never fatal
        return f"{type(x).__name__}: {x}"


def wide_key(read, sur):
    """STYLE 2, `wide`: what the two checks read of the whole calendar, as one hash. read: nametags.wide_words'; sur:
    notesub.surnames'."""
    lower, polls, tags = read
    whole = [sorted(lower), sorted(polls), sorted((t, sorted(ks)) for t, ks in tags.items()), [sorted(x) for x in sur]]
    return hashlib.sha1(repr(whole).encode("utf-8")).hexdigest()


def wide_sheet(series, lst, sec):
    from . import nametags, notesub
    return {"tags": [(i, msg) for i, _, msg in nametags.wide_findings(
                series, [e for e in sec.entries if not str(e.get("id", "")).startswith(f"{lst.key}.thread.")])],
            "notes": notesub.part(series, told(lst, sec))}
