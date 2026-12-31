"""Two branches' witness files (sources/witnesses/<year>.yaml) merged row by row, and in a row field by field.

Git merges by lines, and neighbouring rows end in the same lines ("made: contemporaneous", "open: not held"), so that a
field put in on one side slid into the row beside it: in December 2026 some 320 rows took a neighbour's author, place or
"read". `.gitattributes` gives these files to the driver `bib` (`./bib setup`), which calls merge() here.

STYLE
 1. A row is known by its id, wherever in the row the id stands. Our rows keep their order; a row only theirs has goes after
    the row it follows there.
 2. A field one side changed is taken from that side; changed alike, once. A field both changed otherwise leaves the
    whole row between git's conflict marks, for a reader; so does a row both changed that has a field twice.
 3. A row one side took out is taken out, unless the other side changed it: then it stays.
 4. A row without an id, an id twice in a file, or words before the first row that both sides changed: the driver gives up,
    and git's marks stand round the two whole files' difference (the caller falls back on `git merge-file`).
"""
import re

FIELD = re.compile(r"(?:- |  )([A-Za-z_]+):")
ID = re.compile(r"(?m)^(?:- |  )id: *['\"]?([^\s'\"]+)")


class Unreadable(Exception):
    """A file this cannot take apart into rows with an id each."""


def rows(text):
    """(the words before the first row, {id: the row's text})."""
    head, *parts = re.split(r"(?m)^(?=- )", text)
    out = {}
    for x in parts:
        m = ID.search(x)
        if not m or m[1] in out:
            raise Unreadable(x.split("\n")[0])
        out[m[1]] = x.rstrip("\n") + "\n"
    return head, out


def fields(row):
    """{field: its text, less the two characters that begin its first line}, in the row's order."""
    out, key = {}, None
    for line in row.rstrip("\n").split("\n"):
        m = FIELD.match(line)
        if m:
            key = m[1]
            if key in out:
                raise Unreadable("%s twice in %s" % (key, row.split("\n")[0]))
            out[key] = line[2:]
        else:
            out[key] += "\n" + line
    return out


def pick(base, ours, theirs):
    """(the value, True where both sides changed it otherwise)."""
    if ours == theirs or theirs == base:
        return ours, False
    if ours == base:
        return theirs, False
    return ours, True


def row(base, ours, theirs):
    """The merged row, or None where a field was changed otherwise on both sides or stands twice."""
    whole, clash = pick(base, ours, theirs)
    if not clash:
        return whole
    try:
        b, o, t = fields(base) if base else {}, fields(ours), fields(theirs)
    except Unreadable:                                    # a field twice: a reader settles the row
        return None
    out = []
    for k in list(o) + [k for k in t if k not in o]:
        v, clash = pick(b.get(k), o.get(k), t.get(k))
        if clash:
            return None
        if v is not None:
            out.append(v)
    return "- " + "\n  ".join(out) + "\n"


def merge(base, ours, theirs):
    """(the merged file's text, the ids left between conflict marks)."""
    (hb, B), (ho, O), (ht, T) = rows(base), rows(ours), rows(theirs)
    head, clash = pick(hb, ho, ht)
    if clash:
        raise Unreadable("the words before the first row")
    after, last = {}, None
    for i in T:
        if i in O:
            last = i
        elif i not in B or T[i] != B[i]:          # new, or taken out by us and changed by them (STYLE 3)
            after.setdefault(last, []).append(T[i])
    out, left = [head] + after.get(None, []), []
    for i, x in O.items():
        if i not in T:
            if i not in B or x != B[i]:
                out.append(x)
        else:
            m = row(B.get(i), x, T[i])
            if m is None:
                left.append(i)
                m = "<<<<<<< ours\n%s=======\n%s>>>>>>> theirs\n" % (x, T[i])
            out.append(m)
        out += after.get(i, [])
    return "".join(out), left
