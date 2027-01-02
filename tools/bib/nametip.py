"""A person's full name behind his "Names:" link, and written out at his first "Names:" on a page (the owner, Dec. 29,
2026, rules/owner-words/2026-12.md, "names": "depressing a name link in "Names:" should produce a tooltip with the full
name as given in their "Name" entry, in that language's preferred order, their preferred transliteration if known or our
default, and their standard form in the language's own script"; "all names should be given in their full form on their
first appearance in a "Names:" list on any page").

STYLE
1. The full name (`full`): the name his name entry is filed under, in running order: "Thant, U", "Johnson, Lyndon B."
   as "Lyndon B. Johnson", the suffix last; a Chinese, Japanese, Korean, Vietnamese or Hungarian name with the family
   name first and no comma (OWN: "Kishi Nobusuke"); a name filed in its own order as it stands. A number that tells two
   men of one name apart is left out.
2. The script (`native`): his characters where the tree holds them (cjk._name_chars), else sources/names-native.tsv
   (tools/names/native.py).
3. The tooltip: the full name and the script, over the link: with a mouse while it rests there, with the keys while
   the link has the focus, on a touch screen while the finger is held down (a hold does not follow the link; a tap
   does). The names are not in the pages: build/tips/<letter>.json, by the first letter of the key, asked for at the
   first tooltip that needs it; so the pages keep their size. The script and its style: nametip.js.
4. The first on a page (firsts.py, a kind of its own, `_first_full`): the link shows the full name in place of the
   surname, with the characters where the page gives them there (cjk.py, STYLE 3); every later one is as the note has it.
   In a name entry the firsts are the entry's own (`in_full`), those of its calendar entries as they stand there.
   The data is not changed, and the entry's version (readmarks.py, STYLE 1) does not turn on it.
"""
import csv
import hashlib
import html
import json
import os
import re

from . import store

HERE = os.path.dirname(os.path.abspath(__file__))
NATIVE = os.path.join(store.ROOT, "sources", "names-native.tsv")
OWN = {"prc", "roc", "jp", "rok", "dprk", "drv", "srv", "rvn", "nlf", "hu"}
CJK_LANGS = {"zh", "ja", "ko"}
_N = {}


def native():
    """{key: (his name in its own letters, the language)} (sources/names-native.tsv)."""
    st = os.stat(NATIVE).st_mtime_ns if os.path.exists(NATIVE) else 0
    if _N.get("st") != st:
        out = {}
        if st:
            with open(NATIVE, encoding="utf-8") as f:
                for r in csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t"):
                    out[r["key"]] = (r["native"], r["lang"])
        _N.update(st=st, rows=out)
    return _N["rows"]


def running(name, own=False):
    """A filed name in running order (STYLE 1), its characters and any number left out."""
    from . import cjk
    n = re.sub(r"\s*\([^)]*\)", "", str(name)).strip()
    m = cjk.HAS.search(n)
    if m and n[:m.start()].strip():
        n = n[:m.start()].strip()
    p = [x.strip() for x in n.split(",") if x.strip()]
    if len(p) < 2:
        return n
    if own:
        return f"{p[0]} {p[1]}"
    return f"{p[1]} {p[0]}" + "".join(f", {x}" for x in p[2:])


def _names(series):
    """{key: full name} for everyone with a name entry, once a series."""
    got = series.__dict__.get("_full_names")
    if got is None:
        from . import lives, vis
        pol = vis.polities()["names"]

        def own(k):
            v = pol.get(k)
            return any(isinstance(x, dict) and x.get("polity") in OWN for x in store.as_list(v))
        got = series._full_names = {k: running(p["name"], own(k)) for p in lives.everyone(series)
                                    for k in [lives.key_of(p["name"])]}
    return got


def full(series, key):
    return _names(series).get(key)


def script(series, key):
    from . import cjk
    return cjk._name_chars(series).get(key) or native().get(key, ("",))[0]


def beside(key, name):
    """' 岸信介' after the name his entry is headed with, where sources/names-native.tsv has his characters and the name
    has none."""
    from . import cjk
    n, lang = native().get(key, ("", ""))
    return " " + n.replace(" ", "") if lang in CJK_LANGS and not cjk.HAS.search(name) else ""


def key_of(url):
    """The person's key in a name entry's address ('...names-m.html#mao-zedong~cal.1966-...')."""
    return re.sub(r"(~.*|-y\d{4}(?:-\d\d)?)$", "", str(url or "").rsplit("#", 1)[-1])


def persons(series, e):
    """The key of each person the entry's "Names:" links, in order (firsts.py: what it holds of the kind)."""
    from . import cjk
    toks = cjk._names(e.get("n"))
    if not toks:
        return []
    tags = {str(x)[5:] for x in e.get("tags") or [] if str(x).startswith("name:")}
    hits = cjk._linker(series).names_resolved(toks, tags)
    return [key_of(h[1]) for h in hits if h and h[1]]


def shown(series, e, url, tok, chars=""):
    """The words of a "Names:" link: the token and its characters, or at the person's first on the page his full name."""
    if not e or not e.get("id") or not url:
        return tok + chars
    from . import firsts
    k = key_of(url)
    if (e["id"], k) not in firsts.table(series, "_first_full"):
        return tok + chars
    name = full(series, k)
    if not name or len(name) <= len(tok):
        return tok + chars
    from . import cjk
    whole = cjk._name_chars(series).get(k)
    return name + (f" {whole}" if chars and whole else chars)


NAMES_LINK = re.compile(r'(<a class="nm" href="[^"#]*#([^"]+)">)([^<]*)(.*?</a>)')


def in_full(series, li, seen):
    """A rendered entry whose "Names:" links show the full name of each person not yet in `seen`, which takes them
    (STYLE 4: a name entry's own firsts, among its calendar entries)."""
    from . import cjk
    i = li.rfind("Names: ")
    if i < 0:
        return li

    def one(m):
        k = key_of("#" + m[2])
        if k in seen:
            return m[0]
        seen.add(k)
        tok, chars = cjk.peel(html.unescape(m[3]))
        name = full(series, k)
        return m[1] + html.escape((name if name and len(name) > len(tok) else tok) + chars, quote=False) + m[4]
    return li[:i] + NAMES_LINK.sub(one, li[i:])


# ---------------------------------------------------------------- the files (STYLE 3)

def files(series, out):
    """build/tips/<letter>.json: {key: "full name, script"}."""
    by = {}
    for k, n in _names(series).items():
        s = script(series, k)
        by.setdefault(k[:1] if re.match("[a-z]", k) else "_", {})[k] = f"{n} {s}".strip() if s else n
    os.makedirs(os.path.join(out, "tips"), exist_ok=True)
    done = []
    for c, d in sorted(by.items()):
        rel = f"tips/{c}.json"
        store.atomic_write(os.path.join(out, rel), json.dumps(dict(sorted(d.items())), ensure_ascii=False,
                                                              separators=(",", ":")))
        done.append(os.path.join(out, rel))
    return done


def inject(page, out):
    """The script linked from a page with links to persons."""
    if 'class="nm"' not in page and 'data-rv="' not in page or "tips/nametip-" in page or "</body>" not in page:
        return page
    data = open(os.path.join(HERE, "nametip.js"), "rb").read()
    rel = f"tips/nametip-{hashlib.sha1(data).hexdigest()[:10]}.js"
    path = os.path.join(out, rel)
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        store.atomic_write(path, data.decode("utf-8"))
    return page.replace("</body>", f'<script src="{rel}" defer></script>\n</body>', 1)
