"""Speeches as parts, a reader's splits: the sittings tools/sittings/parts.py left to a reader (C7 [d548]; queue item
"Speeches as parts"), each split as a spec file says, the claim map, cuts, note and tags redone with it.

    python3 -I tools/sittings/split.py SPEC.yaml              a dry run: each split shown
    python3 -I tools/sittings/split.py SPEC.yaml --write      written into lists/cal, and the readers' list's column
    python3 -I tools/sittings/split.py SPEC.yaml --verify REV against the entries at git REV: words and cites kept

STYLE
1. A spec is {split: [entry, ...], leave: {id: why}}. It states the judgments only; the mechanics are here. `leave`
   writes `why` in the last column of notes/sittings/long-sittings-for-reader.tsv.
2. Units. The line's units are its cut parts, named by their numbers, or, in a line with no cut, its sentences, named
   1, 2, 3. `cut: {'4': ['words that open a new unit', ...]}` divides a unit; the pieces are '4.1', '4.2'.
3. `line`: the sitting's new line, unit names and new sentences (a string that is no unit name) in order. `parts`:
   each {u: [units or words]}; a string that is no unit name is a new word or sentence of the part. Every unit of the
   old line stands in the sitting's line or in one part, once (the script refuses otherwise). `sub: [[old, new]]`,
   for the sitting or a part, changes the few words a divided sentence needs to stand alone.
4. Cuts. A line that had cuts keeps them: each unit keeps its number, a divided unit's pieces take new numbers
   (`cut_from` records the old), a new sentence takes a new number. Map rows and variants follow their units; the map's
   hash is renewed. A row for a date or a time stays with the sitting; a row for the place goes to both.
5. Actors (C7): a part is read alone on a thread's page, so its line gives its actor and its sitting: a name in
   place of a pronoun or before the verb (`sub`, or a lead ending in a colon, after which the next word is in lower
   case unless a name). Cites. A part takes each source of the sitting's note that the map ties to its units (or to `all`); with no map,
   every source, which stood for the whole line (C25). `s: [0, 2]` names the part's sources by their place in the
   note instead, `plus: [3]` adds to the map's. A source the map ties only to units that left the sitting leaves the
   sitting's note (it is then in a part), unless `keep: true`. No source is lost.
6. A part's note: its sources, the sitting's "Made public:", the sentences named by `o` (a Check, copied) or `mv`
   (moved from the sitting), "See [[sitting]].", each "To check:" lead standing once, in the part whose words it
   bears on (`mv`) or else in the sitting, never copied; "Names:" of the sitting's names its words give (`names` adds more).
7. Threads (C4): each part is filed by its own words only, given in the spec as `t: [thread, also...]`; nothing is
   copied from the sitting. `also: [...]` on the entry gives the sitting's new list, where a thread now fits only a
   part. A part whose thread is not the sitting's takes its id from its own. `when`, `date`, `at`, `place` are the
   sitting's. Tags: the `name:` tags of the part's names, the sitting's `polity:` and `vis:` tags, and `tags`; the
   sitting loses a name its line no longer gives, and that name's tag; the `a:` tags are made again from the lines
   (tools/places/about.py).
8. `follows`: each part after the one before it, in the line's order, where the line tells the order of a sitting
   (`order: false` where it lists items without one).
"""
import argparse
import collections
import os
import re
import subprocess
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
for p in (os.path.join(HERE, ".."), os.path.join(HERE, "..", "works"), HERE):
    sys.path.insert(0, p)
import parts as P  # noqa: E402

REPO = P.REPO
MARK = re.compile(r"\{(\d+)\}")


def emit(prefix, old, value):
    from newspaper_cites import emit as e
    return e(prefix, old, value)


# ---------------------------------------------------------------- the line

def units_of(stored, cut=None):
    """[(name, text, number or None)] of a stored line (STYLE 2)."""
    if MARK.search(stored):
        got = [(n, t.strip(), n) for t, n in re.findall(r"(.*?)\{(\d+)\}", stored, re.S)]
    else:
        got = [(str(i + 1), s, None) for i, s in enumerate(P.sentences(stored))]
    out = []
    for name, text, num in got:
        at = (cut or {}).get(name)
        if not at:
            out.append((name, text, num))
            continue
        places = [0]
        for w in at:
            i = text.find(w)
            if i <= 0 or i <= places[-1]:
                raise ValueError(f"cut {name}: {w!r} not found in order")
            places.append(i)
        places.append(len(text))
        for k in range(len(places) - 1):
            out.append((f"{name}.{k + 1}", text[places[k]:places[k + 1]].strip(), num))
    return out


def number(units, had_cuts, used):
    """{name: number} for the units of a line with cuts: an undivided unit keeps its number (STYLE 4)."""
    out, cut_from, top = {}, {}, used
    for name, _, num in units:
        if "." in name:
            top += 1
            out[name] = str(top)
            cut_from[str(top)] = num
        else:
            out[name] = name
    return out, cut_from, top


def join(items, texts, nums, after):
    """The stored line of unit names and new sentences. A piece cut from a sentence takes a capital where it now opens
    one, and a full stop for its semicolon where no clause of its own line follows it (STYLE 2)."""
    out, ended = [], True
    for i, x in enumerate(items):
        t = texts[x]
        if ended and t[:1].islower():
            t = t[0].upper() + t[1:]
        if t.endswith(";") and (i + 1 == len(items) or
                                (items[i + 1] != after.get(x) and texts[items[i + 1]][:1].isupper())):
            t = t[:-1] + "."
        ended = bool(re.search(r'[.?!]["”)\]]*$', t))
        out.append(t + ("{%s}" % nums[x] if nums and not t.endswith(":") else ""))     # no cut inside a clause
    return " ".join(out)


# ---------------------------------------------------------------- the map

def row_split(r):
    src, spec = r.rsplit(": ", 1)
    return src, spec


def rows_for(rows, numbers, renamed, part):
    """The map's rows for a line holding `numbers` (old numbers renamed by `renamed`: {old: [new]}), STYLE 4."""
    out = []
    for r in rows:
        src, spec = row_split(r)
        if spec in ("all", "?"):
            out.append(r)
            continue
        got = []
        for t in spec.split(", "):
            if t in ("date", "time", "place"):
                if not part or t == "place":
                    got.append(t)
                continue
            if re.fullmatch(r"\d+\.\d+", t):
                got += [renamed["=" + t][0]] if renamed["=" + t][0] in numbers else []
                continue
            if not t.isdigit():
                raise ValueError(f"a row by letters: {r}")
            got += [n for n in renamed.get(t, [t]) if n in numbers]
        if got:
            out.append(f"{src}: {', '.join(dict.fromkeys(got))}")
    return out


def items_of(e):
    """The note's sources (claims.note_parts) and the rows that name each."""
    from bib import claims
    src, other = claims.note_parts(e.get("n") or "")
    rows = collections.defaultdict(list)
    for r in (e.get("src") or {}).get("rows", []):
        s, spec = row_split(r)
        p = claims.parse_row(r)
        if not p or p[0] == "public":
            continue
        for k, it in enumerate(src):
            if names_row(p, s, it):
                rows[k].append(spec)
                break
    return src, other, rows


def names_row(p, s, item):
    """Whether the map's row, parsed and as written, names the note's item."""
    kind, key, pin = p[0], p[1], p[2]
    if kind == "card":
        return f"[[{key}]]" in item and (not pin or bool(re.search(re.escape(pin) + r"(?![\d–])", item)))
    if kind == "url":
        return key in item
    if kind == "via":
        return f"[[{key}]]" in item and pin in item
    if kind == "text":
        return item.startswith(key)
    return False


def drop_item(n, item):
    """The note with one source item taken out, with its semicolon or full stop."""
    m = re.search(re.escape(item) + r"(?=;|\.(?:\s|$)|\s*$)", n)              # the whole item, not its head
    i = m.start() if m else -1
    if i < 0:
        raise ValueError(f"item not found in the note: {item[:80]}")
    j = i + len(item)
    if n[j:j + 2] == "; ":
        return n[:i] + n[j + 2:]
    if n[i - 2:i] == "; ":
        return n[:i - 2] + n[j:]
    if n[j:j + 1] == ".":
        j += 1
    return (n[:i] + n[j:].lstrip()).strip()


def sentence_of(other, start):
    got = [o for o in other if start in o]
    if len(got) != 1:
        raise ValueError(f"{start!r}: {len(got)} sentences of the note")
    return got[0]


# ---------------------------------------------------------------- one entry

def names_in(text, tokens):
    """The 'Names:' tokens a text names: the whole token, or its last or first word (a Chinese surname is the first:
    "Mao") where no other token has that word."""
    count = collections.Counter(w for t in tokens for w in set(t.split()))

    def has(w):
        return bool(re.search(r"(?<![\w-])" + re.escape(w) + r"(?![\w-])", text))
    return [t for t in tokens
            if has(t) or any(len(w) >= 2 and count[w] == 1 and w[:1].isupper() and has(w)
                             for w in (t.split()[0], t.split()[-1]))]

def subbed(c, pairs):
    """The line with a word changed where a divided sentence needs it to stand alone (STYLE 3)."""
    for old, new in pairs or []:
        if c.count(old) != 1:
            raise ValueError(f"sub {old!r}: {c.count(old)} places")
        c = c.replace(old, new)
    return c


def sound(stored):
    """The plain line, its cuts checked (cuts.py, STYLE 2)."""
    from bib import cuts
    plain, at = cuts.strip(stored)
    bad = cuts.problems(plain, at)
    if bad:
        raise ValueError(f"cuts {bad}: {stored}")
    return plain


def plan(e, spec, tokens_of):
    """(the sitting's new fields, [the parts' fields]) for an entry."""
    from bib import claims, cuts, store
    stored = cuts.insert(e["c"], e["cuts"]) if e.get("cuts") else e["c"]
    units = units_of(stored, spec.get("cut"))
    texts = {name: t for name, t, _ in units}
    after = {a[0]: b[0] for a, b in zip(units, units[1:])}           # the unit that followed each in the old line
    had = bool(e.get("cuts"))
    used = max([int(x) for x in MARK.findall(stored)] + [int(x) for x in (e.get("cut_from") or {})] +
               [int(x) for x in (e.get("cut_from") or {}).values()] + [0])
    nums, cut_from, top = number(units, had, used) if had else ({}, {}, 0)
    renamed = collections.defaultdict(list)
    for name, _, num in units:
        if had and "." in name:
            renamed[num].append(nums[name])
            renamed["=" + name] = [nums[name]]

    def resolve(items, where):
        nonlocal top
        out = []
        for x in items:
            x = str(x)
            if x not in texts:
                if re.fullmatch(r"\d+(\.\d+)?", x):
                    raise ValueError(f"{where}: no unit {x}")
                key = f"new{len(texts)}"
                texts[key] = x
                if had:
                    top += 1
                    nums[key] = str(top)
                x = key
            out.append(x)
        return out

    for p in spec["parts"]:
        if not p.get("t"):
            raise ValueError("a part with no threads (`t`)")
    line = resolve(spec["line"], "line")
    plines = [resolve(p["u"], "part") for p in spec["parts"]]
    taken = collections.Counter(x for items in [line] + plines for x in items if not x.startswith("new"))
    want = collections.Counter(name for name, _, _ in units)
    if taken != want:
        raise ValueError(f"units not each once: missing {dict(want - taken)}, twice {dict(taken - want)}")

    n = e.get("n") or ""
    rows = (e.get("src") or {}).get("rows", [])
    for src_, spec_ in (spec.get("rows") or {}).items():            # a row of a divided unit, told which piece
        if sum(row_split(r)[0] == src_ for r in rows) != 1:
            raise ValueError(f"rows: {src_!r} is not one row")
        rows = [f"{src_}: {spec_}" if row_split(r)[0] == src_ else r for r in rows]
    src_items, other, item_rows = items_of(dict(e, src={"rows": rows}) if rows else e)
    variants = e.get("variants") or []
    tokens = tokens_of(n)

    def numbers(items):
        return {nums[x] for x in items} if had else set()

    for items in [line] + plines:           # a piece ending in a colon has no cut: its rows go with what follows it
        for x, y in zip(items, items[1:]):
            if had and texts[x].endswith(":"):
                for k, v in renamed.items():
                    renamed[k] = [nums[y] if n_ == nums[x] else n_ for n_ in v]
    newc = subbed(join(line, texts, nums, after), spec.get("sub"))
    plain = sound(newc)
    parts_out, moved_items, moved_sentences = [], set(), []
    for p, items in zip(spec["parts"], plines):
        pc = subbed(join(items, texts, nums, after), p.get("sub"))
        pplain = sound(pc)
        ks = numbers(items)
        if "s" in p:
            chosen = list(p["s"])
        elif rows:
            got = set(numbers(items))
            chosen = []
            for k in range(len(src_items)):
                for spec_ in item_rows.get(k, []):
                    ts = spec_.split(", ")
                    if spec_ == "all" or any(set(renamed.get(t, renamed.get("=" + t, [t]))) & got for t in ts):
                        chosen.append(k)
                        break
            chosen = sorted(set(chosen) | set(p.get("plus", [])))
        else:
            chosen = list(range(len(src_items)))
        if not chosen:
            raise ValueError(f"a part with no source: {pplain[:60]}")
        moved_items |= set(chosen)
        bits = []
        cites = [src_items[k].rstrip(".") for k in chosen]
        bits.append("; ".join(cites) + ".")
        bits += [o for o in other if o.startswith("Made public")]
        copied = [sentence_of(other, s) for s in p.get("o", [])]
        if any(x.startswith("To check") for x in copied):
            raise ValueError('a "To check:" lead is moved (`mv`) or left in the sitting, never copied')
        bits += copied
        for s in p.get("mv", []):
            bits.append(sentence_of(other, s))
            moved_sentences.append(sentence_of(other, s))
        bits.append(f"See [[{e['id']}]].")
        names = names_in(pplain, tokens)
        names += [x for x in p.get("names", []) if x not in names]
        if names:
            bits.append("Names: " + ", ".join(names) + ".")
        part = {"c": pc, "n": " ".join(bits), "names": names}
        prow = []
        if rows:
            keep_src = [src_items[k] for k in chosen]
            for r in rows_for(rows, ks, renamed, True):
                parsed = claims.parse_row(r)
                if parsed and parsed[0] == "witness" and row_split(r)[1] not in ("?", "all"):
                    prow.append(r)
                elif parsed and parsed[0] != "public" and any(names_row(parsed, row_split(r)[0], it)
                                                              for it in keep_src):
                    prow.append(r)
            if prow:
                part["src"] = {"c": claims.chash(pplain), "rows": prow}
        pv = []
        for v in variants:
            u = v.get("unit")
            if u is None:
                continue
            got = [x for t in str(u).split(", ") for x in renamed.get(t, [t]) if x in ks]
            if got:
                pv.append(dict(v, unit=", ".join(got)))
        if pv:
            part["variants"] = pv
        part["spec"] = p
        parts_out.append(part)

    # the sitting
    left = numbers(line)
    newn = n
    if not spec.get("keep"):
        for k in sorted(moved_items):
            specs = item_rows.get(k, [])
            if specs and all(s not in ("all", "?") and
                             all(t[:1].isdigit() and not (set(renamed.get(t, renamed.get("=" + t, [t]))) & left)
                                 for t in s.split(", ")) for s in specs):
                newn = drop_item(newn, src_items[k])
    for s in moved_sentences:
        newn = newn.replace(" " + s, "") if " " + s in newn else newn.replace(s, "").strip()
    gone = set(names_in(e["c"], tokens)) - set(names_in(plain, tokens)) - set(spec.get("names", []))
    keep_tokens = [t for t in tokens if t not in gone]
    if newn and set(keep_tokens) != set(tokens):
        newn = P.parent_note(newn, tokens, keep_tokens)
    new = {"c": newc, "n": newn, "gone": sorted(gone), "keep_tokens": keep_tokens}
    if had and cut_from:
        new["cut_from"] = dict(e.get("cut_from") or {}, **cut_from)
    if rows:
        prow = []
        from bib import claims as C
        note_now = C.note_parts(newn)[0]
        for r in rows_for(rows, left, renamed, False):
            parsed = C.parse_row(r)
            if parsed and parsed[0] in ("card", "url", "via", "text") and \
                    not any(names_row(parsed, row_split(r)[0], it) for it in note_now) and \
                    any(names_row(parsed, row_split(r)[0], it) for it in src_items):
                continue
            prow.append(r)
        new["src"] = {"c": C.chash(plain), "rows": prow}
    if variants:
        vs = []
        for v in variants:
            u = v.get("unit")
            if u is None:
                vs.append(v)
                continue
            got = [x for t in str(u).split(", ") for x in renamed.get(t, [t]) if x in left]
            if got:
                vs.append(dict(v, unit=", ".join(got)))
        if vs != variants:
            new["variants"] = vs
    return new, parts_out


# ---------------------------------------------------------------- the file

def spans(lines, a, b):
    """{key: (first line, line after)} of a block's fields."""
    out, key, start = {}, None, None
    for i in range(a, b):
        m = re.match(r"^    (\w+):", lines[i])
        if m:
            if key:
                out[key] = (start, i)
            key, start = m.group(1), i
    if key:
        end = b
        while end > start + 1 and not lines[end - 1].strip():
            end -= 1
        out[key] = (start, end)
    return out


def dump_field(key, value):
    text = yaml.safe_dump({key: value}, allow_unicode=True, sort_keys=False, width=10 ** 6,
                          default_flow_style=False)
    return ["    " + ln for ln in text.rstrip("\n").split("\n")]


def flow_tags(tags):
    return "    tags: [" + ", ".join(tags) + "]"


def tag_key(token, tags, linker):
    hit = linker.names_resolved([token], [str(t)[5:] for t in tags if str(t).startswith("name:")])
    return hit[0][1].rsplit("#", 1)[-1] if hit and hit[0] else None


def run(spec_path, write=False, root=REPO, quiet=False):
    os.environ["BIB_ROOT"] = root
    sys.path.insert(0, os.path.join(root, "tools"))
    from bib import ledger, store
    from bib.build import Linker, names_line, names_tokens
    spec = yaml.safe_load(open(spec_path, encoding="utf-8"))
    series = store.Series()
    lst = series.lists["cal"]
    linker = Linker(series)
    claimed = {r["id"] for r in ledger.rows()}

    def tokens_of(n):
        nl = names_line(n)
        return [t for t, _ in names_tokens(nl[1])] if nl else []

    want = {s["id"]: s for s in spec.get("split", [])}
    done, made, writes = {}, [], []
    for sec in lst.walk():
        if not sec.file or not any(e["id"] in want for e in sec.entries):
            continue
        path = os.path.join(lst.dir, sec.file)
        lines = open(path, encoding="utf-8").read().split("\n")
        where = P.blocks(lines)
        changes = []
        for e in sec.entries:
            eid = e["id"]
            if eid not in want:
                continue
            s = want[eid]
            try:
                new, plist = plan(e, s, tokens_of)
            except ValueError as err:
                sys.exit(f"{eid}: {err}")
            a, b = where[eid]
            f = spans(lines, a, b)
            block = lines[a:b]
            tail = []
            while block and not block[-1].strip():
                tail.append(block.pop())
            etags = [str(t) for t in e.get("tags") or []]
            keep_keys = {tag_key(t, etags, linker) for t in new["keep_tokens"]}
            drop = {tag_key(t, etags, linker) for t in new["gone"]} - keep_keys - {None}
            repl = {}
            old_c = lines[f["c"][0]][len("    c: "):]
            repl["c"] = [emit("    c: ", old_c, new["c"])]
            if new["n"] != (e.get("n") or ""):
                repl["n"] = [emit("    n: ", lines[f["n"][0]][len("    n: "):], new["n"])]
            moved = {t for p in s["parts"] for t in p.get("move_tags", [])}
            if (drop or moved) and "tags" in f:
                repl["tags"] = [flow_tags([t for t in etags if t not in moved and
                                           not (t.startswith("name:") and t[5:] in drop)])]
            if "also" in s and s["also"] != (e.get("also") or []):
                repl["also"] = ["    also: [" + ", ".join(s["also"]) + "]"] if s["also"] else []
            for key in ("src", "variants", "cut_from"):
                if key in new:
                    repl[key] = dump_field(key, new[key])
            out = []
            i = a
            keys_at = {v[0]: (k, v[1]) for k, v in f.items()}
            while i < a + len(block):
                if i in keys_at and keys_at[i][0] in repl:
                    k, end = keys_at[i]
                    out += repl.pop(k)
                    i = end
                    continue
                out.append(lines[i])
                i += 1
            for key in [k for k in repl if k not in f]:         # a field the entry lacked (cut_from): after `c`
                at = next(k for k, ln in enumerate(out) if ln.startswith("    c:")) + 1
                out[at:at] = repl.pop(key)
            prev = None
            ids = []
            for part in plist:
                p = part["spec"]
                thread = p["t"][0]
                pid = P.new_id(series, claimed, e["date"], thread)
                ids.append(pid)
                made.append(pid)
                out.append(f"  - id: {pid}")
                for key in ("when", "date", "at", "place"):
                    if key in f:
                        out += lines[f[key][0]:f[key][1]]
                out.append(f"    thread: {thread}")
                also = p["t"][1:]
                if also:
                    out.append("    also: [" + ", ".join(also) + "]")
                out.append(f"    part_of: {eid}")
                if prev and s.get("order", True):
                    out += ["    follows:", f"      - {prev}"]
                out.append(emit("    c: ", "", part["c"]))
                out.append(emit("    n: ", "", part["n"]))
                tags = []
                for t in part["names"]:
                    k = tag_key(t, etags, linker)
                    if k and f"name:{k}" not in tags:
                        tags.append(f"name:{k}")
                tags += [t for t in etags if t.startswith(("polity:", "vis:"))]
                tags += [t for t in p.get("tags", []) + p.get("move_tags", []) if t not in tags]
                if tags:
                    out.append(flow_tags(tags))
                for key in ("src", "variants"):
                    if key in part:
                        out += dump_field(key, part[key])
                prev = pid
            changes.append((a, b, out + tail[::-1]))
            done[eid] = len(plist)
            if not quiet:
                print(f"\n== {eid}\n   {new['c']}\n   n: {new['n']}")
                if "src" in new:
                    print(f"   r: {new['src']['rows']}")
                for pid, part in zip(ids, plist):
                    print(f" + {pid}: {part['c']}\n   n: {part['n']}")
                    if "src" in part:
                        print(f"   r: {part['src']['rows']}")
        if write:
            for a, b, out in sorted(changes, key=lambda x: -x[0]):
                lines[a:b] = out
            writes.append((path, "\n".join(lines)))          # nothing written until every entry has planned
    missing = set(want) - set(done)
    if missing:
        sys.exit(f"not found: {sorted(missing)}")
    if write:
        for path, text in writes:
            store.atomic_write(path, text)
        retag(root, list(done) + made)
        column(root, {**{i: f"split: {n} parts" for i, n in done.items()}, **spec.get("leave", {})})
    print(f"{len(done)} entries split, {sum(done.values())} parts; {len(spec.get('leave', {}))} left")
    return done


def retag(root, ids):
    """The `a:` tags of the entries written, made from their lines now (tools/places/about.py, its own code, run over
    the whole calendar in memory; only these entries' `tags:` lines are written)."""
    sys.path.insert(0, os.path.join(root, "tools", "places"))
    import about as run_about
    from tools.bib import store as S
    series = S.Series()
    run_about.tag_entries(series, dry=True)
    cal = series.lists["cal"]
    tags = {e["id"]: [str(t) for t in e.get("tags") or []] for _, e in cal.entries() if e["id"] in set(ids)}
    for sec in cal.walk():
        mine = [e["id"] for e in sec.entries if e["id"] in tags] if sec.file else []
        if not mine:
            continue
        path = os.path.join(cal.dir, sec.file)
        lines = open(path, encoding="utf-8").read().split("\n")
        where = P.blocks(lines)
        for eid in sorted(mine, key=lambda i: -where[i][0]):
            a, b = where[eid]
            f = spans(lines, a, b)
            new = [flow_tags(tags[eid])] if tags[eid] else []
            if "tags" in f:
                lines[f["tags"][0]:f["tags"][1]] = new
            elif new:
                at = f["n"][1] if "n" in f else f["c"][1]
                lines[at:at] = new
        S.atomic_write(path, "\n".join(lines))


def column(root, says):
    path = os.path.join(root, P.LIST)
    rows = open(path, encoding="utf-8").read().split("\n")
    for i, r in enumerate(rows):
        cells = r.split("\t")
        if cells[0] in says:
            cells[3] = says[cells[0]]
            rows[i] = "\t".join(cells)
    from bib import store
    store.atomic_write(path, "\n".join(rows))


# ---------------------------------------------------------------- the check against the old entries

def words(c):
    """The line's words, without cut marks, capitals or the stops and commas at their ends."""
    return collections.Counter(w.lower().strip(",;:.") for w in re.findall(r"[^\s{}]+", MARK.sub(" ", c)))


def links(n):
    return set(re.findall(r"\[\[[wx]\.[^\]]+\]\]|https?://[^\s)\]]+", n or ""))


def load(text):
    out = {}

    def walk(x):
        if isinstance(x, dict):
            if str(x.get("id", "")).startswith("cal."):
                out[x["id"]] = x
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    walk(yaml.load(text, Loader=yaml.CSafeLoader))
    return out


def verify(spec_path, rev, root=REPO):
    spec = yaml.safe_load(open(spec_path, encoding="utf-8"))
    old, new = {}, {}
    files = subprocess.run(["git", "-C", root, "diff", "--name-only", rev, "--", "lists/cal"],
                           capture_output=True, text=True, check=True).stdout.split()
    for f in files:
        old.update(load(subprocess.run(["git", "-C", root, "show", f"{rev}:{f}"], capture_output=True, text=True,
                                       check=True).stdout))
        new.update(load(open(os.path.join(root, f), encoding="utf-8").read()))
    bad = 0
    for s in spec.get("split", []):
        eid = s["id"]
        kids = [x for i, x in new.items() if i not in old and x.get("part_of") == eid]
        now = [new[eid]] + kids
        have = collections.Counter()
        for x in now:
            have += words(x["c"])
        missing = words(old[eid]["c"]) - have
        added = have - words(old[eid]["c"])
        lost = links(old[eid].get("n")) - set().union(*(links(x.get("n")) for x in now))
        from bib import claims
        src, other = claims.note_parts(old[eid].get("n") or "")
        all_ = " ".join(x.get("n") or "" for x in now)
        lost |= {t[:80] for t in src + other if not t.startswith("Names:") and t.rstrip(".") not in all_}
        if missing or lost:
            bad += 1
        print(f"{eid}: words missing {dict(missing) or 'none'}; cites lost {sorted(lost) or 'none'}; "
              f"words added {' '.join(added.elements())}")
    print(f"{len(spec.get('split', []))} checked, {bad} with a loss")
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--verify", metavar="REV")
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--root", default=REPO)
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    if a.verify:
        sys.path.insert(0, os.path.join(root, "tools"))
        sys.exit(1 if verify(a.spec, a.verify, root) else 0)
    run(a.spec, a.write, root, a.quiet)


if __name__ == "__main__":
    main()
