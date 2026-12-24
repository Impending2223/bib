"""One parent for each sitting told in several entries (C8, "Length and days" and the links; the owner, Dec. 23,
2026: the exchanges of a single sitting are joined as children of a single parent).

    tools/withlock.sh python3 tools/sittings/group.py SPEC.yaml          the parents written into lists/cal
    python3 tools/sittings/group.py SPEC.yaml --dry-run                  what would be written

STYLE
1. SPEC is a list of sittings, judged by a reader of the entries; the script decides nothing about what is one sitting.
   A row: `parts` (ids without "cal.", in the record's order), `thread`, `also`, `c` (the parent's line), `who` (the
   surnames for "Names:"; a name tag is taken from the parts' tags, or from `keys: {surname: key}`); where wanted,
   `parent` (an entry the calendar has: the parts are only attached to it), `time` ('11:00', local) with `tz`,
   `place`, `approx` (the hour is loose), `paren` (the cite's parenthetical), `check`, `when`, `see` (an entry for "See"), `drop: {part: entry}` (a link that
   only repeats a paper's printed order, taken out), `move` (parts that are parts already, or parents of parts, are
   moved under `parent`: every one of them is listed, since a part holds no parts), `add` (with `parent`: a sentence
   for its line that names the parts). A paper told in several entries takes a parent as a sitting does (C8: `part_of`
   is for an entry split out of a sitting or record).
2. The parent's cite is the parts' document with the pages they cite, from the first to the last; "Made public:" is
   the first part's sentence.
3. The links (C8): each part gets `part_of`. An entry outside, of the same day, that followed a part follows the
   parent. A part's `follows` to an entry outside moves to the parent with its
   "The order:" sentence. A part but the first that follows no sibling follows the one before it, with the record's
   order as the basis. A part that follows a later sibling stops the run: the order given is wrong.
4. A new parent's id is the first free cal.<date>.<thread>[-N] in the tree and the ledger, claimed in the ledger.
5. No line of an old entry changes but a parent's under `add`, whose `src` hash is then renewed.
6. The tree is read and written in one run (run it under tools/withlock.sh). The entries written are then held to
   check's rules for an entry and for subentries, and the problems printed.
"""
import datetime
import os
import re
import sys
import zoneinfo

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from tools.bib import check, cuts, ledger, store, subentries  # noqa: E402

PATCH = "parents"
CITE = re.compile(r"\[\[(w\.[a-z0-9-]+)\]\],? (?:([IVX]+), )?no\. (\d+)(?:, ([0-9]+)(?:[–-]([0-9]+))?)?")


def sentence(note, start):
    """The end of the sentence that begins at `start`: the first period outside brackets before a space or the end."""
    depth = 0
    for i in range(start, len(note)):
        ch = note[i]
        depth += ch in "(["
        depth -= ch in ")]"
        if ch == "." and depth <= 0 and (i + 1 == len(note) or note[i + 1] == " "):
            return i + 1
    return len(note)


def take_order(note, target):
    """(the note without its "The order:" sentence on `target`, the sentence or None)."""
    at = note.find(f"The order: after [[{target}]]")
    if at < 0:
        return note, None
    end = sentence(note, at)
    return (note[:at].rstrip() + " " + note[end:].lstrip()).strip(), note[at:end]


def add_order(note, text):
    """`text` put before the note's "Names:", "To check:" tail or "Check:", else at its end."""
    for mark in (" See [[", " Names: ", " Check:"):
        at = note.find(mark)
        if at >= 0:
            return note[:at] + " " + text + note[at:]
    return note.rstrip() + " " + text


def link(parts, parent_id):
    """`parts` (entries, in the record's order) attached to the parent: (the outside follows, their sentences)."""
    ids = [p["id"] for p in parts]
    outside, words = [], []
    for i, p in enumerate(parts):
        old = store.as_list(p.get("follows"))
        later = [f for f in old if f in ids[i:]]
        if later:
            raise ValueError(f"{p['id']} follows {later}, not before it in the order given")
        keep = [f for f in old if f in ids]
        for f in old:
            if f in ids:
                continue
            p["n"], s = take_order(p.get("n") or "", f)
            if f != parent_id:
                outside.append(f)
                if s:
                    words.append(s)
        if i and not keep:
            keep = [ids[i - 1]]
            m = CITE.search(p.get("n") or "")
            cite = f" ({m.group(0)})" if m else ""
            p["n"] = add_order(p.get("n") or "", f"The order: after [[{ids[i - 1]}]], the record's order{cite}.")
        if keep:
            p["follows"] = keep
        else:
            p.pop("follows", None)
        p["part_of"] = parent_id
    return outside, words


def retarget(entry, part_ids, parent_id):
    """An entry outside, of the parts' day, that follows a part follows the parent instead."""
    old = store.as_list(entry.get("follows"))
    new = list(dict.fromkeys(parent_id if f in part_ids else f for f in old))
    if new == old:
        return False
    entry["follows"] = new
    for f in old:
        if f in part_ids:
            entry["n"] = (entry.get("n") or "").replace(f"The order: after [[{f}]]", f"The order: after [[{parent_id}]]")
    return True


def add_names(entry, sentence_):
    """`sentence_` put at the end of the line, with the next cut mark where the line is cut; the `src` hash renewed.
    False where the map cannot be renewed."""
    marks = [int(m) for m in re.findall(r"\{(\d+)\}", entry["c"])]
    entry["c"] = entry["c"].rstrip() + " " + sentence_.strip() + (f"{{{max(marks) + 1}}}" if marks else "")
    return not entry.get("src") or cuts.renew(entry)


def cite_of(parts, paren):
    hits = [CITE.search(p.get("n") or "") for p in parts]
    first = next(h for h in hits if h)
    docs = {(h[1], h[2], h[3]) for h in hits if h}
    if len(docs) != 1:
        raise ValueError(f"the parts cite more than one document: {docs}")
    pages = [int(x) for h in hits if h for x in (h[4], h[5]) if x]
    out = f"[[{first[1]}]], {first[2] + ', ' if first[2] else ''}no. {first[3]}"
    if pages:
        out += f", {min(pages)}" + (f"–{max(pages)}" if max(pages) > min(pages) else "")
    return out + (f" ({paren})" if paren else "") + "."


def build(row, parts, eid):
    dates = {str(p["date"]) for p in parts}
    if len(dates) != 1:
        raise ValueError(f"{eid}: the parts are of several days {dates}")
    e = {"id": eid, "when": row.get("when") or parts[0]["when"], "date": parts[0]["date"]}
    places = [p.get("place") for p in parts if p.get("place")]
    place = row.get("place") or (places[0] if places else None)
    if not row.get("place") and len({str(x) for x in places}) > 1:
        raise ValueError(f"{eid}: the parts give several places {places}")
    if row.get("time"):
        local = datetime.datetime.fromisoformat(f"{e['date']}T{row['time']}").replace(tzinfo=zoneinfo.ZoneInfo(row["tz"]))
        e["time"] = local.astimezone(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        if row.get("approx"):
            e["time_approx"] = True
    if place:
        e["place"] = place
    e["thread"] = row["thread"]
    if row.get("also"):
        e["also"] = row["also"]
    e["c"] = " ".join(row["c"].split())
    tags, names = [], []
    have = [t for p in parts for t in p.get("tags", []) if t.startswith("name:")]
    keys = row.get("keys") or {}
    for who in [w.strip() for w in row["who"].split(",")]:
        slug = store.slug(who.replace("the ", ""), 6)
        key = keys.get(who)
        if not key:
            found = sorted({t[5:] for t in have if f"-{slug}-" in f"-{t[5:]}-"})
            if len(found) != 1:
                raise ValueError(f"{eid}: no one name tag for {who!r}: {found}")
            key = found[0]
        tags.append(f"name:{key}")
        names.append(who)
    n = cite_of(parts, row.get("paren"))
    made = next((m for p in parts for m in [re.search(r"Made public: ", p.get("n") or "")] if m), None)
    if made:
        src = next(p["n"] for p in parts if "Made public: " in (p.get("n") or ""))
        at = src.find("Made public: ")
        n += " " + src[at:sentence(src, at)]
    e["n"] = n
    e["_tail"] = (f"See [[cal.{row['see']}]]. " if row.get("see") else "") + f"Names: {', '.join(names)}." + (" " + row["check"] if row.get("check") else "")
    e["tags"] = tags
    if row.get("tz") and row.get("time"):
        e["time_zone"] = row["tz"]
    return e


def main(argv):
    dry = "--dry-run" in argv
    spec = yaml.safe_load(open(argv[0], encoding="utf-8"))
    series = store.Series(ROOT)
    idx = series.index()
    taken = set(idx) | {r["id"] for r in ledger.rows()}
    made, touched, failed = [], [], []
    for row in spec:
        ids = ["cal." + x for x in row["parts"]]
        try:
            hits = [idx[i] for i in ids]
            parts = [dict(h[2]) for h in hits]
            done = [p["id"] for p in parts if p.get("part_of")]
            if done and not row.get("move"):
                raise ValueError(f"already parts: {done}")
            sec = hits[0][1]
            if row.get("parent"):
                eid = "cal." + row["parent"]
                parent = idx[eid][2]
            else:
                base = f"cal.{parts[0]['date']}.{row['thread']}"
                eid, k = base, 2
                while eid in taken:
                    eid, k = f"{base}-{k}", k + 1
                parent = build(row, parts, eid)
            for x, target in (row.get("drop") or {}).items():     # a link that only repeats a paper's printed order
                p = next(p for p in parts if p["id"] == f"cal.{x}")
                p["follows"] = [f for f in store.as_list(p.get("follows")) if f != f"cal.{target}"]
                p["n"] = take_order(p.get("n") or "", f"cal.{target}")[0]
            outside, words = link(parts, eid)
            if not row.get("parent"):
                for s in words:
                    for f in outside:
                        s = s.replace(f"[[{f}]]", f"[[{idx[f][2].get('part_of') or f}]]")
                    parent["n"] += " " + s
                parent["n"] += " " + parent.pop("_tail")
                outside = list(dict.fromkeys(idx[f][2].get("part_of") or f for f in outside))
                if outside:
                    parent["follows"] = outside
            elif outside:
                raise ValueError(f"{eid}: parts follow {outside}; move the links by hand")
        except (KeyError, ValueError) as err:
            failed.append(f"{row['parts'][0]}: {err}")
            continue
        if row.get("add") and not add_names(parent, row["add"]):
            failed.append(f"{eid}: the src map is stale after the sentence added")
        taken.add(eid)
        if dry:
            print(yaml.safe_dump(parent, allow_unicode=True, sort_keys=False, width=10000))
            continue
        if not row.get("parent"):
            err = ledger.add(series, str(parent["date"]), parent["thread"], eid, parent["c"][:80], PATCH)
            if err:
                failed.append(f"{eid}: {err}")
                continue
        for p, h in zip(parts, hits):
            h[2].clear()
            h[2].update(p)
        if not row.get("parent"):
            at = next(i for i, x in enumerate(sec.entries) if x is hits[0][2])
            sec.entries.insert(at, parent)
            idx[eid] = (hits[0][0], sec, parent)
        for h in hits:
            if h[1] not in touched:
                touched.append(h[1])
        for s_ in series.lists["cal"].sections:
            for x in s_.entries:
                if x.get("id") not in ids + [eid] and str(x.get("date")) == str(parent["date"]) and x.get("follows") \
                        and not x.get("part_of") and retarget(x, ids, eid):
                    print("  relinked", x["id"], "->", eid)
                    if s_ not in touched:
                        touched.append(s_)
        made.append((eid, ids, len(parent["c"].split())))
    for sec in touched:
        series.save_section(sec)
    for eid, ids, words in made:
        print(f"{eid}\t{len(ids)} parts\t{words} words\t{ids[0]}")
    if made:
        series.invalidate()
        lst = series.lists["cal"]
        idx = series.index()
        for eid, ids, _ in made:
            for i in [eid] + ids:
                for level, msg, rule in check.entry_problems(series, lst, idx[i][1], idx[i][2]):
                    if rule != "place-tags":
                        print("  problem", i, level, msg, rule)
        mine = {i for eid, ids, _ in made for i in [eid] + ids}
        for where, msg in subentries.problems(series):
            if any(i in f"{where} {msg}" for i in mine):
                print("  problem", where, msg)
    for f in failed:
        print("  FAILED", f)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
