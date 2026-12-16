"""The persons the calendar names or tags who have no name entry, or whom it names and does not tag: the measure for
the sweep of ruling 130 (archive/rulings/owner-rulings.md; the owner, Dec. 3, 2026: "Can't we just give everyone with a name tag
a name entry?"). It reads; it changes nothing in lists/, sources/ or inbox/.

    python3 -I tools/names/untagged.py           writes the three lists below and prints their counts

    notes/names/tags-without-entries.tsv   every `name:<key>` tag on a calendar entry that is no person's key: the
                                           register rows to add (sources/people.yaml)
    notes/names/names-unknown.tsv          every token of a 'Names:' line that fits no person (check's names-unknown)
    notes/names/frus-untagged.tsv          the persons FRUS lists for a document an entry cites, whose surname the
                                           entry's `c` writes, and whom the entry does not tag

What is read: the calendar (lists/cal/*.yaml, through store.Series, as the files hold them when the script runs); the
name entries (tools/bib/lives.py, everyone: Part III, the Executive roster, the Congress rosters, FRUS's lists of
persons, the register); sources/frus-names/<letter>.json and persons.json (the persons each FRUS document names or
was sent by, by volume and number).

STYLE
 1. A person with a name entry: a key patchcheck.person_keys gives, the key of a person lives.everyone holds or of a
    FRUS form joined in another's entry (lives frus-alias). It is the test patch-check's [name-tag] rule makes of a
    tag. A tag is that key after "name:".
 2. tags-without-entries.tsv: one row a key no person has: the key; the number of calendar entries (not the threads'
    statements) carrying it; one entry id; the name as that entry's `c` or `n` writes it, and its characters where
    they follow the name. The name is found by its key: a run of up to six words of the text (marks, case and the
    punctuation between words aside) whose key (lives._plain_key) is the tag's, written in its own order ('Feng Xuan')
    or surname last ('Harry F. Byrd, Jr.' for byrd-harry-f-jr); a second man's '-2' left off. The entries carrying
    the key are tried in the calendar's order, `c` before `n`; the id given is the entry where the name was found, else
    the first. Blank where no entry writes it so.
 3. names-unknown.tsv: check's own test, called as check calls it (tools/bib/check.py, the 'Names:' lines): each
    token of a calendar entry's 'Names:' line (build.names_line, names_tokens) that Linker.names_resolved leaves
    unsettled and Linker._named_hits finds no one for. One row a token: the entry id, the token, its kind
    (unknown_kind: not a name; tagged, the person tagged under a form the token does not fit; untagged), the keys of
    the persons with a name entry the token could name were he tagged (Linker._token_fits over every name entry,
    five at most: one key, the tag to add; none, a register row to make; several, the reader chooses), the entry's
    tags.
 4. frus-untagged.tsv: an entry cites a FRUS document where any of its fields links its address at
    history.state.gov (historicaldocuments/<volume>/<id>; frus_survey.LINK). The document's persons are those
    sources/frus-names lists as named in it or its sender, each by his canonical key (frus-alias). Of them, those the
    entry's `c` (its markup taken off) writes by a surname whole and capitalized, as tools/daybook/frus_survey.py,
    STYLE 3 matches a heading (heading_persons, the surname forms built as its main() builds them; the sitting
    President only by "the President" or "President <surname>"). Kept where the entry has no `name:` tag of his
    canonical key. One row a person and document: the entry id; the document (volume/id); the person as FRUS lists him
    (persons.json's name, else his name entry's); the key his name entry has, blank if none; for one with none, the key
    a register row would give him (the name in its own order, given names then surname, the suffix last, by
    lives._plain_key, as register_problems requires: 'Kotlicki, Jan', jan-kotlicki; a name FRUS inverts that is
    written surname first, a Chinese or Vietnamese one, to be put in its own order by hand); FRUS's description of him
    in that volume; and the entry's tags of the same surname (a tag of another key that may be the same man).
 5. The counts printed for the proposal (notes/proposals/name-tags-sweep-2026-12-03.md): each list's rows and keys;
    the calendar's entries citing no FRUS document; of those, the ones whose 'Names:' line names a person
    (who_named) whom the entry does not tag, and the ones with no `name:` tag at all.
"""
import glob
import json
import os
import re
import sys
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "tools", "daybook"))
from bib import lives, patchcheck, store  # noqa: E402
from bib.build import Linker, names_line, names_tokens  # noqa: E402
from bib.markup import plain  # noqa: E402
import frus_survey as F  # noqa: E402

OUT = os.path.join(ROOT, "notes", "names")
WORD = re.compile(r"[^\W\d_]+")
CJK = re.compile(r"\s*([⺀-鿿豈-﫿]+)")
SUFFIX = {"jr", "sr", "ii", "iii", "iv"}
BETWEEN = re.compile(r"^[\s,.'’\-]*$")         # what may stand between the words of one name


def tagkeys(e):
    return [str(t)[5:] for t in e.get("tags") or [] if str(t).startswith("name:")]


def text_of(v):
    return " ".join(str(x) for x in store.as_list(v) if x)


def find_name(text, key):
    """STYLE 2: (the name as the text writes it, its characters) for a key, or None."""
    want = re.sub(r"-[2-9]$", "", key)
    ws = list(WORD.finditer(text))
    for i in range(len(ws)):
        for j in range(i + 1, min(i + 6, len(ws)) + 1):
            if j - i > 1 and not BETWEEN.match(text[ws[j - 2].end():ws[j - 1].start()]):
                break
            span = text[ws[i].start():ws[j - 1].end()]
            words = [w.group(0) for w in ws[i:j]]
            forms = [" ".join(words)]
            if len(words) > 1:                       # surname last: 'Harry F. Byrd, Jr.' -> 'Byrd Harry F Jr'
                suf = [words[-1]] if store.fold(words[-1]).lower() in SUFFIX and len(words) > 2 else []
                core = words[:len(words) - len(suf)]
                forms.append(" ".join([core[-1]] + core[:-1] + suf))
            if any(lives._plain_key(f) == want for f in forms):
                if j < len(ws) and lives._plain_key(text[ws[j].start():ws[j].end()]) and \
                        BETWEEN.match(text[ws[j - 1].end():ws[j].start()]) and \
                        lives._plain_key(" ".join(words + [ws[j].group(0)])) == want:
                    continue
                end = ws[j - 1].end()
                if text[end:end + 1] == "." and len(words[-1]) == 1 or store.fold(words[-1]).lower() in SUFFIX \
                        and text[end:end + 1] == ".":
                    span += "."
                m = CJK.match(text, end)
                return span, (m.group(1) if m else "")
    return None


def unknown_kind(token, ntags):
    """STYLE 3: 'not a name' (a digit, a quotation, characters alone, a lower-case word: the line runs on or is
    broken); 'tagged' (a word of the token is a word of one of the entry's tags: the person is tagged, his form is not
    the token's); else 'untagged' (no tag, no entry: a register row and a tag)."""
    if re.search(r"[0-9\"“”《]", token) or not re.search(r"[A-Z]", plain(token)) or not WORD.search(token):
        return "not a name"
    words = {w for w in lives._plain_key(token).split("-") if len(w) > 2}
    if any(words & set(k.split("-")) for k in ntags):
        return "tagged"
    return "untagged"


def register_key(listed):
    """STYLE 4: the key a register row would give a person FRUS lists ('Kotlicki, Jan'): his name in its own order
    ('Jan Kotlicki'), as lives._plain_key makes it (jan-kotlicki), the suffix last."""
    sur, given = lives.split_name(listed)
    parts = [x.strip() for x in re.sub(r"\s*\([^)]*\)", "", listed).split(",")]
    suf = [x for x in parts[2:] if store.fold(x).lower().rstrip(".") in SUFFIX]
    return lives._plain_key(" ".join(x for x in [given, sur] + suf if x))


def frus_docs(e):
    """STYLE 4: the (volume, id) pairs an entry links."""
    return sorted(set(F.LINK.findall(json.dumps(e, ensure_ascii=False, default=str))))


def main():
    series = store.Series()
    keys = patchcheck.person_keys(series)
    alias = lives._CACHE.get("frus-alias", {})
    canon = lambda k: alias.get(k, k)
    ev = lives.everyone(series)
    name_of = {lives.key_of(p["name"]): p["name"] for p in ev}
    cal = series.lists["cal"]
    entries = [e for _, e in cal.entries() if not e["id"].startswith("cal.thread.")]

    # 1. the tags that are no person's key
    by_key = defaultdict(list)
    for e in entries:
        for k in tagkeys(e):
            if k not in keys:
                by_key[k].append(e)
    rows1 = []
    for k in sorted(by_key):
        es = by_key[k]
        found, where = None, es[0]["id"]
        for e in es:
            for fld in ("c", "n"):
                found = find_name(plain(text_of(e.get(fld))), k)
                if found:
                    where = e["id"]
                    break
            if found:
                break
        rows1.append([k, len(es), where, found[0] if found else "", found[1] if found else ""])

    # 2. check's names-unknown
    linker = Linker(series)
    tn = linker._tag_names()
    by_word = defaultdict(set)                  # a folded word of any of a person's names -> his keys
    for k, (_, ns) in tn.items():
        for n in ns:
            for w in store.fold(n).replace(",", " ").split():
                by_word[w.strip(".")].add(k)

    def fits(token):
        """STYLE 3: the keys of the persons with a name entry the token can name (Linker._token_fits), five at most."""
        ws = [w.strip(".") for w in store.fold(re.sub(r"\s*\([^)]*\)", "", token)).split()]
        pool = set().union(*(by_word.get(w, set()) for w in ws)) if ws else set()
        got = sorted(k for k in pool if any(Linker._token_fits(token, n) for n in tn[k][1]))
        return got[:5] + (["..."] if len(got) > 5 else [])
    rows2 = []
    for lst in series.lists.values():
        if lst.kind != "calendar":
            continue
        for _, e in lst.entries():
            parts = names_line(plain(e.get("n") or ""))
            if not parts:
                continue
            ntags = set(tagkeys(e))
            toks = [t for t, _ in names_tokens(parts[1])]
            for t, h in zip(toks, linker.names_resolved(toks, ntags)):
                if not h and not linker._named_hits(t):
                    kind = unknown_kind(t, ntags)
                    rows2.append([e["id"], t, kind, " ".join(fits(t)) if kind != "not a name" else "",
                                  " ".join(str(x) for x in e.get("tags") or [])])

    # 3. FRUS's persons the line writes and the tags leave out
    surnames = {}
    for p in ev:
        forms = surnames.setdefault(lives.key_of(p["name"]), set())
        for n in set(p.get("names") or ()) | {p["name"]}:
            forms.add(lives.split_name(n)[0])
            if "," not in n:
                forms.add(n)
    pj = json.load(open(os.path.join(ROOT, "sources", "frus-names", "persons.json"), encoding="utf-8"))
    for k, v in pj.items():
        forms = surnames.setdefault(canon(k), set())
        for n in set(v.get("names") or ()) | {v["name"]}:
            forms.add(lives.split_name(n)[0])
    named = defaultdict(dict)                   # (volume, number) -> {canonical key: (listed key, role)}
    for f in sorted(glob.glob(os.path.join(ROOT, "sources", "frus-names", "[A-Z].json"))):
        for k, vols in json.load(open(f, encoding="utf-8")).items():
            for vol, v in vols.items():
                for row in (v.get("named") or []) + (v.get("sent") or []):
                    named[(vol, str(row[0]))].setdefault(canon(k), (k, v.get("role") or ""))
    rows3, frus_ids = [], set()
    for e in entries:
        docs = frus_docs(e)
        if not docs:
            continue
        frus_ids.add(e["id"])
        c = plain(text_of(e.get("c")))
        day = str(e.get("date") or "")
        tagged = {canon(k) for k in tagkeys(e)}
        seen = set()
        for vol, did in docs:
            num = did[1:] if re.fullmatch(r"d\d+[a-z]?", did) else did
            listed = named.get((vol, num), {})
            if not listed or not day:
                continue
            cands = {k: surnames.get(k, set()) for k in listed}
            for k in sorted((F.heading_persons(c, cands, day) & set(listed)) - tagged - seen):
                seen.add(k)
                lk, role = listed[k]
                who = (pj.get(lk) or {}).get("name") or name_of.get(k) or lk
                sur = lives._plain_key(lives.split_name(who)[0])
                same = [t for t in tagkeys(e) if sur and (t == sur or t.startswith(sur + "-"))]
                rows3.append([e["id"], f"{vol}/{did}", who, k if k in keys else "",
                              "" if k in keys else register_key(who), role, " ".join(same)])

    # 5. the entries citing no FRUS document
    rest = [e for e in entries if e["id"] not in frus_ids]
    no_tag = sum(1 for e in rest if not tagkeys(e))
    names_untagged = 0
    for e in rest:
        parts = names_line(plain(e.get("n") or ""))
        if not parts:
            continue
        ntags = set(tagkeys(e))
        toks = [t for t, _ in names_tokens(parts[1])]
        if any(h and h[1].rsplit("#", 1)[-1] not in ntags and canon(h[1].rsplit("#", 1)[-1]) not in
               {canon(t) for t in ntags} for h in linker.names_resolved(toks, ntags)):
            names_untagged += 1

    os.makedirs(OUT, exist_ok=True)
    def write(name, head, rows):
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh:
            fh.write("\t".join(head) + "\n")
            for r in rows:
                fh.write("\t".join(str(x).replace("\t", " ").replace("\n", " ") for x in r) + "\n")
    write("tags-without-entries.tsv", ["key", "entries", "entry", "name", "chars"], rows1)
    write("names-unknown.tsv", ["entry", "token", "kind", "fits", "tags"], rows2)
    write("frus-untagged.tsv", ["entry", "document", "person", "key", "register_key", "frus_role", "tags_of_surname"], rows3)

    print(f"calendar entries: {len(entries)}")
    print(f"1. tags without entries: {len(rows1)} keys on {sum(r[1] for r in rows1)} tags; "
          f"name found for {sum(1 for r in rows1 if r[3])}")
    print(f"2. names-unknown tokens: {len(rows2)} in {len({r[0] for r in rows2})} entries; "
          f"{len({r[1] for r in rows2})} distinct tokens; by kind:",
          {k: sum(1 for r in rows2 if r[2] == k) for k in ("not a name", "tagged", "untagged")},
          "distinct untagged:", len({r[1] for r in rows2 if r[2] == "untagged"}),
          "untagged rows fitting no entry / one / several:",
          [sum(1 for r in rows2 if r[2] == "untagged" and (len(r[3].split()) == n if n < 2 else len(r[3].split()) >= 2))
           for n in (0, 1, 2)])
    print(f"3. FRUS persons untagged: {len(rows3)} rows in {len({r[0] for r in rows3})} entries; "
          f"{len({r[2] for r in rows3})} persons; with no entry: {sum(1 for r in rows3 if not r[3])} rows, "
          f"{len({r[2] for r in rows3 if not r[3]})} persons; a tag of the surname: {sum(1 for r in rows3 if r[6])}")
    print(f"   of the FRUS rows, with no tag of the surname: {sum(1 for r in rows3 if not r[6])} rows, "
          f"{len({r[0] for r in rows3 if not r[6]})} entries, {len({r[2] for r in rows3 if not r[6]})} persons")
    print(f"   entries citing FRUS: {len(frus_ids)}; citing none: {len(rest)}; of those, with no name tag: {no_tag}; "
          f"whose Names line names a person not tagged: {names_untagged}")


if __name__ == "__main__":
    main()
