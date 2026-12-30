"""The names table: one table of every form of a person's name the series meets, a row a form (the owner, Dec. 16,
2026, rules/owner-words/2026-12.md, '# "names"' and the answers after it; work/queue.md, "The names table").
Characters (Chinese, Japanese, Korean, Vietnamese) first, then the Latin forms, the spellings of Cyrillic and Arabic
names among them (Qasim, Qassim, Kassem). It reads the tree; it changes nothing but the files below.

    python3 -I tools/names/table.py          writes the two files below and prints the counts
    python3 -I tools/names/table.py --check  writes nothing: says whether the table is out of date (the rows the tree
                                             would add, drop or change), and ends 1 where it is (STYLE 9)

    sources/name-table.tsv                   the table (check [name-table] and tools/names/apply.py read it)
    notes/names/check-notes-names.tsv        the calendar's "Check:" notes on a name, in entries that give
                                             characters, for a reader of the language (not read here)

The columns: `key` (the person's key, `lives.key_of`; blank where no person of the series fits); `form`; `script`
(Han, Kana, Hangul, Cyrillic, Arabic, Latin); `system` (for characters: "characters"; for a Latin form: "series" for
the name his entry is filed under, else the system its characters read in, nameforms STYLE 2: Pinyin, Wade-Giles,
Vietnamese, Korean; "spelling" for another spelling of a word of his name, STYLE 4 below; "form" for a form
sources/name-forms.yaml keeps); `lang` (the language, by the system, else by his register row's polity; characters also by
the threads of the entries that tag him, four in five of them of one state); `true_cjk` (characters: nameforms.true_cjk, yes/no/?); the readings by script (`pinyin`,
`wade_giles`, `hepburn`, `mr`, `vietnamese`; nameforms STYLE 1: a guide, never an authority); `fix` (the series' form
a line is to write for this one, apply.py and check [name-table]); `authority` (what the person's Latin form rests on,
on the row of that form: his register row's `authority`, STYLE 8); `seen` (how many times); `where` (the files, and up
to five entry ids or cards).

STYLE
1. The register (sources/people.yaml): each row's name ("series") and characters ("characters", where: people.yaml).
2. The forms sources/name-forms.yaml keeps for a name ("form"; its system where it reads his characters).
3. The calendar's lines (`c` and `n`): a run of characters after a name (cjk.CJK_RUN, a book's marks excluded),
   the name being up to five capitalized words before it, a possessive off. The run is a person's where a final run
   of those words is a form of a person the entry tags (`name:` key; his name entry's forms, a natural name's
   family name, a comma name's surname), else where the words are, whole, a form of exactly one person of the series
   (seen "untagged"); otherwise the row has no key. Both the characters and the Latin words are rows. Two men of one
   name and the same characters (lives.py, the register's STYLE), both tagged by the entry: neither has the run.
4. Spellings of a name (`spelling`), in an entry's `c`, of a person the entry tags: a capitalized word of four letters
   or more whose transliteration skeleton (`skeleton`: q and hard c as k, kh as h, ph as f, w as v, y as i, ou as
   u, e as i, doubled letters single, marks off) is that of a word of his surname and whose letters are not; or, where
   his series form reads his characters in Pinyin, two or three capitalized words that read them in Wade-Giles. A
   form so found takes `fix`: the word of his surname, or his series form. None is taken for a person whose series
   form does not read in Pinyin (C13: Chiang Kai-shek, Taiwan and Hong Kong as written there); the skeleton is not
   used for a person whose series form reads his characters (Deng is not Ding) or for an American (the Executive
   roster, the Congress rosters, a register row of the United States: Byrd is not Lady Bird), nor for a word that is
   the surname of any person of the series, or that is the word with letters added (a slip: "Hosea Williamss
   registration drive"), and no form is taken from fewer than two entries. The entries that
   write such a form and do not tag him are counted in `where` ("untagged"), not fixed: a reader tags them.
5. The cards (works/*.yaml): an author's or editor's name with characters ("Wang Dongxing 汪东兴"): both forms, by
   the key of the name (blank where no person of the series has it, or two men have the name and the characters),
   where the card's id.
7. A row with a `fix` in the table as it stood is kept (where: "fixed"), so that check [name-table] holds a line
   apply.py has fixed, and a join apply.py made (the dropped name, fixed to the kept one).
6. The Check notes (notes/names/check-notes-names.tsv): a calendar entry whose `n` has a "Check:" sentence holding
   one of the owner's words ("name", "Latin", "spelling", "character", "in Chinese", "the Chinese", "Chinese
   transcription", "as the page prints them", "as printed", "transliterat", "romaniz", "reading") and whose `c` or
   `n` gives characters: the id, the sentence, the entry's runs of characters, its `name:` tags, a blank column
   for the reader's language and nation.
8. The authority (`authority`; rules/languages.md, L5; the owner, Dec. 19, 2026: "I would like to mark what
   "source/authority" we're relying on, in case we have to clean it up later"): kept in the register's row
   (sources/people.yaml; its form, lives.py's STYLE on the register) and only shown here. A better authority is written
   there, in the old one's place, and this script run again; a form it replaces stays as a row with a `fix` (STYLE 7).
   A run of characters of a person whose row has an authority and no characters is a transcription: `true_cjk` "no"
   where STYLE 3 of nameforms leaves "?" (杨森安 for Duong Sam Ol; the register gives characters only to a true name).
9. Out of date (`stale`): the table is built from the whole tree, so any reading makes it older than the tree. The rows
   built now are compared with the rows of the file, `seen` and `where` aside (`changes`). The scripts that read the
   table (apply.py, take_wikidata.py) are right only for a table of today's tree: run --check, or this script, first.
10. Cyrillic (rules/languages.md, L9 to L11): a person the calendar tags or the register holds, no American, whose
   surname sources/cyrillic-names.tsv or the kept list (sources/romanized-names-kept.tsv) has, gets a row with it in
   Cyrillic (system: its language), seen in the file that has it. A form of the kept list or one the tables settle is
   the series' own: STYLE 4 never fixes it to another spelling, whatever the person's entry is filed under (FRUS's
   lists head Korniyenko "Kornienko"). The row of a kept form says so in `where`. Each other spelling the file has of
   the surname is a row too ("form", with no `fix`), so that the plain Tsedenbal finds Tsėdėnbal.
"""
import argparse
import glob
import os
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from bib import cjk, cyrillic, lives, nameforms as N, store  # noqa: E402

OUT = os.path.join(ROOT, "sources", "name-table.tsv")
CHECKS = os.path.join(ROOT, "notes", "names", "check-notes-names.tsv")
COLS = ["key", "form", "script", "system", "lang", "true_cjk", "pinyin", "wade_giles", "hepburn", "mr", "vietnamese",
        "fix", "authority", "seen", "where"]
CAP = r"[A-ZÀ-ÞĀ-ſƠƯẠ-ỹ][\w'’À-ž\u0300-\u036fƠ-ưẠ-ỹ-]*"
RUN = re.compile(r"(?P<lat>(?:[\"“]?" + CAP + r"[\"”]?,? ){1,5})(?P<run>" + cjk.CJK_RUN + ")")
WORDS = re.compile(r"\b[A-ZÀ-Þ][a-zà-ÿ'’]+(?:[ -][A-Z]?[a-zà-ÿ'’]+){1,2}\b")
CAPWORD = re.compile(r"(?<![\w'’-])[A-ZÀ-ÞĀ-ž][a-zà-ÿā-ž]{3,}(?![\w-])")
CYR_LANG = {"ru": "Russian", "bg": "Bulgarian", "mn": "Mongolian"}
LANG = {**{v: v for v in CYR_LANG.values()}, "Pinyin": "Chinese", "Wade-Giles": "Chinese", "Vietnamese": "Vietnamese", "Korean": "Korean"}
POL_LANG = {"prc": "Chinese", "roc": "Chinese", "hk": "Chinese", "jp": "Japanese", "rok": "Korean", "dprk": "Korean",
            "drv": "Vietnamese", "rvn": "Vietnamese", "nlf": "Vietnamese", "srv": "Vietnamese", "ussr": "Russian",
            "iq": "Arabic", "uar": "Arabic", "sy": "Arabic", "eg": "Arabic", "jo": "Arabic", "lb": "Arabic",
            "sa": "Arabic", "kw": "Arabic", "ly": "Arabic", "dz": "Arabic", "ma": "Arabic", "tn": "Arabic",
            "ye": "Arabic", "yar": "Arabic", "sd": "Arabic", "bg": "Bulgarian", "mn": "Mongolian"}
CHECK_WORDS = re.compile(r"\bname|Latin|spell|character|in Chinese|the Chinese|Chinese transcription|as the page "
                         r"prints them|as printed|transliterat|romani[sz]|reading", re.I)
POSS = re.compile(r"(?:'s|’s|'|’)$")


def script_of(form):
    if N.KANA.search(form):
        return "Kana"
    if N.HANGUL.search(form):
        return "Hangul"
    if N.HAN.search(form):
        return "Han"
    if re.search(r"[Ѐ-ӿ]", form):
        return "Cyrillic"
    if re.search(r"[؀-ۿ]", form):
        return "Arabic"
    return "Latin"


def skeleton(word):
    """The spelling-blind form of a transliterated word (STYLE 4): Qasim, Qassim, Kassem, Kasim -> kasim."""
    s = N.plain(word)
    for a, b in (("kh", "h"), ("ph", "f"), ("ck", "k"), ("q", "k"), ("w", "v"), ("ou", "u"), ("y", "i"), ("e", "i")):
        s = s.replace(a, b)
    s = re.sub(r"c(?=[aouk]|$)", "k", s)
    return re.sub(r"(.)\1+", r"\1", s)


def latin_of(name):
    """A person's name as a line writes it: 'Qassim, Abdul Karim' -> 'Abdul Karim Qassim'; 'Badr 巴德尔' -> 'Badr'."""
    bare = re.sub(r"\s*[^\x00-\u024f\u1e00-\u1eff\u0300-\u036f\"]+$", "", re.sub(r"\s*\([^)]*\)", "", name)).strip()
    if "," in bare:
        sur, given = [x.strip() for x in bare.split(",", 1)]
        given = re.sub(r",?\s*(Jr\.|Sr\.|II|III|IV)$", "", given)
        return f"{given} {sur}".strip()
    return bare


class Table:
    def __init__(self):
        self.rows = {}

    def add(self, key, form, system, where, fix=""):
        form = form.strip()
        if not form:
            return
        r = self.rows.setdefault((key or "", form), {"key": key or "", "form": form, "script": script_of(form),
                                                      "system": system, "fix": fix, "seen": 0, "where": Counter(),
                                                      "ids": []})
        if system and (not r["system"] or r["system"] in ("untagged",)):
            r["system"] = system
        if fix and not r["fix"]:
            r["fix"] = fix
        r["seen"] += 1
        if where.startswith("cal.") or where.startswith("w.") or where.startswith("kja."):
            r["where"][where.split(".")[0] if where.startswith("cal.") else "cards" if where.startswith("w.") else "lists"] += 1
            if len(r["ids"]) < 5 and where not in r["ids"]:
                r["ids"].append(where)
        else:
            r["where"][where] += 1


def person_index(ev):
    bykey, byform = {}, defaultdict(set)
    for p in ev:
        k = lives.key_of(p["name"])
        bykey.setdefault(k, p)
        forms = {latin_of(f) for f in p["names"] | {p["name"]}}
        if lives.natural(p["name"]):
            forms |= set(lives.name_forms(p["name"]))
        for f in forms:
            if len(f.split()) >= 2:
                byform[store.fold(f)].add(k)
    return bykey, byform


def forms_of(p):
    fs = {store.fold(latin_of(f)) for f in p["names"] | {p["name"]}}
    fs |= {store.fold(f) for f in p["names"] | {p["name"]}}
    if lives.natural(p["name"]):
        fs |= {store.fold(f) for f in lives.name_forms(p["name"])}
        first = store.fold(latin_of(p["name"])).split()
        if first and len(first) > 1:
            fs.add(first[0])
    else:
        fs.add(store.fold(p["sur"]))
    return {f for f in fs if f}


def build():
    series = store.Series()
    ev = lives.everyone(series)
    alias = lives._CACHE.get("frus-alias", {})
    bykey, byform = person_index(ev)
    reg = lives.register()
    T = Table()
    chars_of = defaultdict(Counter)          # key -> Counter of runs given for him

    # 1. the register
    for k, r in reg.items():
        if not isinstance(r, dict) or not r.get("name"):
            continue
        T.add(k, str(r["name"]), "series", "people.yaml")
        if r.get("chars"):
            T.add(k, str(r["chars"]), "characters", "people.yaml")
            chars_of[k][str(r["chars"])] += 1
    # 2. name-forms.yaml
    nf = store.load_yaml(os.path.join(ROOT, "sources", "name-forms.yaml")) or {}
    for name, forms in nf.items():
        k = lives.key_of(str(name))
        for f in store.as_list(forms):
            T.add(k, str(f), "form", "name-forms.yaml")

    # 3. the calendar's lines
    cal = series.lists["cal"]
    entries = [e for _, e in cal.entries() if not e["id"].startswith("cal.thread.")]
    tagged_text = defaultdict(list)          # key -> [(entry id, c)]
    for e in entries:
        keys = [alias.get(str(t)[5:], str(t)[5:]) for t in e.get("tags") or [] if str(t).startswith("name:")]
        for k in keys:
            if isinstance(e.get("c"), str):
                tagged_text[k].append((e["id"], e["c"], keys))
        txt = " ".join(str(x) for f in ("c", "n") for x in store.as_list(e.get(f)) if x)
        for m in RUN.finditer(txt):
            run = m.group("run")
            if "《" in run or "〈" in run or not N.HAN.search(run) and not N.HANGUL.search(run):
                continue
            words = [w.strip('"“”,') for w in m.group("lat").split()]
            words[-1] = POSS.sub("", words[-1])
            hit = None
            for k in keys:
                p = bykey.get(k)
                if not p or any(o in keys and run == str(reg[o]["chars"]) for o in lives.same_characters(k)):
                    continue
                fs = forms_of(p)
                for i in range(len(words)):
                    if store.fold(" ".join(words[i:])) in fs:
                        hit = (k, " ".join(words[i:]), "")
                        break
                if hit:
                    break
            if not hit:
                for i in range(len(words)):
                    ks = byform.get(store.fold(" ".join(words[i:])))
                    if ks and len(ks) == 1 and len(words) - i >= 2:
                        hit = (next(iter(ks)), " ".join(words[i:]), "untagged")
                        break
            if hit:
                k, lat, how = hit
                T.add(k, run, "characters", e["id"])
                T.add(k, lat, how, e["id"])
                chars_of[k][run] += 1
            elif "·" in run or len(words) >= 1 and words[-1][:1].isupper() and 2 <= len(N.HAN.findall(run)) <= 12:
                if "·" in run or m.group("lat").strip().startswith(('"', "“")):
                    T.add("", run, "characters", e["id"])
                    T.add("", " ".join(words), "", e["id"])

    # the Vietnamese readings Unihan lacks, learned from the lines too (nameforms.learned_viet)
    lv = N.learned_viet()
    for k, cs in chars_of.items():
        p = bykey.get(k)
        if not p:
            continue
        name = latin_of(p["name"])
        if not re.search(r"[ăâđêôơưạ-ỹ]", name.lower()):
            continue
        ch, _ = cs.most_common(1)[0]
        hs = N.HAN.findall(ch)
        ws = name.replace("-", " ").split()
        if hs and len(hs) == len(ws):
            for c, w in zip(hs, ws):
                lv.setdefault(c, set()).add(N.plain(w))

    # 4. spellings, in the `c` of entries that tag the person
    spell = defaultdict(Counter)             # (key, form) -> entries
    surnames = set()
    for p in bykey.values():
        w = latin_of(p["sur"]).split() if not lives.natural(p["name"]) else latin_of(p["name"]).split()[:1]
        surnames |= {N.plain(x) for x in w}
    for k, items in tagged_text.items():
        p = bykey.get(k)
        if not p:
            continue
        series_form = latin_of(p["name"])
        sur = latin_of(p["sur"]) if not lives.natural(p["name"]) else series_form
        ch = chars_of[k].most_common(1)[0][0] if chars_of.get(k) else ""
        cjk_name = bool(ch) and bool(N.reads_as(ch, series_form))
        us = any(r_ in (1, 2) for _, r_ in p["ranks"]) or (reg.get(k) or {}).get("polity") == "us" \
            if isinstance(reg.get(k, {}), dict) else False
        surw = [w for w in re.split(r"[\s-]+", sur) if len(w) >= 4] if not (cjk_name or us) else []
        sk = {skeleton(w): w for w in surw}
        pinyin_series = bool(ch) and N.reads_as(ch, series_form) == "Pinyin"
        for eid, c, keys in items:
            b = N.bare(c)
            others = set()
            for k2 in keys:
                if k2 != k and bykey.get(k2):
                    others |= {N.plain(w) for w in re.split(r"[\s,-]+", latin_of(bykey[k2]["sur"])) if w}
            for m in CAPWORD.finditer(b):
                w = m.group(0)
                s = skeleton(w)
                if s in sk and N.plain(w) != N.plain(sk[s]) and N.plain(w) not in others | surnames \
                        and not N.plain(w).startswith(N.plain(sk[s])):         # a slip, not a spelling: "Williamss"
                    spell[(k, w, sk[s])][eid] += 1
            if pinyin_series:
                for m in WORDS.finditer(b):
                    w = m.group(0)
                    if N.plain(w) != N.plain(series_form) and N.reads_as(ch, w) == "Wade-Giles":
                        spell[(k, w, series_form)][eid] += 1
    ours = cyrillic.own_words()                                               # STYLE 10
    for x in [x for x in spell if x[1] in ours]:
        del spell[x]
    kept = {(k, w): to for (k, w, to), ids in spell.items() if len(ids) >= 2}
    if kept:                                 # the same spellings in entries that do not tag him, for the table alone
        rx = re.compile(r"(?<![\w'’-])(" + "|".join(sorted({re.escape(w) for _, w in kept}, key=len, reverse=True))
                        + r")(?![\w-])")
        for e in entries:
            c = e.get("c")
            if not isinstance(c, str):
                continue
            tags = {str(t)[5:] for t in e.get("tags") or []}
            for m in set(rx.findall(N.bare(c))):
                for (k, w) in kept:
                    if w == m and k not in tags:
                        T.add(k, w, "", "untagged")
    for (k, w, to), ids in spell.items():
        if len(ids) < 2:
            continue
        p = bykey[k]
        ch = chars_of[k].most_common(1)[0][0] if chars_of.get(k) else ""
        if ch and N.reads_as(ch, latin_of(p["name"])) not in ("Pinyin",) and N.reads_as(ch, w) == "Wade-Giles":
            continue
        sys_ = "Wade-Giles" if ch and N.reads_as(ch, w) == "Wade-Giles" else "spelling"
        for eid in ids:
            T.add(k, w, sys_, eid, fix=to)
        T.add(k, to, "series", "series")

    # 10. the surnames in Cyrillic, and the forms kept against the tables
    cyr = {}
    for r in cyrillic.names():
        if r["kind"] == "person" and " " not in r["form"]:
            for f in (r["form"], cyrillic.settled(r["cyrillic"], r["lang"])):
                cyr[f] = (r["cyrillic"], CYR_LANG[r["lang"]], "cyrillic-names.tsv")
    langs = {r["cyrillic"]: CYR_LANG[r["lang"]] for r in cyrillic.names()}
    cyr.update({f: (c, langs.get(c, "Russian"), "romanized-names-kept.tsv") for c, f in cyrillic.kept().items()})
    for k in sorted(set(tagged_text) | set(reg)):
        p = bykey.get(k)
        if not p or any(r_ in (1, 2) for _, r_ in p["ranks"]) or \
                isinstance(reg.get(k), dict) and reg[k].get("polity") == "us":
            continue
        sur = latin_of(p["name"]).split()[-1] if lives.natural(p["name"]) else latin_of(p["sur"])
        if sur in cyr:
            c, lang, src = cyr[sur]
            T.add(k, c, lang, src)
            for old in cyrillic.variants(sur):
                T.add(k, old, "form", "cyrillic-names.tsv")
            if src.startswith("romanized"):
                T.add(k, sur, "series", src)

    # 7. the fixes the table gave before: kept, so that check holds a line already fixed (and the joins apply.py made)
    if os.path.exists(OUT):
        with open(OUT, encoding="utf-8") as f:
            import csv
            for r in csv.DictReader([l for l in f if not l.startswith("#")], delimiter="\t", quoting=csv.QUOTE_NONE):
                if r.get("fix") and r.get("key") in bykey:
                    T.add(r["key"], r["form"], r["system"], "fixed", fix=r["fix"])

    # 5. the cards
    for path in sorted(glob.glob(os.path.join(ROOT, "works", "*.yaml"))):
        for card in store.load_yaml(path) or []:
            if not isinstance(card, dict):
                continue
            for fld in ("author", "editor", "translator"):
                for a in store.as_list(card.get(fld)):
                    a = str(a)
                    m = re.match(r"^(.*?)\s+(" + cjk.CJK_RUN + r")$", a)
                    if not m or not N.HAN.search(m.group(2)) and not N.HANGUL.search(m.group(2)):
                        continue
                    lat, run = m.group(1).strip(), m.group(2)
                    k = lives.key_of(lat)
                    k = k if k in bykey and not (lives.same_characters(k) and run == str(reg[k]["chars"])) else ""
                    T.add(k, run, "characters", card.get("id", path))
                    T.add(k, lat, "", card.get("id", path))
                    if k:
                        chars_of[k][run] += 1

    # the series forms of every person who has another form
    keyed = {r["key"] for r in T.rows.values() if r["key"]}
    for k in keyed:
        p = bykey.get(k)
        if p and (k, latin_of(p["name"])) not in T.rows:
            T.add(k, latin_of(p["name"]), "series", "series")
    return series, T, bykey, chars_of, reg, entries


def thread_polities():
    d = store.load_yaml(os.path.join(ROOT, "sources", "polities.yaml")) or {}
    out = {}
    for t, v in (d.get("threads") or {}).items():
        ps = v.get("polities") if isinstance(v, dict) else v
        out[t] = [x for x in store.as_list(ps) if x != "us"]
    return out


def finish(T, bykey, chars_of, reg, entries):
    tp = thread_polities()
    pol = defaultdict(Counter)
    for e in entries:
        ps = tp.get(e.get("thread"), [])
        for t in e.get("tags") or []:
            if str(t).startswith("name:") and len(ps) == 1:
                pol[str(t)[5:]][ps[0]] += 1
    out = []
    for r in T.rows.values():
        k = r["key"]
        row = {c: "" for c in COLS}
        row.update(key=k, form=r["form"], script=r["script"], system=r["system"], fix=r["fix"], seen=str(r["seen"]))
        p = bykey.get(k)
        rp = (reg.get(k) or {}).get("polity") if isinstance(reg.get(k), dict) else None
        top = pol[k].most_common(1)[0] if pol.get(k) else None
        polity = rp or (top[0] if top and top[1] >= 3 and top[1] * 5 >= sum(pol[k].values()) * 4 else None)
        if r["script"] in ("Han", "Kana", "Hangul"):
            name = latin_of(p["name"]) if p else ""
            if k in reg and isinstance(reg[k], dict):
                name = str(reg[k].get("name") or name)
            v, s = N.true_cjk(name, r["form"], polity)
            if v == "?" and k in reg and reg[k].get("authority") and not reg[k].get("chars"):
                v = "no"                             # STYLE 8
            if v == "?":
                v = N.reader_verdicts().get((k, r["form"]), v)     # nameforms STYLE 6
            row["true_cjk"] = v
            row["lang"] = LANG.get(s, "") or ("Japanese" if polity == "jp" or N.KANA.search(r["form"]) else
                                              POL_LANG.get(polity, "") if v != "no" else "")
            row.update(N.readings(r["form"]))
        else:
            if r["system"] in ("", "untagged", "series", "form") and chars_of.get(k):
                ch = chars_of[k].most_common(1)[0][0]
                s = N.reads_as(ch, re.sub(r'^"|"$', "", r["form"]))
                if s and r["system"] in ("", "untagged"):
                    row["system"] = s if r["system"] == "" else f"{s}, untagged"
            row["lang"] = LANG.get(row["system"].split(",")[0], "") or POL_LANG.get(rp, "")
        if isinstance(reg.get(k), dict) and r["form"] == str(reg[k].get("name")):
            row["authority"] = str(reg[k].get("authority") or "")
        where = [f"{n} {w}" if n > 1 else w for w, n in sorted(r["where"].items())]
        row["where"] = "; ".join(where + r["ids"])
        out.append(row)
    order = {"Han": 0, "Kana": 0, "Hangul": 0, "Cyrillic": 1, "Arabic": 1, "Latin": 2}
    out.sort(key=lambda x: (order.get(x["script"], 3), x["key"] == "", x["key"], x["form"]))
    return out


def check_notes(entries):
    rows = []
    for e in entries:
        n = e.get("n")
        if not isinstance(n, str):
            continue
        txt = " ".join(str(x) for f in ("c", "n") for x in store.as_list(e.get(f)) if x)
        if not N.HAN.search(txt) and not N.HANGUL.search(txt):
            continue
        for m in re.finditer(r"Check: [^\n]*?(?:\.(?=\s|$)|$)", n):
            sent = m.group(0)
            if CHECK_WORDS.search(sent):
                runs = sorted(set(re.findall(cjk.CJK_RUN, txt)))[:8]
                tags = [str(t)[5:] for t in e.get("tags") or [] if str(t).startswith("name:")]
                rows.append([e["id"], sent.replace("\t", " "), " ".join(runs), " ".join(tags), ""])
    return rows


def write(rows, checks):
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("# The names table (tools/names/table.py; notes/guide/names.md, \"The names table\"). Generated: "
                "do not edit; run the script again.\n")
        f.write("\t".join(COLS) + "\n")
        for r in rows:
            f.write("\t".join(str(r[c]).replace("\t", " ").replace("\n", " ") for c in COLS) + "\n")
    os.makedirs(os.path.dirname(CHECKS), exist_ok=True)
    with open(CHECKS, "w", encoding="utf-8") as f:
        f.write("id\tcheck\tcharacters\ttags\tlanguage and nation (the reader's)\n")
        for r in checks:
            f.write("\t".join(r) + "\n")


def changes(old, new):
    """(rows to add, to drop, changed) between two lists of the table's rows, `seen` and `where` aside (STYLE 9)."""
    def by(rows):
        return {(r["key"], r["form"]): tuple(str(r.get(c) or "") for c in COLS if c not in ("seen", "where"))
                for r in rows}
    a, b = by(old), by(new)
    return ([k for k in b if k not in a], [k for k in a if k not in b], [k for k in b if k in a and a[k] != b[k]])


def stale(rows):
    """The sentence that says the table is out of date, or '' (STYLE 9)."""
    if not os.path.exists(OUT):
        return "the names table is not there: run python3 -I tools/names/table.py"
    add, drop, ch = changes(N.table(), rows)
    if not (add or drop or ch):
        return ""
    some = "; ".join(f"{f} ({k or 'no key'})" for k, f in (add + ch + drop)[:5])
    return (f"the names table is out of date: {len(add)} rows to add, {len(drop)} to drop, {len(ch)} changed "
            f"({some}): run python3 -I tools/names/table.py")


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true", help="say whether the table is out of date; write nothing")
    a = ap.parse_args(argv)
    series, T, bykey, chars_of, reg, entries = build()
    rows = finish(T, bykey, chars_of, reg, entries)
    if a.check:
        said = stale(rows)
        print(said or "the names table is up to date")
        return 1 if said else 0
    checks = check_notes(entries)
    write(rows, checks)
    c = Counter(r["script"] for r in rows)
    print(f"{len(rows)} rows ({', '.join(f'{k} {v}' for k, v in sorted(c.items()))}); "
          f"{len({r['key'] for r in rows if r['key']})} persons; {sum(1 for r in rows if r['fix'])} forms to fix; "
          f"true CJK: {Counter(r['true_cjk'] for r in rows if r['true_cjk'])}; "
          f"{len(checks)} Check notes -> {os.path.relpath(CHECKS, ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
