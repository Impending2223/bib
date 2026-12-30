"""The names of the calendar's foreign persons in their own language's letters, from Wikidata, for the tooltip of a
"Names:" link and, for a Chinese, Japanese or Korean name, his name entry's heading and his first "Names:" on a page
(the owner, Dec. 29, 2026, rules/owner-words/2026-12.md, "names": "their standard form in the language's own script").
A register's fact, by the rule for the registers (the owner, Dec. 30, 2026: a lower minimum of authority, marked, and
settled by better evidence): each row names its item, and no line, note or tag of an entry is changed.

    python3 -I tools/names/native.py --cache DIR [--write]    ask, and write sources/names-native.tsv
    ... --limit N    the first N names only

STYLE
1. Who: a person some calendar entry tags, whose polity (sources/polities.yaml, names) writes in other letters than
   Latin (LANG), and for whom the tree holds no characters (cjk._name_chars) and no row stands in the file.
2. What is asked: the Query Service (https://query.wikidata.org/sparql), 40 names a query: a human whose English label
   or alias is one of his forms (at least a given name and a surname; an initial is no given name), with his label in
   the language, his dates and citizenship.
3. What is taken: one item alone fits: born 1870 to 1950, not dead before 1960, a citizen of the polity (CITIZEN).
   Two that fit, or none: no row.
4. The file: key, the name, its letters, the language, the item. A row put right by hand is `authority` other than
   wikidata, and is never asked for again. In Cyrillic a label "Surname, Given Patronymic" is turned to the running order.
"""
import csv
import io
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from tools.bib import cjk, lives, store  # noqa: E402

OUT = os.path.join(ROOT, "sources", "names-native.tsv")
COLS = ["key", "name", "native", "lang", "authority"]
ARAB = "uar iq sy jo lb sa ye ly tn ma dz sd kw palestine sudan".split()
LANG = {"ussr": "ru", "bg": "bg", "mn": "mn", "ir": "fa", "af": "fa", "il": "he", "gr": "el", "cy": "el", "th": "th",
        "la": "lo", "pathet-lao": "lo", "kh": "km", "bu": "my", "jp": "ja", "rok": "ko", "dprk": "ko", "prc": "zh",
        "roc": "zh", "et": "am", "np": "ne", "pk": "ur", **{a: "ar" for a in ARAB}}
LETTERS = {"ru": "Ѐ-ӿ", "bg": "Ѐ-ӿ", "mn": "Ѐ-ӿ", "fa": "؀-ۿ", "ar": "؀-ۿ", "ur": "؀-ۿ", "he": "֐-׿", "el": "Ͱ-Ͽἀ-῿",
           "th": "฀-๿", "lo": "຀-໿", "km": "ក-៿", "my": "က-႟", "ja": "㐀-鿿぀-ヿ", "ko": "가-힣", "zh": "㐀-鿿",
           "am": "ሀ-፿", "ne": "ऀ-ॿ"}
CITIZEN = {"ussr": "Soviet|Russia|Ukrain|Georgia|Armenia|Uzbek|Kazakh|Belarus|Latvia|Lithuania|Estonia|Azerbaijan|Tajik",
           "bg": "Bulgaria", "mn": "Mongolia", "ir": "Iran|Persia", "af": "Afghan", "il": "Israel", "gr": "Greece",
           "cy": "Cyprus", "th": "Thai|Siam", "la": "Lao", "pathet-lao": "Lao", "kh": "Cambodia|Khmer", "bu": "Myanmar|Burma",
           "jp": "Japan", "rok": "Korea", "dprk": "Korea", "prc": "China", "roc": "Taiwan|China", "et": "Ethiopia",
           "np": "Nepal", "pk": "Pakistan", "uar": "Egypt|United Arab Republic|Syria", "iq": "Iraq", "sy": "Syria|United Arab",
           "jo": "Jordan", "lb": "Lebanon", "sa": "Saudi", "ye": "Yemen", "ly": "Libya", "tn": "Tunisia", "ma": "Morocco",
           "dz": "Algeria|France", "sd": "Sudan", "kw": "Kuwait"}


def rows():
    if not os.path.exists(OUT):
        return {}
    with open(OUT, encoding="utf-8") as f:
        return {r["key"]: r for r in csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t")}


def forms(names):
    """The running-order forms of a person's names that hold a given name and a surname."""
    out = set()
    for n in names:
        n = re.sub(r"\s*\([^)]*\)", "", n).strip()
        if cjk.HAS.search(n):
            n = cjk.HAS.split(n)[0].strip()
        if n.count(",") == 1:
            a, b = (x.strip() for x in n.split(","))
            both = [f"{b} {a}", f"{a} {b}"]
            short = " ".join(w for w in b.split() if not re.fullmatch(r"(\w\.?-?)+\.|\w", w))
            if short and short != b:
                both.append(f"{short} {a}")
            first = b.split()[0]
            if len(first) > 2 and not first.endswith("."):
                both.append(f"{first} {a}")
        elif "," in n:
            continue
        else:
            both = [n]
        for x in both:
            w = x.split()
            if len(w) > 1 and not re.match(r"^\w{1,2}\.", w[0]) and not re.match(r"^\w{1,2}\.", w[-1]):
                out.add(x.replace("’", "'"))
    return out


def ask(q, cache, pause):
    import hashlib
    path = os.path.join(cache, hashlib.sha1(q.encode()).hexdigest() + ".csv")
    if os.path.exists(path):
        return open(path, encoding="utf-8").read()
    for wait in (0, 10, 40, 90):
        time.sleep(wait or pause)
        try:
            r = urllib.request.Request("https://query.wikidata.org/sparql", urllib.parse.urlencode({"query": q}).encode(),
                                       {"User-Agent": "bib-names/0.1", "Accept": "text/csv"})
            t = urllib.request.urlopen(r, timeout=70).read().decode("utf-8")
            open(path, "w", encoding="utf-8").write(t)
            return t
        except Exception as x:                                   # noqa: BLE001: asked again, then left
            err = x
    print("no answer:", err, file=sys.stderr)
    return ""


def main():
    a = sys.argv[1:]
    cache = a[a.index("--cache") + 1]
    limit = int(a[a.index("--limit") + 1]) if "--limit" in a else None
    series = store.Series(ROOT)
    pol = store.load_yaml(os.path.join(ROOT, "sources", "polities.yaml"))["names"]
    have, held = rows(), cjk._name_chars(series)
    tagged = {str(t)[5:] for _, e in series.lists["cal"].entries() for t in e.get("tags") or [] if str(t).startswith("name:")}
    who = {}
    for p in lives.everyone(series):
        k = lives.key_of(p["name"])
        q = pol.get(k)
        q = (q[0] if isinstance(q, list) else q) or {}
        if k in tagged and k not in have and k not in held and q.get("polity") in LANG:
            fs = forms(p["names"] | {p["name"]})
            if fs:
                who[k] = (p["name"], q["polity"], fs)
    print(len(tagged), "tagged;", len(who), "to ask")
    found = {}
    by_lang = {}
    for k, (n, po, fs) in who.items():
        by_lang.setdefault(LANG[po], []).extend((f, k) for f in fs)
    for lang, pairs in by_lang.items():
        pairs = sorted(set(pairs))[:limit]
        by = {}
        for f, k in pairs:
            by.setdefault(f, set()).add(k)
        names = sorted(by)
        for i in range(0, len(names), 40):
            vals = " ".join(json.dumps(n, ensure_ascii=False) + "@en" for n in names[i:i + 40])
            t = ask("SELECT ?name ?p ?n ?b ?d ?cl WHERE { VALUES ?name {%s} ?p rdfs:label|skos:altLabel ?name; wdt:P31 wd:Q5; "
                    "rdfs:label ?n; wdt:P27 ?c. FILTER(lang(?n)=\"%s\") ?c rdfs:label ?cl. FILTER(lang(?cl)=\"en\") "
                    "OPTIONAL{?p wdt:P569 ?b} OPTIONAL{?p wdt:P570 ?d} }" % (vals, lang), cache, 1)
            for r in csv.DictReader(io.StringIO(t)):
                b, d = r["b"][:4], r["d"][:4]
                if not re.search(f"[{LETTERS[lang]}]", r["n"]) or not b.isdigit() or not 1870 <= int(b) <= 1950 or d.isdigit() and int(d) < 1960:
                    continue
                for k in by.get(r["name"], ()):
                    if re.search(CITIZEN[who[k][1]], r["cl"]):
                        found.setdefault(k, {})[r["p"].rsplit("/", 1)[-1]] = (r["n"], lang)
    n2 = 0
    for k, items in found.items():
        if len(items) > 1:
            n2 += 1
            continue
        (qid, (n, lang)), = items.items()
        n = re.sub(r"\s*[(（].*?[)）]", "", n).strip()
        if n.count(",") == 1:
            n = " ".join(reversed([x.strip() for x in n.split(",")]))
        have[k] = {"key": k, "name": who[k][0], "native": n, "lang": lang, "authority": f"wikidata:{qid}"}
    print(len(found) - n2, "found;", n2, "with two items, left")
    if "--write" in a:
        with open(OUT, "w", encoding="utf-8") as f:
            f.write("# Names in their own language's letters (tools/names/native.py). A row put right by hand names its own authority.\n")
            w = csv.DictWriter(f, COLS, delimiter="\t", lineterminator="\n")
            w.writeheader()
            w.writerows(have[k] for k in sorted(have))


if __name__ == "__main__":
    main()
