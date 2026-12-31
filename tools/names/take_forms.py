"""Names a Chinese source gives in pinyin, in quotation marks ("Songcun Qiansan" 松村谦三), taken into the calendar in the
person's own form, from a table kept by hand: the forms found in Wikipedia, the National Diet Library's authority file
and the like (rules/languages.md, L1, L5; rules/content.md, C14, C17). The Check "the Latin form of ..." goes with them.

    python3 -I tools/names/take_forms.py             what it would do, counted; nothing written
    python3 -I tools/names/take_forms.py --show      each entry's words before and after
    python3 -I tools/names/take_forms.py --write     the calendar, sources/people.yaml, sources/polities.yaml and
                                                     sources/name-table.tsv (the old forms) written: run alone, with no
                                                     merge at work, then tools/names/table.py and ./bib check

    notes/names/latin-forms-taken.tsv    read: characters; the quoted pinyin; the form to write; names_as (the "Names:"
                                         and register form, where not the form: a surname in the line); the authority
                                         (as the register takes it; empty where the register has the man already); the
                                         sentence the note takes (empty: none); true_name (yes: a Chinese, Japanese,
                                         Korean or Vietnamese name, whose characters the register keeps); polity

STYLE
1. An entry is changed only where it writes the quoted pinyin, or a Check of its note gives it or the characters. The
   words are changed as take_wikidata.py changes them (its STYLE 4, 6: the line with its part marks and claim map, the
   note, the gloss, "Names:", the Checks read clause by clause). The man is tagged; the note takes the row's sentence
   before "Names:" (C17) where a name was rewritten or a Check answered.
2. The register: the row that has his characters, else the row or the person of another source who has the form, else a
   new row. A row keeps its key, and an authority it has already. A person only another source holds gets no row.
3. The old forms go into the names table with a `fix` (take_wikidata.py, STYLE 7).
4. Run again, it finds nothing to change.
"""
import argparse
import csv
import os
import re
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from bib import lives, nameforms as N, store  # noqa: E402
from bib.build import names_line  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import apply as A  # noqa: E402
import take_wikidata as T  # noqa: E402
from table import latin_of  # noqa: E402

TABLE = os.path.join(ROOT, "notes", "names", "latin-forms-taken.tsv")
POLITIES = os.path.join(ROOT, "sources", "polities.yaml")


class Person:
    def __init__(self, row):
        self.chars, self.was, self.form = row["characters"], row["quoted"], row["form"]
        self.names_as = row["names_as"] or self.form
        self.authority, self.sentence = row["authority"], row["sentence"]
        self.true = row["true_name"] == "yes"
        self.sur = self.form.split()[0] if self.true else self.form.split()[-1]
        self.polity, self.also = row["polity"], []
        self.key, self.row, self.held = "", None, False


def find(persons, reg, known):
    """Each person's register row, or the key another source holds him by, or a new key (STYLE 2)."""
    for p in persons:
        k = next((k for k, r in reg.items() if r.get("chars") == p.chars), "") \
            or known.get(store.fold(p.names_as), "")
        p.key, p.row = k or lives.key_of(p.names_as), reg.get(k) if k else None
        p.held = bool(k) and p.row is None


def new_row(p):
    r = dict(p.row or {})
    if p.row is None or str(r.get("name", "")).startswith('"'):
        r["name"] = p.names_as
    if p.true and not r.get("chars"):
        r["chars"] = p.chars
    if not r.get("polity") and p.polity:
        r["polity"] = p.polity
    if p.authority and r.get("authority") in (None, "recalled"):
        r["authority"] = p.authority
    return r


def register_text(text, persons):
    rows = {p.key: new_row(p) for p in persons if not p.held}
    out = []
    for ln in text.splitlines(keepends=True):
        m = re.match(r"^([a-z0-9-]+): \{.*\}\s*$", ln)
        if m and m.group(1) in rows:
            k = m.group(1)
            r = rows.pop(k)
            if store.yaml.safe_load(ln)[k] != r:
                ln = T.row_text(k, r)
        out.append(ln)
    if rows and out and not out[-1].endswith("\n"):
        out[-1] += "\n"
    return "".join(out) + "".join(T.row_text(k, r) for k, r in rows.items())


def concerns(e, p):
    """Whether the entry writes the quoted pinyin, or a Check of its note gives it or the characters (STYLE 1)."""
    if f'"{p.was}"' in T.text_of(e):
        return True
    return any(f'"{p.was}"' in c or p.chars in c for c in T.CHECK.findall(e.get("n") or ""))


def change(e, ps):
    """One entry for the persons it concerns, changed in place: the Checks that still name one of them."""
    n = e.get("n") or ""
    asked = {re.sub(r"\s+", " ", m).strip(): set(re.findall(T.RUN, m)) for m in T.CHECK.findall(n)}
    txt = T.text_of(e)
    n, answered, stay = T.settle(n, ps, asked)
    reworded = []
    for p in ps:
        others = T.other_of_surname(txt, p)
        before = (e.get("c"), n, str(e.get("gloss")))
        if isinstance(e.get("c"), str):
            c = A.stored_line(e)
            c2 = T.rewrite(c, p, others)
            if c2 != c:
                T.line(e, c2)
        n = T.rewrite(n, p, others)
        if e.get("gloss"):
            g = [T.rewrite(str(x), p, others) for x in store.as_list(e["gloss"])]
            if g != [str(x) for x in store.as_list(e["gloss"])]:
                e["gloss"] = g if isinstance(e["gloss"], list) else g[0]
        if (e.get("c"), n, str(e.get("gloss"))) != before:
            reworded.append(p)
    add = []
    for p in ps:
        n, has = T.in_names(n, p)
        tags = list(e.get("tags") or [])
        named = isinstance(e.get("c"), str) and re.search(rf"(?<![\w'’-]){re.escape(p.form)}(?![\w-])", e["c"])
        if named and (p in reworded or p in answered) and f"name:{p.key}" not in tags:
            e["tags"] = tags + [f"name:{p.key}"]
            if not has:
                add.append(p.names_as)
    for p in ps:
        if p.sentence and (p in reworded or p in answered) and p.sentence not in n:
            n = T.put(n, T.tail_at(n), p.sentence)
    if add:
        parts = names_line(n)
        if parts:
            end = parts[0] + len(parts[1])
            n = n[:end] + ", " + ", ".join(add) + (n[end:] if n[end:].strip() else ".")
        else:
            n = T.put(n, T.tail_at(n), "Names: " + ", ".join(add) + ".")
    if n != (e.get("n") or ""):
        e["n"] = n
    return stay


def polities_text(text, persons, reg_keys):
    """sources/polities.yaml with a `names` line for each new register row that has a polity."""
    lines = text.splitlines(keepends=True)
    start = lines.index("names:\n") + 1
    for p in persons:
        if p.held or p.key in reg_keys or not p.polity or re.search(rf"^  {p.key}:", text, re.M):
            continue
        i = start
        while i < len(lines) and lines[i].startswith((" ", "#")):
            m = re.match(r"^  ([a-z0-9-]+):", lines[i])
            if m and m.group(1) > p.key:
                break
            i += 1
        lines.insert(i, f"  {p.key}: {{polity: {p.polity}, basis: people.yaml}}\n")
    return "".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--show", action="store_true")
    a = ap.parse_args(argv)
    persons = [Person(r) for r in csv.DictReader(open(TABLE, encoding="utf-8"), delimiter="\t",
                                                  quoting=csv.QUOTE_NONE)]
    series = store.Series()
    known = {store.fold(latin_of(n)): lives.key_of(q["name"]) for q in lives.everyone(series)
             for n in q["names"] | {q["name"]}}
    reg = lives.register()
    find(persons, reg, known)
    done, stays, met = [], [], Counter()
    for sec, e in series.lists["cal"].entries():
        if e["id"].startswith("cal.thread."):
            continue
        ps = [p for p in persons if concerns(e, p)]
        if not ps:
            continue
        old = {k: e.get(k) for k in ("c", "n", "gloss", "tags")}
        stays += [(e["id"], s) for s in change(e, ps)]
        if any(old[k] != e.get(k) for k in old):
            done.append((sec, e, old))
            met.update(p.chars for p in ps)
    used = [p for p in persons if p.chars in met]
    text = open(os.path.join(ROOT, "sources", "people.yaml"), encoding="utf-8").read()
    new = register_text(text, used)
    pt = open(POLITIES, encoding="utf-8").read()
    pn = polities_text(pt, used, set(reg))
    rows = [r for r in T.table_rows(used, {(r["key"], r["form"]) for r in N.table() if r["fix"]}) if r["form"] != r["fix"]]
    print(f"{len(used)} names, {len(done)} entries to change, {len(stays)} Checks that stay; register "
          f"{len(new.splitlines()) - len(text.splitlines())} rows to add; {len(rows)} old forms")
    for i, s in stays:
        print("stays", i, s)
    if a.show:
        for _, e, old in done:
            print("##", e["id"])
            for k in old:
                if old[k] != e.get(k):
                    print(f"  - {k}: {old[k]}\n  + {k}: {e.get(k)}")
    if not a.write:
        return 0
    store.atomic_write(os.path.join(ROOT, "sources", "people.yaml"), new)
    if pn != pt:
        store.atomic_write(POLITIES, pn)
    if rows:
        T.write_table(rows)
    lives._REG.clear()
    lives._CACHE.clear()
    secs = {id(x[0]): x[0] for x in done}
    for sec in secs.values():
        series.save_section(sec)
    print(f"written: {len(secs)} calendar files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
