"""Names: a name entry for each person, gathered from the series' own files. build/names.html.

Each entry: the name as Part III writes it, the Directory's description, the pointers into the series, then
  Life                 running text, in order of date: each fact with the date in it and its pincite, linked
                       to the ground source; the series' own pages as pointers beside it (sans serif, not underlined)
                         the Biographical Directory (BD, the 2005 printed edition, by page), one fact a clause;
                         offices held, with their ex officio offices after them (the holder's sources; the
                         Executive Roster as a pointer); seats (BD; the Congress rosters as pointers); elections
                         (the Clerk's Statistics, by page; the election's block as a pointer); the calendar
  Publications         the person's own works in the series and in the Directory's bibliography
  FRUS documents sent  by the daybook's rules for authors
  Primary sources      oral histories, papers, speeches and recordings in the series
  Secondary sources    works on the person: the series' entries, the Directory's bibliography, works citing the name
  Named                FRUS documents that name the person, by volume; presidential documents (found in APP's
                       texts: the Public Papers and the campaign documents), one a line, by year, each linked to its
                       item in GPO's Public Papers where one matches (tools/bib/ppp.py), else to APP
  Television           the Sunday interview programs he was a guest on (daybook/sunday.yaml: Meet the Press, 1945–80;
                       Face the Nation, 1959–70), by date
  Testimony            the committee meetings the Daily Digest names the person a witness at (daybook/committees;
                       tools/bib/committees.py, STYLE 2-3: who is whom), one a line, by date
  Nomination hearings  the printed hearings on his nominations (sources/nomination-hearings.yaml, govinfo; who is
                       whom: tools/bib/hearings.py, RULES, and sources/nomination-hearing-matches.yaml), one a line,
                       by the first day held, the title linked to govinfo
  Recordings           the White House recordings PRDE lists the person as a speaker on, one a line, by year
                       (recording_speakers: who is whom)

STYLE:
 1. Telegraphic: the Directory's clauses as printed, the first letter raised; nicknames and honors of color cut.
 2. Each fact cites its ground source, linked; the series' pages are pointers, not sources. A run of facts from
    the same page of the same source cites it once, at the end of the run.
 3. A fact the Directory and our structured files both give shows once, with both cites.
 4. Abbreviations: BD, CDir., CR, FR, DSB, GOM, Pub. Papers, APP; FRUS by subseries, volume and doc.; Clerk, Election
    Statistics, by year and page; pointers: Exec. (the roster at a term), Cong. (a Congress at its opening),
    Election, Cal.
 6. Each run of sentences sharing their sources and pointers is a sentence block; its source block follows it,
    the cites first, then the pointers; each sentence block is a paragraph.
 5. FRUS headings with 'from' in lower case; works from the Directory's bibliography in the series' form.
 7. The A-Z bar: on the index and on each letter's page, the letters at 1rem, 0.36em apart, the page's own letter
    unlinked and in ink. Each letter's
    page opens with the index's opening paragraphs, the count of its persons ("1,024 persons."), the bar,
    and the index's list for that letter, linked to the entries below.
 9. The calendar's entries in the Life (the owner, Nov. 22, 2026: "Make them look like the calendar entries, but without
    the thread headings, ruled lines, and thread navigation chevrons"): each as the calendar renders it, by its own
    renderer (build.entry_html: the line, its footnotes, the note with its "Names:" line linked, the place and time at
    the right, dateline.py, the □ mark in the corner), the full width, in the calendar's day blocks (daybook.day_open,
    block_open): the day's heading once over the person's entries of the day; a span's, a month's or a loose date's,
    its `when` with its year. No "Cal." pointer. The thread rubric and the rules between entries as on the calendar (and, as
    there, no thread line with its ⟨⟨ ⟩⟩ since Nov. 27, 2026: calsplit.py, STYLE 7), no styling of the page's own (the owner, Nov. 22, 2026, reversing the same day's: "bring
    the entries on the names pages into complete conformity with the calendar pages"). A rubric cut short by its dateline opens on a tap, as on the calendar (dateline.SCRIPT; the owner, Nov. 28, 2026: "The ellipsis tap to expand thread titles doesn't appear to work on Names entries").
 8. "Nomination hearings" (the owner's request, Nov. 5, 2026), after "Testimony before Congress": the printed
    hearings on the person's nominations, a line each, by the first day held (linked to the calendar's day within its
    span), the title as printed to "hearing before", linked to govinfo; the committee, Congress and session, and the
    office named, muted; one line of source under the list. Every matched nominee has it, the calendar's own
    included. Who is whom and the line's form: tools/bib/hearings.py, RULES and STYLE 1.
10. A person's entry over the pages' budget in ranges of years (the owner, Dec. 19, 2026; pages.py, STYLE 6): cut
    at its Life's years (entry_pieces, life_chunks: a paragraph or a day's block goes with its first sentence's
    year), a page a range, "Names: Zhou Enlai, 1960–62"; the head on the first, under his name; a later page opened
    by his name and its years (h2, anchored '<key>-y<year>'), its Life, and on the last the record and the lists;
    each page's list of persons links his first page; each carries the script that sends an anchor another page of
    his years holds to it; his old page a stub that forwards. The build measures each entry alone on a page by year
    for the plan (.cache/pages-map.json `names-years`).
"""
import datetime
import functools
import glob
import json
import sys
import os
import re
from collections import defaultdict

from . import datelist, store
from .markup import to_html, plain, lower_from

fold = functools.lru_cache(maxsize=None)(store.fold)     # the same names are folded many thousand times

SITE = ""   # a base url for the links to the other pages ('' on the site itself)
SERIES_FOR_LINKS = None   # the series, once the pages are being written: the record tables link the other candidates
MONTHS = ["Jan.", "Feb.", "Mar.", "Apr.", "May", "June", "July", "Aug.", "Sept.", "Oct.", "Nov.", "Dec."]
FULL_NAME = [None, "January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
             "November", "December"]
FULL = {m: i for i, m in enumerate(["January", "February", "March", "April", "May", "June", "July", "August",
                                     "September", "October", "November", "December"], 1)}
BD_URL = "https://www.govinfo.gov/content/pkg/GPO-CDOC-108hdoc222/pdf/GPO-CDOC-108hdoc222-4-{part}.pdf#page={pdf}"
BD_CITE = ("*Biographical Directory of the United States Congress, 1774–2005*, H. Doc. 108-222 (Government "
           "Printing Office, 2005)")
HSG = "https://history.state.gov/historicaldocuments/"
# The Presidents' terms: a President's own papers in his term are listed without his name
PRESIDENTS = [("Dwight D. Eisenhower", "1953-01-20", "1961-01-20"), ("John F. Kennedy", "1961-01-20", "1963-11-22"),
              ("Lyndon B. Johnson", "1963-11-22", "1969-01-20"), ("Richard Nixon", "1969-01-20", "1974-08-09"),
              ("Gerald R. Ford", "1974-08-09", "1977-01-20")]
# Clauses of the Directory left out: color, not record
CUT = re.compile(r"^(known (in|as)|called |nicknamed )", re.I)


def esc(t):
    return str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def a(url, text):
    return f'<a href="{esc(url)}">{text}</a>'


def ptr(url, text):
    """A pointer into the series: not a source."""
    return f'<a class="lvp" href="{esc(url)}">{text}</a>'


def fmt(d):
    d = str(d)
    if len(d) == 10:
        return f"{MONTHS[int(d[5:7]) - 1]} {int(d[8:])}, {d[:4]}"
    if len(d) == 7:
        return f"{MONTHS[int(d[5:7]) - 1]} {d[:4]}"
    return d


def key_of(name):
    """'Byrd, Harry F., Jr.' -> 'byrd-harry-f-jr': the anchor, and the key of the person's FRUS and APP lists. A
    register row's own key where it is not the name's (a second man of one name: 'Feng Xuan 冯弦', feng-xuan-2)."""
    own = (_REG.get("keys") if "keys" in _REG else _register_keys()).get(name)
    return own or _plain_key(name)


def _plain_key(name):
    return re.sub(r"[^a-z]+", "-", fold(re.sub(r"\s*\([^)]*\)", "", name).replace("ß", "ss")).lower()).strip("-")


def split_name(name):
    bare = re.sub(r"\s*\([^)]*\)", "", name)
    p = [x.strip() for x in bare.split(",")]
    return p[0], (p[1] if len(p) > 1 else "")


# ---------------------------------------------------------------- the register (sources/people.yaml)
# The fourth source of name entries (the owner, Nov. 22, 2026: "Can't we just give the name register and start
# going?"): a person the calendar's 'Names:' lines name whom Part III, the Executive roster and the Congress rosters
# do not hold. A key a person; `name` as the calendar writes it, in its own order; `chars`, his characters where the
# entries give them; `polity` (sources/polities.yaml) where the threads make it plain; `apart`, the keys of persons
# of the series whose form the name shares and who are other men; `authority`, what his Latin form rests on where it
# was matched from characters (rules/languages.md, L5; the owner, Dec. 19, 2026: "I would like to mark what
# "source/authority" we're relying on"). Nothing else.
# STYLE, `authority`: one of 'wikidata:Q11626638' (the item), 'wikipedia:ja:野坂参三' (the language and the article),
# 'w.card-id, 123' (a card of the catalogue, with the page), a web address, or `recalled`: an agent's own knowledge, to
# check, which any source outweighs (the owner, Dec. 29, 2026). A better authority (the person's own
# usage, a source of the span, a reference work) takes the place of Wikidata's or Wikipedia's. A name in quotation marks
# is Pinyin read from the characters and rests on none. A row with an authority may keep a key older than its name (keys
# are permanent: shukuya-eiichi, Shukutani Eiichi). The names table shows the authority (tools/names/table.py).
# STYLE, two men whose names are written with the same characters (Zhang Wei 张维, Mao's old acquaintance, and Zhang Wei
# 张维, the scientist; Dec. 21, 2026): each row has the characters where one of the two rows names the other in `apart`
# (either row's word is enough); two such rows with no `apart` are one man twice, and check fails. Each is filed under
# the name, the characters and a number in the order of the keys ('Zhang Wei 张维 (1)', '(2)'), so that no name as
# written is both; the name and the characters without the number are neither's, and a line that writes them is
# settled by its name: tag, or not at all.
_REG = {}
REG_KEY = re.compile(r"^[a-z]+(?:-[a-z]+)*(?:-[2-9])?$")
REG_FIELDS = ("name", "chars", "polity", "apart", "authority")
AUTHORITY = re.compile(r"^(?:recalled|wikidata:Q[1-9]\d*|wikipedia:[a-z][a-z-]+:\S(?:.*\S)?|(?P<card>w\.[a-z0-9-]+), \S.*\d.*"
                       r"|https?://\S+)$")


def authority_problem(row, cards=None):
    """What is wrong with a row's `authority`, or '' (the register's STYLE above). cards: the ids of the catalogue."""
    a = row.get("authority")
    if a is None:
        return ""
    m = AUTHORITY.match(a) if isinstance(a, str) else None
    if not m:
        return (f"authority {a!r}: wikidata:Q123, wikipedia:ja:TITLE, w.card-id with its page, a web address, or recalled "
                "(rules/languages.md, L5)")
    if m.group("card") and cards is not None and m.group("card") not in cards:
        return f"authority {a!r}: no card {m.group('card')}"
    if str(row.get("name") or "").startswith('"'):
        return "authority: the name is still in quotation marks (Pinyin read from the characters)"
    return ""


def register_path():
    return os.path.join(store.ROOT, "sources", "people.yaml")


def register():
    """{key: {name, chars?, polity?, apart?, authority?}}, read again when the file changes."""
    p = register_path()
    st = os.stat(p).st_mtime_ns if os.path.exists(p) else None
    if _REG.get("st") != (p, st):
        rows = (store.load_yaml(p) or {}) if st is not None else {}
        _REG.clear()
        _REG.update(st=(p, st), rows=rows if isinstance(rows, dict) else {})
    return _REG["rows"]


def same_characters(key):
    """The keys of the register's other rows with this row's name and its characters, in the file's order; [] for a
    row with no characters."""
    rows = register()
    if "same" not in _REG:
        same = defaultdict(list)
        for k, r in rows.items():
            if isinstance(r, dict) and r.get("chars"):
                same[(str(r.get("name")), str(r["chars"]))].append(k)
        _REG["same"] = {k: [o for o in ks if o != k] for ks in same.values() if len(ks) > 1 for k in ks}
    return _REG["same"].get(key, [])


def rows_apart(a, b):
    """Whether one of two register rows names the other in `apart`: two men."""
    rows = register()
    return b in store.as_list(rows[a].get("apart")) or a in store.as_list(rows[b].get("apart"))


def register_name(row, key=None):
    """The name a register person's entry is filed under: his name, his characters after it ('Huang Hua 黄华', as Part
    III writes them), so that two men of one name are two names; and, given his key, his number among the men marked
    `apart` whose characters are the same too ('Zhang Wei 张维 (2)')."""
    if not row.get("chars"):
        return str(row.get("name") or "")
    name = f"{row['name']} {row['chars']}"
    same = same_characters(key) if key is not None else []
    if any(rows_apart(key, o) for o in same):
        name += f" ({sorted([key, *same]).index(key) + 1})"
    return name


def _register_keys():
    """{name filed under: key} for the rows whose key is not their name's own; and for a name in Cyrillic whose
    settled form came after its key (sources/cyrillic-names.tsv, `key`; cyrillic.py, STYLE 8)."""
    rows = register()
    from . import cyrillic
    _REG["keys"] = {**cyrillic.keys(), **{register_name(r, k): k for k, r in rows.items()
                    if isinstance(r, dict) and r.get("name") and _plain_key(register_name(r)) != k}}
    return _REG["keys"]


def register_problems(series):
    """check: each row a key of the key form (the name's own, or it and -2 ... for a second man), a name in its own
    order, its characters alone in `chars`, a polity sources/polities.yaml holds, each key once; and the name (or a
    form sources/name-forms.yaml gives it) no form of a person another source holds, unless the rules of `people`
    join them (one man) or `apart` names him (another man). Two rows of one name and the same characters, or of one
    name and none, are one man, unless they have characters and one names the other in `apart` (rows_apart)."""
    where = "sources/people.yaml"
    p = register_path()
    if not os.path.exists(p):
        return
    seen = defaultdict(int)
    for line in open(p, encoding="utf-8"):
        m = re.match(r"^([^\s#][^:]*):", line)
        if m:
            seen[m.group(1).strip().strip("'\"")] += 1
    for k, n in seen.items():
        if n > 1:
            yield where, f"{k}: the key {n} times"
    rows = register()
    from . import cjk
    pf = os.path.join(store.ROOT, "sources", "polities.yaml")
    pols = ((store.load_yaml(pf) or {}).get("polities") or {}) if os.path.exists(pf) else {}
    pols = set(pols) | {str(a) for v in pols.values() if isinstance(v, dict)      # an old id too (ruling 67)
                        for a in store.as_list(v.get("aliases"))}
    cards = getattr(getattr(series, "works", None), "cards", None)
    from . import cyrillic
    settled_keys = cyrillic.keys()
    shown = {}
    for k, r in rows.items():
        if not isinstance(r, dict) or not isinstance(r.get("name"), str) or not r["name"].strip():
            yield where, f"{k}: no name"
            continue
        if set(r) - set(REG_FIELDS):
            yield where, f"{k}: only {', '.join(REG_FIELDS)} ({', '.join(sorted(set(r) - set(REG_FIELDS)))})"
        wrong = authority_problem(r, cards)
        if wrong:
            yield where, f"{k}: {wrong}"
        own = _plain_key(r["name"])
        quoted = r["name"].startswith('"')      # ruling 77: a Japanese or Korean name known only from characters is quoted Pinyin; its key stays the old Latin one (keys are permanent)
        if not REG_KEY.match(str(k)) or not (quoted or r.get("authority") not in (None, "recalled") or k in (own, settled_keys.get(r["name"])) or re.fullmatch(re.escape(own) + r"-[2-9]", str(k))):
            yield where, f"{k}: the key is the name's own ({own}), or it and -2 for a second man of the name"
        if "," in r["name"] or cjk.HAS.search(r["name"]):
            yield where, f"{k}: the name as the calendar writes it, in its own order, its characters in chars"
        if r.get("chars") and (not isinstance(r["chars"], str) or re.search(r"[A-Za-z\s]", r["chars"])
                               or not cjk.HAS.search(r["chars"])):
            yield where, f"{k}: chars: his characters alone"
        if r.get("polity") is not None and r["polity"] not in pols:
            yield where, f"{k}: polity {r['polity']!r} is not in sources/polities.yaml"
        before = shown.setdefault(register_name(r), [])
        one = next((o for o in before if not (r.get("chars") and rows_apart(k, o))), None)
        if one:
            yield where, (f"{k}: the same man as {one} (one name, the same characters or none)"
                          + ("; another man: apart" if r.get("chars") else ""))
        before.append(k)
    # the collisions: a form of a person another source holds
    from .build import Linker
    ev = everyone(series)
    mine = {p_["name"]: p_ for p_ in ev if p_.get("reg")}       # the register's alone, by the name filed under
    held = {key_of(p_["name"]) for p_ in ev if not p_.get("reg")}
    others = defaultdict(list)     # a folded word -> (form, key, its two readings folded) of a person another source holds
    for p_ in ev:
        if p_.get("reg") and not any(r_ != 4 for _, r_ in p_["ranks"]):
            continue
        fs = set(p_["names"]) - p_.get("spelt", set()) | {p_["name"]}
        if natural(p_["name"]):
            fs |= set(name_forms(p_["name"]))
        for f in fs:
            s_, c_, g_ = (x.strip() for x in f.partition(","))
            both = (fold(f"{g_} {s_}"), fold(f"{s_} {g_}")) if c_ else (fold(f), fold(f))
            for w in set(fold(f).split()):
                others[w].append((f, key_of(p_["name"]), both))
    pp = os.path.join(store.ROOT, "sources", "frus-names", "persons.json")
    listed = set(json.load(open(pp, encoding="utf-8"))) if os.path.exists(pp) else set()
    alias = _CACHE.get("frus-alias", {})
    allkeys = {key_of(x["name"]) for x in ev} | set(alias)
    for k, r in rows.items():
        if not isinstance(r, dict) or not isinstance(r.get("name"), str):
            continue
        p_ = mine.get(register_name(r, k))
        if p_ is None:
            continue                                 # joined by the rules of people: one man
        if k in listed or k in held:
            yield where, f"{k}: the key of another person (his would be lost): a key of its own, -2"
        apart = set(store.as_list(r.get("apart")))
        hits = set()
        for form in [r["name"]] + [f for f in name_forms(r["name"])[1:] if "," not in f]:
            ft = fold(form)
            for w in set(ft.split()):
                for f, ok, both in others.get(w, []):
                    if ok not in hits and alias.get(ok) != k and (Linker._token_fits(form, f) or ft in both):
                        hits.add(ok)
        for ok in sorted(hits - apart):
            yield where, f"{k}: {r['name']!r} is a form of {ok}, whom another source holds (one man: leave the row out; another: apart)"
        for ok in sorted(apart - allkeys):
            yield where, f"{k}: apart: {ok} names no person"


def joined_dir():
    return os.path.join(store.ROOT, "notes", "names")


def joined_keys():
    """[(kept key, dropped key, the dropped name or None)] of the lists tools/names/join.py was run on
    (notes/names/joined-*.tsv): two keys of one person made one."""
    out = []
    for path in sorted(glob.glob(os.path.join(joined_dir(), "joined-*.tsv"))):
        with open(path, encoding="utf-8") as f:
            for ln in f:
                x = ln.rstrip("\n").split("\t")
                if len(x) > 1 and not ln.startswith("#"):
                    out.append((x[0], x[1], x[2] if len(x) > 2 else None))
    return out


def everyone(series):
    """people(), and every person FRUS's lists of persons give whom no name entry holds (sources/frus-names/
    persons.json, written by tools/lives/frus_names.py --all): an entry of his own, with each volume's description.
    Kept apart from the matching of races, namesakes and authors, which go by people() alone. Persons the lists
    give under several forms of one name are one entry (frus_groups); a form that is a person the series holds
    (sources/name-forms.yaml, sources/frus-joins.yaml) is his."""
    def make():
        ps = list(cached("people", lambda: people(series)))
        keys = {key_of(p["name"]): p for p in ps}
        path = os.path.join(store.ROOT, "sources", "frus-names", "persons.json")
        extra = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else {}
        extra = {k: v for k, v in extra.items() if k not in keys}
        groups, held = frus_groups(ps, extra)
        alias, union = {}, {}
        for k, sk in held.items():               # a person the series holds: his documents go to him
            if sk not in union:                  # his entry a copy: people() itself is left as it is
                i = ps.index(keys[sk])
                ps[i] = keys[sk] = dict(keys[sk])
            union.setdefault(sk, [sk]).append(k)
            alias[k] = sk
            keys[sk]["names"] = set(keys[sk]["names"]) | set(extra[k]["names"]) | {extra[k]["name"]}
        done = set(held)
        for g in groups:
            g = [k for k in g if k not in done]
            if not g:
                continue
            done |= set(g)
            name = frus_name(g, extra)
            pk = key_of(name)
            if (pk in keys or pk in extra) and pk not in g:     # a name shown that is another's: the form's own
                name = extra[g[0]]["name"]
                pk = g[0]
            sur, given = split_name(name)
            ps.append({"name": name, "sur": sur, "given": given, "ranks": {(name, 3)}, "frus": True,
                       "names": {n for k in g for n in set(extra[k]["names"]) | {extra[k]["name"]}} | {name}})
            if len(g) > 1 or pk != g[0]:
                union[pk] = sorted(g, key=lambda k: k != pk)
                alias.update({k: pk for k in g if k != pk})
        for k, v in extra.items():
            if k in done:
                continue
            sur, given = split_name(v["name"])
            ps.append({"name": v["name"], "sur": sur, "given": given, "names": set(v["names"]) | {v["name"]},
                       "ranks": {(v["name"], 3)}, "frus": True})
        at = {key_of(p["name"]): i for i, p in enumerate(ps)}
        for k, d, form in joined_keys():         # a register's key joined to another: still his, an old link's or tag's
            k = alias.get(k, k)
            if k not in at or d in at or d in alias:
                continue
            i = at[k]
            new = {form} - set(ps[i]["names"]) if form else set()
            ps[i] = dict(ps[i], names=set(ps[i]["names"]) | new, spelt=ps[i].get("spelt", set()) | new)
            union.setdefault(k, [k]).append(d)
            alias[d] = k
        _CACHE["frus-alias"], _CACHE["frus-union"] = alias, union
        from . import cyrillic                   # a surname in Cyrillic, in every spelling of it (cyrillic.py, STYLE 8)
        for i, p in enumerate(ps):               # `spelt`: those no list prints (register_problems leaves them out)
            new = {v for n in p["names"] for v in cyrillic.variants(n)} - set(p["names"])
            if new:
                ps[i] = dict(p, names=set(p["names"]) | new, spelt=p.get("spelt", set()) | new)
        return sorted(ps, key=lambda p: (fold(p["sur"]), fold(p["given"])))
    return cached("everyone", make)


# ---------------------------------------------------------------- one person under several forms in FRUS's lists

FRUS_JOINS = os.path.join(store.ROOT, "sources", "frus-joins.yaml")
APOS = re.compile(r"[’'ʼ′‘`´ʻʹ]")
# the words a description shares with another that tell nothing of the post: a nationality or country, the commonest
# words of offices
NATIONS = set("""american british french soviet german italian spanish portuguese egyptian saudi arabian arabia iraqi
iranian syrian jordanian lebanese israeli turkish greek indian pakistani chinese japanese korean vietnamese thai
laotian cambodian burmese indonesian philippine australian canadian mexican brazilian argentine chilean cuban
dominican venezuelan colombian peruvian bolivian ecuadorian uruguayan paraguayan panamanian nicaraguan guatemalan
honduran salvadoran belgian dutch norwegian swedish danish finnish polish czech czechoslovak hungarian yugoslav
romanian bulgarian albanian austrian swiss irish libyan moroccan algerian tunisian sudanese ethiopian kenyan
nigerian ghanaian congolese yemeni kuwaiti afghan nepalese ceylonese egypt saudi iraq iran syria jordan lebanon israel
turkey greece india pakistan china japan korea vietnam thailand laos cambodia burma indonesia philippines australia
canada mexico brazil argentina chile cuba venezuela colombia peru bolivia ecuador uruguay paraguay panama nicaragua
guatemala honduras salvador belgium netherlands norway sweden denmark finland poland czechoslovakia hungary
yugoslavia romania rumania bulgaria albania austria switzerland ireland libya morocco algeria tunisia sudan ethiopia
kenya nigeria ghana congo yemen kuwait afghanistan nepal ceylon spain portugal france germany italy britain england
union soviet ussr kingdom republic""".split())
ROLE_STOP = NATIONS | {"minister", "ministry", "foreign", "member", "staff", "senior", "officer", "adviser",
                              "advisor", "representative", "government", "international", "also", "then", "that",
                              "this", "thereafter", "since", "subsequently", "later", "former", "first", "second",
                              "third", "deputy", "embassy", "mission", "head", "state", "relations"}
PARTICLE = re.compile(r"(?:^|\s)(?:de|da|do|dos|das|del|della|di|du|des|la|le|van|von|der|den|ter|ten|st|san|santa|"
                      r"mac|bin|ibn|abu|abd|al|el|[dl][’'ʼ′])(?:\s|$)|\b[dDlL][’'ʼ′]", re.I)


def frus_joins_file():
    """sources/frus-joins.yaml: {join: [{keys, name?, why}], apart: [{keys, why}]}."""
    return cached("frus-joins-file",
                  lambda: (store.load_yaml(FRUS_JOINS) or {}) if os.path.exists(FRUS_JOINS) else {})


def bracket_forms(s):
    """'Fahmi[y]' -> Fahmi, Fahmiy, Fahmy; 'Arif [Aref]' -> Arif, Aref: a list's bracketed letters or word, each way."""
    m = re.search(r"\s*\[([^\]]*)\]", s)
    if not m:
        return [s]
    alt, pre, post = m.group(1), s[:m.start()], s[m.end():]
    if m.group(0).startswith((" ", "\t")) or len(alt) > 2:          # a word for the word before: 'Arif [Aref]'
        w = re.search(r"(\S+)$", pre)
        outs = [pre + post] + ([pre[:w.start()] + alt + post] if w else [])
    else:                                                           # letters: 'Fahmi[y]'
        outs = [pre + post, pre + alt + post, pre[:-1] + alt + post]
    return [v for o in outs for v in bracket_forms(o)]


@functools.lru_cache(maxsize=None)
def mark_toks(t, keep_first=False):
    """Name words with the marks of transliteration and print folded: diacritics; apostrophes, primes and ʻayns
    ('Sa’ud', 'DʼOrlandi', 'd′Estaing'); hyphens and dashes as spaces; bin as ibn, Abdul and Abdel as Abd; the Arabic
    article (al-, el-, al, Al) left out, but for a name's first word (keep_first: 'Al' as a given name)."""
    t = APOS.sub("", t)
    t = re.sub(r"\b([A-Z]{2,3})\.", lambda m: ". ".join(m.group(1)) + ".", t)       # 'Eric CM.': C. M.
    ws = [w for w in re.split(r"[\s.,;]+", fold(t).lower()) if w]
    out = []
    for i, w in enumerate(ws):
        w = {"bin": "ibn", "abdul": "abd", "abdel": "abd", "abdal": "abd", "abdul-": "abd"}.get(w, w)
        if w in ("al", "el") and not (keep_first and i == 0):
            continue
        out.append(w)
    return tuple(out)


@functools.lru_cache(maxsize=None)              # a few thousand names, each asked hundreds of times; not to be changed
def frus_forms(name):
    """The comparison forms of a listed name: [{sur, given, sfx, paternal}] (given None for a name in its own order),
    one a reading of its bracketed letters. A Spanish or Portuguese surname, paternal and maternal ('Franco
    Bahamonde', 'Franco y Bahamonde', 'Castelo Branco'), also gives the paternal alone (paternal)."""
    out = []
    bare = re.sub(r"\s*\([^)]*\)|\s*\([^)]*$|\s*[“\"][^”\"]*[”\"]", "", name).strip()
    sfx = suffix(bare)
    if sfx:
        bare = re.sub(r",\s*(Jr|Sr|II|III|IV)\b\.?\s*$", "", bare)
    for v in bracket_forms(bare):
        if "," not in v:
            v = re.sub(r"\s+al[\s-]+sa[’'ʼ]?ud$", "", v, flags=re.I)      # the house: 'Fahd ibn Abd al-Aziz Al Sa’ud'
            out.append({"sur": mark_toks(v, True), "given": None, "sfx": sfx, "paternal": None})
            continue
        sur, given = [x.strip() for x in v.split(",", 1)]
        st = mark_toks(re.sub(r"(?<=\S) [ye] (?=[A-ZÁÉÍÓÚ])", " ", sur))       # 'Franco y Bahamonde'
        pat = st[:1] if (len(st) == 2 and re.fullmatch(r"[A-ZÁÉÍÓÚÑ][^\s]+(?: [ye])? [A-ZÁÉÍÓÚÑ][^\s]+", sur)
                         and not PARTICLE.search(sur)) else None
        g = tuple(w for i, w in enumerate(mark_toks(given, True))
                  if w not in ("jr", "sr", "ii", "iii", "iv", "de", "da", "do", "dos", "von", "van", "zu", "und")
                  and not (i and w in ("al", "el")))
        out.append({"sur": st, "given": g, "sfx": sfx, "paternal": pat})
    return out


def one_edit(x, y, most=1):
    """The two words differ by at most `most` letters dropped, added or changed (Vaughan, Vaughn; Ismael, Ismail)."""
    if abs(len(x) - len(y)) > most:
        return False
    prev = list(range(len(y) + 1))
    for i, a_ in enumerate(x, 1):
        cur = [i]
        for j, b_ in enumerate(y, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a_ != b_)))
        prev = cur
    return prev[-1] <= most


def spelled_alike(x, y):
    """Two given names at one place alike: the same, an initial or an abbreviation of the other ('Ya.',
    'Yakovlevich'), a short form, or one spelling of the other with the same first letter ('Josef', 'Joseph';
    'Yuli', 'Yuly')."""
    from difflib import SequenceMatcher
    if x == y or x.startswith(y) and len(y) <= 3 or y.startswith(x) and len(x) <= 3 or nick(x, y):
        return True
    tr = lambda w: w.replace("ph", "f").replace("ks", "x").replace("iy", "y").replace("kh", "h").replace("ou", "u")
    x, y = tr(x), tr(y)
    return x == y or one_edit(x, y) or (x[0] == y[0] and min(len(x), len(y)) >= 4
                                         and SequenceMatcher(None, x, y).ratio() >= 0.8)


def misprint(A, B, loose=False):
    """Word lists alike but one word misspelled by a letter (by two, loose, for words of seven letters or more)."""
    if len(A) != len(B):
        return False
    diff = [(x, y) for x, y in zip(A, B) if x != y]
    if loose:
        return all(min(len(x), len(y)) >= 4 and one_edit(x, y, 2 if min(len(x), len(y)) >= 7 else 1) for x, y in diff)
    return len(diff) == 1 and min(len(diff[0][0]), len(diff[0][1])) >= 4 and one_edit(*diff[0])


def form_tier(a, b, loose=False):
    """How two forms of a name agree: 1, alike but for the marks of transliteration and print (mark_toks), the
    spacing of a surname ('Fitz Gerald', 'FitzGerald'), a 'y' between a Spanish surname's two parts; 2, the given
    names agreeing by same_person's rule but not word for word ('Nikolai', 'Nikolai V.'), or one form in its own
    order a part of the other, or a Spanish surname's paternal part alone ('Franco', 'Franco Bahamonde'); 3, a word
    misspelled by a letter ('Vaughan', 'Vaughn'); None, not alike. The suffix must agree."""
    if a["sfx"] != b["sfx"]:
        return None
    if (a["given"] is None) != (b["given"] is None):
        return None
    if a["given"] is None:
        A, B = a["sur"], b["sur"]
        if A == B:
            return 1
        short, long_ = (A, B) if len(A) < len(B) else (B, A)
        if len(short) >= 3 and long_[:len(short)] == short:
            return 2
        # in a name in its own order, each word with its first letter: 'Tran Van Chuong' is not 'Tran Van Huong'
        return 3 if misprint(A, B, loose) and all(x[0] == y[0] for x, y in zip(A, B)) else None
    sa, sb = "".join(a["sur"]), "".join(b["sur"])
    if sa == sb:
        st = 1
    elif (a["paternal"] and a["paternal"] == b["sur"]) or (b["paternal"] and b["paternal"] == a["sur"]):
        st = 2
    elif len(a["sur"]) == len(b["sur"]) and misprint(a["sur"], b["sur"], loose):
        st = 3
    else:
        return None
    G, H = a["given"], b["given"]
    if G == H:
        gt = 1
    elif given_fit(list(G), list(H)) and all(spelled_alike(x, y) for x, y in zip(G, H)):
        gt = 2
    elif misprint(G, H, loose):
        gt = 3
    else:
        return None
    if st == 3 and gt == 3 and not loose:
        return None
    return max(st, gt)


def name_tier(n, m, loose=False):
    """The best agreement (form_tier) of any of the two names' forms."""
    ts = [t for a in frus_forms(n) for b in frus_forms(m) for t in [form_tier(a, b, loose)] if t]
    return min(ts) if ts else None


def frus_data(key):
    """The person's FRUS documents and descriptions by volume: those of every key joined in his entry
    (frus_groups), the volumes' documents united, a volume's description the first given."""
    keys = _CACHE.get("frus-union", {}).get(key, [key])
    if len(keys) == 1:
        return letter_json("frus-names", keys[0][:1].upper()).get(keys[0], {})
    out = {}
    for k in keys:
        for vol, v in letter_json("frus-names", k[:1].upper()).get(k, {}).items():
            y = out.setdefault(vol, {"named": [], "sent": [], "role": ""})
            y["named"] += [d for d in v.get("named") or [] if d not in y["named"]]
            y["sent"] += [d for d in v.get("sent") or [] if d not in y["sent"]]
            if v.get("role") and not y["role"]:
                y["role"] = v["role"]
    for y in out.values():
        y["named"].sort(key=lambda d: (str(d[1] or ""), str(d[0])))
    return out


def frus_keys_of(key):
    """Every key whose FRUS lists the person's entry holds (his own first)."""
    return _CACHE.get("frus-union", {}).get(key, [key])


def role_words(key):
    """The telling words of the descriptions the lists give a key: an office, a post, a place (ROLE_STOP and STOP
    aside)."""
    t = " ".join((v.get("role") or "") for v in letter_json("frus-names", key[:1].upper()).get(key, {}).values())
    return set(re.findall(r"[a-z]{4,}", fold(t))) - ROLE_STOP - STOP


def frus_name(keys, extra):
    """The name a joined person is shown by: the hand file's, else of the forms the lists print, one free of
    misprinted marks (a bracket, a doubled period, a run-together article, the modifier apostrophe or the prime) and
    not led by the Arabic article, in the most volumes, then the most documents, then the fullest; its marks put right where every form has them."""
    for j in frus_joins_file().get("join") or []:
        if j.get("name") and set(keys) & set(j.get("keys") or []):
            return j["name"]
    def score(k):
        n = extra[k]["name"]
        d = letter_json("frus-names", k[:1].upper()).get(k, {})
        odd = bool(re.search(r"[\[\]ʼ′–]|\.\.|[a-z]al-|\(|“", n))
        article = bool(re.match(r"(?:al|el)\b[- ]?", n, re.I))         # 'Sadat, Anwar', not 'al-Sadat, Anwar'
        return (not odd, not article, len(d), sum(len(v.get("named") or []) + len(v.get("sent") or []) for v in d.values()), len(n))
    n = extra[max(keys, key=score)]["name"]
    return re.sub(r"\s*\([^)]*$", "", re.sub(r"\.\.", ".", re.sub(r"[ʼ′]", "’", n))).strip()


def frus_groups(ps, extra):
    """([[key]] of persons from the lists alone that are one person, {key: the key of a person the series holds}).

    By rule (form_tier): two forms of a name are one person where they are alike but for the marks of
    transliteration and print (tier 1); where they agree by same_person's rule, or a Spanish or Portuguese surname's
    paternal part stands alone, or a word is misspelled by a letter, only where the lists' descriptions share a
    telling word, an office, a post or a place, or a word of office and a country (tiers 2 and 3; roles_agree), and
    do not name only other countries (nations). A person the series holds takes a form of his name only so, at any tier. Forms that join only
    through a third are one person only where every two of them are alike (loosely: a misspelling of two letters in
    a long word) and no two are persons the series holds; else none joins. By hand, sources/frus-joins.yaml: `join`
    groups (a key of a person the series holds among them makes the others his), `apart` pairs the rule would
    join. A form sources/name-forms.yaml gives a natural-order person the series holds is his."""
    from itertools import combinations
    hand = frus_joins_file()
    apart = {frozenset(x.get("keys") or []) for x in hand.get("apart") or []}
    held_keys = {key_of(p["name"]): p for p in ps}
    held = {}
    # natural-order names the series holds, by their forms (sources/name-forms.yaml)
    forms = {}
    for p in ps:
        if natural(p["name"]):
            for f in name_forms(p["name"]):
                if "," in f:
                    f = f.split(",", 1)[1].strip() + " " + f.split(",", 1)[0].strip()
                forms[mark_toks(f, True)] = key_of(p["name"])
    for k, v in extra.items():
        for n in set(v["names"]) | {v["name"]}:
            hit = forms.get(mark_toks(n if "," not in n else n.split(",", 1)[1] + " " + n.split(",", 1)[0], True))
            if hit:
                held[k] = hit
    # each by every form of his name; but forms joined through a third are alike by the names they are shown by (the
    # forms frus_names.py joined are not all sound: 'Ibn Saud, Abdul Aziz' holds 'Saud ibn Abdul-Aziz', his son)
    names = {k: sorted(set(v["names"]) | {v["name"]}, key=lambda n: n != v["name"]) for k, v in extra.items()}
    names.update({k: sorted(p["names"] | {p["name"]}) for k, p in held_keys.items()})
    parent = {k: k for k in names}
    def root(x):
        while parent[x] != x:
            x = parent[x]
        return x
    by = {}
    for k, ns in names.items():
        for n in ns[:6]:
            for f in frus_forms(n):
                h = {"".join(f["sur"])[:3]} if f["given"] is not None else {(f["sur"][:1] or ("",))[0][:3]}
                if f["paternal"]:
                    h.add(f["paternal"][0][:3])
                for x in h:
                    by.setdefault(x, set()).add(k)
    tier = {}
    def tier_of(x, y, loose=False):
        if (x, y, loose) not in tier:
            ts = [t for n in names[x][:1 if loose and x in extra else 6] for m in names[y][:1 if loose and y in extra else 6]
                  for t in [name_tier(n, m, loose)] if t]
            tier[(x, y, loose)] = min(ts) if ts else None
        return tier[(x, y, loose)]
    edges = []
    for h, ks in by.items():
        if not any(k in extra for k in ks):
            continue
        for x, y in combinations(sorted(ks), 2):
            if (x in held_keys and y in held_keys) or frozenset((x, y)) in apart:
                continue
            t = tier_of(x, y)
            if t is None:
                continue
            if t > 1 and not roles_agree(x, y):
                continue
            if t == 1 and (x in held_keys or y in held_keys) and not roles_agree(x, y) and not (
                    nations(x) & nations(y)):
                continue
            edges.append((x, y))
    for x, y in edges:
        a_, b_ = root(x), root(y)
        if a_ != b_:
            parent[a_] = b_
    comps = {}
    for k in names:
        comps.setdefault(root(k), []).append(k)
    groups, refused = [], []
    for g in comps.values():
        if len(g) > 1 and sum(k in held_keys for k in g) <= 1 and all(
                tier_of(x, y, True) and frozenset((x, y)) not in apart for x, y in combinations(g, 2)):
            groups.append(sorted(g))
        elif len(g) > 1:
            refused.append(sorted(g))
    _CACHE["frus-refused"] = refused      # for review: joined only through a third, or two the series holds
    # by hand: groups joined whole, with the rule's groups they touch
    for j in hand.get("join") or []:
        ks = [k for k in j.get("keys") or [] if k in names]
        touched = [g for g in groups if set(g) & set(ks)]
        groups = [g for g in groups if g not in touched] + [sorted(set(ks).union(*map(set, touched)))]
    # a group holding a person the series holds, or a form of one (name-forms.yaml), is his
    out = []
    for g in groups:
        hs = {k for k in g if k in held_keys} | {held[k] for k in g if k in held}
        if len(hs) == 1:
            held.update({k: next(iter(hs)) for k in g if k not in held_keys})
        elif not hs:
            out.append(g)
    return out, held


NATION_OF = {"spanish": "spain", "british": "britain", "english": "britain", "french": "france", "dutch": "netherlands",
             "swiss": "switzerland", "soviet": "ussr", "russian": "ussr", "union": "ussr", "danish": "denmark",
             "swedish": "sweden", "finnish": "finland", "polish": "poland", "turkish": "turkey", "greek": "greece",
             "philippine": "philippines", "irish": "ireland", "afghan": "afghanistan", "argentine": "argentina",
             "laotian": "laos", "thai": "thailand", "burmese": "burma", "ceylonese": "ceylon", "yemeni": "yemen",
             "kuwaiti": "kuwait", "rumania": "romania", "czech": "czechoslovakia", "czechoslovak": "czechoslovakia"}


def nations(key):
    """The countries the lists' descriptions of a key name, by their first four letters ('egyp', 'saud')."""
    t = " ".join((v.get("role") or "") for v in letter_json("frus-names", key[:1].upper()).get(key, {}).values())
    ws = set(re.findall(r"[a-z]+", fold(t))) & NATIONS - {"union", "republic", "kingdom", "american"}
    return {NATION_OF.get(w, w)[:4] for w in ws}


HEAD_OFFICE = {"president", "premier", "prime", "king", "queen", "prince", "emperor", "shah", "minister", "foreign",
               "ambassador", "chief", "head", "state", "secretary", "chairman", "director", "deputy", "representative",
               "governor", "commander", "general", "counselor", "consul", "delegate"}


def office_words(key):
    """The words of office the lists' descriptions of a key use ('president', 'minister'), HEAD_OFFICE's."""
    t = " ".join((v.get("role") or "") for v in letter_json("frus-names", key[:1].upper()).get(key, {}).values())
    return set(re.findall(r"[a-z]+", fold(t))) & HEAD_OFFICE


def roles_agree(x, y, words=True):
    """The lists' descriptions of two keys agree: they share a telling word (role_words), or a word of office and a
    country ('President of Venezuela', 'Venezuelan President'); and where both name countries, they share one.
    words=False: the countries alone."""
    a_, b_ = nations(x), nations(y)
    if a_ and b_ and not a_ & b_:
        return False
    if not words:
        return True
    return bool(role_words(x) & role_words(y)) or bool(a_ & b_ and office_words(x) & office_words(y))


def natural(name):
    """A name written in its own order, family name first or a single name, without a comma: 'Mao Zedong', 'Ngô Đình
    Diệm', 'Souphanouvong', 'Malcolm X'. The whole name stands as the surname; its other forms (romanizations, the
    form a source lists or a text uses: 'Mao Tse-tung', 'Diem, Ngo Dinh', 'President Diem') are in
    sources/name-forms.yaml."""
    return "," not in re.sub(r"\s*\([^)]*\)", "", name)


def name_forms(name):
    """The forms of a natural-order name: the name as written (its own script dropped), then those of
    sources/name-forms.yaml."""
    def make():
        return store.load_yaml(os.path.join(store.ROOT, "sources", "name-forms.yaml")) or {}
    bare = re.sub(r"\s*\([^)]*\)", "", name).strip()
    latin = re.sub(r"\s*[^\x00-\u024f\u1e00-\u1eff]+$", "", bare).strip()
    return list(dict.fromkeys([latin] + list(cached("name-forms", make).get(latin) or [])))


SUFFIX = {"jr", "sr", "ii", "iii", "iv"}


def gtoks(g):
    """'Hubert H., Jr.' -> ['hubert', 'h']; 'George H.W.' -> ['george', 'h', 'w']; a name in parentheses dropped."""
    g = re.sub(r"\([^)]*\)", " ", g)
    return [t for t in re.split(r"[\s.,]+", fold(g)) if t and t not in SUFFIX]


def suffix(name):
    """'Vinson, Fred M., Jr.' -> 'Jr'; 'McCain, John S., III' -> 'III'; '' if none."""
    m = re.search(r",\s*(Jr|Sr|II|III|IV)\b\.?(?=\s*(\(|$))", name)
    return m.group(1) if m else ""


def nick(a, b):
    """Bill and William, Ted and Edward: the short forms the Congress rosters use."""
    from .congress import SHORT
    return b in SHORT.get(a, ()) or a in SHORT.get(b, ())


def same_person(sur, given, other_sur, other_given):
    """The surnames agree; the first given names agree, by initial, or as a short form; and where both give a second
    given name or initial, those agree."""
    if fold(sur) != fold(other_sur):
        return False
    return given_fit(gtoks(given), gtoks(other_given))


def given_fit(A, B):
    """same_person's rule for the given names, as tokens ('hubert', 'h')."""
    if not A or not B:
        return False
    a, b = A[0], B[0]
    if not (a == b or (len(a) == 1 and b.startswith(a)) or (len(b) == 1 and a.startswith(b)) or nick(a, b)):
        return False
    # each further initial the one gives is among the other's further names, in order ('Thomas L.' and 'Thomas
    # William Ludlow'; not 'William O.' and 'William P.')
    # 'J. Skelly' goes by Skelly: the other gives Skelly too ('James Skelly'; not 'Jim')
    for X, Y in ((A, B), (B, A)):
        if len(X[0]) == 1 and len(X) > 1 and len(X[1]) > 1 and X[1] not in Y[:2]:
            return False
    short, long_ = (A, B) if len(A) <= len(B) else (B, A)
    rest = iter(t[0] for t in long_[1:])
    return all(t[0] in rest for t in short[1:])


# ---------------------------------------------------------------- sentences

def sent(key, text, ext=(), intl=(), para=False, kind="", dates=()):
    return {"key": str(key), "text": text, "ext": list(ext), "int": list(intl), "para": para, "kind": kind,
            "dates": set(dates)}


DATE_RE = re.compile(r"(January|February|March|April|May|June|July|August|September|October|November|December) "
                     r"(\d{1,2}), (\d{4})")


def iso_dates(t):
    return [f"{y}-{FULL[m]:02d}-{int(d):02d}" for m, d, y in DATE_RE.findall(t)]


_CACHE = {}
KEPT = None              # the persons as an earlier run made them (sheets.People), where a command has set it


def cached(key, make):
    if key not in _CACHE:
        if KEPT is not None and KEPT.load(key, _CACHE):
            return _CACHE[key]
        _CACHE[key] = make()
        if KEPT is not None:
            KEPT.save(key, _CACHE)
    return _CACHE[key]


def letter_json(folder, letter):
    def make():
        p = os.path.join(store.ROOT, "sources", folder, letter + ".json")
        return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else ([] if folder == "bd" else {})
    return cached((folder, letter), make)


STOP = {"united", "states", "department", "office", "assistant", "deputy", "special", "general", "director", "chief",
        "member", "chairman", "president", "secretary", "under", "national", "council", "commission", "board", "affairs",
        "administration", "service", "executive", "with", "from", "after", "before", "until", "acting"}


def bd_entry(sur, given, member=True, words=(), sfx="", alive=None):
    """The Directory's entry for the person. The member lived into the period (the entry's latest year 1953 or
    later, and no death before 1953 or before alive, the first day the series shows the person: a seat at an
    opening, an office), so a namesake of the last century or a father is not taken ('Dingell, John D.' of the
    87th is not the John David Dingell who died in 1955). Of several, the one whose service spans that first day,
    then the one whose given names agree most fully ('Albert W.' is Albert Walter Johnson, not Washington's Albert
    Johnson). A member of Congress at an opening may match by a
    middle name he went by ('Thad Cochran', 'William Thad'); anyone else only where the entry also names one of
    his offices (a word of its title: 'Ambassador to India'); by a short form of his first name ('Sam', 'Samuel
    William') only where two words of his offices agree ('Mayor of Los Angeles')."""
    best = None
    for e in letter_json("bd", fold(sur)[:1].upper()):
        m = re.match(r"([^,(]+), ([^(]+?)(?:,? \(|$)", e["name"]) or re.match(r"([^,]+), (.+)", e["name"])
        if not m or fold(m.group(1)) != fold(sur):
            continue
        yrs = [int(y) for y in re.findall(r"\b(1[789]\d\d|20\d\d)\b", e["text"])]
        if not yrs or max(yrs) < 1953:
            continue
        g = m.group(2)
        # the suffix agrees: Fred M. Vinson, Jr., is not his father; Adm. John S. McCain, Jr., not the Senator, III
        head = re.sub(r"\([^)]*\)|\[[^]]*\]", "", re.split(r", (?:an?|the) [A-Z]", e["text"], 1)[0])
        sm = re.search(r"\b(Jr|Sr|II|III|IV)\b", head.split(",", 1)[-1])
        if sfx not in ("", "Sr") and (sm.group(1) if sm else "") != sfx:
            continue
        ok = same_person(sur, given, sur, g)
        short = False        # a short form ('Sam' for 'Samuel William'): taken only where two of his words agree
        if ok and not member:
            # anyone else gives his initials in full in the Directory ('William P.' is not 'Will')
            full = len(gtoks(g)) >= len(gtoks(given))
            short = full and nick(gtoks(given)[0], gtoks(g)[0])
            ok = full and not short
        if not ok and not short:
            # the middle name he went by ('Brooks Hays', 'Lawrence Brooks'); anyone else needs the words too (below)
            A, B = gtoks(given), gtoks(g)
            ok = len(A) == 1 and any(A[0] == b or nick(A[0], b) for b in B[1:])
        if (ok or short) and not member:
            bw = set(re.findall(r"[a-z]{4,}", fold(e["text"])))
            if re.search(r"\bPresident of the United States\b", re.split(r";\s*born\b", e["text"], 1)[0]):
                bw.add("@president")
            ok = len(set(words) & bw) >= (2 if short else 1)    # Sam Yorty: 'mayor', 'angeles'
            short = False
        d = death_day(e)
        if ok and d and d < max("1953-01-01", alive or ""):
            ok = False
        if ok:
            A, B = gtoks(given), gtoks(g)
            score = sum(1 for a, b in zip(A, B) if a == b or (len(a) == 1 and b.startswith(a)) or
                        (len(b) == 1 and a.startswith(b)))
            # first, the one whose service spans the first day the series shows him (John James Duncan sat at the
            # 89th's opening, not his son John J.)
            if alive and any(x is e and ((ch_, congress_of(alive)) in wins or any(f <= alive < t for f, t in spans))
                             for x, _, seats, spans, wins in bd_service().get(fold(sur), []) for ch_ in "hs"):
                score += 100
            if not best or score > best[0]:
                best = (score, e)
    return best and best[1]


def holders_of(sur):
    """[(unit, office, holder)] in the Executive roster with the surname."""
    from . import executive as X

    def make():
        idx = {}
        for u in X.load().values():
            for o in u.get("offices") or []:
                for h in o.get("holders") or []:
                    idx.setdefault(fold(split_name(h["name"])[0]), []).append((u, o, h))
        return idx
    return cached("holders", make).get(fold(sur), [])


def person_words(sur, given, names=None, roles=""):
    """The distinctive words of the person's offices in the roster and his roles in Part III ('Governor of
    Arkansas'), for matching the Directory; '@president' for the President or Vice President, which the Directory
    gives in its head ('35th President of the United States')."""
    from . import executive as X
    hs = [(o, h) for u, o, h in holders_of(sur)
          if (h["name"] in names if names else same_person(*split_name(h["name"]), sur, given))]
    t = roles
    for o, h in hs:
        t += f"\n{X.title_at(o, h['from'])} {h.get('title') or ''}"
    w = set(re.findall(r"[a-z]{4,}", fold(t))) - STOP
    if re.search(r"^\s*(?:Vice )?President(?:,|\s*$| of the United States)", t, re.M):
        w.add("@president")
    return w


def part3_roles(series, names):
    """Part III's role lines for the person's names, each on its own line."""
    def make():
        idx = {}
        for l in series.lists.values():
            for sec, e in l.entries():
                if (sec.code or "").startswith("III") and e.get("s"):
                    for n in re.split(r";\s*", e["s"]):
                        n = re.sub(r"\s*\(.*?\)\s*$", "", n).strip()
                        idx[n] = idx.get(n, "") + "\n" + (e.get("r") or "")
        return idx
    return "".join(cached("part3-roles", make).get(n, "") for n in names)


def bd_cite(e):
    return a(BD_URL.format(part=e["part"], pdf=e["pdf"]), f"BD {e['page']}")


BLUEBOOK_ST = {"N.Dak.": "N.D.", "N. Dak.": "N.D.", "S.Dak.": "S.D.", "S. Dak.": "S.D.", "Calif.": "Cal.",
               "Kans.": "Kan.", "Nebr.": "Neb.", "Oreg.": "Or.", "N.Mex.": "N.M.", "N. Mex.": "N.M.",
               "W.Va.": "W. Va.", "Wisc.": "Wis."}
BLUEBOOK_RE = re.compile("|".join(re.escape(k) for k in sorted(BLUEBOOK_ST, key=len, reverse=True)))


def bd_style(t):
    """The Directory's text in the series' forms: the States abbreviated as the Bluebook does (T12.1 of the Indigo
    Book: N.D., S.D., Cal., Kan., Neb., Or., N.M., W. Va., Wis.), a span of years or dates with an en dash ('1960–1970',
    'January 3, 1971–present', 'Jan. 3, 1939–Jan. 3, 1969': the owner, Nov. 5, 2026)."""
    t = BLUEBOOK_RE.sub(lambda m: BLUEBOOK_ST[m.group(0)], t)
    return re.sub(r"(\d)-(?=\d|present\b|(?:Jan|Feb|Mar|Apr|May|June?|July?|Aug|Sept?|Oct|Nov|Dec)[a-z]*\.? \d)", r"\1–", t)


def bd_sentences(e):
    text = e["text"].replace("‘‘", "“").replace("’’", "”")
    text = re.sub(r"(?<=[a-z])(?=(?:1[789]|20)\d\d\b)", " ", text)        # 'State senate1915-1925': a space lost
    out, last = [], "0000"
    for c in [c.strip() for c in re.split(r";\s+", text)][1:]:     # the first: the name and description
        if CUT.match(c):
            continue
        ds = iso_dates(c)
        yrs = re.findall(r"\b(1[789]\d\d|20\d\d)\b", c)
        k = ds[0] if ds else (yrs[0] if yrs else last)
        last = k
        t = re.sub(r"\b(1[789]\d\d|20\d\d)-(1[789]\d\d|20\d\d)\b", r"\1–\2", c)
        t = re.sub(r"\b(January|February|March|April|May|June|July|August|September|October|November|December)\b",
                   lambda m: MONTHS[FULL[m.group(1)] - 1], t)
        t = t[0].upper() + t[1:]
        t = bd_style(t)
        out.append(sent(k, esc(t.rstrip(".")) + ".", [bd_cite(e)], kind="bd", dates=ds))
    return out


def roster_href(day):
    from . import executive as X
    return max(j for j, t in enumerate(X.TERMS) if t[0] <= day)


THE = {"Soviet Union", "United Kingdom", "Netherlands", "Philippines", "Holy See", "Dominican Republic", "Bahamas",
       "Gambia", "Central African Republic", "United Arab Emirates", "United Arab Republic", "Ivory Coast",
       "Marshall Islands", "Maldives", "Seychelles", "Comoros", "Solomon Islands", "Czech Republic",
       "Slovak Republic", "Kyrgyz Republic"}
TITLE_STOP = {"department", "office", "united", "states", "administration", "agency", "bureau", "service",
              "commission", "council", "board", "national", "federal", "with", "from", "the", "and", "for"}


def the(place):
    """'the Soviet Union', 'the United Nations'; 'India', 'UNESCO'."""
    lead = place.split(" (")[0].split(";")[0]
    org = lead.startswith(("United Nations", "Organization", "North Atlantic", "European", "International"))
    return f"the {place}" if lead in THE or org or lead.startswith("Congo") else place


def shown_title(u, o, h):
    """(title, acting prefix wanted): the office as a reader needs it outside its unit. A chief of mission by his
    post ('Ambassador to the Soviet Union'); an office whose title does not name its agency, with the agency
    ('Commissioner, Federal Trade Commission')."""
    from . import executive as X
    raw = h.get("title") or X.title_at(o, h["from"])
    if u["unit"] == "missions" and o.get("many") and h.get("title"):
        return raw, True                 # an officer of the embassies: his post as the list gives it
    if u["unit"] == "missions":
        place = X.title_at(o, h["from"])
        org = (o.get("group") or "") == "International organizations"
        if h.get("acting"):
            return f"Chargé d'Affaires ad interim {'to' if org else 'in'} {the(place)}", False
        return f"{h.get('title') or ('Representative' if org else 'Ambassador')} to {the(place)}", True
    words = lambda t: set(re.findall(r"[a-z]{4,}", fold(t))) - TITLE_STOP
    if u.get("name") and not words(raw) & words(u["name"]):
        return f"{raw}, {u['name']}", True
    return raw, True


def office_sentences(sur, given, names=None):
    """Each office held, with the ex officio offices held by virtue of it after it."""
    from . import executive as X, executive_sources as S, votes as V

    held = [(u, o, h) for u, o, h in holders_of(sur)
            if (h["name"] in names if names else same_person(*split_name(h["name"]), sur, given))]

    def cites(u, o, h):
        s = S.html(h)
        ext = [s.replace('<span class="exs">Sources: ', "").replace(".</span>", "")] if s else []
        start = max(str(h["from"]), X.TERMS[0][0]).ljust(10, "0").replace("-00", "-01")
        i = roster_href(start)
        # the first term whose table holds the office and him (a unit begun later: the PSAC chair before 1957)
        i = next((j for j in range(i, len(X.TERMS)) if X.exists(u, *X.term_span(j)) and X.exists(o, *X.term_span(j))
                  and X.in_term(h, *X.term_span(j))), None)
        if i is None:
            return ext, []
        rid = X.rid_for()(i, u["unit"], o["id"])
        return ext, [ptr(f"{SITE}executive.html#{rid}", f"Exec. {X.TERMS[i][0][:4]}")]

    def when(h, host=None):
        f, t = h["from"], h.get("to")
        if host and str(f) == str(host["from"]) and str(t) == str(host.get("to")):
            return ""
        a_ = (f"in office by {fmt(f)}" if h.get("_seen") else f"from {fmt(f)}") if not host or str(f) != str(host["from"]) else ""
        b_ = (f"last listed {fmt(t)}" if h.get("_last") else f"to {fmt(t)}") if t and (not host or str(t) != str(host.get("to"))) else ""
        if h.get("_seen") and h.get("_last") and t and str(f) == str(t):
            return f"listed {fmt(f)}"
        return ("; " if b_.startswith("last") and a_ else " ").join(x for x in (a_, b_) if x)

    xo = [(u, o, h) for u, o, h in held if o.get("appt") == "XO"]
    hosts = [(u, o, h) for u, o, h in held if o.get("appt") != "XO"]
    out = []
    for u, o, h in sorted(hosts, key=lambda x: str(x[2]["from"])):
        title = h.get("title") or X.title_at(o, h["from"])
        pairs = [(k, h[k]) for k in ("nominated", "confirmed") if h.get(k)]
        if h.get("confirmed"):
            pairs[-1] = ("confirmed", h["confirmed"], V.confirmed_suffix(h, o.get("_key")))
        if h.get("recess"):
            pairs.insert(0, ("recess appointment", h["recess"]))
        pairs += V.later_pairs(h, o.get("_key"))
        extra = "; " + X.dates_run(pairs) if pairs else ""
        out_ = " " + to_html(h["out"]).rstrip(".") + "." if h.get("out") else ""
        shown, prefix = shown_title(u, o, h)
        acting = "Acting " if prefix and h.get("acting") and not shown.startswith("Acting") else ""
        t = f"{acting}{esc(shown)} {when(h)}{extra}.{out_}"
        ext, intl = cites(u, o, h)
        ds = {str(h[k]) for k in ("from", "to", "nominated", "confirmed", "appointed") if h.get(k)}
        out.append(sent(h["from"], t, ext, intl, para=not h.get("acting"), kind="office", dates=ds))
        # the ex officio offices held by virtue of this one, with their own dates where they differ
        for xu, xo_, xh in sorted(xo, key=lambda x: str(x[2]["from"])):
            if (xh.get("title") or "") == title or (xh.get("title") and xh["title"] in title):
                w = when(xh, h)
                ext, intl = cites(xu, xo_, xh)
                t = f"{esc(shown_title(xu, xo_, xh)[0])}, ex officio{', ' + w if w else ''}."
                out.append(sent(h["from"], t, ext, intl, kind="xo"))
                xh["_placed"] = True
    for xu, xo_, xh in xo:
        if not xh.pop("_placed", False):
            ext, intl = cites(xu, xo_, xh)
            out.append(sent(xh["from"], f"{esc(shown_title(xu, xo_, xh)[0])}, ex officio, {when(xh)}.", ext, intl,
                            kind="office"))
    return out


def vote_sentences(names):
    """The Senate's roll calls on a nomination to a post the roster does not hold (a judge; an ambassador who did
    not serve), by sources/vote-matches.yaml: "Confirmed Associate Justice of the Supreme Court, Aug. 30, 1967
    (69–11)." Each its own sentence block, cited to Voteview."""
    from . import votes as V
    return [sent(d, t, [src], para=True, kind="office", dates={d}) for n in sorted(names) for d, t, src in
            V.person_sentences(n)]


POCOM_URL = "https://history.state.gov/departmenthistory/people/"
POCOM_END = {"Left post on": "Left post.", "Left post on or soon after": "Left post.", "Presented recall on":
             "Presented recall.", "Died at post on": "Died at post.", "Relinquished charge": "Relinquished charge.",
             "Superseded": "Superseded."}
WINDOW = ("1953-01-20", "1974-08-31")


def pocom_sentences(p, has_bd):
    """From POCOM (sources/pocom.json, tools/lives/make_pocom.py): the years of birth and death where the Directory
    gives none; the career type and home State; and the posts the Executive roster does not hold, those ended
    before Jan. 20, 1953, or begun after Aug. 31, 1974."""
    from .congress import STATE
    d = cached("pocom", lambda: json.load(open(os.path.join(store.ROOT, "sources", "pocom.json"), encoding="utf-8"))
               if os.path.exists(os.path.join(store.ROOT, "sources", "pocom.json")) else {})
    pid = (d.get("match") or {}).get(key_of(p["name"]))
    r = (d.get("persons") or {}).get(pid) if pid else None
    if not r:
        return []
    cite = [a(POCOM_URL + pid, "POCOM")]
    out = []
    states = [{"DC": "the District of Columbia"}.get(x.upper()) or STATE.get(x.upper(), x.upper())
              for x in r.get("states") or []]
    home = ", of " + (" and ".join(states) if len(states) < 3 else ", ".join(states[:-1]) + ", and " + states[-1]) \
        if states else ""
    first = (r.get("posts") or [[None, "", ""]])[0]
    k0 = r.get("birth") or (first[2] or first[1] or "")[:4]
    if r.get("birth") and not has_bd:
        out.append(sent(r["birth"], f"Born {r['birth']}.", cite, kind="pocom"))
    if r.get("career") or home:
        t = (r.get("career") or "") + home if r.get("career") else home[2:].capitalize()
        out.append(sent(k0, f"{t}.", cite, kind="pocom"))
    note = (d.get("check") or {}).get(key_of(p["name"]))
    if note:                             # a match made by hand, to verify
        out.append(sent(k0, f"Check: {esc(note.rstrip('.'))}.", cite, kind="pocom"))
    for label, ap, began, ended, end_note, note in r.get("posts") or []:
        b = began or ap
        if b and b <= WINDOW[1] and (ended or "9999") >= WINDOW[0]:
            continue                     # the roster holds it
        label = re.sub(r"\s+", " ", label)
        if not re.search(r"State|Ambassador|Representative|Minister|Chargé|Envoy|Agent|Administrator|Director of the|"
                         r"Trade|Chief of Mission|Principal Officer", label):
            label += ", Department of State"   # POCOM's principal officers of the Department: 'Counselor'
        if began:
            t = f"{esc(label)} from {fmt(began)}" + (f" to {fmt(ended)}" if ended else "")
            t += (f"; commissioned {fmt(ap)}" if ap and ap != began else "") + "."
        elif ap:
            t = f"Commissioned {esc(label)}, {fmt(ap)}."
        else:
            continue
        if POCOM_END.get(end_note):
            t += " " + POCOM_END[end_note]
        elif end_note and not end_note.endswith(" on"):
            t += " " + esc(end_note.rstrip(".")) + "."
        if note:
            t += " " + esc(re.sub(r"\s+", " ", note).rstrip(".")) + "."
        out.append(sent(b, t, cite, para=True, kind="office", dates={x for x in (ap, began, ended) if x}))
    if r.get("death") and not has_bd:
        out.append(sent(f"{r['death']}-99", f"Died {r['death']}.", cite, kind="pocom"))
    return out


def roster_pointers(sur, given, names=None):
    """[(day, Congress, pointer)] for each Congress at whose opening the person held a seat."""
    from .congress import ordinal

    def make():
        idx = {}
        for f in sorted(os.listdir(os.path.join(store.ROOT, "congress"))):
            m = re.match(r"(\d\d)\.yaml$", f)
            if not m:
                continue
            d = store.load_yaml(os.path.join(store.ROOT, "congress", f)) or {}
            for ch, rows in (("s", d.get("senate") or []), ("h", d.get("house") or [])):
                for r in rows:
                    if r.get("name"):
                        idx.setdefault(fold(split_name(r["name"])[0]), []).append((int(m.group(1)), d, ch, r))
        return idx
    out = []
    for c, d, ch, r in cached("congress", make).get(fold(sur), []):
        if True:
            if True:
                rs, rg = split_name(r.get("name") or ",")
                if r.get("name") and (r["name"] in names if names else same_person(rs, rg, sur, given)):
                    seat = r.get("cl") if ch == "s" else r.get("d", 0)
                    out.append((str(d.get("opened")), c, ch, r["st"],
                                ptr(f"{SITE}congress.html#cg{c}-{ch}-{r['st']}-{seat}", f"{ordinal(c)} Cong."), seat))
    return out





def last_word(n):
    """The surname of a name as the returns print it: 'Harry F. Byrd Jr.' -> 'Byrd'."""
    w = [x for x in re.sub(r",", " ", n).split() if not re.fullmatch(r"(Jr|Sr|II|III|IV)\.?", x)]
    return w[-1] if w else n


def returns_given(n):
    """The given names of a name as the returns print it: 'Harry F. Byrd Jr.' -> 'Harry F.'."""
    ws = [w for w in re.sub(r",", " ", n).split() if not re.fullmatch(r"(Jr|Sr|II|III|IV)\.?", w)]
    return " ".join(ws[:-1])


def letters(s):
    """The letters alone, folded: 'St. Germain' and 'St Germain', 'du Pont' and 'DuPont' agree."""
    return re.sub(r"[^a-z]", "", fold(s))


def returns_split(n, sur):
    """(given names, suffix) of a name as the returns print it, where its surname is sur ('William Van Pelt',
    'Pierre S. DuPont IV', 'Fernand St Germain'); None where it is not."""
    m = re.search(r",? (Jr|Sr|II|III|IV)\.?$", n or "")
    ws = (n[:m.start()] if m else (n or "")).replace(",", " ").split()
    for k in (1, 2, 3):
        if len(ws) > k and letters(" ".join(ws[-k:])) == letters(sur):
            return " ".join(ws[:-k]), (m.group(1) if m else "")
    return None


def returns_suffix(n):
    """'Harry F. Byrd Jr.' -> 'Jr'; '' where none, or Sr."""
    m = re.search(r",? (Jr|II|III|IV)\.?$", n)
    return m.group(1) if m else ""


def roster_given():
    """{the roster's name: its full given names} ('Beall, James G.': 'James Glenn'), 87th to 93rd."""
    def make():
        idx = {}
        for f in sorted(os.listdir(os.path.join(store.ROOT, "congress"))):
            if re.match(r"\d\d\.yaml$", f):
                d = store.load_yaml(os.path.join(store.ROOT, "congress", f)) or {}
                for r in (d.get("senate") or []) + (d.get("house") or []):
                    if r.get("name") and r.get("given"):
                        idx.setdefault(r["name"], r["given"])
        return idx
    return cached("roster-given", make)


def seat_holders():
    """{(Congress, chamber, State, district or class): [the roster's names]} at each opening, 87th to 93rd (an
    at-large seat, 0, holds several)."""
    def make():
        idx = {}
        for f in sorted(os.listdir(os.path.join(store.ROOT, "congress"))):
            m = re.match(r"(\d\d)\.yaml$", f)
            if m:
                d = store.load_yaml(os.path.join(store.ROOT, "congress", f)) or {}
                for ch, rows in (("s", d.get("senate") or []), ("h", d.get("house") or [])):
                    for r in rows:
                        if r.get("name"):
                            idx.setdefault((int(m.group(1)), ch, r["st"], r.get("cl") if ch == "s" else r.get("d", 0)),
                                           []).append(r["name"])
        return idx
    return cached("seat-holders", make)


DATE = r"(January|February|March|April|May|June|July|August|September|October|November|December) (\d{1,2}),? (\d{4})"


ORD_UNITS = {"first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6, "seventh": 7, "eighth": 8,
             "ninth": 9, "tenth": 10, "eleventh": 11, "twelfth": 12, "thirteenth": 13, "fourteenth": 14,
             "fifteenth": 15, "sixteenth": 16, "seventeenth": 17, "eighteenth": 18, "nineteenth": 19}
ORD_TENS = {"twentieth": 20, "thirtieth": 30, "fortieth": 40, "fiftieth": 50, "sixtieth": 60, "seventieth": 70,
            "eightieth": 80, "ninetieth": 90, "hundredth": 100}
TENS = {"twenty": 20, "thirty": 30, "forty": 40, "fifty": 50, "sixty": 60, "seventy": 70, "eighty": 80, "ninety": 90}
UNITS = {"one": 1, "two": 2, "three": 3, "four": 4, "five": 5, "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
         "eleven": 11, "twelve": 12, "thirteen": 13, "fourteen": 14, "fifteen": 15, "sixteen": 16, "seventeen": 17,
         "eighteen": 18, "nineteen": 19}
ORD_RX = r"\b(?:One Hundred(?:th)? )?[A-Z][a-z]+(?:-[a-z]+)?"


def ordinal_number(w):
    """'Sixty-third' 63, 'One Hundred First' 101, 'One Hundredth' 100; None for anything else."""
    w = w.lower().strip()
    n = 0
    if w.startswith("one hundredth"):
        return 100
    if w.startswith("one hundred "):
        n, w = 100, w[len("one hundred "):]
    if "-" in w:
        t, u = w.split("-", 1)
        return n + TENS[t] + ORD_UNITS[u] if t in TENS and u in ORD_UNITS else None
    v = ORD_UNITS.get(w) or ORD_TENS.get(w)
    return n + v if v else None


def cardinal_number(w):
    """'twenty-four' 24, 'two' 2; None for anything else."""
    w = w.lower()
    if "-" in w:
        t, u = w.split("-", 1)
        return TENS[t] + UNITS[u] if t in TENS and u in UNITS else None
    return UNITS.get(w) or TENS.get(w)


def bd_wins(text):
    """{(chamber, Congress)}: the Congresses the Directory says the member was elected to: 'elected ... to the
    Sixty-third and to the twenty-four succeeding Congresses', 'reelected to the six succeeding Congresses', 'elected
    to the United States Senate in 1952; reelected in 1958' (a Senate year is the race that chose the next Congress).
    Clauses of unsuccessful candidacies aside; a clause without 'Senate' keeps the chamber of the one before."""
    out, ch, last = set(), "h", None
    for cl in text.split(";"):
        if re.search(r"unsuccessful|not a candidate|candidate for", cl) or not re.search(r"\b(?:re)?elected\b", cl):
            continue
        if "Senate" in cl:
            ch = "s"
        elif "Congress" in cl:
            ch = "h"
        if re.search(r"\bSpeaker\b|\bchair", cl):
            continue
        nums = [n for n in (ordinal_number(m) for m in re.findall(ORD_RX, cl)) if n]
        if "Congress" in cl and nums:
            for n in nums:
                out.add((ch, n))
            last = max(nums)
        m = re.search(r"\bto the (?:([a-z]+(?:-[a-z]+)?) )?succeeding Congress", cl)
        if m and last:
            k = cardinal_number(m.group(1)) if m.group(1) else 1
            if k:
                for n in range(last + 1, last + k + 1):
                    out.add((ch, n))
                last += k
        head = re.split(r"\bserved\b|\bwhen\b", cl, 1)[0]
        if ch == "s" and not ("Congress" in cl and nums) and ("Senate" in cl or re.match(r"\s*re-?elected in", cl)) \
                and not re.search(r"\bPresident\b|\bGovernor\b", head):
            bare = re.sub(DATE, "", head)
            for y in re.findall(r"\b(?:in|and|again in)\s+(19\d\d|20\d\d)\b|,\s*(19\d\d|20\d\d)\b", bare):
                y = int(y[0] or y[1])
                out.add(("s", (y - 1788) // 2 + 1))
    return out


def bd_service():
    """{surname: [(entry, given names, {(chamber, State)}, [(from, to)])]}: whom the Directory seats from which State,
    and when, for the entries of the period. The chambers and States from the entry's head ('a Representative and a
    Senator from Massachusetts'); the spans from each clause that gives service from one full date to another or to
    'present' ('served from January 3, 1953 to December 22, 1960'; '(January 3, 1965-present)'); 'unsuccessful
    candidate' clauses aside. A span without its closing date is left out (the Directory's 'January 3,)')."""
    from .congress import STATE
    states = sorted(((v, k) for k, v in STATE.items()), key=lambda x: -len(x[0]))

    def make():
        idx = {}
        for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            for e in letter_json("bd", letter):
                m = re.match(r"([^,(]+), ([^(,]+)", e["name"])
                if not m:
                    continue
                yrs = [int(y) for y in re.findall(r"\b(1[789]\d\d|20\d\d)\b", e["text"])]
                if not yrs or max(yrs) < 1953:
                    continue
                head = re.split(r";\s*born\b", re.sub(r"\([^)]*\)", "", e["text"]), 1)[0]
                seats = set()
                for kind, kind2, rest in re.findall(r"\b(Representative|Senator|Delegate)(?: and a (Representative|Senator))? from "
                                                    r"([A-Z][^;]*)", head):
                    st = next((k for v, k in states if rest.startswith(v)), None)
                    for k_ in (kind, kind2):
                        if k_ and st:
                            seats.add(("s" if k_ == "Senator" else "h", st))
                spans = []
                for cl in e["text"].split(";"):
                    if re.search(r"unsuccessful|candidate", cl) or not re.search(r"served from|Congress|\(", cl):
                        continue
                    ds = [f"{y}-{FULL[mo]:02d}-{int(d):02d}" for mo, d, y in re.findall(DATE, cl)]
                    if "present" in cl and ds:
                        spans.append((ds[0], "9999"))
                    elif len(ds) >= 2:
                        spans.append((ds[0], ds[-1]))
                wins = bd_wins(e["text"])
                if seats and (spans or wins):
                    idx.setdefault(fold(m.group(1).strip()), []).append((e, m.group(2).strip(), seats, spans, wins))
        return idx
    return cached("bd-service", make)


def bd_winner(sur, n, ch, st, opened):
    """The Directory's member who won the race: the one entry of the surname whose given names agree with the
    returns' ('Lester Johnson': Lester Roland Johnson), who sat for the State in the chamber, and whose service
    spans the opening of the Congress the race chose. None where no entry or more than one answers."""
    cg = returns_given(n)

    def agree(g):                        # or by the middle name he went by ('Hale Boggs': Thomas Hale)
        A, B = gtoks(cg), gtoks(g)
        return same_person(sur, g, sur, cg) or (len(A) == 1 and any(A[0] == b or nick(A[0], b) for b in B[1:]))
    hits = {e["name"]: e for e, g, seats, spans, wins in bd_service().get(fold(sur), [])
            if (ch, st) in seats and agree(g)
            and ((ch, congress_of(opened)) in wins or any(f <= opened < t for f, t in spans))}
    return next(iter(hits.values())) if len(hits) == 1 else None   # (an entry printed twice is one)


def bd_names_agree(bd, sur, g):
    """The returns' given names agree with the Directory's full ones ('George B.' is not George Lloyd Murphy), or
    name the middle name he went by ('Hale': Thomas Hale Boggs)."""
    bg = re.sub(r"\([^)]*\)|\[[^]]*\]", " ", re.match(r"[^,]+, ([^(]+)", bd["name"] + " ").group(1))
    bg = re.sub(r",?\s*\b(Jr|Sr|II|III|IV)\b\.?", "", bg).strip(" ,")
    nicks = re.findall(r"\(([A-Z][a-z]+)\)", bd["name"])
    A, B = gtoks(g), gtoks(bg)
    return (same_person(sur, bg, sur, g) or any(same_person(sur, k, sur, g) for k in nicks)
            or (len(A) >= 1 and any(A[0] == b or nick(A[0], b) for b in B[1:])))


def race_key(y, r):
    """A race as the hand files name it: the year, then the readings' key ('1962 h AL 0', '1962 s OR 2 special')."""
    pos = f"-{r['position']}" if r.get("position") else ""
    return f"{y} {r['ch']} {r['st']} {r.get('seat') or 0}{pos}" + (" special" if r.get("special") else "")


def renominations_by():
    """elections/renominations.yaml: {'<race key> | <incumbent>': {party, source}}, the renominations lost by primary
    where a source says so (kept by hand)."""
    def make():
        p = os.path.join(store.ROOT, "elections", "renominations.yaml")
        return {re.sub(r"\s*\|\s*", " | ", k): v for k, v in ((store.load_yaml(p) or {}).items() if os.path.exists(p) else [])}
    return cached("renominations", make)


def primaries():
    """elections/primaries.yaml: {race key: {page, footnote, rounds: [{label, cands: [[name, party, votes, share]]}]}},
    CQ's primary returns (kept by hand)."""
    def make():
        p = os.path.join(store.ROOT, "elections", "primaries.yaml")
        return (store.load_yaml(p) or {}) if os.path.exists(p) else {}
    return cached("primaries", make)


def same_candidate(a_, b_):
    """Two names in one race are one candidate: the surnames agree, and the first initials (suffixes aside: CQ prints
    'Harry F. Byrd Sr.', the returns 'Harry F. Byrd')."""
    ga, gb = returns_given(a_), returns_given(b_)
    return letters(last_word(a_)) == letters(last_word(b_)) and (not ga or not gb or fold(ga)[:1] == fold(gb)[:1])


def primary_rounds(key, name):
    """The rounds of the race's primaries (elections/primaries.yaml) that name the candidate: [(label, rows, me)]."""
    p = primaries().get(key) or {}
    out = []
    for rd in p.get("rounds") or []:
        me = next((c for c in rd["cands"] if same_candidate(c[0], name)), None)
        if me:
            out.append((rd["label"], rd["cands"], me))
    return out


def primary_cells(key, name):
    """The record's cells for the primary rounds that name the candidate, each under its label, the person in bold;
    then the label of the November vote (a lost renomination drops it, and the November vote). [] where none."""
    rs = primary_rounds(key, name)
    if not rs:
        return []
    lab = lambda s: f'<span class="lvpl">{esc(s)}</span>'
    cells = []
    for label, rows, me in rs:
        cells.append(lab(label))
        cells += [cand(c[0], c[1], (f"{c[2]:,}" if c[2] else "") + (f" ({c[3]:.1f}%)" if c[3] is not None else ""), c is me)
                  for c in rows]
    return cells + [lab("General election")]


def primary_cite(key):
    """The race's source: `cite` where the race gives one (America Votes 7's House primaries), else CQ's *Guide* by page."""
    p = primaries().get(key)
    if not p:
        return ""
    return p.get("cite") or f"CQ Guide 6th (2010) {p['page']}"


def race_matches():
    """sources/race-matches.yaml: {person: {refuse: {race: why}, confirm: {race: why}}}, kept by hand."""
    def make():
        p = os.path.join(store.ROOT, "sources", "race-matches.yaml")
        return (store.load_yaml(p) or {}) if os.path.exists(p) else {}
    return cached("race-matches", make)


def congress_of(day):
    """The Congress sitting on a day ('1961-01-03' the 87th): the one whose first year is the odd year at or before
    it; Jan. 1 and 2 of an odd year still the one before."""
    y = int(day[:4]) - (1 if day[5:] < "01-03" else 0)
    return (y - 1789) // 2 + 1


def problems(series):
    """sources/race-matches.yaml: each person a name the series holds; each race a key the returns hold, with a
    candidate of his surname; none both refused and confirmed. The register too (register_problems)."""
    yield from register_problems(series)
    from .elections import load
    where = "sources/race-matches.yaml"
    names = {n for p in cached("people", lambda: people(series)) for n in p["names"]}
    ap = os.path.join(store.ROOT, "sources", "people-apart.yaml")
    for x in ((store.load_yaml(ap) or []) if os.path.exists(ap) else []):
        for n in x.get("names") or []:
            if n not in names:
                yield "sources/people-apart.yaml", f"{n}: no source writes this name"
    keys = {}
    for y, d in sorted(load().items()):
        for r in (d or {}).get("races") or []:
            keys.setdefault(race_key(str(y), r), set()).update(fold(last_word(c["n"])) for c in r.get("cands") or []
                                                                if c.get("n"))
    for k, p in primaries().items():           # elections/primaries.yaml: a race the returns hold
        if k not in keys:
            yield "elections/primaries.yaml", f"{k}: no such race"
        for rd in (p or {}).get("rounds") or []:
            for c in rd.get("cands") or []:
                if len(c) != 4 or (c[2] is not None and not isinstance(c[2], int)):
                    yield "elections/primaries.yaml", f"{k}, {rd.get('label')}: {c}: [name, party, votes, share]"
    pkeys = {key_of(p["name"]) for p in everyone(series)} | set(_CACHE.get("frus-alias", {}))
    for k, es in calendar_tagged(series).items():  # the calendar's hidden name tags: each a person's entry
        if k not in pkeys:
            for e in es:
                yield "lists/cal", f"{e['id']}: tag name:{k} names no person (the key of a name entry: name:mcnamara-robert-s)"
    # sources/frus-joins.yaml: each key a person FRUS's lists give, or one the series holds
    fj = "sources/frus-joins.yaml"
    pp = os.path.join(store.ROOT, "sources", "frus-names", "persons.json")
    listed = set(json.load(open(pp, encoding="utf-8"))) if os.path.exists(pp) else set()
    held = {key_of(p["name"]) for p in cached("people", lambda: people(series))}
    hand = frus_joins_file()
    if set(hand) - {"join", "apart"}:
        yield fj, "only join: and apart: lists"
    for part in ("join", "apart"):
        for j in hand.get(part) or []:
            ks = j.get("keys") if isinstance(j, dict) else None
            if not isinstance(ks, list) or len(ks) < 2 or (part == "apart" and len(ks) != 2):
                yield fj, f"{part}: {j}: keys: a list of {'two' if part == 'apart' else 'two or more'} keys"
                continue
            if not j.get("why"):
                yield fj, f"{part}: {ks[0]}: no why:"
            for k in ks:
                if k not in listed and k not in held:
                    yield fj, f"{part}: {k}: names no one (a key of sources/frus-names/persons.json or of a name entry)"
            if part == "join" and len([k for k in ks if k in held]) > 1:
                yield fj, f"join: {ks[0]}: two persons the series holds"
    for n, v in race_matches().items():
        if n not in names:
            yield where, f"{n}: no person of that name"
            continue
        if not isinstance(v, dict) or set(v) - {"refuse", "confirm"}:
            yield where, f"{n}: only refuse: and confirm: maps"
            continue
        for k in set(v.get("refuse") or {}) & set(v.get("confirm") or {}):
            yield where, f"{n}: {k} both refused and confirmed"
        for k in list(v.get("refuse") or {}) + list(v.get("confirm") or {}):
            if k not in keys:
                yield where, f"{n}: no race {k}"
            elif fold(split_name(n)[0]) not in keys[k]:
                yield where, f"{n}: no candidate of the name in {k}"


def opening(cong):
    """The day the Congress first met: the roster's 'opened', else Jan. 3 of its first year."""
    p = os.path.join(store.ROOT, "congress", f"{cong}.yaml")
    if os.path.exists(p):
        d = cached(f"congress-{cong}", lambda: store.load_yaml(p) or {})
        if d.get("opened"):
            return str(d["opened"])
    return f"{1789 + 2 * (cong - 1)}-01-03"


def election_sentences(sur, given, sfx="", strict=False, givens=(), held=(), seated=(), names=(), bd=None, last=None):
    """The person's races, from elections/. A candidate's suffix as Wikipedia writes it ('Harry F. Byrd Jr.') agrees
    with the person's; one without a suffix is taken only where no namesake has an entry (strict: the person is the
    son, and the father, written bare, has his own).

    A race the name gives is refused only on certain grounds (refused, below) or by hand (sources/race-matches.yaml);
    one nothing confirms (confirmed, below) is shown with a Check. bd: the person's Directory entry; last: the last
    day the series shows him alive."""
    from .elections import rid as erid
    from .congress import STATE, BLUEBOOK
    out = []
    first = fold(given.split()[0]) if given else ""
    died = death_day(bd)
    hand = {}
    for n in names or ():
        for k, v in (race_matches().get(n) or {}).items():
            hand.setdefault(k, {}).update(v or {})

    gs_ = [g for g in givens if g] or [given]
    nicks_ = {fold(x) for n in names or () for x in re.findall(r"\(([A-Z][a-z]+)\)", n)}   # the rosters' "(Dan)"
    further = {t for g in gs_ for t in gtoks(g)[1:] if len(t) > 1}
    # the name he went by after an initial, as the series writes him ('Sanders, H. Barefoot', 'Beall, J. Glenn')
    goes_by = {gtoks(n_)[1] for n_ in [split_name(x)[1] for x in names or ()] + [given]
               if len(gtoks(n_)) > 1 and len(gtoks(n_)[0]) == 1 and len(gtoks(n_)[1]) > 1}

    def mine(n):
        """The returns' name is the person's by its surname and first given name: the first name, or a short form
        of it ('Dick Clark' for Richard C. (Dick) Clark), or the rosters' own short form ('Dan Daniel': Wilbur C.
        (Dan)); an initial with more names after it ('H. Carl Andersen', 'O. C. Fisher'); or a further given name he
        went by, where the series writes him by it ('Barefoot Sanders': H. Barefoot); or the first initial and a
        further given name spelled out, where his full given names (the rosters', or as written) spell it ('H. Carl
        Andersen': Herman Carl; 'J. Glenn Beall'). Initials alone ('J. C. Carter' is not Jimmy Carter) and a
        further name alone ('Andrew Young' is not John A. Young; 'Dale Alford') are left to the seat (below).
        The rest agree below (mine_race)."""
        sp = returns_split(n, sur) if n else None
        if not sp or not gtoks(sp[0]):
            return False
        g, cs = sp
        t = gtoks(g)
        w0 = t[0]
        if not (w0 == first or nick(w0, first) or w0 in nicks_ or w0 in goes_by
                or (len(w0) == 1 and first.startswith(w0) and len(t) > 1 and t[1] in further)):
            return False
        cs = "" if cs == "Sr" else cs
        return (cs == sfx or {cs, sfx} == {"Jr", "II"}) if cs else not strict

    def given_agrees(cg):
        """The returns' given names agree with one of the person's: as same_person; or the rosters' short form
        ('Dan'); or a further given name and what follows it ('Dale' in Thomas Dale, 'Melvin' in Charles Melvin)."""
        t = gtoks(cg)
        if not t:
            return False
        if any(same_person(sur, g, sur, cg) for g in gs_) or (t[0] in nicks_ and len(t) == 1):
            return True
        for g in gs_:
            G = gtoks(g)
            for k in range(1, len(G)):
                if G[k] == t[0] and len(G[k]) > 1:
                    rest = iter(x[0] for x in G[k + 1:])
                    if all(x[0] in rest for x in t[1:]):
                        return True
        return False

    def mine_race(c):
        """A candidate in a race for Congress is the person by name: the name (above), and the further given names
        agree where both give one ('John F.' is not Illinois's John A. Kennedy)."""
        n = c.get("n")
        return mine(n) and given_agrees(returns_split(n, sur)[0])

    def agrees(g):
        return any(same_person(sur, x, sur, g) for x in ([x for x in givens if x] or [given]))

    def refused(r, y, day, me, by_seat=False):
        """Certain grounds that the candidate is another man:
        - the race is after the person's death (Howard H. Baker, d. Jan. 7, 1964: the son's race);
        - the roster seats another man of the name from it, or seated him as its incumbent (Texas's Charles Wilson,
          not Eisenhower's Secretary of Defense);
        - the Directory's member who won it is another man: the person has his own entry, or the member's given
          names disagree with his (Lester Roland Johnson, not Lester D.), or the member died before the series last
          shows the person alive (Senator William Langer, d. 1959, not the historian);
        - he won while holding an executive office on the day the Congress met (Art. I, sec. 6, cl. 2: no person
          holding any office under the United States shall be a member of either House during his continuance in
          office).
        A race the roster's seat gives him (by_seat) is refused only by his death or an executive office."""
        cong = (int(y) - 1788) // 2 + 1
        if died and day > died:
            return "after his death"
        if by_seat:
            return "in executive office when the Congress met" if me.get("w") and any(
                f <= opening(cong) <= t for f, t in held) else None
        if bd and not bd_names_agree(bd, sur, returns_split(me["n"], sur)[0]):
            return "the Directory's given names disagree"
        inc = any(i.get("n") == me.get("n") for i in r.get("inc") or [])
        for k, cond in (((cong, r["ch"], r["st"], r.get("seat") or 0), me.get("w")),
                        ((cong - 1, r["ch"], r["st"], r.get("seat") or 0), inc)):
            for h in seat_holders().get(k) or []:
                hs, hg = split_name(h)
                sp = returns_split(me["n"], hs)
                if cond and h not in names and sp and any(same_person(hs, g_, hs, sp[0])
                                                          for g_ in (hg, roster_given().get(h) or hg)) \
                        and returns_suffix(me["n"]) in ("", suffix(h).replace("Sr", "")):
                    # (a 'Jr.' in the returns the holder lacks is the son: Harry F. Byrd Jr. in his father's seat,
                    # 1966; the returns may drop a holder's 'Jr.', never add one)
                    return f"the roster seats {h}"
        if me.get("w"):
            w = bd_winner(sur, me["n"], r["ch"], r["st"], opening(cong))
            if w and not (bd and w["name"] == bd["name"]):
                wg = re.match(r"[^,]+, ([^(,]+)", w["name"]).group(1).strip()
                if bd or not agrees(wg) or (death_day(w) and last and death_day(w) < last):
                    return f"the Directory's member is {w['name']}"
            if any(f <= opening(cong) <= t for f, t in held):
                return "in executive office when the Congress met"
        return None

    def confirmed(r, y, me):
        """The race is the person's on other evidence than the name: the roster seats him from it or seated him as
        its incumbent; the Directory's member who won it is his entry; his entry names a candidacy that year."""
        cong = (int(y) - 1788) // 2 + 1
        seat = r.get("seat") or 0
        inc = any(i.get("n") == me.get("n") for i in r.get("inc") or [])
        if (me.get("w") and set(seat_holders().get((cong, r["ch"], r["st"], seat)) or []) & set(names or ())) or \
                (inc and set(seat_holders().get((cong - 1, r["ch"], r["st"], seat)) or []) & set(names or ())):
            return True
        if bd and me.get("w"):
            w = bd_winner(sur, me["n"], r["ch"], r["st"], opening(cong))
            if w and w["name"] == bd["name"]:
                return True
        return bool(bd) and any(y in cl and "candidate" in cl for cl in bd["text"].split(";"))

    def rostered():
        return cached("rostered", lambda: {k[0] for k in seat_holders()})

    def by_year():
        return cached("elections-by-year", lambda: dict(cached("elections", make)))

    def make():                          # the elections module's copy: the build has read them once already
        from .elections import load
        return [(str(y), d or {}) for y, d in sorted(load().items()) if y != 1956]

    def cand_index():
        """surname -> {year: [the races (by index) with a candidate of that surname]}; -1 the presidential race."""
        idx = {}
        for y, d in cached("elections", make):
            for i, r in enumerate(d.get("races") or []):
                for c in (r.get("cands") or []) + (r.get("inc") or []):
                    if c.get("n"):
                        rs = idx.setdefault(letters(last_word(c["n"])), {}).setdefault(y, [])
                        if i not in rs:
                            rs.append(i)
            for c in (d.get("president") or {}).get("cands") or []:
                if c.get("n"):
                    idx.setdefault(letters(last_word(c["n"])), {}).setdefault(y, []).append(-1)
            from . import elections as E
            pf = E.facts().get("president") or {}
            vn = list(((pf.get("vice") or {}).get(int(y)) or {}).values())
            vn += [n for split in ((pf.get("vice_cast") or {}).get(int(y)) or {}).values() for n in split]
            for n in vn:                 # the running mates
                idx.setdefault(letters(last_word(n)), {}).setdefault(y, []).append(-1)
        return idx
    def renominations(r, y, d, cong, url):
        """The incumbent who lost renomination: not among the November candidates, named in the race's fates (Wikipedia's
        race tables). He is the person where the roster seated him from the State at the last opening (a redistricting
        contest moves him); else by name, with a Check. The fate as written ('Lost renomination in a redistricting
        contest'); whether by primary or convention the fate does not say."""
        res_ = []
        if not any("renomination" in (i.get("result") or "").lower() for i in r.get("inc") or []):
            return res_
        sat = {n_ for (c_, ch_, st_, s_), ns in seat_holders().items() if (c_, ch_, st_) == (cong - 1, r["ch"], r["st"])
               for n_ in ns} & set(names)
        for i in r.get("inc") or []:
            fate = i.get("result") or ""
            if "renomination" not in fate.lower() or not returns_split(i.get("n") or "", sur):
                continue
            if any(c.get("n") == i.get("n") for c in r.get("cands") or []):
                continue                         # he ran in November all the same: the race's own row says how
            if not (sat or mine_race(i)) or (died and d["date"] > died):
                continue
            key = race_key(y, r)
            if key in hand.get("refuse", {}):
                continue
            check = not (sat or key in hand.get("confirm", {}))
            what = re.sub(r"^Incumbent\s+", "", fate.split(". ")[0].split(";")[0]).strip().rstrip(".")
            what = what[:1].upper() + what[1:]
            by = renominations_by().get(f"{key} | {i.get('n')}")   # by primary, where a source says so
            rounds = primary_rounds(key, i.get("n") or "")
            if by and what == "Lost renomination":
                what += f" in the {by['party']} " + ("runoff" if rounds and "runoff" in rounds[-1][0].lower() else "primary")
            figs = ""
            if rounds:                           # the round he lost, as CQ prints it
                _, rows_, me_ = rounds[-1]
                others_ = "; ".join(f"{esc(c[0])} ({c[1]}) {c[2]:,}" for c in rows_ if c is not me_ and c[2])
                figs = (f": {me_[2]:,} votes ({me_[3]:.1f} percent)" if me_[2] else "") + (f"; {others_}" if others_ else "")
            where = STATE.get(r["st"], r["st"])
            seat_ = "Senate, " + where if r["ch"] == "s" else f"House, {r['st']}-{r['seat'] or 'AL'}"
            wiki = f"https://en.wikipedia.org/wiki/{y}_United_States_{'Senate' if r['ch'] == 's' else 'House_of_Representatives'}_elections"
            src = a(wiki, f"Wikipedia, {y} {'Senate' if r['ch'] == 's' else 'House'} elections")
            if by and by.get("source", "").startswith("Wikipedia: "):
                art = by["source"][len("Wikipedia: "):]
                src += "; " + a("https://en.wikipedia.org/wiki/" + art.replace(" ", "_"), f"Wikipedia, {esc(art)}")
            cs = r.get("cands") or []
            tot = sum(c.get("v") or 0 for c in cs) + (r.get("scat") or 0)
            if rounds:
                src += "; " + primary_cite(key)
            res_.append(sent(d["date"], f"{what}: {seat_}, {y}{figs}.", [src],
                             [ptr(f"{SITE}congress.html#{erid(y, r)}", f"Election {y}")], para=True, kind="election",
                             dates={d["date"]}))
            res_[-1]["row"] = {
                "cong": cong, "ch": r["ch"], "st": r["st"], "date": d["date"],
                "election": ptr(f"{SITE}congress.html#{erid(y, r)}", fmt(d["date"])),
                "seat": f"Senate, {BLUEBOOK.get(r['st'], r['st'])}" if r["ch"] == "s" else
                        f"{BLUEBOOK.get(r['st'], r['st'])}-{r['seat'] or 'AL'}",
                "result": what,
                # the nominees who ran in November
                "cands": [cand(c["n"], c.get("p"), (f"{c['v']:,}" + (f" ({pct(c['v'], tot)})" if tot else "")) if c.get("v")
                               else "") for c in sorted(cs, key=lambda c: -(c.get("v") or 0))],
                "cnames": [c["n"] for c in sorted(cs, key=lambda c: -(c.get("v") or 0))],
                "src": src + ("; Check: matched by name only" if check else ""),
                "key": key, "check": check, "n": i.get("n"), "renomination": True,
                "pre": primary_cells(key, i.get("n") or "")[:-1]}
            if res_[-1]["row"]["pre"]:           # the rounds he lost say it all: the November vote left out
                res_[-1]["row"]["cands"], res_[-1]["row"]["cnames"] = [], []
        return res_

    def special_rows():
        """The specials held between general elections (congress/specials.yaml, the States' and CQ's figures laid
        over), by the same rules: the name; the seat (the winner of the surname whom the roster seats from it at
        the next opening)."""
        from . import specials as SP
        res = []
        def index():
            """{letters of a candidate's last word: [(Congress, special, its final rows)]}"""
            loaded, idx = SP.load(), {}
            for c_ in sorted(loaded):
                for x in SP.between(c_, loaded):
                    rows = SP.final(x)
                    for k in {letters(last_word(r_[0])) for r_ in rows}:
                        idx.setdefault(k, []).append((c_, x, rows))
            return idx
        idx = cached("specials-by-name", index)
        found = []
        for k in dict.fromkeys((letters(last_word(sur)), letters(sur))):
            found += [t for t in idx.get(k, []) if t not in found]
        for c_, x, rows in found:
            if True:
                if not any(returns_split(r_[0], sur) for r_ in rows):
                    continue
                me = next((r_ for r_ in rows if mine_race({"n": r_[0]})), None)
                by_seat = False
                nxt = set(seat_holders().get((c_ + 1, x["ch"], x["st"], x["seat"])) or []) & set(names or ())
                hit = [r_ for r_ in rows if r_[4] and nxt and returns_split(r_[0], sur)]
                if len(hit) == 1 and (me is None or me is hit[0]):
                    me, by_seat = hit[0], True
                if not me:
                    continue
                if died and x["date"] > died:
                    continue
                if x["key"] in hand.get("refuse", {}):
                    continue
                check = not (by_seat or x["key"] in hand.get("confirm", {}))
                won = me[4]
                where = STATE.get(x["st"], x["st"])
                seat_ = "Senate" if x["ch"] == "s" else f"House, {x['st']}-{x['seat'] or 'AL'}"
                tot = sum(r_[2] or 0 for r_ in rows)
                votes = (f": {me[2]:,} votes ({100 * me[2] / tot:.1f} percent)" if me[2] and tot else
                         f": {me[3]:.1f} percent" if me[3] is not None else "")
                others = ", ".join(f"{esc(r_[0])} ({r_[1]}) " + (f"{r_[2]:,}" if r_[2] else f"{r_[3]:.1f}%" if r_[3] is not None else "")
                                   for r_ in rows if r_ is not me and r_[0] != "Scattering")
                t = (f"{'Elected' if won else 'Defeated'} {'to' if won else 'for'} the {seat_}"
                     f"{', ' + where if x['ch'] == 's' else ''} in {'the State' + chr(39) + 's first election' if x.get('new') else 'a special election'}, {fmt(x['date'])}{votes}"
                     + (f"; {others}" if others else "") + ".")
                from .congress import ordinal as ord_
                cite = re.sub(r"[*]([^*]+)[*]", r"<i>\1</i>", esc(x.get("source") or ""))
                src = a(x["url"], cite) if x.get("url") and cite else cite
                there = ptr(f"{SITE}congress.html#{SP.rid(x)}", f"Specials, {ord_(c_)} Cong.")
                res.append(sent(x["date"], t, [src] if src else [], [there], para=True, kind="election", dates={x["date"]}))
                res[-1]["row"] = {
                    "cong": c_, "ch": x["ch"], "st": x["st"], "date": x["date"],
                    "election": ptr(f"{SITE}congress.html#{SP.rid(x)}", fmt(x["date"]) + (" (first election)" if x.get("new") else " (special)")),
                    "seat": f"Senate, {BLUEBOOK.get(x['st'], x['st'])}" if x["ch"] == "s" else
                            f"{BLUEBOOK.get(x['st'], x['st'])}-{x['seat'] or 'AL'}",
                    "result": "",
                    "cands": [cand(r_[0], r_[1], (f"{r_[2]:,}" + (f" ({pct(r_[2], tot)})" if tot else "")) if r_[2]
                                   else (f"{r_[3]:.1f}%" if r_[3] is not None else ""), r_ is me) for r_ in rows],
                    "cnames": [None if r_ is me else r_[0] for r_ in rows],
                    "src": (src or "") + ("; Check: matched by name only" if check else ""),
                    "key": x["key"], "check": check, "n": me[0], "special": True}
        return res

    ci = cached("election-races", cand_index)
    years = {}
    for k in dict.fromkeys((letters(last_word(sur)), letters(sur))):      # 'Van Pelt' by 'pelt'; 'du Pont' by 'dupont'
        for y_, rs_ in ci.get(k, {}).items():
            years.setdefault(y_, [])
            years[y_] += [i for i in rs_ if i not in years[y_]]
    for y, d in cached("elections", make):
        if y not in years:
            continue
        url = (d.get("source") or {}).get("url", "")

        def clerk(pg=None):
            return a(url + (f"#page={pg}" if pg else ""), f"Clerk, Election Statistics {y}" + (f", p. {pg}" if pg else ""))
        races = d.get("races") or []
        for r in (races[i] for i in years[y] if i >= 0):
            cs = r.get("cands") or []
            me = next((c for c in cs if mine_race(c)), None)
            cong = (int(y) - 1788) // 2 + 1
            by_seat = False
            if names:
                # the seat: the winner of the surname whom the roster seats from this race at the Congress's opening
                # is the person, whatever the returns make of his given names ('Tip O'Neill', 'Mo Udall', 'Pete
                # McCloskey', 'John D. Dingell Jr.'); so is the incumbent of the surname it seated at the last
                # opening, where his first name agrees (mine) (a widow who succeeded her husband between openings
                # is not him). The seat decides even where the name matched.
                seat = r.get("seat") or 0
                incs = {i.get("n") for i in r.get("inc") or []}
                now = set(seat_holders().get((cong, r["ch"], r["st"], seat)) or []) & set(names)
                later = set()            # the names the race two years on gives as the seat's incumbents
                if cong not in rostered():
                    # a Congress with no roster (the 86th): the next one's, where nothing intervened: the Senator
                    # of the class at its opening; the Representative whom the seat's race two years on names as
                    # incumbent by the same name
                    now = set(seat_holders().get((cong + 1, r["ch"], r["st"], seat)) or []) & set(names)
                    later = {i.get("n") for x in (by_year().get(str(int(y) + 2)) or {}).get("races") or []
                             if x["ch"] == r["ch"] and x["st"] == r["st"] and (x.get("seat") or 0) == seat
                             and not x.get("special") for i in x.get("inc") or []}
                before = set(seat_holders().get((cong - 1, r["ch"], r["st"], seat)) or []) & set(names)
                won = lambda c: c.get("w") and now and (cong in rostered() or c["n"] in later or (r["ch"] == "s" and mine(c["n"])))
                hit = [c for c in cs if returns_split(c.get("n") or "", sur)
                       and (won(c) or (c.get("n") in incs and before
                                       and mine(re.sub(r",? (Jr|II|III|IV)\.?$", "", c["n"]) if not sfx else c["n"])))]
                if len(hit) == 1 and (me is None or me is hit[0]):
                    me, by_seat = hit[0], True
            if not me:
                if names:
                    out += renominations(r, y, d, cong, url)
                continue
            key = race_key(y, r)
            if key in hand.get("refuse", {}) or refused(r, y, d["date"], me, by_seat):
                continue
            check = not (key in hand.get("confirm", {}) or by_seat or confirmed(r, y, me))
            tot = sum(c.get("v") or 0 for c in cs) + (r.get("scat") or 0)
            share = f" ({100 * me['v'] / tot:.1f} percent)" if tot and me.get("v") else ""
            others = ", ".join(f"{esc(c['n'])} ({c['p']}) {c['v']:,}" for c in cs if c is not me and c.get("v"))
            inc = any(mine(i.get("n")) or i.get("n") == me["n"] for i in r.get("inc") or [])
            what = ("Reelected" if inc else "Elected") if me.get("w") else ("Defeated for reelection" if inc else "Defeated")
            where = STATE.get(r["st"], r["st"])
            seat = "Senate" if r["ch"] == "s" else f"House, {r['st']}-{r['seat'] or 'AL'}"
            votes = f": {me['v']:,} votes{share}" + (f"; {others}" if others else "") if me.get("v") else (
                ": unopposed, no vote printed" if len(cs) == 1 else "")
            t = f"{what} {'to' if me.get('w') or inc else 'for'} the {seat}{', ' + where if r['ch'] == 's' else ''}, {fmt(d['date'])}{votes}."
            out.append(sent(d["date"], t, [clerk(r.get("page"))], [ptr(f"{SITE}congress.html#{erid(y, r)}", f"Election {y}")],
                            para=True, kind="election", dates={d["date"]}))
            out[-1]["row"] = {
                "cong": (int(y) - 1788) // 2 + 1, "ch": r["ch"], "st": r["st"], "date": d["date"],
                "election": ptr(f"{SITE}congress.html#{erid(y, r)}", fmt(d["date"])),
                "seat": f"Senate, {BLUEBOOK.get(r['st'], r['st'])}" if r["ch"] == "s" else
                        f"{BLUEBOOK.get(r['st'], r['st'])}-{r['seat'] or 'AL'}",
                "result": "",
                # every candidate by the final tally, the person among them in bold
                "cands": cut([cand(c["n"], c.get("p"), (f"{c['v']:,}" + (f" ({pct(c['v'], tot)})" if tot else "")) if c.get("v")
                                   else ("unopposed; no vote printed" if len(cs) == 1 else ""), c is me)
                              for c in sorted((c for c in cs if c is me or c.get("v")), key=lambda c: -(c.get("v") or 0))],
                             r, sorted((c for c in cs if c is me or c.get("v")), key=lambda c: -(c.get("v") or 0))),
                # the same candidates' names as the returns print them, for linking the others to their entries
                "cnames": cut([None if c is me else c["n"]
                               for c in sorted((c for c in cs if c is me or c.get("v")), key=lambda c: -(c.get("v") or 0))],
                              r, sorted((c for c in cs if c is me or c.get("v")), key=lambda c: -(c.get("v") or 0)), None),
                "src": (re.sub(r"[*]([^*]+)[*]", r"<i>\1</i>", esc(r["src"])) if r.get("src") else   # the Clerk prints none
                        a(url + (f"#page={r['page']}" if r.get("page") else ""),
                          f"Clerk {y}" + (f", p. {r['page']}" if r.get("page") else "")))
                       + (f"; {primary_cite(key)}" if primary_rounds(key, me["n"]) else "")
                       + ("; Check: matched by name only" if check else ""),
                "key": key, "check": check, "n": me["n"], "pre": primary_cells(key, me["n"])}
        out += ticket_rows(y, d, url, mine)

    out += special_rows()
    return out


def series_html(ptrs, text, home, e=None):
    """Text with the series' own markup made pointers: '[[id]]' (a calendar date, the year added where it differs),
    '[[w.id]]' (a work, its short form linked to works.html), and the references to lists and sections ('K–J Adm.
    II.D')."""
    from .build import label_of
    series, linker = ptrs.series, ptrs.linker
    toks = []

    def tok(html):
        toks.append(html)
        return f"\x01{len(toks) - 1}\x01"

    def link(m):
        eid, shown = m.group(1), m.group(2)
        if eid.strip().startswith("w."):     # a work: its short form, linked to the A–Z list, by to_html below
            return m.group(0)
        hit = series.get(eid)
        if not hit:
            return shown or eid
        lst, sec, x = hit
        lab = shown or label_of(series, eid) or eid
        if not shown and x.get("date") and e is not None and x["date"][:4] != (e.get("date") or "")[:4]:
            lab += f", {x['date'][:4]}"
        return tok(ptr(f"{SITE}{lst.key}.html#{eid}", esc(lab)))
    text = re.sub(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", link, text)
    out, pos = [], 0
    for a_, b_, key, code in linker.refs.scan(text, home):
        sec = linker.refs.section_for(key, code) if code else None
        lst = series.lists.get(key)
        if not lst:
            continue
        href = f"{SITE}{key}.html#{sec.id}" if sec else f"{SITE}{key}.html"
        out.append(text[pos:a_] + tok(ptr(href, esc(text[a_:b_]))))
        pos = b_
    out.append(text[pos:])
    html = to_html("".join(out))
    return re.sub(r"\x01(\d+)\x01", lambda m: toks[int(m.group(1))], html)


def subjects(ptrs, name, ok):
    """[(list, section, entry)]: the series' entries whose subject line ('s') is the person (Part III and the
    subject entries of Part II), by the name keys, a namesake's suffix left out (ok). An entry whose subject line is
    exactly another person's name is that person's, not his: the keys go by surname and first name, so 'Moses,
    Robert P.' (Bob Moses) and 'Moses, Robert' share one (the owner, Dec. 9, 2026: "many (? most?) of the entries
    were mistagged"; the sweep in check.py, [names-joined])."""
    out, seen = [], set()
    by = named_as(ptrs.series)
    for k in ptrs.keys(name)[0]:
        for l, s, e in ptrs.linker.people.get(k, []):
            if e["id"] not in seen and ok(e.get("s") or "") and mine(by, plain(e.get("s") or ""), name):
                seen.add(e["id"])
                out.append((l, s, e))
    return out


def named_as(series):
    """{a name as written: the persons it is a name of}: a subject line that is a name of others only is theirs."""
    def make():
        by = defaultdict(set)
        for p in everyone(series):
            for n in p["names"] | {p["name"]}:
                by[n].add(p["name"])
        return by
    return cached("names-as-written", make)


def mine(by, s, name):
    """Whether a subject line can be this person's: it is not a name, as written, of others only (with its nickname
    or without it: 'Butler, Richard A. (Rab)')."""
    for form in (s, re.sub(r"\s*\([^)]*\)", "", s)):
        who = by.get(form)
        if who:
            return name in who
    return True


def calendar_tagged(series):
    """{person key: [calendar entries]}: the hidden tags 'name:<key>' on calendar entries, the key that of the
    person's name entry (key_of: 'name:mcnamara-robert-s'). Kept by hand; not shown."""
    def make():
        out = defaultdict(list)
        for l in series.lists.values():
            if l.kind != "calendar":
                continue
            for s, e in l.entries():
                for tg in e.get("tags") or []:
                    if str(tg).startswith("name:"):
                        out[str(tg)[5:]].append(e)
        return out
    return cached("calendar-tagged", make)


def calendar_of(ptrs, subs, key=None, series=None, only=None):
    """The calendar entries of a person, in the calendar's order (chron.py): those whose 'Names:' line names one of
    his Part III entries, and those tagged 'name:<his key>' (every person the entry's statement names, President
    included). only: a test of an entry; those that fail it are left out (before the sort, the dear part)."""
    out, seen = [], set()
    for l, s, x in subs:
        for e in ptrs.calx.get(x["id"], []):
            if e["id"] not in seen:
                seen.add(e["id"])
                out.append(e)
    tagged = [e for k in (frus_keys_of(key) if key else []) for e in calendar_tagged(series).get(k, [])] \
        if series is not None else []
    for e in tagged:
        if e.get("date") and e["id"] not in seen:
            seen.add(e["id"])
            out.append(e)
    if only is not None and all("when" in e for e in out):       # (an entry without its `when` is laid out with all)
        out = [e for e in out if only(e)]
    if not out:
        return out
    from . import chron
    out = chron.sort(series if series is not None else ptrs.series, out)
    return out if only is None else [e for e in out if only(e)]


def series_lines(subs, cal):
    """The 'In the series' pointers: each entry by list and section, then the calendar's dates."""
    out = [ptr(f"{SITE}{l.key}.html#{e['id']}", f"{esc(l.abbr)} {esc(s.code)}") for l, s, e in subs]
    if cal:                                                      # by year (datelist STYLE)
        out.append("Cal. " + datelist.run([(e["date"], ptr(f"{SITE}cal.html#{e['id']}", esc(e["when"]))) for e in cal]))
    return out


def shown_day(e):
    """What a calendar entry is keyed by in a Life: the day it is shown at (loose.place_day), so that the Life keeps
    the calendar's order (chron.py)."""
    from . import loose
    day = loose.place_day(e)
    return day.isoformat() if day else str(e["date"])


def shown_year(e):
    """The month of a Life a calendar entry is shown in ('1961-04'; '1961' where it has none), or None."""
    m = re.match(r"\d{4}(?:-\d\d)?", shown_day(e)) if e.get("date") else None
    return m.group() if m else None


def life_years(series, linker=None):
    """{key: (his years' parts, {entry id: the month his Life shows it in})} for each person whose name entry is split
    by years (pages.py, STYLE 6), found without rendering the Lives: the calendar's pages, built before the Names,
    link to an entry's place in them (namelinks.at_entry). Made once a plan (pages.reset)."""
    from . import pages as PG
    if "lives" not in PG.NAMES:
        split = {str(part["only"]): years for part, years in PG.person_pages().values()}
        out = {}
        if split:
            from . import cjk
            from .congress import Pointers
            ptrs = Pointers(series, linker or cjk._linker(series))
            for p in everyone(series):
                k = key_of(p["name"])
                if k in split:
                    out[k] = (split[k], {e["id"]: shown_year(e) for e in page_entries(series, ptrs, p)[1]})
        PG.NAMES["lives"] = out
    return PG.NAMES["lives"]


def life_exceptions(series):
    """{anchor: page} for the entries a Life split by years shows in another year than their id's (pages.year_page)."""
    from . import pages as PG
    out = {}
    for k, (years, shown) in life_years(series).items():
        for eid, y in shown.items():
            a, pg = f"{k}~{eid}", years[PG.year_index(years, y)]["page"]
            if PG.ENTRY_ANCHOR.match(a) and PG.year_page(years, a) != pg:
                out[a] = pg
    return out


def calendar_sentences(ptrs, cal, key=""):
    """Each calendar entry of the person as the calendar renders it (STYLE 9): build.entry_html, the calendar's own,
    with its footnotes (footnotes.py), its note and 'Names:' line linked (build.list_text_html), its place and time at
    the right (dateline.py), the □ mark in the corner (permalink.py, STYLE 2); no thread rubric, thread line or claims'
    spans. Each carries the heading of its day block (life_html): the day's, as the calendar's (daybook.day_open), or
    for a span, a month or a loose date its `when` with its year (daybook.block_open). key: the person's, so that an
    entry two persons of one page give has its anchors twice, each its own."""
    from . import build, daybook, dateline, nametip
    out, renderers, seen = [], {}, set()
    own = "|".join(re.escape(k) for k in dict.fromkeys([key] + frus_keys_of(key))) if key else ""
    for e in cal:
        hit = ptrs.series.get(e["id"])
        if not hit:
            continue
        lst, sec, _ = hit
        if lst.key not in renderers:
            renderers[lst.key] = build.list_text_html(ptrs.series, lst.key, ptrs.linker)
        rub = daybook.rubric(lst, e, build.thread_name) or (daybook.rubric_row("", e) if dateline.html_(e) else "")
        li = build.entry_html(ptrs.series, lst, sec, e, renderers[lst.key], rubric=rub, home=key or None, site=SITE)
        if key:                          # the person's entries, for the names' index counts (readmarks.py, STYLE 3)
            from . import readmarks
            readmarks.member("nm", key, e["id"])
        # a link to an entry of the calendar goes to the calendar (the build's router finds its page); the
        # footnotes' own anchors stay on this page
        li = re.sub(r'href="#(?!f[nr]-)([^"]+)"', lambda m: f'href="{esc(SITE + lst.key)}.html#{m.group(1)}"', li)
        if own:                          # not a name in its own entry (namelinks): his own in the Names: line plain
            li = re.sub(r'<a class="nm" href="[^"#]*#(' + own + r')(?:~[^"]*|-y[\d-]+)?">(.*?)</a>', r"\2", li)
        li = nametip.in_full(ptrs.series, li, seen)
        d = str(e.get("date") or "")
        if len(d) == 10 and daybook.end_of(e) == datetime.date.fromisoformat(d):
            head = daybook.day_open(datetime.date.fromisoformat(d), None, True, None) + "</div>"
        elif len(d) == 7 and str(e.get("when")).rstrip(".") in (FULL_NAME[int(d[5:])], MONTHS[int(d[5:]) - 1].rstrip(".")):
            head = daybook.block_open(f"{FULL_NAME[int(d[5:])]} {d[:4]}")
        else:
            head = daybook.block_open(build.date_label(e))
        s_ = sent(shown_day(e), li, para=True, kind="cal")
        s_["head"] = head
        out.append(s_)
    return out


def merge(structured, bd, rosters):
    """The Directory's clauses into the structured sentences: a clause whose full dates all fall in one sentence's
    dates, or whose year and words match one, becomes that sentence's second cite. The rosters as pointers on the
    clause that gives the service they fall in."""
    out = [s for s in structured]
    hosts = [s for s in structured if s["kind"] in ("office", "election")]
    W = lambda t: set(re.findall(r"[a-z]{4,}", plain(re.sub(r"<[^>]+>", " ", t)).lower())) - {"united", "states", "with", "from", "until"}
    for b in bd:
        words = W(b["text"])
        cand = [s for s in hosts if b["dates"] and s["dates"] and b["dates"] <= s["dates"]]
        if not cand and not b["dates"]:
            cand = [s for s in hosts if s["key"][:4] == b["key"][:4] and len(words & W(s["text"])) >= 2]
        if cand:
            host = max(cand, key=lambda s: (len(words & W(s["text"])), -len(W(s["text"]) - words)))
            # a cite the host already gives (the roster's own 'BD 1415') is not given twice
            have = "; ".join(re.sub(r"<[^>]+>", "", y) for y in host["ext"])
            host["ext"] = host["ext"] + [x for x in b["ext"] if x not in host["ext"] and not re.search(
                r"(?:^|; )" + re.escape(re.sub(r"<[^>]+>", "", x)) + r"(?:;|$)", have)]
            continue
        out.append(b)
    from .congress import ordinal

    def serves(b, day):
        """A clause of service ('served from Jan. 3, 1971, until his death') that holds the day."""
        if b["kind"] != "bd" or not re.search(r"served from", b["text"]) or not b["dates"]:
            return False
        end = max(b["dates"]) if len(b["dates"]) >= 2 else "9999"
        return min(b["dates"]) <= day <= end
    for day, c, ch, st, p, *_ in rosters:
        span = next((b for b in out if serves(b, day)), None)
        if span:
            span["int"].append(p)
        else:
            out.append(sent(day, f"In the {'Senate' if ch == 's' else 'House'} at the opening of the {ordinal(c)} "
                                 f"Congress.", [], [p], kind="seat"))
    return sorted(out, key=lambda s: (s["key"][:10].ljust(10, "0")))


def pointers(ps):
    """'87th Cong.' and '88th Cong.' as one pointer, '87th, 88th Cong.', each Congress linked."""
    out, cg = [], []
    for p in dict.fromkeys(ps):
        m = re.match(r'(<a class="lvp" href="[^"]+">)(\d+\w+) Cong\.</a>', p)
        if m:
            cg.append(m.group(1) + m.group(2) + "</a>")
        else:
            out.append(p)
    if cg:
        out.append(", ".join(cg) + ' <span class="lvp">Cong.</span>')
    return "; ".join(out)


def cand(name, party, votes, me=False):
    """A candidate's line in the record, in three columns: 'Ray Wolfram (R)', '17,471', '14.1%' (the count and the
    share right-aligned); the person's own in bold. A row of the grid the cell's candidates make (lvcs)."""
    n = f"<b>{esc(name)}</b>" if me else esc(name)
    n += f' <span class="lvpa">{esc(party)}</span>' if party else ""       # the party as the election tables set it
    m = re.match(r"^(.*?)\s*\(([^()]*%)\)$", votes or "")
    v, s_ = (m.group(1), m.group(2)) if m else (votes or "", "")
    # a ticket's electoral votes over its popular, the popular in the shares' shade
    parts = v.split("; ")
    v = "<br>".join(f'<span class="lvpv">{x}</span>' if x.endswith(" PV") else x for x in parts)
    two = len(parts) > 1 and parts[-1].endswith(" PV")     # the share is the popular vote's: on its line
    return f'<span class="lvn">{n}</span><span class="lvv">{v}</span><span class="lvs{" lvs2" if two else ""}">{s_}</span>'


def cut(items, r, ordered, mark='<span class="lvcut"></span>'):
    """A race for several seats (an at-large delegation): a dashed rule between the last winner and the first loser,
    the candidates being in order of votes. Where the winners are not the top of the tally, no rule."""
    n = sum(1 for c in ordered if c.get("w"))
    if (r.get("seats") or 1) < 2 or not 0 < n < len(ordered) or not all(c.get("w") for c in ordered[:n]):
        return items
    return items[:n] + [mark] + items[n:]


def pct(v, tot):
    """A share of the vote: '85.9%'; under a tenth of a point, '<0.1%'."""
    x = 100 * v / tot
    return f"{x:.1f}%" if x >= 0.05 else "<0.1%"


PARTY_LETTER = {"Democratic": "D", "Republican": "R", "American Independent": "AIP", "Libertarian": "L",
                "Socialist Labor": "SL", "Unpledged Democratic": "U"}


def ticket_rows(y, d, url, mine):
    """The person's candidacies for President and Vice President in the year: a sentence and a table row each, with
    the electoral votes before the popular. The running mates and their electoral votes: elections/facts.yaml
    (president: vice, vice_cast)."""
    from . import elections as E
    p = d.get("president")
    if not p:
        return []
    facts = (E.facts().get("president") or {}) if hasattr(E, "facts") else {}
    vice, vcast = (facts.get("vice") or {}).get(int(y), {}), (facts.get("vice_cast") or {}).get(int(y), {})
    pv, ev = {}, {}
    for st in p["states"]:
        for s_ in st.get("slates") or []:
            if s_.get("k"):
                pv[s_["k"]] = pv.get(s_["k"], 0) + s_["v"]
        for k_, n_ in (st.get("cast") or {}).items():
            ev[k_] = ev.get(k_, 0) + n_
    allv = sum(pv.values()) or 1
    letter = {c["k"]: PARTY_LETTER.get(c.get("party") or "", "") for c in p["cands"]}
    pres = {c["k"]: c.get("n") or c["k"] for c in p["cands"]}
    winner = max(ev, key=ev.get)
    out = []
    for office, names in (("President", pres), ("Vice President", vice)):
        # (name, key, electoral votes): a running mate takes his ticket's, an elector's split its own
        field = [(n, k_, ev.get(k_, 0)) for k_, n in names.items() if k_ not in vcast or office == "President"]
        if office == "Vice President":
            for k_, split in vcast.items():
                field += [(n, None, v) for n, v in split.items()]
        me = next((f for f in field if mine(f[0])), None)
        if not me:
            continue
        n, k, e = me
        lt = letter.get(k, "")
        won = k == winner
        result = "Elected" if won else "Defeated"
        share = lambda x: f"{pv.get(x, 0):,} PV ({pct(pv.get(x, 0), allv)})" if pv.get(x) else ""
        line = lambda n2, k2, e2: "; ".join(x for x in (f"{e2} EV" if e2 else "", share(k2) if k2 else "") if x)
        # every candidate by electoral votes, then popular; the person among them in bold
        shown = [(n2, k2, e2) for n2, k2, e2 in sorted(field, key=lambda f: (-f[2], -pv.get(f[1], 0)))
                 if (n2, k2) == (n, k) or e2 or pv.get(k2, 0) >= allv * 0.01]
        field_ = [cand(n2, letter.get(k2, "") if k2 else "", line(n2, k2, e2), (n2, k2) == (n, k)) for n2, k2, e2 in shown]
        t = (f"{result.split(' (')[0]} {'to' if won else 'for'} the office of {office}, {fmt(d['date'])}: {e} electoral "
             f"votes; {share(k)} popular." if k else f"{office}, {fmt(d['date'])}: {e} electoral votes.")
        out.append(sent(d["date"], t, [a(url, f"Clerk, Election Statistics {y}")],
                        [ptr(f"{SITE}congress.html#e{y}", f"Election {y}")], para=True, kind="election",
                        dates={d["date"]}))
        out[-1]["row"] = {
            "cong": None, "ch": "p" if office == "President" else "v", "st": "", "date": d["date"],
            "election": ptr(f"{SITE}congress.html#e{y}", fmt(d["date"])), "seat": office, "result": "",
            "exec": exec_pointer(n, office, f"{int(y) + 1}-01-20") if k == winner else "",
            "cands": field_, "src": a(url, f"Clerk {y}"),
            "cnames": [None if (n2, k2) == (n, k) else n2 for n2, k2, e2 in shown], "ticket": True}
    return out


def exec_pointer(name, office, day):
    """'Exec. 1965', to the office in the term the election chose, as the roster holds it."""
    from . import executive as X
    sur = last_word(name)
    for u, o, h in holders_of(sur):
        if str(h.get("from")) <= day <= str(h.get("to") or "9999") and X.title_at(o, day) in (office, f"{office} of the United States") \
                and fold(split_name(h["name"])[1].split()[0] if split_name(h["name"])[1] else "") == fold(name.split()[0]):
            i = roster_href(day)
            return ptr(f"{SITE}executive.html#{X.rid_for()(i, u['unit'], o['id'])}", f"Exec. {X.TERMS[i][0][:4]}")
    return ""


def record_html(rows, rosters):
    """The record in Congress, a table after the life: a row an election, with the Congress it chose and the seat at
    that Congress's opening; a row a Congress where the member sat at its opening without an election here (a Senator
    between elections, "Continuing"); a row a candidacy for President or Vice President. The candidates by the final
    tally (electoral votes, then popular), the person in bold: where he stands shows how he did. Every cite and
    pointer the running text gave."""
    from .congress import BLUEBOOK
    seats = {(c, ch): (day, st, p, seat) for day, c, ch, st, p, seat in rosters}
    used, out = set(), []
    for r in rows:
        k = (r["cong"], r["ch"]) if r["cong"] else None
        hit = seats.get(k) if k else None
        if hit and hit[1] == r["st"]:
            used.add(k)
        else:
            hit = None
        cands = r["cands"]
        if r.get("cnames") and r.get("ticket") and SERIES_FOR_LINKS is not None:
            # the other tickets' candidates, where one person with an entry fits the name
            from . import namelinks
            cands = [h if not n or not namelinks.written(SERIES_FOR_LINKS, n) else
                     h.replace(esc(n), namelinks.a(SERIES_FOR_LINKS, namelinks.written(SERIES_FOR_LINKS, n), esc(n)), 1)
                     for h, n in zip(cands, r["cnames"])]
        if r.get("cnames") and r.get("key"):
            # the other candidates linked to their name entries, where the entries confirm the race (race_people)
            idx = race_people(SERIES_FOR_LINKS) if SERIES_FOR_LINKS is not None else {}
            from . import namelinks
            cands = [h if not n or (r["date"][:4], r["key"], n) not in idx else
                     h.replace(esc(n), f'<a class="nm" href="{namelinks.url(SERIES_FOR_LINKS, idx[(r["date"][:4], r["key"], n)])}">'
                                       f'{esc(n)}</a>', 1)
                     for h, n in zip(cands, r["cnames"])]
        if r.get("pre"):                         # the primaries first, then the November vote
            cands = r["pre"] + list(cands)
        out.append((r["cong"] or 0, r["date"], hit[2] if hit else r.get("exec", ""), r["election"], r["seat"], r["result"],
                    f'<span class="lvcs">{"".join(cands)}</span>', r["src"]))
    for (c, ch), (day, st, p, seat) in seats.items():
        if (c, ch) in used:
            continue
        where = f"Senate, {BLUEBOOK.get(st, st)}" if ch == "s" else f"{BLUEBOOK.get(st, st)}-{seat or 'AL'}"
        out.append((c, day, p, "", where, "", "Continuing", ""))
    if not out:
        return ""
    out.sort(key=lambda x: (x[1][:4], x[0], x[1]))
    head = "<tr><th>Election<br>Congress</th><th>Seat</th><th>Candidates<br>Source</th></tr>"
    two = lambda a_, b_: f"{a_}<br>{b_}" if a_ and b_ else (a_ or b_)
    body = "".join(
        f"<tr><td>{two(el, cg)}</td><td>{two(seat, res)}</td>"
        f'<td>{cands}{f"""<span class="lvts">{src}</span>""" if src else ""}</td></tr>'
        for _, _, cg, el, seat, res, cands, src in out)
    return (f'<h3>Elections and Congresses</h3><div class="lvtw"><table class="lvt"><thead>{head}</thead>'
            f"<tbody>{body}</tbody></table></div>")


def life_html(sents):
    """Running text. Each run of sentences with the same sources and the same pointers is one sentence block, its
    source block after it (the cites, then the pointers), and each sentence block is a paragraph; a new paragraph
    also at each office and election. The calendar's entries in its day blocks, a block a heading (STYLE 9)."""
    return "".join(h for _, h in life_chunks(sents))


def life_chunks(sents):
    """life_html's paragraphs and day blocks in order, each with the month of its first sentence: [('1961-04', html)]
    (pages.ym; a year alone, '1961'), the marks a person's entry is cut at when it is over the pages' budget (pages.py, STYLE 6). A sentence with no year in
    its key takes the year before it (the first, the first year after it)."""
    paras, cur, block, first = [], [], None, None

    def close():
        nonlocal block, cur, first
        if block:
            ext, intl = block
            if ext:
                cur.append(f'<span class="lvc">{"; ".join(x.rstrip(".") for x in ext)}.</span>')
            if intl:
                cur.append('<span class="lvq">' + pointers(list(intl)) + "</span>")
        if cur:
            paras.append((first, " ".join(cur)))
        cur, block, first = [], None, None
    days = None                         # the calendar's day block open: [its heading, its entries, its first key]

    def close_day():
        nonlocal days
        if days:
            paras.append((days[2], days[0] + '<ol class="e">' + "".join(days[1]) + "</ol></div>"))
        days = None
    for s in sents:
        if s["kind"] == "cal":           # the calendar's entries, in its day blocks, a block a day (STYLE 9)
            close()
            if days and days[0] != s["head"]:
                close_day()
            days = days or [s["head"], [], s["key"]]
            days[1].append(s["text"])
            continue
        close_day()
        key = (tuple(dict.fromkeys(s["ext"])), tuple(dict.fromkeys(s["int"])))
        if block is not None and (key != block or s["para"]):
            close()
        if not cur:
            first = s["key"]
        cur.append(s["text"])
        block = key
    close()
    close_day()
    got = [re.match(r"\d{4}(?:-\d\d)?", str(k or "")) for k, _ in paras]
    years = [m.group() if m else None for m in got]
    known = [y for y in years if y is not None]
    last = known[0][:4] if known else "0"
    out = []
    for y, (_, p) in zip(years, paras):
        last = y if y is not None and not last.startswith(y) else last       # "1961" after "1961-04": April's page
        out.append((last, p if p.startswith('<div class="day') else f'<p class="lvl">{p}</p>'))
    return out


# ---------------------------------------------------------------- the lists

def article(title, rest):
    """“Title,” in Where (1977)."""
    rest = re.sub(r"^In\b", "in", rest.strip()).rstrip(".")
    return f"“{title.rstrip('.,')}{',' if rest else ''}”" + (f" {rest}" if rest else "")


def bd_work(item):
    """The Directory's 'Thurber, Timothy N. The Politics of Equality. New York: Columbia University Press, 1999.'
    in the series' form: 'Timothy N. Thurber, *The Politics of Equality* (1999)'."""
    m = re.match(r"^([A-Z][\w'’\- ]+), (.*)$", item)
    if not m:
        return f"*{item.rstrip('.')}*"
    sur, toks = m.group(1), m.group(2).split(" ")
    sm = re.match(r"^([^,]+), (Jr\.|Sr\.|II|III|IV)\.? (.*)$", m.group(2))
    if sm:                               # 'Byrd, Harry F., Jr. ‘‘The Limitations of Detente.’’ In ...'
        given, sfx, rest = sm.group(1).strip(), sm.group(2), sm.group(3)
        q = re.match(r"^(?:‘‘|“|\")(.+?)[.,]?(?:’’|”|\")\s*(.*)$", rest)
        if q:
            return f"{given} {sur}, {sfx}, " + article(q.group(1), q.group(2))
        return bd_work(f"{sur}, {given} {rest}").replace(f"{given} {sur},", f"{given} {sur}, {sfx},", 1)
    # an article: 'Smith, John. ‘‘Title.’’ In Journal ...'
    am = re.match(r"^(.*?)\. (?:‘‘|“)(.+?)[.,]?(?:’’|”)\s*(.*)$", m.group(2))
    if am and len(am.group(1)) < 40:
        return f"{am.group(1)} {sur}, " + article(am.group(2), am.group(3))
    # the given names run to a word that ends with a period, or to an initial not followed by another initial
    k = 0
    while k < len(toks):
        t_ = toks[k]
        if re.fullmatch(r"[A-Z]\.", t_):
            if k + 1 < len(toks) and re.fullmatch(r"[A-Z]\.", toks[k + 1]):
                k += 1
                continue
            break
        if t_.endswith("."):
            break
        k += 1
    given, rest = " ".join(toks[:k + 1]).rstrip("."), " ".join(toks[k + 1:])
    given = re.sub(r"\b([A-Z])$", r"\1.", given)
    # the title runs to the imprint ('. New York: Columbia University Press, 1999') or the bare year ('. 1976.')
    imp = re.search(r"\.\s+(?:[A-Z][A-Za-z ,'’]*(?:[A-Z]\.){0,3}: [^.:]*?, |)(1[89]\d\d|20\d\d)\b", rest)
    title = rest[:imp.start()] if imp else rest.rstrip(".")
    return f"{given} {sur}, *{title}*" + (f" ({imp.group(1)})" if imp else "")


def bd_bib(e, sur, lines):
    if not e or not e.get("bib"):
        return [], []
    own, about = [], []
    for item in re.split(r";\s+", e["bib"]):
        parts = item.split(". ")
        title = fold(parts[1] if len(parts) > 1 and "," in parts[0] else parts[0])
        title = re.split(r"[:.]", title)[0].strip()
        hit = next((i for i, l in enumerate(lines) if title and title in fold(plain(re.sub(r"<[^>]+>", "", l)))), None)
        if hit is not None:
            lines[hit] = lines[hit][:-len("</span>")] + f"; {bd_cite(e)}</span>"
            continue
        line = f'{to_html(bd_work(item))}. <span class="lvc">{bd_cite(e)}</span>'
        (own if re.match(re.escape(sur) + r",", item, re.I) else about).append(line)
    return own, about


def frus_lists(name):
    d = frus_data(key_of(name))
    titles = cached("frus-volumes", lambda: json.load(open(os.path.join(store.ROOT, "sources", "frus-names", "volumes.json"),
                                                         encoding="utf-8")) if os.path.exists(os.path.join(
                                                         store.ROOT, "sources", "frus-names", "volumes.json")) else {})
    from .executive_sources import frus_label
    sent_, named = [], []
    for vol, v in d.items():
        lab = frus_label(vol)
        # one line a heading in a volume: 'Telegram from the Department of State to the Embassy in France.
        # FRUS 1961–63, XIV, docs. 12 (Feb. 3, 1961), 15 (Feb. 9, 1961)'
        heads = {}
        for n, date, title in v["sent"]:
            heads.setdefault(lower_from(title), []).append((n, date))
        for title, docs in heads.items():
            first = min(d for _, d in docs) if any(d for _, d in docs) else ""
            nums = ", ".join(f'<span class="lvg" data-v="{esc(vol)}" data-n="{esc(n)}">{esc(n)}</span>'
                             + (f" ({fmt(d)})" if d else "") for n, d in docs)
            sent_.append((first, f'{esc(title)}. <span class="lvc">{esc(lab)}, {"doc." if len(docs) == 1 else "docs."} '
                                 f'{nums}</span>'))
        if not v["named"]:                   # a volume that lists the person and no document of it names him
            continue
        # the numbers only; the page links each to its document (the script below), to keep the pages light
        docs = " ".join(esc(n) for n, _ in v["named"])
        k = len(v["named"])
        named.append((vol, f'{esc(lab)}{": " + esc(titles.get(vol, "")) if titles.get(vol) else ""}: '
                           f'{"doc." if k == 1 else "docs."} <span class="lvf" data-v="{esc(vol)}">{docs}</span>.'))
    sent_.sort()
    return [x for _, x in sent_], [x for _, x in sorted(named, key=lambda t: vol_order(t[0]))]


POST_SMALL = {"the", "of", "to", "in", "at", "on", "for", "and", "a", "an", "until", "from", "after", "since", "thereafter",
              "then", "also", "as", "with", "by", "january", "february", "march", "april", "may", "june", "july",
              "august", "september", "october", "november", "december"}
POST_RANK = {"deputy", "assistant", "acting", "alternate", "vice", "under", "principal", "chief", "first", "second",
             "third", "special", "executive", "associate", "former", "designate", "minister", "counselor", "secretary",
             "consul", "attache", "commander", "chairman", "director", "president", "ambassador",
             "representative", "delegate", "head", "member", "adviser", "advisor", "officer"}


def same_post(a, b):
    """Two descriptions of one post in other words: nearly all the telling words of the shorter in the longer (dates,
    articles, prepositions aside) and most of the longer's, and no word of rank or office in one that the other lacks ('Permanent
    Representative of France at the United Nations' and 'French Representative at the United Nations'; not 'Deputy
    Representative' and 'Permanent Representative'); and not where each names a place the other does not ('British
    Ambassador in Austria; Deputy Under Secretary in the British Foreign Office' is not 'Deputy Under Secretary of the
    British Foreign Office; Ambassador to the United States')."""
    def w(t):
        t = fold(re.sub(r"\([^)]*\)|;\s*also\b.*", " ", t.lower()))   # '(Premier)'; '; also Member of the Politburo'
        for x, y in (("union of soviet socialist republics", "soviet"), ("united soviet socialist republics", "soviet"),
                     ("soviet union", "soviet"), ("u.s.s.r.", "soviet"), ("ussr", "soviet"), ("french", "france"),
                     ("british", "britain"), ("u.s.", "united states"), ("secretary-general", "secretary general")):
            t = t.replace(x, y)
        t = re.sub(r"\b([a-z]{5,})(of|to|in|at)\b", r"\1 \2", t)     # a space dropped: 'Representativeof'
        return {x for x in re.findall(r"[a-z]+", t) if x not in POST_SMALL and len(x) > 1}
    A, B = w(a), w(b)
    if not A or not B:
        return False
    # the places the posts are in, where both give them: 'in Austria' is not 'to the United States'
    def at(t):
        t = re.sub(r"\([^)]*\)", " ", t).replace("French", "France").replace("British", "Britain")
        months = r"(?!(?:January|February|March|April|May|June|July|August|September|October|November|December)\b)"
        return {re.sub(r"^(?:britain|france|the)\s+", "", fold(x).lower().strip()) for x in
                re.findall(rf"\b(?:to|in|at|for|of)\s+(?:the\s+)?((?:{months}[A-Z][\w’'-]*\.?\s?)+)", t)}
    generic = {"office", "bureau", "department", "division", "embassy", "staff", "section", "branch", "mission"}
    Pa, Pb = at(a) - generic, at(b) - generic
    if Pa - Pb and Pb - Pa:              # each names a place the other does not
        return False
    if (A ^ B) & POST_RANK:
        return False
    return len(A & B) / min(len(A), len(B)) >= 0.8 and len(A & B) / max(len(A), len(B)) >= 0.7


def frus_keys():
    """Every person key the FRUS index holds."""
    def make():
        ks = set()
        for L_ in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            ks |= set(letter_json("frus-names", L_))
        return ks
    return cached("frus-keys", make)


RUN_ON = re.compile(r"(?=\b[A-Za-z][a-z]*\.? ([A-ZÇ][\w’'-]{2,}), ((?:Sir |Dr\. )?[A-Z][a-z]+(?: [A-Z][a-z]+| [A-Z]\.)*), )")


def run_on(desc, own):
    """A description a list runs on into the next person's entry ('... British Foreign Office Caglayangil, Ihsan
    Sabri, Turkish Foreign Minister'; '... Prime Minister of Tunisia Nyerere, Julius, President of Tanzania'): cut
    where that person's name begins, the name being one a FRUS list gives (its key, or a key it begins). own: the
    person's own keys."""
    own = {own} if isinstance(own, str) else set(own)
    keys = frus_keys()
    for m in RUN_ON.finditer(desc):
        k = key_of(m.group(1) + ", " + re.sub(r"^(?:Sir|Dr\.) ", "", m.group(2)))
        if k not in own and (k in keys or any(x.startswith(k) for x in keys if x[:4] == k[:4])):
            return desc[:m.start(1)].strip(" ,.;:—–-")
    return desc


def frus_roles(name, only=None):
    """The descriptions FRUS's lists of persons give the person, each once, with the volumes that give it, in the
    volumes' order ('French Ambassador to the United States. FRUS 1961–63, I; FRUS 1961–63, XXIV.'). `only`: the
    volumes whose name begins so ('frus1958-60')."""
    from .executive_sources import frus_label
    d = frus_data(key_of(name))
    by = {}
    for vol in sorted((v for v in d if not only or v.startswith(only)), key=vol_order):
        r = run_on((d[vol].get("role") or "").strip(), set(frus_keys_of(key_of(name))))
        if r:
            by.setdefault(r[0].upper() + r[1:], []).append(vol)
    # one post worded volume by volume ('French Ambassador to the United States', 'Ambassador to the United States',
    # 'French Ambassador in the United States'): one line, in the wording most volumes use, citing them all
    groups = []                          # [[(description, volumes)]]
    for r, vols in by.items():
        g = next((g for g in groups if any(same_post(r, x) for x, _ in g)), None)
        if g is None:
            groups.append([(r, vols)])
        else:
            g.append((r, vols))
    by = {}
    for g in groups:
        r = max(g, key=lambda t: (len(t[1]), len(t[0])))[0]
        by[r] = sorted({v for _, vs in g for v in vs}, key=vol_order)
    def cites(vols):                     # 'FRUS 1958–60, I, II; 1961–63, XXIV'
        subs = {}
        for v in vols:
            sub, _, rest = frus_label(v).partition(", ")
            subs.setdefault(sub, []).append(rest.replace(", pt.", " pt.").replace(", microfiche", " microfiche"))
        return "; ".join((sub if i == 0 else sub.replace("FRUS ", "")) + (", " + ", ".join(r for r in rs if r) if any(rs) else "")
                         for i, (sub, rs) in enumerate(subs.items()))
    return [f'<p class="lvd">{esc(r.rstrip("."))}. <span class="lvc">{esc(cites(vols))}.</span></p>'
            for r, vols in by.items()]


def vol_order(vol):
    m = re.match(r"frus(\d{4})-\d+v(e?)(\d+)(.*)", vol)
    return (m.group(1), m.group(2), int(m.group(3)), m.group(4)) if m else (vol, "", 0, "")


def app_list(name, sur):
    """The presidential documents that name the person (sources/app-names: indexes into sources/app-index.jsonl)."""
    # those of every key joined in his entry (frus_groups), each once
    hits = list(dict.fromkeys(h for k in frus_keys_of(key_of(name))
                              for h in letter_json("app-names", k[:1].upper()).get(k, [])))
    if not hits:
        return []
    rows = cached("app-index", lambda: [json.loads(l) for l in open(os.path.join(store.ROOT, "sources", "app-index.jsonl"),
                                                                    encoding="utf-8")])
    # documents a shared title gives him and another alike, which nothing in them settles (app_names.py, holds)
    cp = os.path.join(store.ROOT, "sources", "app-names-checks.json")
    checks = cached("app-checks", lambda: json.load(open(cp, encoding="utf-8")) if os.path.exists(cp) else {})
    mine_checks = checks.get(key_of(name), {})
    keep = []
    for i in hits:
        r = dict(rows[i])
        d = datetime.datetime.strptime(r["date"], "%b %d, %Y").date().isoformat()
        if str(i) in mine_checks:
            t, others = mine_checks[str(i)]
            r["check"] = (f'Check: “{t} {sur}” may be '
                          + " or ".join(f"{split_name(o)[1]} {split_name(o)[0]}".strip() for o in others) + ".")
        keep.append((d, r))
    keep.sort(key=lambda t: t[0])
    by_year = {}
    given = split_name(name)[1]
    me = lambda who: fold(last_word(who)) == fold(sur) and fold(who.split()[0]) == fold((given.split() or [""])[0])
    is_president = any(me(n) for n, _, _ in PRESIDENTS)
    for d, r in keep:
        sitting = any(n == r["who"] and f <= d < t for n, f, t in PRESIDENTS)
        # who issued it: in a President's own entry, nothing for his own documents and the name of the sitting
        # President for another's; elsewhere, nothing for the sitting President and the name for anyone else
        if me(r["who"]):
            who = ""
        elif is_president and sitting:
            who = esc(r["who"])
        else:
            who = "" if sitting else esc(r["who"])
        # the title, then who and when, as the speeches are cited: 'Address on Mississippi (Sept. 30, 1962), APP.'
        from . import ppp                   # the Public Papers in GPO's volume where an item matches (ppp, STYLE 3)
        pp = ppp.match(r["url"])
        by_year.setdefault(d[:4], []).append(
            f'{esc(r["title"].rstrip("."))} ({who + ", " if who else ""}{fmt(d)}), '
            + f'<span class="lvc">{ppp.link_html(pp, app=r["url"]) if pp else a(r["url"], "APP")}</span>.'
            + (f' <span class="lvc">{esc(r["check"])}</span>' if r.get("check") else ""))
    return [f'<b>{y}</b>' + "".join(f'<span class="lvad">{x}</span>' for x in v) for y, v in by_year.items()]



def person_named(series, s):
    """The name entry (the name it is filed under) of a person a source writes 'Surname, Given[ Suffix]' ('Kennedy,
    Robert F.', 'Boggs, T. Hale Sr.', 'Connally, John B.'): the one with a written form (any of his `names`) whose
    surname is the same, whose given names agree by the series' rule (is_person), and whose suffix agrees. 'Sr.' and
    'II' are the name written bare, as Part III writes a father; 'Jr.' takes a bare form only where no form of the name
    carries 'Jr.' and the son is not one sources/app-matches.yaml keeps strict (Humphrey, Russell: Part III writes
    them bare); a bare name takes a 'Jr.' form only where no bare form of the name fits (Connally). A source may drop
    a first initial the series writes (Sargent Shriver), or, where nothing else fits, give the middle name he went by
    where the series writes it as an initial (Vance Hartke: 'Hartke, Rupert V.'); the rosters' go-by name in parentheses is a form ('Symington,
    William S. (Stuart)'). A name in its own order (no comma) is
    looked up as written. Of several
    persons, the one a form of whose given names is the same; else None. The White House recordings' speakers and the Sunday
    programs' guests are matched so."""
    def make():
        sfx = re.compile(r"(?:,\s*|\s+)(Jr\.|Sr\.|II|III|IV)$")

        def parts(n):                    # 'Boggs, Thomas H., Sr.' -> ('Boggs', 'Thomas H.', 'Sr.')
            n = re.sub(r"\s*[“\"][^”\"]*[”\"]|\s*\([^)]*\)", "", n).strip()
            if "," not in n:
                return None
            sur, given = [x.strip() for x in n.split(",", 1)]
            suf = None
            m = sfx.search(given)
            if m:
                suf, given = m.group(1), given[:m.start()].strip().rstrip(",")
            m = sfx.search(sur)
            if m:
                suf, sur = m.group(1), sur[:m.start()].strip()
            return (sur, given, suf) if sur and given else None
        bare = lambda s_: None if s_ in (None, "Sr.", "II") else s_
        strict = {n for n, v in (store.load_yaml(os.path.join(store.ROOT, "sources", "app-matches.yaml")) or {}).items()
                  if isinstance(v, dict) and v.get("strict")}
        forms = {}                       # folded surname: [(person, given, suffix)]
        for p in everyone(series):
            for n in dict.fromkeys(list(p.get("names") or []) + [p["name"]]):
                x = parts(n)
                if x:
                    forms.setdefault(fold(x[0]), []).append((p, x[1], bare(x[2])))
                    m = re.search(r"\(([A-Z][\w'’.\- ]+)\)", n)   # the roster's go-by name: 'William S. (Stuart)'
                    if m:
                        forms[fold(x[0])].append((p, m.group(1), bare(x[2])))
        memo = {}

        def who(s_):
            if s_ in memo:
                return memo[s_]
            x = parts(s_)
            res = None
            if not x and s_.strip():             # a name in its own order ('Trần Lệ Xuân'): as written, or folded
                from . import namelinks
                res = namelinks.person(series, s_)
            if x:
                sur, given, suf = x
                # the given names agree; or the source drops a first initial the series writes ('Sargent' for
                # 'R. Sargent', 'Stuart' for 'W. Stuart')
                fits = [(p, g, sf) for p, g, sf in forms.get(fold(sur), [])
                        if is_person(f"{given} {sur}", sur, g)
                        or re.match(r"^[A-Z]\.\s+\S", g) and is_person(f"{given} {sur}", sur, re.sub(r"^[A-Z]\.\s+", "", g))]
                if not fits and re.fullmatch(r"[A-Z][a-z]+", given):
                    # only then, the middle name he went by, the series writing it as an initial ('Vance' for 'Rupert V.')
                    fits = [(p, g, sf) for p, g, sf in forms.get(fold(sur), [])
                            if re.fullmatch(rf"[A-Z][a-z]+ {given[0]}\.", g)]
                want = bare(suf)
                cands = {id(p): p for p, g, sf in fits if sf == want}
                if not cands and want == "Jr." and not any(sf == "Jr." for _, _, sf in fits):
                    cands = {id(p): p for p, g, sf in fits if sf is None and p["name"] not in strict}
                if not cands and want is None and not any(sf is None for _, _, sf in fits):
                    cands = {id(p): p for p, g, sf in fits if sf == "Jr." and p["name"] not in strict}
                if len(cands) > 1:                   # of several, the one a form of whose names is the same
                    same = {id(p) for p, g, sf in fits if fold(g) == fold(given) and id(p) in cands}
                    cands = {k: v for k, v in cands.items() if k in same}
                cands = list(cands.values())
                res = cands[0]["name"] if len(cands) == 1 else None
            memo[s_] = res
            return res
        return who
    return cached("person-named", make)(s)


def recording_speakers(series):
    """{the name an entry is filed under: [recording]} for the White House recordings PRDE catalogues
    (daybook/recordings, tools/daybook/make_recordings.py), each speaker matched by person_named."""
    def make():
        from . import daybook
        out, names = {}, {}
        for x in daybook.load()[0]:
            if x.get("src") == "prde":
                for s in x.get("speakers", []):
                    if s not in names:
                        names[s] = person_named(series, s)
                    if names[s]:
                        out.setdefault(names[s], []).append(x)
        return out
    return cached("recording-speakers", make)


FTN_BOOK = "<i>Face the Nation, 1954–1970: Index</i> (1972)"
SPIVAK = ('Library of Congress, Prints and Photographs Division, <i>Visual Materials from the Lawrence E. Spivak '
          'Papers</i>, LOT 13025')
SPIVAK_URL = "https://hdl.loc.gov/loc.pnp/eadpnp.pp020019"


def tv_programs(series, name):
    """The Sunday interview programs the person was a guest on (daybook/sunday.yaml), by date, each guest matched by
    person_named."""
    def make():
        from . import daybook
        out = {}
        for d, rows in sorted(daybook.programs().items()):
            for r in rows:
                for g in r.get("guests", []):
                    who = person_named(series, g)
                    if who:
                        out.setdefault(who, []).append((r, g))
        return out
    return cached("tv-guests", make).get(name, [])


def tv_list(series, name):
    """(items, sources): one item a program, 'Face the Nation (CBS), June 5, 1960.', with a Check where the TV listings
    name another guest; under the list, on one line, a sentence a program naming its source, not a cite on each item."""
    items, shows, listed = [], set(), False
    for r, g in tv_programs(series, name):
        shows.add(r["show"])
        listed |= r.get("src") == "listings"
        mark = " From the TV listings." if r.get("src") == "listings" else ""
        check = f' {esc(r["check"])}' if r.get("check") else ""
        items.append(f'<i>{esc(r["show"])}</i> ({esc(r["network"])}), {fmt(r["date"])}.'
                     + (f'<span class="lvc">{mark}{check}</span>' if mark or check else ""))
    src = []
    if "Face the Nation" in shows:
        src.append(f"<i>Face the Nation</i> interviews from {FTN_BOOK}.")
    if "Meet the Press" in shows:
        src.append(f"<i>Meet the Press</i> interviews from {a(SPIVAK_URL, SPIVAK)}"
                   + ("; one from the TV listings." if listed else "."))
    return items, src


def tv_sentences(series, name):
    """An office the Face the Nation index gives the person where the owner asked for it (FTN_ROLES in
    tools/daybook/make_sunday.py), as a sentence of the Life cited to the index by page."""
    out = []
    for r, g in tv_programs(series, name):
        role = (r.get("roles") or {}).get(g)
        if role:
            out.append(sent(r["date"], f'{esc(role["as"])}, {fmt(r["date"])}.', [f'{FTN_BOOK} {role["page"]}'],
                            kind="tv", dates={r["date"]}))
    return out


def recordings_list(series, name):
    """The White House recordings the person speaks on, by year: PRDE's title, linked to the free page at the Miller
    Center where there is one (tools/bib/daybook.py, free), the day and time, the tape, and PRDE's page.
    Not in a President's own entry: the recordings are his, and the calendar's days list them."""
    sur, given = split_name(name)[:2]
    if any(fold(n.split()[-1]) == fold(sur) and fold(n.split()[0]) == fold((given.split() or [""])[0])
           for n, _, _ in PRESIDENTS):
        return []
    by_year = {}
    for x in recording_speakers(series).get(name, []):
        when = fmt(x["date"]) + (f', {x["time"]}' if x.get("time") else "")
        title = a(x["free"]["url"], esc(x["title"])) if x.get("free") else esc(x["title"])
        by_year.setdefault(x["date"][:4], []).append(
            f'{title} ({when}), <span class="lvc">' + (f'{esc(x["tape"])}, ' if x.get("tape") else "")
            + f'{a(x["url"], "PRDE")}' + ("" if x.get("free") else " (PRDE only)") + "</span>.")
    return [f'<b>{y}</b>' + "".join(f'<span class="lvad">{x}</span>' for x in v) for y, v in by_year.items()]


# ---------------------------------------------------------------- the entry

def person_for(series, name):
    """The person (people()) a name given on the command line is: the one holding it as written, else one whose
    names it agrees with."""
    allp = everyone(series)
    return (next((p for p in allp if name in p["names"]), None)
            or next((p for p in allp if same_person(p["sur"], p["given"], *split_name(name))), None)
            or {"name": name, "sur": split_name(name)[0], "given": split_name(name)[1], "names": {name}})


def namesakes(series):
    """(surname, first given name) held by more than one person: there a bare name in the returns is not taken."""
    def make():
        n = {}
        for p in cached("people", lambda: people(series)):
            k = (fold(p["sur"]), (gtoks(p["given"]) or [""])[0])
            n[k] = n.get(k, 0) + 1
        return {k for k, v in n.items() if v > 1}
    return cached("namesakes", make)


def person_suffix(series, p):
    """(suffix, strict): the person's Jr., II, III or IV, if any name gives one; strict where a namesake has his own
    entry, so a bare name elsewhere is the namesake's."""
    sfx = next((suffix(n) for n in sorted(p["names"]) if suffix(n) not in ("", "Sr")), "")
    sur, given = split_name(p["name"])
    return sfx, bool(sfx) and (fold(sur), (gtoks(given) or [""])[0]) in namesakes(series)


def death_day(e):
    """The day of the person's own death the Directory gives ('died in Dallas, Tex., November 22, 1963'; 'until his
    death in Knoxville, Tenn., January 7, 1964'), the last such; not 'the vacancy caused by the death of' another."""
    if not e:
        return None
    ms = re.findall(r"(?:\bdied\b|\buntil (?:his|her) death\b)[^;]*?\b(January|February|March|April|May|June|July|"
                    r"August|September|October|November|December) (\d{1,2}), (\d{4})", e["text"])
    return f"{ms[-1][2]}-{FULL[ms[-1][0]]:02d}-{int(ms[-1][1]):02d}" if ms else None


def last_day(rp, names):
    """The last day the series shows the person alive: his last seat at an opening, the end of his last office (its
    start where it has no end)."""
    days = [str(d) for d, *_ in rp] + [t if t != "9999" else f for f, t in held_spans(names)]
    return max(days) if days else None


def alive_day(rp, names):
    """The first day the series shows the person alive: his first seat at an opening, his first office."""
    days = [str(d) for d, *_ in rp] + [f for f, t in held_spans(names)]
    return min(days) if days else None


def held_spans(names):
    """[(from, to)]: the person's tenures in the Executive roster, ex officio offices aside."""
    out = []
    for u, o, h in [x for n in names for x in holders_of(split_name(n)[0]) if x[2]["name"] == n]:
        if o.get("appt") != "XO":
            # the days he was surely in office: a date by year or month only, its latest day for the start and its
            # earliest for the end ('1966' begins Dec. 31, 1966)
            f, t = str(h.get("from") or h.get("seen") or ""), str(h.get("to") or h.get("last") or "9999")
            if not f:
                continue
            f = f if len(f) == 10 else (f + "-12-31" if len(f) == 4 else f + "-31")
            t = t if len(t) == 10 or t == "9999" else (t + "-01-01" if len(t) == 4 else t + "-01")
            out.append((f, t))
    return out


def full_givens(names):
    """The full given names the rosters record for the person's names ('Edward Lewis'): the Executive roster's and
    the Congress rosters'."""
    out = []
    for u, o, h in [x for n in names for x in holders_of(split_name(n)[0]) if x[2]["name"] == n]:
        if h.get("given"):
            out.append(h["given"])

    def make():
        idx = {}
        for f in sorted(os.listdir(os.path.join(store.ROOT, "congress"))):
            if re.match(r"\d\d\.yaml$", f):
                d = store.load_yaml(os.path.join(store.ROOT, "congress", f)) or {}
                for r in (d.get("house") or []) + (d.get("senate") or []):
                    if r.get("name") and r.get("given"):
                        idx.setdefault(r["name"], r["given"])
        return idx
    out += [cached("roster-givens", make)[n] for n in names if n in cached("roster-givens", make)]
    return out


def person_races(series, p):
    """(roster pointers, Directory entry, election sentences) for a person: the races the returns give him."""
    return cached(("person-races", p["name"]), lambda: _person_races(series, p))


def _person_races(series, p):
    if p.get("reg"):                     # the register's: no roster, races or Directory (people.yaml)
        return [], None, []
    name, names = p["name"], p["names"]
    sur, given = split_name(name)
    sfx, strict = person_suffix(series, p)
    rp = roster_pointers(sur, given, names)
    member = bool(rp)
    e = bd_entry(sur, given, member, () if member else person_words(sur, given, names, part3_roles(series, names)), sfx,
                 alive_day(rp, names))
    races = election_sentences(sur, given, sfx, strict, [split_name(n)[1] for n in names] + full_givens(names),
                               held_spans(names), {(c, ch, st) for _, c, ch, st, *_ in rp}, names, e, last_day(rp, names))
    return rp, e, races + primary_rows(series, name) + governor_rows(series, name)


def governor_rows(series, name):
    """The general elections for governor whose returns name the person (elections/governors.yaml; governors.py):
    a row each in the record, by date: the race, the date linked to the calendar's entry for the day, every candidate
    with votes and share, the person in bold, the source the race's article gives. One sentence each in the Life."""
    from . import governors as G, namelinks
    from .congress import BLUEBOOK
    from .elections import pct_text

    def index():
        G.SERIES = series
        out = defaultdict(list)
        for r in G.load().get("races") or []:
            for x in G.candidates(r):
                if G.OTHERS.match(x["name"]):
                    continue
                who = namelinks.written(series, x["name"])
                sfx = lambda n: (re.search(r"\b(Jr|Sr|II|III|IV)\.?$", n.strip()) or [None, ""])[1]
                if who and sfx(who) == sfx(x["name"]):
                    out[who].append((r, x["name"]))
        return out
    days = cached("governor-days", lambda: G.tagged(series))
    res = []
    for r, me in cached("governor-index", index).get(name, []):
        cl = G.candidates(r)
        cs = []
        for x in cl:
            nm = f"<b>{esc(x['name'])}</b>" if x["name"] == me else G.name_html(x["name"])
            pa = f' <span class="lvpa">{esc(", ".join(x["parties"]))}</span>' if x["parties"] else ""
            v = f'{x["votes"]:,}' if x["votes"] is not None else ""
            cs.append(f'<span class="lvn">{nm}{pa}</span><span class="lvv">{v}</span>'
                      f'<span class="lvs">{pct_text(x["pct"]) if x["pct"] is not None else "—"}</span>')
        mine = next(x for x in cl if x["name"] == me)
        eid = days.get(r["date"])
        el = ptr(f"{SITE}cal.html#{eid}", fmt(r["date"])) if eid else esc(fmt(r["date"]))
        src = G.source_html(r) or "Wikipedia"
        state = BLUEBOOK.get(r["st"], r["st"])
        what = "elected" if mine["won"] else "not elected"
        res.append(sent(r["date"], f"Candidate for governor of {r['state']}, {fmt(r['date'])}: {what}.", [src], [],
                        para=True, kind="election", dates={r["date"]}))
        res[-1]["row"] = {"cong": None, "ch": "g", "st": r["st"], "date": r["date"], "election": el,
                          "seat": f"Governor, {state}", "result": "", "cands": cs, "src": src}
    return res


def primary_rows(series, name):
    """The presidential primaries in which CQ prints the person (elections/pres-primaries.yaml; primaries.py, STYLE 6):
    a row each in the record, by date: the party's primary in the State, the date linked to the calendar's entry for
    the day, every candidate with votes and CQ's share, the person in bold, the pinpoint cite. Not in the running
    text."""
    from . import primaries as Q, namelinks
    from .congress import BLUEBOOK
    from .elections import pct_text

    def index():
        Q.SERIES = series
        out = defaultdict(list)
        for y, Y in sorted(Q.load().items()):
            for r in Y["races"]:
                for p_ in "RD":
                    for x in Q.rows_of(r, p_):
                        who = Q.person_of(y, x["n"])
                        if who and (y, r["date"], r["st"], p_) not in [(a_[0], a_[1]["date"], a_[1]["st"], a_[2]) for a_ in out[who]]:
                            out[who].append((y, r, p_, x))
        return out
    days = cached("primary-days", lambda: {d: eid for (k, d), eid in Q.tagged(series).items() if k == "day"})
    res = []
    for y, r, p_, me in cached("primary-index", index).get(name, []):
        cs = []
        for x in sorted(Q.ranked(y, r, p_), key=lambda x: x["i"]):
            sh = Q.share(x)
            if x is me or x["n"] == me["n"]:
                nm = f"<b>{esc(Q.who(y, x['n']))}</b>"
            else:
                nm = Q.name_html(y, x)
            wi = ' <span class="lvpa">write-in</span>' if x["wi"] else ""
            cs.append(f'<span class="lvn">{nm}{wi}</span><span class="lvv">{x["v"]:,}</span>'
                      f'<span class="lvs">{pct_text(sh) if sh is not None else "—"}</span>')
        eid = days.get(r["date"])
        el = ptr(f"{SITE}cal.html#{eid}", fmt(r["date"])) if eid else esc(fmt(r["date"]))
        src = esc(Q.cite(r))
        res.append(sent(r["date"], f"{Q.PARTY[p_]} presidential primary, {fmt(r['date'])}.", [src], [],
                        para=True, kind="election", dates={r["date"]}))
        res[-1]["row"] = {"cong": None, "ch": "q", "st": r["st"], "date": r["date"], "election": el,
                          "seat": f"{Q.PARTY[p_]} presidential primary, {BLUEBOOK.get(r['st'], r['st'])}", "result": "",
                          "cands": cs, "src": src}
    return res


def race_people(series):
    """{(year, race key, candidate as the returns write him): the person's name}: every race a name entry gives its
    person and something confirms (not 'Check'), for linking the election tables to the entries."""
    def make():
        out = {}
        for p in cached("people", lambda: people(series)):
            for s_ in person_races(series, p)[2]:
                r = s_.get("row")
                if r and r.get("key") and not r.get("check"):
                    out[(r["date"][:4], r["key"], r["n"])] = p["name"]
        return out
    return cached("race-people", make)


def page_entries(series, ptrs, p, only=None):
    """(Part III and subject entries, calendar entries): what a person's Names page points to (only: calendar_of's)."""
    name = p["name"]
    sfx, strict = person_suffix(series, p)
    # Part III's pointers go by surname and first name: a person Part III does not hold, whose namesake it does
    # (Harry F. Byrd, Jr.; Adlai E. Stevenson III), has none
    def ok(s_):
        es = suffix(re.sub(r"\s*\([^)]*\)\s*$", "", plain(s_)))
        return es == sfx if es not in ("", "Sr") else not strict
    subs = subjects(ptrs, name, ok)
    cal = calendar_of(ptrs, [x for x in subs if (x[1].code or "").startswith("III")], key_of(name), series, only)
    return subs, cal


JOINED = "names-joined"


def joined_problems(series, linker):
    """A Names page that shows a namesake's calendar entries (the owner, Dec. 9, 2026, on Bob Moses and Robert Moses:
    "many (? most?) of the entries were mistagged ... Can we catch it in the future?"). Part III's pointers go by
    surname and first name, so two persons who share them (Robert P. Moses, Robert Moses) can each draw the other's
    entries. For each such pair: an entry on one's page that carries the other's name: tag and not his own."""
    from .congress import Pointers
    ptrs = Pointers(series, linker)
    groups = defaultdict(list)
    for p in everyone(series):
        ks = ptrs.keys(p["name"])[0]
        if ks:
            groups[ks[0]].append(p)
    out = []
    for k, ps in groups.items():
        if len(ps) < 2:
            continue
        keys = {key_of(p["name"]) for p in ps}
        for p in ps:
            mine = key_of(p["name"])

            def theirs(e):
                tags = {str(t)[5:] for t in e.get("tags") or [] if str(t).startswith("name:")}
                return None if mine in tags else (tags & keys) - {mine}
            for e in page_entries(series, ptrs, p, theirs)[1]:
                out.append((e["id"], f"shown on {p['name']}'s Names page, but tagged for {', '.join(sorted(theirs(e)))}"))
    return out


def entry(series, linker, ptrs, p, pieces=None):
    """The person's name entry, from its pieces where the caller has them."""
    head, life, tail = pieces or entry_pieces(series, linker, ptrs, p)
    return "\n".join(head + (["<h3>Life</h3>" + "".join(h for _, h in life)] if life else []) + tail)


def entry_pieces(series, linker, ptrs, p):
    """A person's name entry in three: ([its head's elements], [(year, html)] its Life's paragraphs and day blocks,
    [the rest's elements, to the section's close]); entry() joins them, and a person's entry in years is cut at its
    Life's years (pages.py, STYLE 6). No Life where it has no words."""
    if isinstance(p, str):
        p = person_for(series, p)
    name, names = p["name"], p["names"]
    sur, given = split_name(name)
    sfx, strict = person_suffix(series, p)
    subs, cal = page_entries(series, ptrs, p)
    if p.get("frus") or p.get("reg"):    # a person FRUS's lists, or the register, alone give: no roster, races or Directory
        rp, e, races = [], None, []
        structured = calendar_sentences(ptrs, cal, key_of(name))
    else:
        rp, e, races = person_races(series, p)
        structured = (office_sentences(sur, given, names) + vote_sentences(p["names"]) + races
                      + calendar_sentences(ptrs, cal, key_of(name)) + pocom_sentences(p, bool(e)) + tv_sentences(series, name))
    record = [s_["row"] for s_ in structured if s_.get("row")]
    structured = [s_ for s_ in structured if s_["kind"] != "election"]
    life = merge(structured, bd_sentences(e) if e else [], [])
    # the Directory's account of service in Congress opens a paragraph, with its own source block
    for s_ in life:
        if s_["kind"] == "bd" and re.match(r"(Elected|Appointed|Was elected|Successfully contested)\b", s_["text"]) \
                and re.search(r"Congress|Senate|House", s_["text"]):
            s_["para"] = True
            break
    works = series_works(series, linker, ptrs, name, subs, strict)
    sent_, named = frus_lists(name)
    ppp = app_list(name, sur)
    rec = recordings_list(series, name)
    tv, tv_src = tv_list(series, name)
    from . import nametip                    # a Chinese, Japanese or Korean name's characters (nametip.py, STYLE 2)
    out = [f'<section class="lv" id="{key_of(name)}"><h2 id="{key_of(name)}-h" data-crumb="{esc(name)}">{esc(name)}{esc(nametip.beside(key_of(name), name))}</h2>']   # the top bar: the name as the header gives it (Nov. 22)
    # the keys of the forms joined in this entry (frus_groups) stay anchors on it
    out[0] += "".join(f'<span id="{esc(k)}"></span>' for k in frus_keys_of(key_of(name)) if k != key_of(name))
    if e:
        head = re.split(r";\s+", e["text"])[0]
        # from the description's article: the name's 'Jr.' and its '(brother of …)' left out
        m = re.search(r", ((?:an?|the) [A-Z0-9].*)", re.sub(r"\([^)]*\)|\[[^]]*\]", "", head))
        desc = (m.group(1) if m else (head.split("), ", 1)[-1] if "), " in head else head.split(", ", 2)[-1])).strip(" .")
        desc = re.sub(r" and (?:an?) ", " and ", re.sub(r"^(?:an?) ", "", desc))   # 'Senator from Minnesota and Vice President' 
        desc = bd_style(desc)
        out.append(f'<p class="lvd">{esc(desc[0].upper() + desc[1:])}. <span class="lvc">{bd_cite(e)}.</span></p>')
    shown = None                         # the pointer the role line already gives, not repeated below it
    if p.get("frus"):
        out += frus_roles(name)
    if not e:
        roles = [(l, s_, x) for l, s_, x in subs if (s_.code or "").startswith("III") and x.get("r")]
        if roles:
            l, s_, x = roles[0]
            shown = ptr(f"{SITE}{l.key}.html#{x['id']}", f"{esc(l.abbr)} {esc(s_.code)}")
            out.append(f'<p class="lvd">{to_html(x["r"])}. <span class="lvq">{shown}</span></p>')
    if not p.get("frus"):                # a person the series holds: what FRUS 1958–60's lists call him (the owner,
        out += frus_roles(name, "frus1958-60")   # Dec. 3, 2026: "have the substance of those identifiers in their Name entry")
    pts = [p_ for p_ in series_lines(subs, cal) if p_ != shown]
    if pts:
        out.append('<p class="lvs">In the series: ' + "; ".join(pts) + ".</p>")
    chunks = life_chunks(life)
    if not re.sub(r"<[^>]+>|\s", "", "".join(h for _, h in chunks)):    # no heading over an empty life
        chunks = []
    head, out = out, []
    out.append(record_html(record, rp))

    def section(title, items, empty="None in the series.", cls="lvb", fold=None, foot=()):
        if not items:                    # an empty section is left out
            return
        body = f'<ul class="{cls}">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"
        body += f'<p class="lvc lvf2">{" ".join(foot)}</p>' if foot else ""   # the sources of the whole list, one line
        if fold:                         # the long lists closed until opened
            out.append(f'<details class="lvz"><summary><h3>{title}</h3> <span class="lvc">{fold}</span></summary>{body}</details>')
        else:
            out.append(f"<h3>{title}</h3>" + body)
    from . import committee_rosters             # his committees across the Congresses (its STYLE 4)
    cm_items, cm_foot = committee_rosters.person_items(rp, names, SITE)
    section("Committees", cm_items, foot=cm_foot)
    kinds = lambda k: [w for w in works if w[0] == k]
    g_own, g_prim, g_about = grouped(kinds("own")), grouped(kinds("primary")), grouped(kinds("about"))
    every = g_own + g_prim + g_about
    bown, babout = bd_bib(e, sur, every)
    n1, n2 = len(g_own), len(g_own) + len(g_prim)
    g_own, g_prim, g_about = every[:n1], every[n1:n2], every[n2:]
    section("Publications", by_date(g_own + bown))
    ns = sum(x.count('class="lvg"') for x in sent_)
    section("FRUS documents sent", sent_, "None found.", "lvb lvnb", fold=f"{ns:,}" if len(sent_) > 20 else None)
    section("Oral histories given, papers, and other primary sources", by_date(g_prim))
    nf = sum(x.count(" ") + 1 for x in re.findall(r'class="lvf" data-v="[^"]*">([^<]*)<', "".join(named)))
    section("FRUS documents that name", named, "None found.", "lvb lvf lvnb",
            fold=f"{nf:,} in {len(named)} {'volume' if len(named) == 1 else 'volumes'}")
    na = sum(x.count('class="lvad"') for x in ppp)
    section("Presidential documents that name", ppp, "None found.", "lvb lvf lvy", fold=f"{na:,}")
    from . import committees              # the Daily Digest's meetings he testified at (committees.py, STYLE 3)
    cm = committees.testimony_list(series, name, SITE)
    section("Testimony before Congress", cm, "None found.", "lvb lvnb", fold=f"{len(cm):,}" if len(cm) > 12 else None,
            foot=("From the Daily Digest of the <i>Congressional Record</i>, bound edition, by page.",) if cm else ())
    from . import hearings                # the printed hearings on his nominations (hearings.py, STYLE 1)
    nh = hearings.person_items(series, name, SITE)
    section("Nomination hearings", nh, "None found.", "lvb lvnb", foot=(hearings.FOOT,) if nh else ())
    section("Television interviews", tv, "None found.", "lvb lvnb", fold=f"{len(tv):,}" if len(tv) > 12 else None,
            foot=tv_src)
    nr = sum(x.count('class="lvad"') for x in rec)
    section("White House recordings", rec, "None found.", "lvb lvf lvy", fold=f"{nr:,}")
    section("Secondary sources", by_date(g_about + babout))
    out.append("</section>")
    return head, chunks, out


CSS = """<style>
/* Names (tools/bib/lives.py) */
.lv .cmh{font-variant:small-caps;text-transform:lowercase;letter-spacing:.02em}
.lv h2{margin-top:2rem}
.lv h3{font-size:.8rem;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin:1.4rem 0 .4rem}
.lvd{font-size:.95rem}
.lv p.lvf2{margin:.3rem 0 0;font-size:.8rem}
p.lvd{margin:.6rem 0 .2rem}
.lvs{font-size:.82rem;color:var(--muted)}
p.lvs{margin:.2rem 0 .9rem}
/* the A-Z bar: 1rem, the letters set apart by 0.36em, a third more than the gap they had spread across the column at
   1.6rem (0.27em) */
div.azw{margin:.4rem 0 .8rem}
p.az{display:flex;flex-wrap:wrap;gap:0 .36em;margin:0;font-family:var(--sans);font-weight:600;font-size:1rem;line-height:1.4}
p.az a{color:var(--muted);text-decoration:none}
p.az a:hover{color:var(--ink);text-decoration:underline;text-decoration-thickness:1px}
p.az span{color:var(--ink)}
.lvl{margin:.5rem 0;line-height:1.55}
ul.lvx{list-style:none;margin:.3rem 0 1rem;padding:0;columns:2;column-gap:1.5rem;font-size:.92rem;line-height:1.5}
ul.lvx li{break-inside:avoid;padding-left:1em;text-indent:-1em}
ul.lvx a{color:var(--ink);text-decoration:none}
ul.lvx a:hover{text-decoration:underline;text-decoration-color:var(--muted)}
.lvtw{overflow-x:auto;-webkit-overflow-scrolling:touch;margin:.3rem 0 .8rem}
table.lvt{border-collapse:collapse;font-size:.82rem;line-height:1.35;min-width:100%}
table.lvt th{font-family:var(--sans);font-size:.7rem;font-weight:600;letter-spacing:.04em;text-transform:uppercase;
  color:var(--muted);text-align:left;border-bottom:1px solid var(--rule,#ccc);padding:.25rem .5rem .25rem 0;white-space:nowrap}
table.lvt td{vertical-align:top;padding:.3rem .6rem .3rem 0;border-bottom:1px solid var(--rule,#e5e5e5)}
table.lvt td:nth-child(1){white-space:nowrap}
table.lvt td:nth-child(3){padding-right:0}
table.lvt b{font-weight:600}
table.lvt .lvcs{display:grid;grid-template-columns:minmax(6em,1fr) auto auto;column-gap:.7em}
table.lvt .lvv,table.lvt .lvs{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}
table.lvt .lvs,table.lvt .lvpv{color:var(--muted)}
table.lvt .lvpa{font-family:var(--sans);font-size:.78em;color:var(--muted)}
table.lvt .lvs{min-width:3.2em}
table.lvt .lvs2{padding-top:1.35em}
@media (max-width:520px){table.lvt .lvcs{grid-template-columns:minmax(6em,1fr) auto}table.lvt .lvn{grid-column:1;grid-row:span 2}
  table.lvt .lvv,table.lvt .lvs{grid-column:2}table.lvt .lvs2{padding-top:0}}
table.lvt .lvpl{grid-column:1/-1;font-family:var(--sans);font-size:.72em;letter-spacing:.04em;text-transform:uppercase;
  color:var(--muted);padding-top:.75em}
table.lvt .lvpl:first-child{padding-top:0}
table.lvt .lvcut{grid-column:1/-1;border-top:1px dashed var(--muted);opacity:.6;margin:.2em 0}
table.lvt .lvts{display:block}
table.lvt .lvts,table.lvt .lvts a{color:var(--muted);font-size:.92em}
table.lvt td a.lvp{font-size:.9em}
.lvc{font-size:.85em;color:var(--muted)}
.lvc a{color:inherit}
/* pointers into the series: sans serif, not underlined, as the headings */
a.lvp,span.lvp{font-family:var(--sans);font-size:.74em;font-weight:600;letter-spacing:.01em;color:var(--muted);text-decoration:none}
a.lvp:hover{color:var(--ink);text-decoration:underline}
.lvq{white-space:normal}
.lvq a.lvp{margin-left:.15em}
ul.lvb{margin:.2rem 0 .6rem;padding-left:1.1rem;font-size:.9rem;line-height:1.45}
ul.lvb li{margin:.25rem 0}
ul.lvf{font-size:.84rem}
ul.lvy{list-style:none;padding-left:0}
ul.lvy li{margin:.35rem 0}
ul.lvy .lvad{display:list-item;list-style:disc;margin:.35rem 0 0 1.1rem}
ul.lvy b+.lvad{margin-top:0}
ul.lvnb li{margin:.35rem 0}
.lvn{font-size:.85rem;color:var(--muted)}
details.lvz>summary{cursor:pointer;list-style:none;border-top:1px solid var(--rule);margin-top:1.4rem;padding-top:.6rem}
details.lvz>summary h3{display:inline;border-top:0;margin:0;padding-top:0}
details.lvz>summary::before{content:"▸ ";color:var(--muted)}
details.lvz[open]>summary::before{content:"▾ "}
</style>
<script>
/* the FRUS document numbers, linked when their list is first opened */
function lvLink(d) {
  if (d.dataset.done) return;
  d.dataset.done = 1;
  d.querySelectorAll("span.lvg").forEach(function (s) {
    s.innerHTML = '<a href="https://history.state.gov/historicaldocuments/' + s.getAttribute("data-v") + '/d' +
      s.getAttribute("data-n") + '">' + s.innerHTML + '</a>';
  });
  d.querySelectorAll("span.lvf").forEach(function (s) {
    var v = s.getAttribute("data-v");
    s.innerHTML = s.textContent.trim().split(/\\s+/).map(function (n) {
      return '<a href="https://history.state.gov/historicaldocuments/' + v + '/d' + n + '">' + n + '</a>';
    }).join(", ");
  });
}
document.addEventListener("toggle", function (ev) {
  var d = ev.target;
  if (d.open && d.classList && d.classList.contains("lvz")) lvLink(d);
}, true);
/* the short lists, never folded, linked at once */
document.addEventListener("DOMContentLoaded", function () {
  document.querySelectorAll(".lv ul.lvb").forEach(function (u) {
    if (!u.closest("details.lvz")) lvLink(u);
  });
});
</script>"""


INTRO = ['<p class="lede">A name entry for each person in the series, the Executive roster, the Congresses at '
         "their openings, and the lists of persons of FRUS, 1952–76 (there, the list's description of the person, "
         "volume by volume): the life, each fact with its source; then the person's publications and papers, the FRUS "
         "documents the person sent, the works on the person, and the FRUS and presidential documents that name the "
         "person.</p>",
         '<p class="logic">Sources: BD, the ' + to_html(BD_CITE) + ", by page; CDir., the *Congressional "
         "Directory*; CR, the *Congressional Record*; FR, the *Federal Register*; DSB, the *Department of State "
         "Bulletin*; GOM, the *Government Organization Manual*; Clerk, Election Statistics, the Clerk of the House's "
         "*Statistics of the Presidential and Congressional Election* of that year, by page; CQ Guide 6th (2010), "
         "Congressional Quarterly, *Guide to U.S. Elections*, 6th ed. (2010), by page; FRUS, by subseries, "
         "volume, and document; Pub. Papers, the *Public Papers of the Presidents*, GPO's volumes on govinfo, by "
         "the volume's years and page (\"1961 Pub. Papers 1\"); APP, the American Presidency Project (a document the "
         'Public Papers do not print, and the campaign documents). Pointers into the series: <span class="lvp">Exec.</span>, the Executive '
         'Branch at the term named; <span class="lvp">Cong.</span>, a Congress at its opening; '
         '<span class="lvp">Election</span>, the election\'s block; <span class="lvp">Cal.</span>, the '
         "calendar.</p>"]
INTRO = [re.sub(r"\*([^*]+)\*", r"<i>\1</i>", x) for x in INTRO]      # the series' *Title* as italics


def letter_of(p):
    return (fold(p["sur"])[:1] or "x").lower()


def page(series, linker, template, names):
    """One page for the persons named ('Humphrey, Hubert H.')."""
    from .congress import Pointers
    global SERIES_FOR_LINKS
    SERIES_FOR_LINKS = series
    ptrs = Pointers(series, linker)
    main = ["<h1>Names</h1>"] + INTRO + [entry(series, linker, ptrs, n) for n in names]
    return wrap(template, "Names", main)


def wrap(template, title, main):
    pg = open(template, encoding="utf-8").read()
    pg = pg.replace("{{page_title}}", title).replace("{{main}}", "\n".join(main))
    from . import daybook, dateline, footnotes, permalink   # the permalink mark's style, where the page has marks
    if 'class="fm"' in pg:               # (permalink.py); the footnotes', where it has footnotes (footnotes.py)
        pg = pg.replace("</head>", footnotes.STYLE + "\n</head>", 1)
    if '<div class="day' in pg:          # the calendar's day blocks and datelines (STYLE 9)
        pg = pg.replace("</head>", daybook.STYLE + dateline.STYLE + "\n</head>", 1)
        pg = pg.replace("</body>", dateline.SCRIPT + "\n</body>", 1)   # the tap that opens a rubric cut short
    return permalink.inject(pg.replace("</body>", CSS + "\n</body>", 1))


def pages(series, linker, template):
    """{file name: html}: names.html, the index of names by letter; names-a.html ... names-z.html, the entries (a letter
    over the pages' budget in surname ranges, names-ma-mc.html ...: tools/bib/pages.py; its letter's old page then
    forwards); and lives.html, lives-a.html ..., the pages' old names, sending a reader on (anchor kept)."""
    from .congress import Pointers
    from . import pages as PG
    global SITE, SERIES_FOR_LINKS
    SERIES_FOR_LINKS = series
    ptrs = Pointers(series, linker)
    allp = everyone(series)
    by_letter = {}
    for p in allp:
        by_letter.setdefault(letter_of(p), []).append(p)
    filed = {key_of(p["name"]): letter_of(p) for p in allp}
    from . import par
    out, aliases = par.Packed(), {}                  # compressed until they are written (par.py, STYLE 4)
    index = ["<h1>Names</h1>"] + INTRO + [f'<p class="logic">{len(allp):,} persons.</p>']
    seq = PG.names_sequence(sorted(by_letter))       # every page in order: a letter, or its ranges (STYLE 7)

    def home(p):
        return PG.names_page(letter_of(p), key_of(p["name"]))

    def nav(cur=None, part=None):
        """The letters across the column, the page's own letter unlinked (STYLE 7); a letter in ranges, the ranges
        under it, the page's own unlinked."""
        h = '<div class="azw"><p class="az">' + "".join(
            f'<span aria-current="page">{L.upper()}</span>' if L == cur else
            f'<a href="{PG.names_page(L, "")}.html">{L.upper()}</a>'
            for L in sorted(by_letter)) + "</p>"
        if cur and PG.names_parts(cur):
            h += '<p class="az azr">' + "".join(
                f'<span aria-current="page">{lab}</span>' if pg == part else
                f'<a href="{pg}.html">{lab}</a>' for pg, lab in PG.names_bar(cur)) + "</p>"
        return h + "</div>"

    def names_list(ps, here):
        """The index's list for a letter: on the index, links to the letter's page; on that page, to its anchors."""
        return '<ul class="lvx">' + "".join(
            f'<li><a href="{"" if here else f"{home(p)}.html"}#{key_of(p["name"])}" data-rg="nm:{key_of(p["name"])}">'
            f'{esc(p["name"])}</a></li>'
            for p in ps) + "</ul>"
    measured = {}                       # a person alone on a page: his entry's sizes by year (pages.py, STYLE 6)
    in_years = {}                       # a person in years: his entry's pieces by page, and the anchors' exceptions

    def years_of(p, part):
        """A person's entry in years (pages.py, STYLE 6): ({page: [its elements]}, {anchor: page} the entries shown
        in a year other than their id's)."""
        k = key_of(p["name"])
        if k not in in_years:
            years = part["years"]
            head, life, tail = pieces(p)
            by = [[] for _ in years]
            for y, h in life:
                by[PG.year_index(years, y)].append(h)
            x, got = {}, {}
            for i, q in enumerate(years):
                for a in PG.IDS.findall("".join(by[i])):
                    if PG.ENTRY_ANCHOR.match(a) and PG.year_page(years, a) != q["page"]:
                        x[a] = q["page"]
                if i == 0:
                    els = list(head)
                else:
                    yt = PG.years_text(q["from"], q.get("to") or q["from"])
                    els = [f'<section class="lv" id="{k}-y{q["from"]}"><h2 id="{k}-y{q["from"]}-h" '
                           f'data-crumb="{esc(p["name"])}">{esc(p["name"])}, {yt}</h2>']
                if by[i]:
                    els.append("<h3>Life</h3>" + "".join(by[i]))
                els += tail if i + 1 == len(years) else ["</section>"]
                got[q["page"]] = els
            PG.NAMES.setdefault("x", {}).update(x)
            in_years[k] = (got, x)
            measured[k] = sizes_of(p, head, life, tail)
        return in_years[k]

    def sizes_of(p, head, life, tail):
        ms = {}
        for when, h in life:
            ms[PG.ym(when)] = ms.get(PG.ym(when), 0) + len(h.encode("utf-8"))
        ms = ms or {(0, 1): 0}
        ms[min(ms)] += sum(len(h.encode("utf-8")) + 1 for h in head)
        ms[max(ms)] += sum(len(h.encode("utf-8")) + 1 for h in tail)
        months = {}
        for (y, m), n in sorted(ms.items()):
            months.setdefault(str(y), []).append([m, n])
        return {"letter": letter_of(p), "name": re.sub(r"<[^>]+>", "", p["name"]), "months": months,
                "years": [[int(y), sum(n for _, n in mm)] for y, mm in months.items()]}
    from . import build
    order = []                           # the persons as the pages come to them, their entries made over the
    for L in sorted(by_letter):          # processors (par.py), taken up a page at a time
        for pg in [x[0] for x in seq if x[2] == L]:
            yr = PG.year_of_page(pg)
            order += [p for p in by_letter[L] if (key_of(p["name"]) == str(yr[0]["only"]) if yr else home(p) == pg)]
    order = list({id(p): p for p in order}.values())

    def make(p):
        try:
            return entry_pieces(series, linker, ptrs, p)
        except Exception as ex:          # raised where the page takes the entry up, below
            import traceback
            ex.at = traceback.format_exc().splitlines()[-3]
            return ex
    if order:
        warmed = build.apart(make)       # what they all read, made before the workers start: by 200 persons of the whole
        for p in order[::max(1, len(order) // 200)]:      # alphabet, since no one person asks for every table (a member
            warmed(p)                    # of Congress alone took a worker ten seconds); their entries are made again below
    ready, coming = {}, zip(order, build.joined(par.each(build.apart(make), order, 25)))

    def pieces(p):
        while id(p) not in ready:
            q, got = next(coming)
            ready[id(q)] = got
        got = ready.pop(id(p))
        if isinstance(got, Exception):
            raise got
        return got
    index.append(nav())
    for L in sorted(by_letter):
        ps = by_letter[L]
        index.append(f'<h2 id="{L}" data-short="{L.upper()}">{L.upper()}</h2>'
                     + ('<p class="lvs">' + " · ".join(f'<a class="lvp" href="{pg}.html">{lab}</a>'
                                                     for pg, lab in PG.names_bar(L)) + "</p>" if PG.names_parts(L) else "")
                     + names_list(ps, False))
        parts = [(pg, lab) for pg, lab, L_ in seq if L_ == L]
        for pg, lab in parts:
            yr = PG.year_of_page(pg)     # one of a person's years' pages (pages.py, STYLE 6): his entry's piece
            mine = [p for p in ps if key_of(p["name"]) == str(yr[0]["only"])] if yr else \
                [p for p in ps if home(p) == pg]
            split = len(parts) > 1
            title = f"Names: {lab}" if split else f"Names: {L.upper()}"
            i = [x[0] for x in seq].index(pg)
            main = [f"<h1>{title}</h1>"] + INTRO + [
                    f'<p class="logic">{len(mine):,} {"person" if len(mine) == 1 else "persons"}'
                    + (f"; {len(ps):,} under {L.upper()}." if split else ".") + "</p>",
                    nav(L, pg), '<p class="lvs"><a class="lvp" href="names.html">Index</a></p>' if not split else
                    seam_line(seq, i), names_list(mine, not yr or yr[2] == 0)]
            alone = None                 # a person alone on the page: his entry's bytes, for the plan (STYLE 6)
            for p in mine:
                try:
                    if yr:
                        main.append("\n".join(years_of(p, yr[0])[0].pop(pg)))      # each piece taken once
                        alone = (key_of(p["name"]), len(main[-1].encode("utf-8")))
                    elif len(mine) == 1 and split:       # alone on a page: measured by year, for the plan
                        head, life, tail = pieces(p)
                        main.append("\n".join(head + (["<h3>Life</h3>" + "".join(h for _, h in life)] if life
                                                       else []) + tail))
                        measured[key_of(p["name"])] = sizes_of(p, head, life, tail)
                        alone = (key_of(p["name"]), len(main[-1].encode("utf-8")))
                    else:
                        main.append(entry(series, linker, ptrs, p, pieces(p)))
                except Exception as ex:          # one entry's fault names the person and does not stop the page; counted
                    import traceback              # (faults.py): the build exits 1
                    from . import faults
                    faults.record(f"names: {p['name']}", repr(ex), line=f"names: {p['name']}: {ex!r} "
                                  + (getattr(ex, "at", None) or traceback.format_exc().splitlines()[-3]))
            if split:
                main.append(seam_line(seq, i))
            # an anchor of a form joined in an entry filed elsewhere, sent on to it ('names-e.html#el-baghdadi-…')
            away = {k: PG.names_href(filed[pk], pk) for k, pk in _CACHE.get("frus-alias", {}).items()
                    if PG.names_page(k[:1], k) == pg and PG.names_page(filed.get(pk, k[:1]), pk) != pg}
            if away:
                main.append("<script>(function(){var m=" + json.dumps(away) + ";var t=m[location.hash.slice(1)];"
                            "if(t)location.replace(t);})();</script>")
            if yr:                       # an anchor another page of his years holds, sent there
                main.append(PG.years_script(yr[1], pg, in_years.get(str(yr[0]["only"]), ({}, {}))[1]))
            out[f"{pg}.html"] = html = wrap(template, title, main)
            if alone and alone[0] in measured:           # the page's bytes around his entry
                m = measured[alone[0]]
                m["fixed"] = max(m.get("fixed") or 0, len(html.encode("utf-8")) - alone[1])
        for part in PG.names_parts(L) or []:     # a person in years: his old page forwards (pages.py, STYLE 6)
            if part.get("years"):
                k = str(part["only"])
                nm = next((p["name"] for p in ps if key_of(p["name"]) == k), None)
                out[f"{part['page']}.html"] = PG.person_stub(part, in_years.get(k, ({}, {}))[1], nm)
        if PG.names_parts(L):          # the letter's old page: an anchor to its range's page (pages.py, STYLE 4)
            alias = {k: PG.names_href(filed[pk], pk) for k, pk in _CACHE.get("frus-alias", {}).items()
                     if k[:1] == L and pk in filed}
            mine_ = {pg for pg, _ in PG.names_bar(L)}      # a form joined in an entry of this letter whose own key
            for a, at in (PG.names_anchors() or anchors(series)).items():   # files it in another range or letter
                if at in mine_ and PG.names_page(L, a) != at:           # ('teng-hsiao-ping', in Deng's entry)
                    alias.setdefault(a, f"{at}.html#{a}")
            out[f"names-{L}.html"] = PG.names_stub(L, alias)
            aliases[L] = alias
        out[f"lives-{L}.html"] = moved(f"names-{L}.html")
    live = PG.live_pages()
    for old in (PG.conf().get("retired") or []):     # a range a later plan replaced: forwarded by its letter's ranges,
        L = old[len("names-"):][:1] if old.startswith("names-") else ""     # with the letter's aliases
        if L and old not in live and f"{old}.html" not in out and PG.names_parts(L):
            part = PG.retired_years_page(old)          # a page of a person's years a later plan replaced: by his
            out[f"{old}.html"] = PG.person_stub(part, PG.NAMES.get("x")) if part else \
                PG.names_stub(L, aliases.get(L) or {})
    out["names.html"] = wrap(template, "Names", index)
    out["lives.html"] = moved("names.html")
    if measured:
        PG.save_names_cache(measured)
    return out


def anchors(series):
    """{anchor: page} for every name entry where its letter is in ranges (pages.py): the person's key, its heading's,
    and the keys of the forms joined in it (its spans), each on the page the person's key puts it."""
    from . import pages as PG
    out = {}
    for p in everyone(series):
        L, k = letter_of(p), key_of(p["name"])
        if not PG.names_parts(L):
            continue
        pg = PG.names_page(L, k)
        for a in [k, f"{k}-h"] + list(frus_keys_of(k)):
            out.setdefault(a, pg)
    return out


def seam_line(seq, i):
    """A range's page, at its head and foot: the page before, the index, the page after (pages.py, STYLE 5)."""
    xs = ([f'<a class="lvp" href="{seq[i - 1][0]}.html">‹ {seq[i - 1][1]}</a>'] if i else []) + \
        ['<a class="lvp" href="names.html">Index</a>'] + \
        ([f'<a class="lvp" href="{seq[i + 1][0]}.html">{seq[i + 1][1]} ›</a>'] if i + 1 < len(seq) else [])
    return '<p class="lvs">' + " · ".join(xs) + "</p>"


def moved(to):
    """A page under its old name, sending the reader to the new one with the anchor."""
    return (f'<!doctype html><meta charset="utf-8"><title>Names</title><link rel="canonical" href="{to}">'
            f'<meta http-equiv="refresh" content="0; url={to}">'
            f'<script>location.replace("{to}" + location.hash)</script><p><a href="{to}">Names</a></p>')


PRIMARY = re.compile(r"Recording|Archive|Document|Record|Paper|Oral|Speech|Tape|Interview|Film|Screen")
# the sections of records (not the portrayals, Part I): what they hold that names a person is his record
RECORD_SEC = re.compile(r"^(?!.*Portrayal).*(Recording|Archive|Document|Record|Paper|Oral|Speech|Tape|Interview)")


def series_works(series, linker, ptrs, name, subs=None, strict=False):
    """[(kind, citation html, pointer html)] for every citation in the series that is by or names the person:
    kind 'own' (the person's work), 'primary' (the person's speech, recording, or papers: an entry in a section
    of documents, recordings, or archives), or 'about'."""
    sur, given = split_name(name)
    out, seen = [], set()
    hits = []
    for l, s, e in subs:
        if e["id"] not in seen and not (s.code or "").startswith("III"):
            seen.add(e["id"])
            hits.append((l, s, e, True))
    q = [fold(x) for x in ([f"{given.split()[0]} {sur}", f"{sur}, {given.split()[0]}", f"{given} {sur}"]
                                 if given else [sur])]
    def make():
        """Every entry outside Part III and the calendar, with its folded text, indexed by its words."""
        idx = {}
        for l in series.lists.values():
            if l.kind == "calendar":
                continue
            for s, e in l.entries():
                if (s.code or "").startswith("III"):
                    continue
                txt = fold(plain(" ".join(store.as_list(e.get("c"))) + " " + (e.get("n") or "") + " " + (e.get("s") or "")))
                row = (l, s, e, txt, " ".join(x.title for x in chain(s)))
                for w in set(re.findall(r"[a-z]+", txt)):
                    idx.setdefault(w, []).append(row)
        return idx
    words = re.findall(r"[a-z]+", fold(sur))
    # a President's surname alone as a title is a work about him (Sorensen, *Kennedy*)
    bare = re.compile(r"\*" + re.escape(sur) + r"\*") if given and any(
        fold(last_word(n)) == fold(sur) and fold(n.split()[0]) == fold(given.split()[0]) for n, _, _ in PRESIDENTS) else None
    # a son whose father, written bare, has his own entry: only the entries whose subject is the son
    for l, s, e, txt, sec in ([] if strict else cached("works", make).get(words[-1] if words else "", [])):
        if True:
            if e["id"] in seen:
                continue
            if any(x in txt for x in q) or (bare and any(bare.search(c) for c in store.as_list(e.get("c")))):
                seen.add(e["id"])
                hits.append((l, s, e, False))
            elif PRIMARY.search(sec) and \
                    re.search(r"\b" + re.escape(fold(sur)) + r"(?:s| papers)\b", txt):
                seen.add(e["id"])        # an archive holding the person's papers ('Humphrey's papers')
                hits.append((l, s, e, "papers"))
    for l, s, e, subject in hits:
        sec = " ".join(x.title for x in chain(s))
        ptr_html = ptr(f"{SITE}{l.key}.html#{e['id']}", f"{esc(l.abbr)} {esc(s.code or s.id)}")
        if subject == "papers":
            out.append(("primary", esc(e.get("s") or ""), f" {series_html(ptrs, e['n'], l.key, e)}" if e.get("n") else "", ptr_html))
            continue
        cs = store.as_list(e.get("c"))
        prev = None                      # the author a title-first line continues ('*Flawed Giant*' after Dallek)
        for i, c in enumerate(cs):
            author = author_of(c)
            if author is None and i:
                author = prev
            prev = author if author is not None else prev
            kind = work_kind(c, author, sur, bool(subject), sec, given, name)
            body = plain(c)[len(author) + 2:] if author and plain(c).startswith(author) else plain(c)
            if kind != "own" and not any(x in fold(body) for x in q) and not (subject and kind) \
                    and not (bare and bare.search(c)):
                continue           # another work in the same entry
            if not kind:
                continue
            note = f" {series_html(ptrs, e['n'], l.key, e)}" if e.get("n") and len(cs) == 1 else ""
            from . import namelinks          # the authors linked to their entries, not the person's own name
            lead, rest = namelinks.author_split(series, c, own=name)
            if author is None and e.get("s") and ";" not in e["s"] and not subject:
                # a title alone in another's subject entry is that person's work (his memoir): his name before it
                subj = re.sub(r"\s*\([^)]*\)\s*$", "", plain(e["s"])).strip()
                if "," in subj and namelinks.person(series, subj) != namelinks.person(series, name):
                    lead = namelinks.a(series, subj, esc(running(subj))) + ", "
            out.append((kind, (lead or "") + to_html(rest), note, ptr_html))
    return out


def running(name):
    """'Sorensen, Theodore C.' -> 'Theodore C. Sorensen'; 'Schlesinger, Arthur M., Jr.' -> 'Arthur M. Schlesinger Jr.'"""
    parts = [x.strip() for x in name.split(",")]
    sfx = [x for x in parts[2:] if re.fullmatch(r"(Jr|Sr|II|III|IV)\.?", x)]
    return " ".join([parts[1]] if len(parts) > 1 else []) + (" " if len(parts) > 1 else "") + parts[0] + \
        (" " + sfx[0] if sfx else "")


def chain(s):
    while s is not None:
        yield s
        s = s.parent


RECORDS = re.compile(r"\b(Tapes|Recordings?|Papers|Diary|Diaries|Letters|Speeches|Press Conferences|Transcripts?)\b")


def author_of(c):
    """The author a citation names before its title ('Robert Dallek, *Flawed Giant*'), or None where it opens with
    the title ('*Taking Charge*', '*Flawed Giant*' continuing the line above)."""
    if c.lstrip().startswith(("*", "'", "\"", "“")):
        return None
    # a name, then the title or what it is: 'Robert Dallek, *Flawed Giant*'; 'Lyndon B. Johnson, address to a joint
    # session (Nov. 27, 1963)'; not 'Speech to Am. Friends of Viet., June 1956, *in* ...'
    nm = r"[A-Z][\w'’.\-]*(?: (?:[A-Z][\w'’.\-]*|de|van|von|du|la))*(?:,? (?:Jr|Sr)\.|,? I{2,3})?"
    m = re.match(rf"^({nm}(?: (?:&|and) {nm})*), ", plain(c))
    return m.group(1) if m and len(m.group(1).split()) <= 8 else None


def same_suffix(a, name):
    """A son written with his suffix is not his father written without it (the Names' rule): 'James Lawton Collins,
    Jr.' is not 'Collins, J. Lawton'."""
    m = re.search(r",?\s+(Jr|Sr|II|III|IV)\.?$", a.strip())
    return not m or not name or bool(re.search(r"\b" + m.group(1) + r"\b", name))


def work_kind(c, author, sur, subject, sec, given="", name=None):
    """'own', 'primary', 'about', or '' (not about the person). The person's own: a citation he is the author of, or
    one with no author in his own subject entry. A collection someone else edited ('Beschloss ed.') is not his: his
    tapes, papers and the like are primary sources; essays and remembrances are about him."""
    edited = re.search(r"\(([^()]*?) eds?\.,", plain(c)) if c.lstrip().startswith("*") else None
    if author is not None:
        if any(is_person(a, sur, given) and same_suffix(a, name) for a in re.split(r" & | and |, (?!(?:Jr|Sr)\.)", author)):
            return "primary" if PRIMARY.search(sec) or not re.search(r"\*", c) else "own"
        # a recording, a document, an archive that names him is his record, whoever heads it (the CBS tour of the
        # White House, in which Kennedy appears; the Kennedy Library)
        return "primary" if RECORD_SEC.search(sec) else "about"
    if RECORD_SEC.search(sec) and not subject:
        return "primary"
    if edited and not (fold(sur) in fold(edited.group(1))):
        if subject and fold(sur) not in fold(plain(c).split("(")[0]):
            return "own"                 # his writings, collected by another: *The Strategy of Peace* (Nevins ed.)
        return "primary" if RECORDS.search(plain(c)) else "about"
    if subject:
        return "primary" if PRIMARY.search(sec) else "own"
    return "primary" if RECORDS.search(plain(c)) and fold(sur) in fold(plain(c)) else "about"


def is_person(a, sur, given):
    """'Lyndon Baines Johnson' and 'Lyndon B. Johnson' are the person; 'Jacqueline Kennedy' is not John F."""
    a = a.strip()
    if not a or fold(last_word(a)) != fold(sur):
        return False
    g = a[: a.rfind(last_word(a))].strip()
    return not g or not given or same_person(sur, given, sur, g) or nick(gtoks(given)[0], (gtoks(g) or [""])[0])


def by_date(items):
    """Citations in the order of their dates: the first parenthesis that gives a year ('(Jan. 20, 1961)', '(CBS
    Feb. 14, 1962)', '(Michael R. Beschloss ed., 1997)', '(3 vols., 1962–64)'), with its month and day where given;
    one without a date last."""
    mo = {m.lower(): i + 1 for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "june", "july", "aug", "sept",
                                                     "oct", "nov", "dec"])}

    def key(x):
        t = re.sub(r"<[^>]+>", "", x)
        pp = re.match(r"Public Papers of the Presidents[^(]*\([^()]*?(\d{4})(?:[–-](\d{2,4}))?\)", t)
        if pp:                           # a President's Public Papers after his last speech: the year the set closed
            end = pp.group(2) or pp.group(1)
            return ((pp.group(1)[:4 - len(end)] + end) if len(end) < 4 else end, 13, 0)
        for inner in re.findall(r"\(([^()]*)\)", t):
            y = re.search(r"\b(1[5-9]\d\d|20\d\d)\b", inner)
            if y:
                m = re.search(r"\b(Jan|Feb|Mar|Apr|May|June|July|Aug|Sept|Oct|Nov|Dec)[a-z]*\.?(?: (\d{1,2}))?", inner[:y.start()])
                return (y.group(1), mo[m.group(1).lower()] if m else 0, int(m.group(2) or 0) if m else 0)
        return ("9999", 0, 0)
    return sorted(items, key=key)


def grouped(items):
    """Citations of the same work (by its title in italics) on one line, with every pointer."""
    by, order = {}, []
    for kind, c, note, ptr in items:
        m = re.search(r"<i>(.*?)</i>", c)
        k = fold(re.sub(r":.*", "", m.group(1))) if m else c
        if k not in by:
            by[k] = [c, note, []]
            order.append(k)
        if len(c) > len(by[k][0]):
            by[k][0] = c
        if note and not by[k][1]:
            by[k][1] = note
        by[k][2].append(ptr)
    return [f'{by[k][0]}.{by[k][1]} <span class="lvc">{"; ".join(dict.fromkeys(by[k][2]))}</span>' for k in order]




# ---------------------------------------------------------------- who has an entry

CONG = re.compile(r"\b(Senators?|Senate|Representatives?|House|Congress|Speaker|Rep\.|Sen\.|Whip|Leader)\b")


def people(series):
    """Everyone with an entry: the persons of Part III, the Executive roster's holders, the members of Congress at
    each opening, and the register's (sources/people.yaml: rank 4, joined to no one else), one a person. Two names are one person where the surnames agree and the given names are
    compatible ('Hubert H.' and 'Hubert H., Jr.'; not 'Hubert' and 'Harold'). The name shown: Part III's form, else
    the roster's, else the Congress roster's."""
    from . import executive as X
    cands = []                           # (name, source rank)
    role = {}                            # Part III name -> its roles and section titles
    office = {}                          # roster name -> its offices' titles and units
    full = {}                            # roster name -> its full given names ('Ellsworth, Robert': 'Robert Fred')
    words = lambda t: set(re.findall(r"[a-z]{4,}", fold(t))) - STOP
    for l in series.lists.values():
        for s, e in l.entries():
            # a name in its own order, without a comma, is a person too ('Mao Zedong', 'Ngô Đình Diệm', 'Malcolm X'),
            # but not a group ('Wise Men', tagged 'group')
            if (s.code or "").startswith("III") and e.get("s") and "group" not in (e.get("tags") or []):
                for n in re.split(r";\s*", e["s"]):          # 'Dirksen, Everett M.; Kuchel, Thomas H.': two
                    n = re.sub(r"\s*\(.*?\)\s*$", "", n).strip()
                    if n:
                        cands.append((n, 0))
                        role[n] = role.get(n, "") + " " + (e.get("r") or "") + " " + " ".join(x.title for x in chain(s))
    for u in X.load().values():
        for o in u.get("offices") or []:
            for h in o.get("holders") or []:
                cands.append((h["name"], 1))
                office[h["name"]] = office.get(h["name"], "") + f" {X.title_at(o, h['from'])} {h.get('title') or ''} {u.get('name') or ''}"
                if h.get("given"):
                    full.setdefault(h["name"], h["given"])
    for f in sorted(os.listdir(os.path.join(store.ROOT, "congress"))):
        if re.match(r"\d\d\.yaml$", f):
            d = store.load_yaml(os.path.join(store.ROOT, "congress", f)) or {}
            for r in (d.get("house") or []) + (d.get("senate") or []):
                if r.get("name"):
                    cands.append((r["name"], 2))
                    if r.get("given"):
                        full.setdefault(r["name"], r["given"])
    reg = {}                             # the register (sources/people.yaml): its name filed under -> its row
    for k, r in register().items():
        if isinstance(r, dict) and isinstance(r.get("name"), str) and r["name"].strip():
            reg[register_name(r, k)] = r
            cands.append((register_name(r, k), 4))
    mp = os.path.join(store.ROOT, "sources", "app-matches.yaml")
    strict_sons = {n for n, v in ((store.load_yaml(mp) or {}) if os.path.exists(mp) else {}).items()
                   if isinstance(v, dict) and v.get("strict")}

    ap = os.path.join(store.ROOT, "sources", "people-apart.yaml")
    apart = {frozenset(x["names"]) for x in ((store.load_yaml(ap) or []) if os.path.exists(ap) else [])}

    def one(a, ra, b, rb):
        """Names a and b (from sources ra, rb) are one person: compatible with each other (every name the person
        has, so 'J. Skelly' and 'Jim' do not join through 'James'), and their suffixes agree. 'Jr.' and none may
        join across sources (Part III writes 'Humphrey, Hubert H.'; the rosters, 'Humphrey, Hubert H., Jr.'); two
        suffixes that differ never join (James L. Holloway, Jr., and III). A pair kept apart by hand
        (sources/people-apart.yaml: Robert Moses the builder, Robert P. Moses of SNCC) never joins."""
        if a == b:
            return True
        if 4 in (ra, rb):                # the register's: one man only by the name as written
            return False
        if frozenset((a, b)) in apart:
            return False
        # a member Part III names by the name he went by: 'Patman, Wright' is 'Patman, John W.' (John William
        # Wright); 'Thurmond, Strom' is 'Thurmond, J. Strom'; 'Gravel, Mike' is 'Gravel, Maurice R. (Mike)'
        for (n0, r0), (n1, r1) in (((a, ra), (b, rb)), ((b, rb), (a, ra))):
            g0 = gtoks(split_name(n0)[1])
            if r0 == 0 and r1 == 2 and len(g0) == 1 and fold(split_name(n0)[0]) == fold(split_name(n1)[0]):
                later = set(gtoks(split_name(n1)[1])[1:]) | set(gtoks(full.get(n1, ""))[1:]) | {
                    fold(x) for x in re.findall(r"\(([^)]+)\)", n1)}
                if g0[0] in later:
                    return suffix(n0) in ("", "Sr") or suffix(n0) == suffix(n1)
        # the roster's full given names stand for its initials ('Robert' is 'Robert Fred'; 'Jim' is 'James Robert')
        ga, gb = full.get(a) or split_name(a)[1], full.get(b) or split_name(b)[1]
        if not (same_person(*split_name(a), *split_name(b)) or same_person(split_name(a)[0], ga, split_name(b)[0], gb)):
            return False
        A, B = gtoks(ga), gtoks(gb)
        # an initial that is not the other's first ('W. Thomas' and 'Thomas Francis'): only the bare name he went by
        for X, Y in ((A, B), (B, A)):
            if X and Y and len(X[0]) == 1 and not Y[0].startswith(X[0]) and not (len(Y) == 1 and X[1:2] == Y[:1]):
                return False
        paren = {fold(x) for x in re.findall(r"\(([^)]+)\)", a + " " + b)}
        in_cong = lambda n, r: r == 0 and CONG.search(role.get(n, ""))
        if A[0] != B[0] and not (len(A[0]) == 1 or len(B[0]) == 1):
            # by a short form ('Bob' and 'Robert'): where the roster gives it ('Robert C. (Bob)'), or both give
            # the middle initial, or Part III's man of that name sat in Congress and the other is a member
            if not (paren & {A[0], B[0]} or (len(A) > 1 and len(B) > 1)
                    or (in_cong(a, ra) and rb == 2) or (in_cong(b, rb) and ra == 2)):
                return False
        if (len(A) == 1) != (len(B) == 1) and ra != rb:
            # a bare name and a fuller one ('Anderson, Jack' and 'Anderson, Jack Z.'): Part III's role shares a
            # word with the roster's office, or Part III's man sat in Congress and the other is a member
            # a roster name Part III also writes takes Part III's word for it
            (n0, r0), (n1, r1) = sorted(((a, 0 if a in role else ra), (b, 0 if b in role else rb)), key=lambda x: x[1])
            if r0 == r1 == 0:
                pass
            elif r0 == 0 and r1 == 1:
                if role.get(n0, "").strip() and not words(role[n0]) & words(office.get(n1, "")):
                    return False
            elif r0 == 0 and r1 == 2:
                # or the member's Directory entry gives Part III's role ('Governor of Oklahoma')
                if not in_cong(n0, r0) and not paren & {A[0], B[0]}:
                    e = bd_entry(*split_name(n1), True, (), suffix(n1))
                    if not (e and len(words(role.get(n0, "")) & words(e["text"])) >= 2):
                        return False
            else:                        # the Executive roster and the Congress rosters: initials both, or none
                return False
        sa, sb = suffix(a), suffix(b)
        real = lambda x: x not in ("", "Sr")
        if real(sa) and real(sb) and sa != sb:
            return False
        # a son known by his suffix (sources/app-matches.yaml, strict) is not his father written bare ('Clay,
        # Lucius D.', the General; 'Clay, Lucius D., Jr.', his son)
        if (a in strict_sons and not real(sb)) or (b in strict_sons and not real(sa)):
            return False
        if ra != rb:
            return True
        # within one source. The Congress rosters write each member one way: two names are two members (Charles
        # Wilson and Charles H. Wilson). Part III may drop a middle initial (Clark Clifford, Clark M. Clifford) but
        # writes a suffix every time. The Executive roster may drop a suffix but not an initial (Philip M. and
        # Philip M., Jr.; not Robert and Robert B. Anderson).
        if ra == 2:
            return False
        if ra == 0:
            return sa.replace("Sr", "") == sb.replace("Sr", "") and A[0] == B[0]
        return len(A) == len(B) and all(x == y or (len(x) == 1 and y.startswith(x)) or (len(y) == 1 and x.startswith(y))
                                        for x, y in zip(A, B))

    by_sur, out = {}, []
    # a name as written is one person in every source; then names written differently join, a suffixed name first
    exact = {}
    for name, rank in cands:
        exact.setdefault(name, set()).add(rank)
    for name, ranks in sorted(exact.items(), key=lambda x: (min(x[1]), suffix(x[0]) in ("", "Sr"), x[0])):
        sur, given = split_name(name)
        if not given and not (natural(name) and ranks & {0, 4}):
            continue
        mine = {(name, r) for r in ranks}
        group = by_sur.setdefault(fold(sur), [])
        hit = next((p for p in group if all(one(a, ra, b, rb) for a, ra in mine for b, rb in p["ranks"])), None)
        if hit:
            hit["names"].add(name)
            hit["ranks"] |= mine
            continue
        p = {"name": name, "sur": sur, "given": given, "names": {name}, "ranks": mine}
        group.append(p)
        out.append(p)
    count = defaultdict(int)
    for r in reg.values():
        count[r["name"]] += 1
    for p in out:                        # the register's alone: no roster, races or Directory; its forms
        if p["ranks"] == {(p["name"], 4)}:
            r = reg[p["name"]]
            p["reg"] = True
            fs = set(name_forms(r["name"]))
            if count[r["name"]] > 1:     # two men of one name: each by his characters alone (Feng Xuan 冯铉, 冯弦)
                fs.discard(r["name"])
            p["names"] |= fs
    return sorted(out, key=lambda p: (fold(p["sur"]), fold(p["given"])))
