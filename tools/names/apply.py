"""What the names table settles, made by script (the owner, Dec. 16, 2026, rules/owner-words/2026-12.md, '# "names"'
and the answers after it: "Fill the name rows, Join namesakes, Fix the lines, Check by script, Fill the name rows only
for 'true' CJK names"). Reads sources/name-table.tsv (tools/names/table.py: run it first) and the tree.

    python3 -I tools/names/apply.py             what it would do, printed; nothing written
    python3 -I tools/names/apply.py --write     sources/people.yaml, the calendar's tags and lines written
    python3 -I tools/names/apply.py --untagged notes/names/untagged-after-strip.tsv     the list of STYLE 6

STYLE
1. Fill (`fill`): a register row with no characters takes the run of characters the lines that tag him give after
   his name (the table's rows of his key, system "characters", seen in the calendar), where every such run is one
   string, it reads as his name (nameforms.reads_as), and no other row has his name and those characters.
2. Characters only for true CJK names (`strip`): a register row whose characters nameforms.true_cjk finds "no" (a
   transcription of a foreign name: 巴德尔 for Badr) loses them, unless a second man of the name is told apart by
   them (key-2) or another row has his name and no characters. The characters stay in the lines, and in the table.
3. Join namesakes the table proves (`joins`): two register rows of one string of characters, true CJK (for one of
   them "yes", for the other not "no": Unihan lacks 鸿's Vietnamese reading), where every
   line that gives characters for either gives that string, are one man. The row kept is the one whose name the
   characters read as in their usual readings (nameforms.pinyin, or Vietnamese with its marks: Phạm Hồng, not the
   quoted Pinyin "Fan Hong"); the other row goes, its entries are tagged for the kept one, the other name is
   written as the kept one in their `c` and their "Names:" sentence, and the kept row takes the characters (STYLE 1).
   Never two rows of which one names the other in `apart`: two men written with the same characters (Zhang Wei 张维).
4. A tag to the right namesake (`retags`): an entry tags a register row whose name has a second man (key, key-2),
   and its lines give, after the name, the characters of the other man and not his own: the tag goes to the other;
   where two other men have those characters, to neither.
5. Fix the lines (`fixes`): in the `c` of an entry that tags a person, a form the table gives a `fix` for becomes
   that form (nameforms.line_problems, outside quotation marks, italics and links: Qasim -> Qassim). A line is
   changed with its cut marks in it and set with them (cuts.set_line), so each mark stays with its words; a claim
   map whose hash was the old line's takes the new one's (cuts.renew, STYLE 12).
6. The tags the strip shows wanting (`untagged_list`): a name filed with a transcription's characters ("Sékou Touré
   塞古·杜尔") hid the person from check's [name-untagged]; once the characters are out, each entry whose `c` names
   him untagged (nametags.findings) is listed, not tagged: many such rows are a person another source holds under
   another form (the register's "Sékou Touré", Part III's "Touré, Ahmed Sékou"; "Badr", "al-Badr"), and the entry
   tags him so already. The list gives the entry's tags that share a word of the name, for a reader to join the
   row to that person or to tag the entry.
"""
import argparse
import os
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from bib import claims, cuts as C, lives, nameforms as N, store  # noqa: E402
from bib.build import names_line  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from table import COLS, POSS, RUN  # noqa: E402

REG = os.path.join(ROOT, "sources", "people.yaml")


def tagkeys(e):
    return [str(t)[5:] for t in e.get("tags") or [] if str(t).startswith("name:")]


def entry_runs(entries):
    """{key: Counter of strings} from the lines directly: the run after the name of a person the entry tags."""
    reg = lives.register()
    out = defaultdict(Counter)
    for e in entries:
        keys = [k for k in tagkeys(e) if k in reg]
        if not keys:
            continue
        txt = " ".join(str(x) for f in ("c", "n") for x in store.as_list(e.get(f)) if x)
        for m in RUN.finditer(txt):
            words = [w.strip('"“”,') for w in m.group("lat").split()]
            words[-1] = POSS.sub("", words[-1])
            for k in keys:
                nm = store.fold(str(reg[k].get("name", "")).strip('"'))
                if store.fold(" ".join(words)).endswith(nm) and nm:
                    out[k][m.group("run")] += 1
    return out


def plan(series):
    reg = lives.register()
    cal = series.lists["cal"]
    entries = [e for _, e in cal.entries() if not e["id"].startswith("cal.thread.")]
    given = entry_runs(entries)
    names = defaultdict(list)
    for k, r in reg.items():
        if isinstance(r, dict):
            names[str(r.get("name"))].append(k)

    def collides(k, name, chars):
        return any(o != k and str(reg[o].get("chars") or "") == (chars or "") for o in names.get(name, []))

    # 3. joins
    joins = []
    by_chars = defaultdict(set)
    for k, r in reg.items():
        if not isinstance(r, dict):
            continue
        for s in set(given.get(k, {})) | ({str(r["chars"])} if r.get("chars") else set()):
            v = N.true_cjk(r.get("name"), s, r.get("polity"))[0]
            if v in ("yes", "?") and len(N.HAN.findall(s)) >= 2:
                by_chars[s].add((k, v))
    for s, kv in by_chars.items():
        ks = sorted(k for k, _ in kv)
        if len(ks) != 2 or not any(v == "yes" for _, v in kv):
            continue
        a, b = ks
        ra, rb = reg[a], reg[b]
        if b in store.as_list(ra.get("apart")) or a in store.as_list(rb.get("apart")):
            continue
        if any(set(given.get(k, {})) - {s} for k in ks) or any(reg[k].get("chars") not in (None, s) for k in ks):
            continue

        def usual(r):
            nm = str(r.get("name")).strip('"')
            return (not str(r.get("name")).startswith('"'), N.pinyin(s) == nm or N.reads_as(s, nm) == "Vietnamese")
        keep, drop = (a, b) if usual(ra) >= usual(rb) else (b, a)
        if usual(reg[keep]) == usual(reg[drop]):
            continue
        joins.append((keep, drop, s))

    # 1, 2. fill and strip
    joined = {d for _, d, _ in joins}
    fill, strip = [], []
    for k, r in reg.items():
        if not isinstance(r, dict) or k in joined:
            continue
        name = str(r.get("name"))
        if not r.get("chars"):
            g = given.get(k)
            if g and len(g) == 1:
                s = next(iter(g))
                if N.reads_as(s, name.strip('"')) and not collides(k, name, s):
                    fill.append((k, s))
        else:
            if re.search(r"-[2-9]$", k) or f"{k}-2" in reg:
                continue
            if N.true_cjk(name, r["chars"], r.get("polity"))[0] == "no" and not collides(k, name, None):
                strip.append((k, str(r["chars"])))
    for keep, drop, s in joins:
        if not reg[keep].get("chars"):
            fill.append((keep, s))

    # 4. retags
    retags = []
    for e in entries:
        for k in tagkeys(e):
            r = reg.get(k)
            if not isinstance(r, dict) or not r.get("chars"):
                continue
            sibs = [o for o in names.get(str(r["name"]), []) if o != k and reg[o].get("chars")]
            if not sibs:
                continue
            txt = " ".join(str(x) for f in ("c", "n") for x in store.as_list(e.get(f)) if x)
            own = str(r["chars"]) in txt
            to = [o for o in sibs if not own and str(reg[o]["chars"]) in txt and o not in tagkeys(e)]
            for o in to:
                if not any(x in to for x in lives.same_characters(o)):     # two men of the characters: neither
                    retags.append((e["id"], k, o))
    return reg, entries, joins, fill, strip, retags


def set_row(text, key, chars=None, drop_chars=False, drop_row=False):
    """One register row changed in the file's text, the rest of the file as it stands."""
    out = []
    for line in text.splitlines(keepends=True):
        m = re.match(r"^([a-z0-9-]+): \{(.*)\}\s*$", line)
        if not m or m.group(1) != key:
            out.append(line)
            continue
        if drop_row:
            continue
        body = m.group(2)
        if drop_chars:
            body = re.sub(r",\s*chars: [^,}]+", "", body)
        if chars:
            body = re.sub(r"^(name: (?:'[^']*'|\"[^\"]*\"|[^,]+))", r"\1, chars: " + chars, body)
        out.append(f"{key}: {{{body}}}\n")
    return "".join(out)


def set_line(e, line):
    """The line set with its marks (cuts.set_line); a claim map fresh before it is renewed (cuts.py, STYLE 12)."""
    src = e.get("src")
    fresh = isinstance(src, dict) and src.get("c") == claims.chash(e.get("c") or "")
    C.set_line(e, line)
    if fresh:
        C.renew(e)


def stored_line(e):
    """The line with its cut marks in it (cuts.py, STYLE 5, 6): a name changed in it keeps the marks with their words."""
    c = e.get("c")
    return C.insert(c, e["cuts"]) if isinstance(c, str) and e.get("cuts") else c


def replace_name(e, old, new):
    """`c`, and the 'Names:' sentence of `n`: the name `old` written as `new` (STYLE 3)."""
    changed = False
    rx = re.compile(r"(?<![\w'’-])" + re.escape(old) + r"(?![\w-])")
    c = stored_line(e)
    if isinstance(c, str) and rx.search(c):
        set_line(e, rx.sub(new, c))
        changed = True
    n = e.get("n")
    if isinstance(n, str):
        parts = names_line(n)
        if parts:
            start, body, rest = parts
            nb = rx.sub(new, body)
            if old.startswith('"'):                 # a 'Names:' sentence writes a quoted name bare
                nb = re.sub(r"(?<![\w'’-])" + re.escape(old.strip('"')) + r"(?![\w-])", new, nb)
            if nb != body:
                e["n"] = n[:start] + nb + n[start + len(body):]
                changed = True
    return changed


def fix_line(c, fx_k):
    """The `c` with each form the table fixes written in the series' form, outside quotation marks and italics."""
    b = N.bare(c)
    spans = []
    for form, to in fx_k.items():
        for m in N.form_re(form).finditer(b):
            spans.append((m.start(), m.end(), to))
    for s, t, to in sorted(spans, reverse=True):
        c = c[:s] + to + c[t:]
    return c


def untagged_list(series, path):
    """STYLE 6: the entries whose `c` names, untagged, a person whose register row has no characters and whose
    characters the table finds a transcription, each with the persons the entry tags who share a word of his name."""
    from bib import nametags
    reg = lives.register()
    stripped = {r["key"] for r in N.table() if r["script"] == "Han" and r["true_cjk"] == "no"
                and isinstance(reg.get(r["key"]), dict) and not reg[r["key"]].get("chars")}
    ents = {e["id"]: e for e in nametags.calendar_entries(series)}
    rows = []
    for eid, k, words in nametags.findings(series):
        if k not in stripped:
            continue
        mine = {w for w in store.fold(str(reg[k]["name"]).strip('"')).split() if len(w) > 2}
        same = [t for t in tagkeys(ents[eid]) if t != k and mine & set(t.split("-"))]
        rows.append([eid, k, str(reg[k]["name"]), words, " ".join(same)])
    with open(path, "w", encoding="utf-8") as f:
        f.write("id\tkey\tname\twords\ttagged, a word of the name shared (the same man?)\n")
        for r in rows:
            f.write("\t".join(r) + "\n")
    print(f"{len(rows)} rows ({sum(1 for r in rows if r[4])} with a tag that may be the same man) -> "
          f"{os.path.relpath(path, ROOT)}")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--untagged", metavar="TSV", help="write the list of STYLE 6 to TSV, and stop")
    a = ap.parse_args(argv)
    series = store.Series()
    if a.untagged:
        return untagged_list(series, a.untagged)
    reg, entries, joins, fill, strip, retags = plan(series)
    fx = N.fixes()
    print(f"joins {len(joins)}: {joins}")
    print(f"fill {len(fill)}; strip {len(strip)}; retags {len(retags)}: {retags}")
    fixes = []
    for e in entries:
        for k in tagkeys(e):
            if fx.get(k) and isinstance(e.get("c"), str):
                if fix_line(stored_line(e), fx[k]) != stored_line(e):
                    fixes.append((e["id"], k))
    print(f"line fixes {len(fixes)}: {fixes}")
    if not a.write:
        for x in fill[:15]:
            print("  fill", x)
        for x in strip:
            print("  strip", x)
        return
    # the register, by small exact edits to its text
    text = open(REG, encoding="utf-8").read()
    for k, s in fill:
        text = set_row(text, k, chars=s)
    for k, _ in strip:
        text = set_row(text, k, drop_chars=True)
    for _, drop, _ in joins:
        text = set_row(text, drop, drop_row=True)
    store.atomic_write(REG, text)
    if joins:                                # the joins as fixes in the table (table.py, STYLE 7)
        tp = N.table_path()
        with open(tp, "a", encoding="utf-8") as f:
            for keep, drop, _ in joins:
                old, new = str(reg[drop]["name"]).strip('"'), str(reg[keep]["name"])
                row = {c: "" for c in COLS}
                row.update(key=keep, form=old, script="Latin", system="join", fix=new, seen="1",
                           where=f"joined {drop}")
                f.write("\t".join(row[c] for c in COLS) + "\n")
    lives._REG.clear()
    lives._CACHE.clear()
    # the calendar
    cal = series.lists["cal"]
    drop_to = {d: (k, str(reg[d]["name"]), str(reg[k]["name"])) for k, d, _ in joins}
    re_to = defaultdict(list)
    for eid, k, o in retags:
        re_to[eid].append((k, o))
    secs = {}
    for sec, e in cal.entries():
        ch = False
        tags = list(e.get("tags") or [])
        for d, (k, old, new) in drop_to.items():
            if f"name:{d}" in tags:
                tags = [t for t in tags if t != f"name:{d}"]
                if f"name:{k}" not in tags:
                    tags.append(f"name:{k}")
                replace_name(e, old, new)
                ch = True
        for k, o in re_to.get(e["id"], []):
            tags = [f"name:{o}" if t == f"name:{k}" else t for t in tags]
            ch = True
        if ch:
            e["tags"] = tags
        for k in tagkeys(e):
            if fx.get(k) and isinstance(e.get("c"), str):
                new = fix_line(stored_line(e), fx[k])
                if new != stored_line(e):
                    set_line(e, new)
                    ch = True
        if ch:
            secs[id(sec)] = sec
    for sec in secs.values():
        series.save_section(sec)
    print(f"written: sources/people.yaml; {len(secs)} calendar files")


if __name__ == "__main__":
    main()
