"""The names, places and titles of sources in Cyrillic brought to their settled form (rules/languages.md, L9 to L11; the
owner, Dec. 20, 2026, rules/owner-words/2026-12.md, "Russian romanization"). Dry unless told: it prints the counts and
writes nothing.

    python3 -I tools/names/russian.py               the counts by kind of change, and what is left for a reader
    python3 -I tools/names/russian.py --show        every text it would change, before and after
    python3 -I tools/names/russian.py --sample 40   that many of them, drawn at random (the same ones each time)
    python3 -I tools/names/russian.py --report      notes/names/russian-romanization.tsv: a row a form, old and new, with
                                                    its count by place; then the forms waiting for the owner, and those
                                                    left as printed
    python3 -I tools/names/russian.py --write       the tree changed. Run it alone, with no merge at work; then
                                                    tools/names/table.py, then ./bib check

STYLE
1. The forms are tools/bib/cyrillic.py's: sources/cyrillic-names.tsv (each spelling with its Cyrillic) and
   sources/romanized-names-kept.tsv. The program makes up no form and finds none by its look: a name the file has not is
   not changed. To settle another name, add its row and run this again.
2. What is changed: the calendar's lines, notes, glosses, short titles and variants; the lists' subject lines, roles and
   notes; the register's names; the gazetteer's names; the names shown in sources/frus-joins.yaml, which repeat Part
   III's. Nowhere in a quotation, a title printed in Latin letters, a link, a [[ ]], or a cite of a work under its
   author's printed name (cyrillic.py, STYLE 9). Never an id, a key, a tag, a file's name or an address.
3. A title: on a card, and in any text that gives '*Latin letters* Cyrillic', it is written again from its Cyrillic
   (cyrillic.py, STYLE 4). An italic title the file lists (a newspaper, a journal) takes its settled form. A card with
   no Cyrillic keeps its title until a reader gives the Cyrillic from a source that prints it. The author or editor of
   a card with Cyrillic, printed in Cyrillic too, is written by the table; every other card's as printed. In a card's
   note a publisher or a series, not in italics, is changed as well.
4. A listing that shows its card's citation (`work:`) is changed only in what its own file holds: the card is the card's.
5. A line is set with its cut marks, and a claim map that was fresh stays so (take_wikidata.line): a spelling moves no
   punctuation.
6. A register row whose settled name is another man's in FRUS's lists names him in `apart` (APART).
7. The old form stays findable: `key` in sources/cyrillic-names.tsv keeps the name entry's key, the spellings of a
   surname are all forms of the person (cyrillic.variants), and a place takes its old key as an alias in the gazetteer.
8. A second run changes nothing: a settled form is no old form (tests/unit/test_cyrillic.py holds the file to it).
"""
import argparse
import os
import random
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from bib import claims, cuts, cyrillic as C, lives, store  # noqa: E402

REG = os.path.join(ROOT, "sources", "people.yaml")
PLACES = os.path.join(ROOT, "sources", "places.yaml")
JOINS = os.path.join(ROOT, "sources", "frus-joins.yaml")
OUT = os.path.join(ROOT, "notes", "names", "russian-romanization.tsv")


class Run:
    def __init__(self):
        self.count = defaultdict(Counter)        # (old, new, kind) -> {part of the tree: uses}
        self.left = defaultdict(Counter)         # (form, why) -> uses
        self.first = {}                          # (old, new) or (form, why) -> the first id
        self.changed = []                        # (id, field, before, after)

    def text(self, t, where, part, prose=True, plain_titles=False, line=False):
        """The text with its settled forms, counted."""
        if not isinstance(t, str) or not t:
            return t
        spans, left = C.spans(t, prose, line)
        kinds = {a: "name" for a, _, _ in spans}
        for a, b, now, new in C.in_text(t):
            if new is None:
                self.left[(now, "the title does not answer to its Cyrillic")][part] += 1
                self.first.setdefault((now, "the title does not answer to its Cyrillic"), where)
            elif new != now:
                spans = [s for s in spans if not a <= s[0] < b] + [(a, b, new)]
                kinds[a] = "title with its Cyrillic"
        if plain_titles:
            for (f, k), new in C.changes().items():
                if k == "title":
                    for m in re.finditer(r"(?<![\w*])" + re.escape(f) + r"(?![\w*])", t):
                        spans.append((m.start(), m.end(), new))
        for a, _, _ in spans:
            if t[a - 1:a] == "*" and kinds.get(a) == "name" or a not in kinds:
                kinds[a] = "title"
        for a, b, why in left:
            self.left[(t[a:b], why)][part] += 1
            self.first.setdefault((t[a:b], why), where)
        for a, b, new in sorted(spans, reverse=True):
            self.count[(t[a:b], new, kinds[a])][part] += 1
            self.first.setdefault((t[a:b], new), where)
            t = t[:a] + new + t[b:]
        return t

    def deep(self, v, where, part):
        """The same through a gloss or a list of variants: every string but a key, a witness's card or a place in it."""
        if isinstance(v, list):
            return [self.deep(x, where, part) for x in v]
        if isinstance(v, dict):
            return {k: x if k in ("witness", "unit", "at") else self.deep(x, where, part) for k, x in v.items()}
        return self.text(v, where, part)

    def note(self, where, field, old, new):
        if old != new:
            self.changed.append((where, field, old, new))
        return old != new


def set_line(e, new):
    """The line set with its marks; a claim map that was fresh stays fresh (STYLE 5)."""
    src, old = e.get("src"), e.get("c") or ""
    fresh = isinstance(src, dict) and src.get("c") == claims.chash(old)
    cuts.set_line(e, new)
    if fresh and len(claims.units(old)) == len(claims.units(e["c"])):
        e["src"] = dict(src, c=claims.chash(e["c"]))


def calendar(series, run):
    secs = {}
    for sec, e in series.lists["cal"].entries():
        ch = False
        if isinstance(e.get("c"), str):
            now = cuts.insert(e["c"], e["cuts"]) if e.get("cuts") else e["c"]
            new = run.text(now, e["id"], "calendar lines", line=True)
            if run.note(e["id"], "c", now, new):
                set_line(e, new)
                ch = True
        for f in ("n", "s", "short", "gloss", "variants"):
            if e.get(f):
                new = run.deep(e[f], e["id"], "calendar notes")
                if run.note(e["id"], f, e[f], new):
                    e[f] = new
                    ch = True
        if ch:
            secs[id(sec)] = sec
    return list(secs.values())


def lists(series, run):
    secs = {}
    for lst in series.lists.values():
        if lst.key == "cal":
            continue
        for sec, e in lst.entries():
            own = store.stored_form(e)                       # STYLE 4
            ch = False
            for f in ("s", "r", "n", "c"):
                if not own.get(f):
                    continue
                old = own[f]
                new = [run.text(x, e["id"], "lists", prose=f != "c") for x in store.as_list(old)]
                new = new if isinstance(old, list) else new[0]
                if run.note(e["id"], f, old, new):
                    own[f] = new
                    ch = True
            if ch:
                for k in [k for k in e if not k.startswith("_") or k == "_derived"]:
                    del e[k]
                e.update(own)
                secs[id(sec)] = sec
    return list(secs.values())


def cards(series, run):
    files = set()
    for cid, card in series.works.cards.items():
        ch = False
        titles = C.card_titles(card)
        for f, now, new in titles:
            if new is None:
                run.left[(now, "the title does not answer to its Cyrillic")]["cards"] += 1
                run.first.setdefault((now, "the title does not answer to its Cyrillic"), cid)
        for f, now, new in titles:
            if f == "title" and new and new != now:
                run.count[(now, new, "title with its Cyrillic")]["cards"] += 1
                run.first.setdefault((now, new), cid)
                ch |= run.note(cid, f, card[f], new)
                card[f] = new
        for f in ("c", "n") + (("author", "editor", "translator") if titles else ()):
            old = card.get(f)
            if not old or f == "c" and not titles:
                continue
            new = [run.text(x, cid, "cards", plain_titles=f == "n") if isinstance(x, str) else x
                   for x in store.as_list(old)]
            new = new if isinstance(old, list) else new[0]
            if run.note(cid, f, old, new):
                card[f] = new
                ch = True
        if ch:
            files.add(cid)
    return files


def scalar(s):
    return "'" + s.replace("'", "''") + "'" if re.search(r"^[\"'\[{*&!|>%@`#-]|: | #|[,\[\]{}]|:$", s) else s


def register(run):
    """The register's text, the names in their settled form (each row in its place, its key as it was)."""
    ch, out = C.changes(), []
    for ln in open(REG, encoding="utf-8"):
        m = re.match(r"^([a-z0-9-]+): \{name: ('(?:[^']|'')*'|\"[^\"]*\"|[^,}]+)", ln)
        if m:
            old = str(store.yaml.safe_load(m.group(2)))
            new = ch.get((old, "person"))
            if new:
                run.count[(old, new, "name")]["register"] += 1
                run.first.setdefault((old, new), m.group(1))
                run.note(m.group(1), "name", old, new)
                ln = ln[:m.start(2)] + scalar(new) + ln[m.end(2):]
                other = APART.get(m.group(1))
                if other and "apart:" not in ln:
                    ln = re.sub(r"\}\s*$", f", apart: [{other}]}}\n", ln)
        out.append(ln)
    return "".join(out)


def gazetteer(run):
    """The gazetteer's text: a place's name settled, and the key of each old form an alias of the place (STYLE 7)."""
    text = open(PLACES, encoding="utf-8").read()
    rows = store.yaml.safe_load(text)
    held = {str(k) for r in rows for k in [r["key"], *store.as_list(r.get("aliases"))]}
    for (old, kind), new in C.changes().items():
        if kind != "place":
            continue
        row = next((r for r in rows if r.get("name") in (old, new)), None)
        if row is None:
            continue
        if row["name"] == old:
            run.count[(old, new, "name")]["gazetteer"] += 1
            run.note(row["key"], "name", old, new)
            text = re.sub(rf"(?m)^(- key: {re.escape(row['key'])}\n  name: ).*$", lambda m: m.group(1) + scalar(new), text)
        k = store.slug(old, 99)
        if k not in held:
            al = [*store.as_list(row.get("aliases")), k]
            run.note(row["key"], "aliases", row.get("aliases"), al)
            block = re.search(rf"(?m)^- key: {re.escape(row['key'])}\n(?:  .*\n)*", text)
            b = re.sub(r"(?m)^  aliases: .*\n", "", block.group(0)) + f"  aliases: [{', '.join(al)}]\n"
            text = text[:block.start()] + b + text[block.end():]
    return text


def joins(run):
    ch, out = C.changes(), []
    for ln in open(JOINS, encoding="utf-8"):
        m = re.match(r"^(    name: )(.*)$", ln)
        if m and (m.group(2), "person") in ch:
            new = ch[(m.group(2), "person")]
            run.note("frus-joins", "name", m.group(2), new)
            ln = f"{m.group(1)}{scalar(new) if ': ' in new else new}\n"
        out.append(ln)
    return "".join(out)


# A register row whose settled name is another man's in FRUS's lists: the other man's key, for the row's `apart`.
APART = {"ilyichev": "ilichev-ivan-ivanovich"}           # Leonid F. Ilyichev, the party's secretary; the ambassador


PARTS = ("calendar lines", "calendar notes", "lists", "cards", "register", "gazetteer")


def waiting_counts(series):
    """{form: Counter} of the forms the owner has still to settle (cyrillic.py, STYLE 7), quotations and links aside; a
    title inside its italics."""
    rows = {r["form"]: r for r in C.names() if C.waiting(r)}
    rx = re.compile(r"(?<![\w'’-])(?:" + "|".join(re.escape(f) for f in sorted(rows, key=len, reverse=True))
                    + r")(?=s?(?![\w-]))")
    out = defaultdict(Counter)
    for lst in series.lists.values():
        for _, e in lst.entries():
            for f in ("s", "c", "n", "r"):
                for t in store.as_list(e.get(f)):
                    if not isinstance(t, str):
                        continue
                    b = C.MASK.sub(lambda m: m.group(0) if m.group(0)[1:-1] in rows and m.group(0)[0] == "*"
                                   else " " * len(m.group(0)), t)
                    for m in rx.finditer(b):
                        part = {"c": "calendar lines"}.get(f, "calendar notes") if lst.key == "cal" else "lists"
                        out[m.group(0)][part] += 1
    return rows, out


def report(series, run):
    rows = [("status", "old", "new", "kind", *PARTS, "all", "first")]

    def line(status, old, new, kind, c, first):
        rows.append((status, old, new, kind, *(str(c[p]) for p in PARTS), str(sum(c.values())), first))
    for (old, new, kind), c in sorted(run.count.items(), key=lambda x: (-sum(x[1].values()), x[0])):
        line("changed", old, new, kind, c, run.first.get((old, new), ""))
    ask, found = waiting_counts(series)
    for f, r in sorted(ask.items(), key=lambda x: -sum(found[x[0]].values())):
        line("the owner's", f, C.settled(r["cyrillic"], r["lang"], r["kind"]), r["why"], found[f], r["cyrillic"])
    for (f, why), c in sorted(run.left.items(), key=lambda x: (x[0][1], -sum(x[1].values()), x[0])):
        line("left", f, "", why, c, run.first.get((f, why), ""))
    store.atomic_write(OUT, "".join("\t".join(str(x).replace("\t", " ").replace("\n", " ") for x in r) + "\n"
                                    for r in rows))
    print(f"written: {os.path.relpath(OUT, ROOT)} ({len(rows) - 1} rows)")


def around(old, new, width=90):
    """The two texts at the first place they differ."""
    old, new = (x if isinstance(x, str) else str(x) for x in (old, new))
    i = next((k for k, (x, y) in enumerate(zip(old, new)) if x != y), min(len(old), len(new)))
    a = max(0, i - width)
    return tuple(("..." if a else "") + re.sub(r"\s+", " ", t[a:i + width]) + ("..." if len(t) > i + width else "")
                 for t in (old, new))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--show", action="store_true")
    ap.add_argument("--sample", type=int, metavar="N")
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args(argv)
    series, run = store.Series(), Run()
    if a.report:
        ask = store.Series()                     # the tree as it stands, for the owner's forms
    secs = calendar(series, run) + lists(series, run)
    files = cards(series, run)
    texts = {REG: register(run), PLACES: gazetteer(run), JOINS: joins(run)}
    by_kind, by_part = Counter(), Counter()
    for (_, _, kind), c in run.count.items():
        by_kind[kind] += sum(c.values())
        by_part.update(c)
    print(f"{sum(by_kind.values())} uses of {len(run.count)} forms to change in {len({x[0] for x in run.changed})} "
          f"entries, cards and rows\n  by kind: {dict(by_kind)}\n  by place: {dict(by_part)}\n"
          f"left as they are: {dict(Counter(k[1] for k in run.left for _ in range(sum(run.left[k].values()))))}")
    if a.show or a.sample:
        picks = run.changed if a.show else random.Random(1968).sample(run.changed, min(a.sample, len(run.changed)))
        for i, f, old, new in picks:
            x, y = around(old, new)
            print(f"{i} {f}\n  - {x}\n  + {y}")
    if a.report:
        report(ask, run)
    if not a.write:
        return 0
    for p, t in texts.items():
        if t != open(p, encoding="utf-8").read():
            store.atomic_write(p, t)
    lives._REG.clear()
    lives._CACHE.clear()
    for sec in secs:
        series.save_section(sec)
    for cid in files:
        series.works.save(cid)
    print(f"written: {len(secs)} files of the lists, {len(files)} cards: now run python3 -I tools/names/table.py")
    return 0


if __name__ == "__main__":
    sys.exit(main())
