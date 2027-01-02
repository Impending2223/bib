"""The calendar patches, each shown with what it changed (the owner, Dec. 22, 2026): the files patches.html reads.

    PYTHONPATH=tools python3 -m bib.patchpages OUT [--jobs N] [--only PATCH.yaml ...] [--part K/N]
    PYTHONPATH=tools python3 -m bib.patchpages OUT --join N

writes OUT/patches.html (tools/patchview.html with the calendar page's styles), OUT/patches/index.json (the patches that
name calendar entries) and OUT/patches/p/PATCH.yaml.json.gz (each patch's entries, ready to show). Needs a clone with its
whole history. Everything but the marks is the calendar's own code (build.entry_html), so a citation block has its
footnotes and a work its long or short form as the calendar prints them.

STYLE
 1. A patch is a file in inbox/merged/. Its change is the difference between the commit that added that file and the
    commit before it, over the calendar entries the patch names. Where that commit holds none of the change, the one
    before it (some patches were filed after their change landed); LANDED gives the commits for the two this does not
    find.
 2. Both versions of an entry are printed as today's calendar would print them (the owner, Dec. 22, 2026, asked whether
    as then or as today: "As today's calendar"): today's works cards, registers and code, and a first citation judged by
    the version's own place on its page (Today, below).
 3. Marks (the owner, Dec. 22, 2026). Words only added: what was there is greyed, what is new is in full ink. Words only
    deleted: struck through. Both: new underlined, old struck, nothing greyed. Only thread tags, names, places or the
    dateline changed: everything else greyed. A changed thread tag is underlined (a dropped one struck). Name tags
    changed with no change to the "Names:" line get a "Name tags:" line. An entry with none of these changes is not
    shown. The claim map is never shown, and a change to it alone shows nothing.
 4. Which marks an entry takes is told from its data, so that a citation the page reprints (a full form gone to another
    footnote, an "id." come or gone, a new number) is not by itself a word added or deleted; the marks then go on the
    rendered words.
 5. A row of the claim map that joins a record no reader has read prints that record behind "To check:" (footnotes.py,
    STYLE 7): those words count as the entry's, so an entry whose only change is such a record is shown. Both versions are read
    against today's records (STYLE 2): a record found by its note's number alone, with no row, counts as there before.
"""
import argparse
import calendar
import datetime
import difflib
import functools
import gzip
import html
import json
import multiprocessing
import os
import re
import subprocess
import sys
import time
from html.parser import HTMLParser

from . import (build, calsplit, cjk, daybook, dayorder, firsts, footnotes, loose, perhaps, placepages, readmarks, store,
               smart, vispage, works, zhcite)

KEEP_FILES = 60          # section files' entries kept, and versions of entries, in each process
KEEP_VERSIONS = 12_000
LANDED = {   # the commits, oldest first, where the change is not in the filing commit or the one before it (STYLE 1)
    "2026-12-02-frus-1960-08-4.yaml": ["9348df17be631025131fb020f9d8875ec811b3cc"],
    "2026-12-03-frus-1960-ednotes-2.yaml": ["962c33a241d20e970b884f27a8ee054891ac3b7f",
                                            "10419e1d89be05913a21235c860d23dedfd19b97"],
}
CAL_FILE = re.compile(r"^lists/cal/(?!list\.yaml$|th\.yaml$)[\w.-]+\.yaml$")
NAMES_SENTENCE = re.compile(r"Names: .*?(?=\.\s+(?:Check|See|Made public|Also|Characters)\b|[.\s']*$)\.?", re.S)
WORD = re.compile(r"[㐀-鿿豈-﫿]|[^\W_]+(?:['’.,:]\d+)*(?:['’][^\W\d_]+)?|\S")


# ---------------------------------------------------------------- git

class Git:
    """Files and commits of the clone, the blobs through one `git cat-file --batch`."""

    def __init__(self, root):
        self.root, self._cat, self._pid, self._files = root, None, None, {}

    def run(self, *args):
        return subprocess.run(["git", "-C", self.root, "-c", "core.quotepath=off", *args], check=True,
                              capture_output=True).stdout.decode("utf-8")

    def read(self, what):
        """The text of a blob, by its name or as rev:path, or None."""
        if self._pid != os.getpid():                 # a forked worker keeps its own
            self._cat = subprocess.Popen(["git", "-C", self.root, "cat-file", "--batch"], stdin=subprocess.PIPE,
                                         stdout=subprocess.PIPE)
            self._pid = os.getpid()
        self._cat.stdin.write(f"{what}\n".encode("utf-8"))
        self._cat.stdin.flush()
        head = self._cat.stdout.readline().split()
        if head[-1] == b"missing":
            return None
        data = self._cat.stdout.read(int(head[2]) + 1)[:-1]
        return data.decode("utf-8")

    def history(self):
        """(patch name -> the commit that first added it, commit -> {sha, parent, date, message, added patches})."""
        out = self.run("log", "--diff-filter=A", "--no-renames", "--date=short", "--name-only",
                       "--format=%x01%H%x00%P%x00%ad%x00%s", "--", "inbox/merged")
        adding, commits = {}, {}
        for chunk in out.split("\x01")[1:]:
            head, _, names = chunk.partition("\n")
            sha, parents, date, message = head.split("\0")
            added = [n[len("inbox/merged/"):] for n in names.split("\n") if n.startswith("inbox/merged/")]
            commits[sha] = {"sha": sha, "parent": parents.split(" ")[0], "date": date, "message": message, "added": added}
            for n in added:
                adding[n] = sha                      # newest first: the last kept is the first that added it
        return adding, commits

    def commit(self, sha, commits):
        if sha not in commits:
            full, parents, date, message = self.run("log", "-1", "--date=short", "--format=%H%x00%P%x00%ad%x00%s",
                                                    sha).rstrip("\n").split("\0")
            added = self.run("diff-tree", "-r", "--no-renames", "--diff-filter=A", "--name-only", full + "^", full,
                             "--", "inbox/merged").split("\n")
            commits[sha] = {"sha": full, "parent": parents.split(" ")[0], "date": date, "message": message,
                            "added": [n[len("inbox/merged/"):] for n in added if n]}
        return commits[sha]

    def changed(self, sha, parent):
        """The calendar files a commit changed: [(the blob before, the blob after)], None where there is none."""
        out = self.run("diff-tree", "-r", "--no-renames", parent, sha, "--", "lists/cal")
        rows = [line.split("\t") for line in out.split("\n") if line]
        return [tuple(None if set(b) == {"0"} else b for b in head.split()[2:4])
                for head, path in rows if CAL_FILE.match(path)]

    def entries(self, blob):
        """{id: its text} of a section file, by its blob; the last read are kept, for the patches after this one that
        changed the same month."""
        got = self._files.pop(blob, None)
        if got is None:
            got = blocks(self.read(blob) if blob else "")
        self._files[blob] = got
        while len(self._files) > KEEP_FILES:
            del self._files[next(iter(self._files))]
        return got


# ---------------------------------------------------------------- a patch's change (STYLE 1)

def patch_ids(text):
    """The calendar ids a patch names, in order; and its `patch` and `by` lines."""
    ids, meta = {}, {}

    def put(x):
        if isinstance(x, str) and x.startswith("cal.") and not x.startswith("cal.thread."):
            ids[x] = True
    try:
        doc = store._parse_yaml("patch.yaml", text) or {}
        for op in store.as_list(doc.get("ops")):
            for v in (op or {}).values():
                if isinstance(v, dict):
                    put(v.get("id"))
                    put((v.get("entry") or {}).get("id") if isinstance(v.get("entry"), dict) else None)
                    put(v.get("keep"))
                    put(v.get("drop"))
        meta = {"patch": str(doc.get("patch") or ""), "by": str(doc.get("by") or "")}
    except (store.DataError, AttributeError):
        for m in re.finditer(r"\b(?:id|keep|drop): ['\"]?(cal\.[^\s'\",}\]]+)", text):
            put(m.group(1))
    return list(ids), meta


def blocks(text):
    """{id: its text} of a section file's entries: only those wanted are parsed."""
    into = {}
    for part in re.split(r"\n(?= {2}- id: )", text or ""):
        m = re.match(r" {2}- id: ['\"]?([^\s'\"]+)", part)
        if m:
            into[m.group(1)] = part.rstrip()
    return into


def change(git, name, adding, commits):
    """(info, [(id, block before or None, block after or None)]) of one patch."""
    ids, meta = patch_ids(git.read("HEAD:inbox/merged/" + name) or "")
    want = set(ids)
    info = {"name": name, "named": len(want), "landed": name in LANDED, **meta}
    if not want:
        return info, []

    def take(spans):
        before, after, seen, shas, others = {}, {}, {}, [], 0
        for sha in spans:
            c = git.commit(sha, commits)
            shas.append(c)
            others = max(others, len([n for n in c["added"] if n != name]))
            a, b = {}, {}
            for old, now in git.changed(c["sha"], c["parent"]):
                for blob, into in ((now, a), (old, b)):
                    held = git.entries(blob)
                    into.update((i, held[i]) for i in want & held.keys())
            for i in ids:
                if (i not in a and i not in b) or a.get(i) == b.get(i):
                    continue
                if i not in seen and i in b:
                    before[i] = b[i]
                if i in a:
                    after[i] = a[i]
                else:
                    after.pop(i, None)
                seen[i] = True
        return seen, before, after, shas, others

    seen, before, after, shas, others = take(LANDED.get(name) or [adding[name]])
    if not seen and name not in LANDED:              # filed after its change: the commit before the filing one
        earlier = take([shas[0]["parent"]])
        if earlier[0]:
            seen, before, after, shas = earlier[:4]
            info["landed"] = True
    info["commits"] = [{k: c[k] for k in ("sha", "date", "message")} for c in shas]
    info["others"] = others
    return info, [(i, before.get(i), after.get(i)) for i in ids if i in seen]


# ---------------------------------------------------------------- an entry as today's calendar prints it (STYLE 2)

class Firsts:
    """A first-appearance table (works.first_cites and its fellows), answering for the version being printed by that
    version's place on its page: it is the first unless an entry before it has the thing."""

    def __init__(self, today, table, pos):
        self.today, self.table, self.first = today, table, {}
        for eid, x in table:
            h, i = pos[eid]
            self.first[(h, x)] = min(i, self.first.get((h, x), i))

    def __contains__(self, key):
        eid, x = key
        if eid != self.today.eid:
            return key in self.table
        return self.today.at <= self.first.get((self.today.page, x), float("inf"))


class Today:
    """Today's series, printing any version of a calendar entry."""

    def __init__(self, say=lambda s: None):
        self.series = s = store.Series()
        self.lst = next(x for x in s.lists.values() if x.kind == "calendar")
        self.canon = store.polity_canon()
        self.text_html = build.list_text_html(s, self.lst.key, build.Linker(s))     # the calendar pages' own
        self.eid, self.page, self.at = None, 1, 0
        say("series read")
        rows = cjk.page_rows(s, self.lst)
        self.rows, self.pos = {}, {}
        for i, (h, e) in enumerate(rows):
            self.rows.setdefault(h, []).append((i, e))
            self.pos[e["id"]] = (h, i)
        firsts.warm(s)                               # what each entry holds, over the processors (firsts.py, par.py)
        for attr, make in (("_first_cites", works.first_cites), ("_first_cjk", cjk.firsts),
                           ("_first_terms", cjk.term_firsts), ("_first_zh", zhcite.firsts),
                           ("_first_full", lambda s: firsts.table(s, "_first_full"))):
            s.__dict__[attr] = Firsts(self, make(s), self.pos)
            say(attr[1:])
        placepages.gather(s)
        say("places")
        self.named_perhaps = {}                      # id -> the ids of the entries whose own `perhaps` names it
        for _, e in self.lst.entries():
            for x in perhaps.stored(e):
                self.named_perhaps.setdefault(x, []).append(e["id"])
        self.alias = {a: e["id"] for _, e in self.lst.entries() for a in e.get("aliases") or []}
        perhaps.links(self.lst)
        dayorder._see_map(self.lst)

    def parse(self, block):
        if block is None:
            return None
        e = (store._parse_yaml("entry.yaml", block) or [None])[0]
        return store.normalize_entry(e, canon=self.canon) if e else None

    def place(self, e):
        """(section, page, position on it) of a version of an entry."""
        s, eid = self.series, e["id"]
        hit = s.get(eid)
        hit = hit if hit and hit[0] is self.lst and hit[2]["id"] == eid else None
        if hit and eid in self.pos and all(str(hit[2].get(k)) == str(e.get(k))
                                           for k in ("date", "at", "when", "time", "time_range", "thread")):
            return (hit[1], *self.pos[eid])
        day = str(loose.place_iso(e))
        h = calsplit.half_of_date(self.lst, day) if calsplit.cfg(self.lst) else 1
        rows = self.rows.get(h) or next(iter(self.rows.values()))
        lo, hi = 0, len(rows)
        while lo < hi:                               # the first entry of the page dated after it
            mid = (lo + hi) // 2
            if str(loose.place_iso(rows[mid][1])) <= day:
                lo = mid + 1
            else:
                hi = mid
        near = rows[min(lo, len(rows) - 1)]
        at = near[0] - 0.5 if lo < len(rows) else near[0] + 0.5
        return (hit[1] if hit else s.get(near[1]["id"])[1]), h, at

    def html(self, e):
        """The entry's <li>, as its calendar page would print it (its quotation marks curled, smart.py)."""
        s, lst, eid = self.series, self.lst, e["id"]
        sec, self.page, self.at = self.place(e)
        self.eid = eid
        see, idx = dayorder._see_map(lst)
        maybe = perhaps.links(lst)
        each = placepages._C["each"]
        outside = vispage.c_html, daybook.SERIES, calsplit.CUR["half"]
        saved = []                                   # (table, what it held for this id, whether it held anything)

        def put(table, value):
            saved.append((table, table.get(eid), eid in table))
            table[eid] = value
        try:
            now = idx.get(eid)

            def real(ids):                           # ids as written -> the entries they mean today
                return dict.fromkeys(x for x in (self.alias.get(str(i), str(i)) for i in store.as_list(ids))
                                     if x in idx and x != eid)
            mine = real(e.get("follows"))
            if now is None or list(mine) != list(real(now.get("follows"))):   # the version's own "See" (dayorder STYLE 8)
                theirs = [x for x in see.get(eid, []) if eid in (self.alias.get(str(i), str(i))
                                                                for i in store.as_list(idx[x].get("follows")))]
                put(idx, e)
                put(see, sorted(dict.fromkeys([*mine, *theirs]),
                                key=lambda x: (str(idx[x].get("date") or ""), 0 if x in mine else 1, x)))
            if now is None or perhaps.stored(e) != perhaps.stored(now):
                put(maybe, list(dict.fromkeys(perhaps.stored(e) + self.named_perhaps.get(eid, []))))
            put(each, placepages.where(s, lst, e))
            readmarks.HASH.pop(eid, None)
            vispage.c_html = lambda *a, **k: None    # no claims' spans: nothing here hides a claim
            daybook.SERIES = s                       # as the build sets it: the "Places:" line reads it
            calsplit.CUR["half"] = calsplit.half_of_entry(lst, sec, e) or 1
            rub = daybook.rubric(lst, e, build.thread_name)
            return smart.smarten(build.entry_html(s, lst, sec, e, self.text_html, rubric=rub))
        finally:                                     # everything as it was, for the next entry
            for table, held, had in reversed(saved):
                if had:
                    table[eid] = held
                else:
                    table.pop(eid, None)
            readmarks.HASH.pop(eid, None)
            vispage.c_html, daybook.SERIES, calsplit.CUR["half"] = outside
            self.eid = None


def plain_li(e):
    """An entry the renderer cannot print (an old shape of the data): its words as written."""
    words = [str(x) for x in store.as_list(e.get("c"))] + [str(e.get("n") or "")]
    return (f'<li><span class="c"><i>{html.escape(str(e.get("when") or ""))}</i> {html.escape(words[0] if words else "")}'
            f'</span>' + "".join(f'<span class="n">{html.escape(w)}</span>' for w in words[1:] if w) + "</li>")


# ---------------------------------------------------------------- what changed, told from the data (STYLE 3, 4)

def source_words(text):
    text = re.sub(r"\[\[(w\.[^\]|]+)(?:\|[^\]]*)?\]\]", r" work:\1 ", str(text or ""))
    text = re.sub(r"\[\[([^\]|]+)(?:\|[^\]]*)?\]\]", r" ref:\1 ", text)
    text = re.sub(r"\[([^\[\]]+)\]\(((?:[^()\s]|\([^()\s]*\))+)\)", r"\1 url:\2 ", text)
    return WORD.findall(re.sub(r"\{\d+\}", "", text))


def fields(e, series=None):
    """(the words of the text, {what else is printed: its words}); with the series, the records its rows bring (STYLE 5)."""
    gl = e.get("gloss") or {}
    gl = gl if isinstance(gl, dict) else {"text": gl}
    note = str(e.get("n") or "")
    names = " ".join(m.group(0) for m in NAMES_SENTENCE.finditer(note))
    text = []
    for part in (*store.as_list(e.get("c")), e.get("r"), e.get("polls_close"), e.get("when"),
                 NAMES_SENTENCE.sub("", note), gl.get("title"), *store.as_list(gl.get("text"))):
        text += source_words(part) + ["¶"] if part else []
    for k in ("follows", "perhaps"):
        text += [f"{k}:{x}" for x in store.as_list(e.get(k))]
    if e.get("conflict"):
        text.append("conflict")
    for _, item in footnotes.unread(series, e)[0] if series is not None else []:
        text += source_words(item) + ["¶"]
    other = {"names": source_words(names),
             "place": [str(x) for x in store.as_list(e.get("place"))],
             "time": [f"{k}:{e[k]}" for k in ("date", "time", "time_range", "time_zone", "time_band") if e.get(k)],
             "threads": [str(x) for x in [e.get("thread"), *store.as_list(e.get("also"))] if x],
             "tags": sorted(str(t)[5:] for t in store.as_list(e.get("tags")) if str(t).startswith("name:"))}
    return text, other


def added_deleted(a, b):
    ops = {op for op, *_ in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes()}
    return bool(ops & {"insert", "replace"}), bool(ops & {"delete", "replace"})


def modes(before, after, series=None):
    """None where nothing printed changed; else what is marked."""
    if before is None or after is None:
        return {"new": before is None, "gone": after is None, "underline": False, "grey": False, "strike": after is None}
    (ta, oa), (tb, ob) = fields(before, series), fields(after, series)
    added, deleted = added_deleted(ta, tb)
    text = added or deleted
    other = False
    for k in oa:
        a, d = added_deleted(oa[k], ob[k])
        added, deleted, other = added or a, deleted or d, other or a or d
    if not (text or other):
        return None
    return {"new": False, "gone": False, "underline": added and deleted, "strike": deleted,
            "grey": not text or not deleted}


# ---------------------------------------------------------------- the marks on the rendered words

BLOCK = {("li", ""), ("span", "c"), ("span", "n"), ("span", "r"), ("span", "glp"), ("span", "rubrow"), ("span", "s rub")}


class Words(HTMLParser):
    """An entry's HTML as items (tags as written, texts unescaped), and its words: each with its item, its place in
    the text, its key, and its block."""

    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.items, self.words, self.stack, self.blocks = [], [], [], []
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = a.get("class") or ""
        if (tag, cls if tag == "span" else "") in BLOCK:
            self.blocks.append([tag, self.get_starttag_text(), len(self.items), None])
            block = len(self.blocks) - 1
        else:
            block = None
        self.stack.append((tag, cls, a.get("href") or "", block))
        self.items.append(["tag", self.get_starttag_text()])

    def handle_endtag(self, tag):
        while self.stack:
            t, _, _, block = self.stack.pop()
            if block is not None:
                self.blocks[block][3] = len(self.items)
            if t == tag:
                break
        self.items.append(["tag", f"</{tag}>"])

    def handle_data(self, data):
        n = len(self.items)
        self.items.append(["text", data])
        if any(t == "a" and c.split()[:1] in (["pl"], ["rt"]) for t, c, _, _ in self.stack):
            return                                   # the permalink's box; a thread's name (marked by itself)
        number = any((t == "sup" and c == "fm") or (t == "a" and c == "fk") for t, c, _, _ in self.stack)
        italic = any(t in ("i", "em") for t, _, _, _ in self.stack)
        href = next((h for t, _, h, _ in self.stack if t == "a" and h.startswith(("http", "works"))), "")
        block = next((b for _, _, _, b in reversed(self.stack) if b is not None), None)
        for m in WORD.finditer(data):
            key = "¶number" if number else (m.group(0), italic, href)
            self.words.append({"item": n, "start": m.start(), "end": m.end(), "key": key, "text": m.group(0),
                               "italic": italic, "number": number, "block": block})


def difference(a, b):
    """[(op, i, j)] over the words' keys: '=' both, '+' b[j], '-' a[i]; a lone short word or mark that happens to match
    inside a rewritten passage is taken as rewritten with the rest."""
    out = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, [w["key"] for w in a], [w["key"] for w in b],
                                                      autojunk=False).get_opcodes():
        if op == "equal":
            out += [("=", i1 + k, j1 + k) for k in range(i2 - i1)]
        else:
            out += [("-", i, None) for i in range(i1, i2)] + [("+", None, j) for j in range(j1, j2)]
    folded, k = [], 0
    while k < len(out):
        if out[k][0] == "=" and folded and folded[-1][0] != "=" and k + 1 < len(out) and out[k + 1][0] != "=" \
                and len(b[out[k][2]]["text"]) <= 2 and any(o == "-" for o, *_ in folded[-3:]) \
                and any(o == "+" for o, *_ in folded[-3:]):
            folded += [("-", out[k][1], None), ("+", None, out[k][2])]
        else:
            folded.append(out[k])
        k += 1
    return folded


def span(cls, inner):
    return f'<span class="{cls}">{inner}</span>' if cls else inner


def struck(words):
    out = []
    for k, w in enumerate(words):
        t = html.escape(w["text"], quote=False)
        gap = " " if k and w["spaced"] else ""
        out.append(gap + (f"<i>{t}</i>" if w["italic"] else t))
    return span("del", "".join(out))


def marked(before, after, mode):
    """The after version's HTML with the marks; before's struck words put in where they stood."""
    a, b = Words(before), Words(after)
    for side in (a, b):
        last = None
        for w in side.words:
            data = side.items[w["item"]][1]
            w["spaced"] = w["start"] > 0 and data[w["start"] - 1].isspace() or (
                w["start"] == 0 and last is not None and side.items[last][1][-1:].isspace())
            last = w["item"]
    cls, gone_after, loose_runs = {}, {}, []
    ops = difference(a.words, b.words)
    prev = -1                                        # the last word of `after` passed
    k = 0
    while k < len(ops):
        op, i, j = ops[k]
        if op == "=":
            cls[j], prev = ("old" if mode["grey"] else ""), j
        elif op == "+":
            cls[j], prev = ("u" if mode["underline"] else ""), j
        else:
            run = []
            while k < len(ops) and ops[k][0] == "-":
                run.append(ops[k][1])
                k += 1
            if mode["strike"]:
                words = [a.words[x] for x in run if not a.words[x]["number"]]
                blk = a.words[run[0]]["block"]
                whole = blk is not None and {x for x, w in enumerate(a.words) if w["block"] == blk} <= set(run)
                if words and whole:
                    loose_runs.append((prev, a.blocks[blk][1], a.blocks[blk][0], words))
                elif words:
                    gone_after.setdefault(prev, []).extend(words)
            continue
        k += 1
    by_item = {}
    for j, w in enumerate(b.words):
        by_item.setdefault(w["item"], []).append(j)
    after_item = {}                                  # item index -> struck blocks to put after it
    for prev, start, tag, words in loose_runs:
        blk = b.words[prev]["block"] if prev >= 0 else None
        at = b.blocks[blk][3] if blk is not None else len(b.items) - 2
        if tag == "li" and (blk is None or b.blocks[blk][0] != "li"):
            start, tag = '<span class="n">', "span"
        elif tag != "li" and blk is not None and b.blocks[blk][0] == "li":
            at += 1                                  # past the list of footnotes
        start = re.sub(r' id="[^"]*"', "", start)
        after_item.setdefault(at, []).append(f"{start}{struck(words)}</{tag}>")
    out = []
    head = struck(gone_after[-1]) + " " if -1 in gone_after else ""
    for n, (kind, data) in enumerate(b.items):
        if kind == "tag":
            out.append(data)
        else:
            pieces, last, run = [], 0, None
            for j in by_item.get(n, []):
                w = b.words[j]
                c = "" if w["number"] and cls[j] == "old" and not mode["grey"] else cls[j]
                gap = html.escape(data[last:w["start"]], quote=False)
                t = html.escape(w["text"], quote=False)
                if run and run[0] == c:
                    run[1] += gap + t
                else:
                    if run:
                        pieces.append(span(*run))
                    pieces.append(gap)
                    run = [c, t]
                last = w["end"]
                if j in gone_after:
                    pieces.append(span(*run))
                    pieces.append(" " + struck(gone_after[j]))
                    run = None
            if run:
                pieces.append(span(*run))
            pieces.append(html.escape(data[last:], quote=False))
            if head and by_item.get(n):
                pieces.insert(0, head)
                head = ""
            out.append("".join(pieces))
        out.extend(after_item.get(n, []))
    return "".join(out)


RUBRIC_LINK = re.compile(r'<a class="rt" href="#[^"]*\.thread\.([^"]+)">(.*?)</a>')


def thread_marks(page, lst, before, after, mode):
    """The rubric's thread names: a new one underlined, a dropped one struck after the rest (STYLE 3)."""
    old = fields(before)[1]["threads"] if before else []
    new = fields(after)[1]["threads"] if after else []

    def sub(m):
        slug = m.group(1)
        if mode["new"]:
            return m.group(0)
        if mode["gone"]:
            return span("del", m.group(0))
        return span("u" if slug not in old else "old" if mode["grey"] else "", m.group(0))
    page = RUBRIC_LINK.sub(sub, page)
    dropped = [] if mode["new"] or mode["gone"] else [s for s in old if s not in new]
    if dropped:
        names = " · ".join(span("del", html.escape(build.thread_name(lst, s))) for s in dropped)
        ms = list(RUBRIC_LINK.finditer(page))
        if ms:
            end = ms[-1].end()
            end += 7 if page[end:end + 7] == "</span>" else 0
            page = page[:end] + " · " + names + page[end:]
    return page


def tags_line(before, after, mode):
    """"Name tags:" where the name tags changed and the "Names:" line did not (STYLE 3)."""
    if before is None or after is None:
        return ""
    a, b = fields(before)[1], fields(after)[1]
    if a["tags"] == b["tags"] or a["names"] != b["names"]:
        return ""
    kept = "old" if mode["grey"] else ""
    out = [span(kept, "Name tags:")]
    out += [span(kept, html.escape(t)) for t in a["tags"] if t in b["tags"]]
    out += [span("del", html.escape(t)) for t in a["tags"] if t not in b["tags"]]
    out += [span("u" if mode["underline"] else "", html.escape(t)) for t in b["tags"] if t not in a["tags"]]
    return f'<span class="n">{" ".join(out)}</span>'


def links_home(page):
    """A link within the calendar's page, to the page that holds it (patches.html stands beside them)."""
    page = re.sub(r'href="#(cal\.[^"]+)"', r'href="e.html#\1"', page)
    return re.sub(r'href="#(cal[0-9A-Za-z-]*)(\.thread\.[^"]*)"', r'href="\1.html#\1\2"', page)


def heading(e):
    """[year, month, day] above an entry."""
    d = str(e.get("date") or "")
    year = d[:4]
    month = calendar.month_name[int(d[5:7])] + " " + year if len(d) >= 7 else ""
    if e.get("at"):
        day = str(e.get("when"))
    elif len(d) == 10:
        day = datetime.date.fromisoformat(d)
        day = f"{calendar.day_name[day.weekday()]}, {daybook.day_label(day, False)}"
    elif len(d) == 7:
        day = calendar.month_name[int(d[5:7])]
    else:
        day = year
    return [year, month, day]


class Versions:
    """The versions of entries, by their text: each read once and printed once while kept, since the version one patch
    leaves is most often the one the next patch of the entry begins from."""

    def __init__(self, today):
        self.read = functools.lru_cache(KEEP_VERSIONS)(today.parse)
        self.today, self.printed = today, functools.lru_cache(KEEP_VERSIONS)(self._printed)

    def _printed(self, block):
        """(its <li>, the fault of an old shape of the data or None)."""
        v = self.read(block)
        try:
            return self.today.html(v), None
        except Exception as err:                     # noqa: BLE001: an old shape of the data
            return plain_li(v), f"{v.get('id')}: {type(err).__name__}: {err}"


def entry_row(versions, was, now):
    """{h, html} for one entry's change, from its text before and after, or None where nothing printed changed; `sort`
    for the calendar's order."""
    today, before, after = versions.today, versions.read(was), versions.read(now)
    mode = modes(before, after, today.series)
    if mode is None:
        return None
    e = after or before

    new, bad = versions.printed(was if after is None else now)
    old, bad2 = versions.printed(was) if before is not None and after is not None else (new, None)
    if mode["gone"]:
        body = marked(new, "<li></li>", {"grey": False, "underline": False, "strike": True})
    elif mode["new"]:
        body = new
    else:
        body = marked(old, new, mode)
    body = thread_marks(body, today.lst, before, after, mode)
    line = tags_line(before, after, mode)
    box = re.search(r'<a [^>]*class="pl"[^>]*>.*?</a>', new)
    rv = re.search(r' data-rv="([0-9a-f]+)"', new)
    body = re.sub(r'<a [^>]*class="pl"[^>]*>.*?</a>', "", body)
    inner = body[body.index(">") + 1:body.rindex("</li>")]
    attrs = ' class="sub"' if e.get("part_of") else ""
    tail = ""
    if not mode["gone"] and rv:
        attrs += f' data-id="{html.escape(e["id"])}" data-rv="{rv.group(1)}"'
        tail = re.sub(r">[^<]*</a>$", ">\u25a1</a>", box.group(0)) if box else ""
    _, page, at = today.place(e)
    return {"h": heading(e), "html": links_home(smart.smarten(f"<li{attrs}>{inner}{line}{tail}</li>")), "sort": [page, at, e["id"]],
            "kind": "new" if mode["new"] else "removed" if mode["gone"] else "changed",
            "bad": bad or bad2}


# ---------------------------------------------------------------- the files

def styles():
    """The calendar page's styles (build.py's pages: list.html, then the styles the pages with days add)."""
    from . import dateline, permalink
    page = open(os.path.join(build.TEMPLATES, "list.html"), encoding="utf-8").read()
    base = "".join(re.findall(r"<style[^>]*>.*?</style>", page, re.S))
    return base + daybook.STYLE + footnotes.STYLE + dateline.STYLE + permalink.style()


WORK = {}


def one(name):
    """One patch's file; (name, its line for the index, the renders that failed)."""
    versions, git, out = WORK["versions"], WORK["git"], WORK["out"]
    info, pairs = change(git, name, WORK["adding"], WORK["commits"])
    if not info["named"]:
        return name, None, []
    rows, bad = [], []
    counts = {"new": 0, "changed": 0, "removed": 0}
    for _, was, now in pairs:
        row = entry_row(versions, was, now)
        if row is None:
            continue
        counts[row.pop("kind")] += 1
        failed = row.pop("bad")
        if failed:
            bad.append(failed)
        rows.append(row)
    rows.sort(key=lambda r: r.pop("sort"))
    info.update(counts=counts, silent=info["named"] - len(rows))
    blob = json.dumps({"info": info, "rows": rows}, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    with open(os.path.join(out, "patches", "p", name + ".json.gz"), "wb") as f:
        f.write(gzip.compress(blob, 6, mtime=0))
    return name, {"n": name, "shown": len(rows)}, bad


CHUNK = 16            # patches handed out together: neighbours share versions and files


def part_of(names, part):
    """The names the K-th of N machines makes ("2/3"): every N-th run of CHUNK, so that each has old patches and new."""
    k, n = (int(x) for x in part.split("/"))
    if not 1 <= k <= n:
        raise ValueError(f"--part {part}: K/N, K from 1 to N")
    return [x for i, x in enumerate(names) if i // CHUNK % n == k - 1]


def join(out, n):
    """The N parts' indexes (index-K.json, their files all put in OUT) made one, index.json."""
    parts = [os.path.join(out, "patches", f"index-{k}.json") for k in range(1, n + 1)]
    rows = []
    for p in parts:                                  # one not there: an error, so that no patch is left out unsaid
        with open(p, encoding="utf-8") as f:
            rows += json.load(f)
    with open(os.path.join(out, "patches", "index.json"), "w", encoding="utf-8") as f:
        json.dump(sorted(rows, key=lambda x: x["n"]), f, separators=(",", ":"))
    for p in parts:
        os.remove(p)
    return len(rows)


def main(argv=None):
    ap = argparse.ArgumentParser(prog="patchpages", description=__doc__.split("\n")[0])
    ap.add_argument("out")
    ap.add_argument("--jobs", type=int, default=min(4, os.cpu_count() or 1))
    ap.add_argument("--only", nargs="+", metavar="PATCH", help="these patches alone")
    ap.add_argument("--part", metavar="K/N", help="the K-th of N shares, for N machines at once; its index is index-K.json")
    ap.add_argument("--join", type=int, metavar="N", help="make one index of the N shares' in OUT; nothing else")
    a = ap.parse_args(argv)
    if a.join:
        print(f"{join(a.out, a.join)} patches, from {a.join} parts")
        return
    t0 = time.time()

    def say(what):
        print(f"{time.time() - t0:7.1f}s {what}", flush=True)
    git = Git(store.ROOT)
    if git.run("rev-parse", "--is-shallow-repository").strip() == "true":
        sys.exit("patchpages: this clone has not the whole history (git fetch --unshallow)")
    adding, commits = git.history()
    names = a.only or sorted(n for n in os.listdir(os.path.join(store.ROOT, "inbox", "merged"))
                             if n.endswith(".yaml") and n in adding)
    if a.part:
        names = part_of(names, a.part)
    os.makedirs(os.path.join(a.out, "patches", "p"), exist_ok=True)
    WORK.update(git=git, adding=adding, commits=commits, out=a.out, versions=Versions(Today(say)))
    if a.jobs > 1 and len(names) > 1 and "fork" in multiprocessing.get_all_start_methods():
        with multiprocessing.get_context("fork").Pool(a.jobs) as pool:
            done = pool.map(one, names, chunksize=CHUNK)
    else:
        done = [one(n) for n in names]
    index = sorted((line for _, line, _ in done if line), key=lambda x: x["n"])
    own = f"index-{a.part.split('/')[0]}.json" if a.part else "index.json"
    with open(os.path.join(a.out, "patches", own), "w", encoding="utf-8") as f:
        json.dump(index, f, separators=(",", ":"))
    page = open(os.path.join(store.ROOT, "tools", "patchview.html"), encoding="utf-8").read()
    with open(os.path.join(a.out, "patches.html"), "w", encoding="utf-8") as f:
        from . import dateline
        f.write(page.replace("<!-- the calendar page's styles -->", styles())
                .replace("<!-- the calendar page's scripts -->", dateline.SCRIPT))
    bad = [b for _, _, bs in done for b in bs]
    size = sum(os.path.getsize(os.path.join(a.out, "patches", "p", x["n"] + ".json.gz")) for x in index)
    say(f"{len(index)} patches, {sum(x['shown'] for x in index)} entries shown, {size / 1e6:.1f} MB; "
        f"{len(bad)} entries the calendar's code could not print")
    for b in bad[:12]:
        print("  " + b[:200])


if __name__ == "__main__":
    main()
