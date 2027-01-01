"""A person the line names whom the entry neither tags nor lists in "Names:", given the tag and the listing, where check's
[name-untagged] is sure who is meant (the owner, Dec. 31, 2026, on the 1960 year pages: "named but not listed or
linked").

    python3 -I tools/names/tag_named.py [--write] [--sample N]

STYLE
 1. What is named is nametags.py's to find (its STYLE 1-9): a full name, a title and a name, a surname alone. A full
    name is taken as it is found, but one of a single word ('Maladi'), which goes by 2.
 2. A surname after a title is left to a reader (of 20 read, 3 were another man: "Governor Cox" of 1920, "Minister Sato"
    of the embassy at Paris). A surname alone is taken where the one person the entry's thread tags by it is also the man of
    that surname the calendar tags in the year on either side: three entries of his at least, and three times those
    of anyone else who bears it, no other having five ('Hoover' is J. Edgar, or Herbert) ('White' in the Goldwater entries may be Theodore H. or F. Clifton: left to a reader).
    A surname fifteen persons of the series or more bear ('Wilson') is left, but a President's; so is one that is a
    word the calendar writes in lower case ('Bible reading'), and a Chinese surname alone, often a county's ('Kang').
    So is a firm's ('Klein and Saks'). So is one the line introduces ('Keita, Minister of State for Justice' is not Mali's President).
    And only where he is tied to the matter already (the queue session, Jan. 1, 2027): the entry's own note has his full
    name; or an entry it links to, or that links to it, tags him; or two entries of its own lead thread within 60 days
    do (three in the year, where the entry has no day), and no one else of the surname is tagged in that thread.
    What is written by a surname alone is listed in LEDGER (entry, key, words, the tie), so that it can be taken back.
    An entry on a day he was not yet tagged within a year of, or no longer, is left too.
 3. The "Names:" line takes the name as the line writes it, less its title and its possessive.
 4. What it leaves stays check's warning, for a reader. A second run finds nothing new to write but what 2 now lets
    in by the tags the first wrote: run it once a sweep.
"""
import datetime
import os
import random
import re
import sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from tools.bib import about, addops, lives, nametags, store  # noqa: E402


SYLLABLES = set('''bian chang chao chen cheng chou dang deng ding dong fang feng gong guan guang guo hong huang jiang jiao kang
kong kuang liang liao ling long meng ming ning pang peng qian qiao ruan shang shao shen sheng shi song tang tian tong
wang weng xiang xiao xiong yang ying yuan zeng zhai zhan zhang zhao zheng zhong zhou zhuang zong'''.split())


INTRODUCED = re.compile(r"['’]?s?, (?:the |a |an |his |her |its |chief |head |chairman |[A-Z][\w-]+ (?:[A-Z][\w-]+ )?(?:of|for|to) )")


def day(e):
    d = str(e.get("date") or "")
    try:
        return datetime.date(int(d[:4]), int(d[5:7] or 7), int(d[8:10] or 15)).toordinal()
    except ValueError:
        return None


def bearers(series, alias):
    """({surname, folded: {key}}, {key: [the days of the entries that tag him]})"""
    forms, days = defaultdict(set), defaultdict(list)
    for e in nametags.calendar_entries(series):
        d = day(e)
        for t in e.get("tags") or []:
            if d and str(t).startswith("name:"):
                days[alias.get(t[5:], t[5:])].append(d)
    for p in lives.everyone(series):
        k = lives.key_of(p["name"])
        if k in days:
            for f in nametags.surname_forms(p["name"]):
                forms[store.fold(f)].add(k)
    borne = Counter(store.fold(f) for p in lives.everyone(series) for f in nametags.surname_forms(p["name"]))
    return forms, days, borne


LEDGER = os.path.join("notes", "names", "tagged-by-surname.tsv")


class Ties:
    """What ties a person to an entry before this script writes (STYLE 2)."""

    def __init__(self, series, alias, forms):
        self.alias, self.forms = alias, forms
        self.tags, self.links, self.thread = {}, defaultdict(set), defaultdict(lambda: defaultdict(list))
        for e in nametags.calendar_entries(series):
            i = e["id"]
            self.tags[i] = {alias.get(t[5:], t[5:]) for t in map(str, e.get("tags") or []) if t.startswith("name:")}
            to = set(re.findall(r"\[\[(cal\.[^\]|]+)", f"{e.get('c')} {e.get('n')}"))
            f = e.get("follows")
            to |= set(f if isinstance(f, list) else [f] if f else [])
            for x in to:
                self.links[i].add(x)
                self.links[x].add(i)
            for k in self.tags[i]:
                self.thread[e.get("thread")][k].append((day(e), i))
        self.full = defaultdict(set)
        for p in lives.everyone(series):
            k = lives.key_of(p["name"])
            self.full[alias.get(k, k)] |= {x for x in nametags.running_forms(p["name"]) if " " in x}

    def tie(self, e, k, w):
        n = str(e.get("n") or "")
        if any(x in n for x in self.full[k]):
            return "note"
        for x in sorted(self.links[e["id"]]):
            if k in self.tags.get(x, ()):
                return x
        th = self.thread[e.get("thread")]
        if any(th.get(x) for x in self.forms[store.fold(w)] if x != k):
            return None
        whole, d = len(str(e.get("date"))) == 10, day(e)
        near = [i for y, i in th.get(k, ()) if y and abs(y - d) <= (60 if whole else 183)]
        return "thread: " + ", ".join(near[:3]) if len(near) >= (2 if whole else 3) else None


PRESIDENTS = {"eisenhower-dwight-d", "kennedy-john-f", "johnson-lyndon-b", "nixon-richard-m"}


def plain_case(w, k, d, forms, days, borne, lower):
    """STYLE 2."""
    f = store.fold(w)
    if k not in PRESIDENTS and borne[f] >= 15 or f.lower() in lower or len(f) < 4:
        return False
    near = lambda x: sum(1 for y in days[x] if abs(y - d) <= 366)
    his = near(k)
    others = max([near(x) for f in {store.fold(w), store.fold(w.split()[-1])} for x in forms[f] if x != k] or [0])
    return his >= 3 and his >= 3 * others and (others < 5 or k in PRESIDENTS and his >= 20 * others)


def found(series):
    """[(entry, key, the words for "Names:", kind, sure)]"""
    index, _ = nametags.table(series)
    lives.everyone(series)
    alias = lives._CACHE.get("frus-alias", {})
    W = nametags.wide_table(series)
    forms, days, borne = bearers(series, alias)
    ties = Ties(series, alias, forms)
    lower = about.common_words(series, 5) | SYLLABLES
    full = defaultdict(list)
    for eid, k, words in nametags.findings(series):
        full[eid].append((k, words))
    out = []
    for e in nametags.calendar_entries(series):
        d, seen = day(e), set()
        for k, words in full.get(e["id"], ()):
            seen.add(k)
            out.append((e, k, words, "full", " " in words or bool(d) and plain_case(words, k, d, forms, days, borne, lower)))
        for kind, words, what, k in nametags.wide_hits(e, W, alias):
            if k and alias.get(k, k) not in seen:
                seen.add(alias.get(k, k))
                w = re.sub(r"['’]s?$", "", what if kind == "title" else words)
                at = str(e.get("c")).find(words)
                new = at >= 0 and INTRODUCED.match(str(e["c"])[at + len(w):]) or f"{w} and Saks" in str(e.get("c"))
                ok = not new and kind == "surname" and bool(d) and plain_case(w, alias.get(k, k), d, forms, days, borne, lower)
                out.append((e, k, w, kind, ok and ties.tie(e, alias.get(k, k), w)))
    return out


def main():
    series = store.Series(ROOT)
    got = found(series)
    print("found", Counter((x[3], "sure" if x[4] else "left") for x in got))
    sure = [x for x in got if x[4]]
    if "--sample" in sys.argv:
        random.seed(int(os.environ.get("SEED", 11)))
        n = int(sys.argv[sys.argv.index("--sample") + 1])
        for kind in ("full", "surname"):
            rows = [x for x in sure if x[3] == kind]
            for e, k, w, _, _t in random.sample(rows, min(n, len(rows))):
                c = str(e.get("c"))
                i = max(0, nametags.fold_keep(c).find(nametags.fold_keep(w)))
                print(f"{kind:8}{e['id']} | {w} -> {k} | {_t} | ...{c[max(0, i - 90):i + 90]}")
    if "--write" not in sys.argv:
        return
    with open(os.path.join(ROOT, LEDGER), "a", encoding="utf-8") as f:
        f.writelines(f"{e['id']}\tname:{k}\t{w}\t{t}\n" for e, k, w, kind, t in sure if kind == "surname")
    ids = defaultdict(list)
    for e, k, w, _, _ in sure:
        ids[e["id"]].append((k, w))
    for lst in series.lists.values():
        if lst.kind != "calendar":
            continue
        for sec in lst.walk():
            hit = False
            for i, e in enumerate(sec.entries):
                if e.get("id") in ids:
                    new, err = addops.names(e, {"add": [w for _, w in ids[e["id"]]],
                                                "tags": [f"name:{k}" for k, _ in ids[e["id"]]]})
                    if not err:
                        sec.entries[i], hit = new, True
            if hit:
                series.save_section(sec)
    print("written", len(ids), "entries,", len(sure), "names")


if __name__ == "__main__":
    main()
