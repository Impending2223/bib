"""The names table's rules: the readings of a name's characters by script, whether a name is a true Chinese,
Japanese, Korean or Vietnamese name (and so takes its characters in its register row), and check's rule on the
register and the lines (the owner, Dec. 16, 2026, rules/owner-words/2026-12.md, '# "names"' and the answers after it:
"Fill the name rows only for 'true' CJK names; other names should display Latin alone or Latin and their primary
script"; "Check by script"). The table itself is built by tools/names/table.py into sources/name-table.tsv; the
fixes are made by tools/names/apply.py.

STYLE
1. Readings by script (`readings`), from sources/unihan-readings.tsv (tools/names/unihan.py): Pinyin (each
   character's usual Mandarin reading, the family name apart, the given name run together, an apostrophe before a
   syllable opening in a, o or e: "Mao Zedong", "Xi'an"); Wade-Giles (the same syllables converted, `wade_giles`,
   the given name's syllables hyphened: "Mao Tse-tung"); Hepburn (each character's first on reading, long vowels
   marked: a guide only); McCune-Reischauer (each character's Korean reading in hangul, romanized syllable by
   syllable, `mr`, the voicing of k, t, p, ch between voiced sounds in the given name: "Kim Il-sŏng"); Vietnamese
   (each character's first Sino-Vietnamese reading: "Hồ Chí Minh"). None is an authority: C13 asks a cited one for a
   Japanese or Korean reading.
2. A name's characters read as its Latin form (`reads_as`) where the Latin form, its marks, case, spaces, hyphens
   and apostrophes aside, can be cut into the characters' readings in order, any reading of each: Mandarin (in Pinyin
   or Wade-Giles), Sino-Vietnamese, or Korean (MR, or the loose spellings the press used: o and u alike, eo, eu;
   k/g, t/d, p/b, ch/j, l/r alike). It gives the system the form is in: "Pinyin", "Wade-Giles", "Vietnamese",
   "Korean".
3. A true CJK name (`true_cjk`), of a register row with characters: "yes" where the characters read as the name
   (STYLE 2), or the row's polity is Japan (a Japanese name, read by an authority, or quoted Pinyin by ruling 77);
   "no" where the characters hold the name dot (a foreign name the Chinese source transcribes), or the polity is a
   state whose names are not written in characters (not PRC, ROC, Japan, either Korea, either Vietnam, Hong Kong,
   Macao, Singapore, Malaysia, Thailand, Indonesia, Burma, the Philippines, Laos, Cambodia, Mongolia, the UN), or,
   with no polity, two in three of the characters are ones the tree's dotted transcriptions use and others' names do
   not (`transcribing`), or the name is no romanization (`romanized`: a word that does not cut into Pinyin or
   Wade-Giles syllables, no Vietnamese marks), its first word does not read the first character, and a character is
   one of those transcriptions use ("Trotsky" 托洛茨基; not "Sun Yat-sen" 孙中山, "Tan Kah Kee" 陈嘉庚); "?" otherwise, for a reader (Ulanhu 乌兰夫; Li Na 李讷).
4. check [name-table] (`problems`): an error where a register row gives characters to a name STYLE 3 finds "no"
   (unless a second man of the name is told apart by them: key-2); an error where a calendar entry's `c` writes a
   form the table gives as another spelling of a person the entry tags (the table's `fix` column: Qasim, Kassem for
   Qassim; Chou En-lai for Zhou Enlai), outside quotation marks and italics; the forms the series keeps by the
   owner's word (C13: Chiang Kai-shek, and the forms of Taiwan and Hong Kong) are never fixes.
5. A foreign name a Chinese source only transcribes (`transcribed`: 巴德尔 for Badr), which the note's "Names:" shows in
   Latin letters alone (cjk.py, STYLE 3; the owner, Dec. 16, 2026: "other names should display Latin alone"). The names
   table says which: the run's row for the person (his key), its `true_cjk` "no"; a run of his the table leaves to a
   reader ("?": 西哈努克), where another run of his is "no" (诺罗敦·西哈努克) and none is "yes"; failing a row of his, the
   run's rows under any key, all "no". A run the table has not (a line newer than it) is judged by STYLE 3 on the
   name's form and the register row's polity, "no" alone counting. A "?" with nothing more keeps its characters.
6. A reader settles a "?" in sources/cjk-verdicts.tsv, a row a person and a run of characters, with the reason; the
   table takes it where STYLE 3 says "?".
"""
import csv
import os
import re
import unicodedata
from functools import lru_cache

from . import store

RULE = "name-table"
TABLE = ("sources", "name-table.tsv")
READINGS = ("sources", "unihan-readings.tsv")
HAN = re.compile(r"[㐀-䶿一-鿿豈-﫿]")
KANA = re.compile(r"[぀-ヿ]")
HANGUL = re.compile(r"[가-힯]")
CJK_POLITIES = {"prc", "roc", "jp", "rok", "dprk", "drv", "rvn", "srv", "nlf", "hk", "mo", "sg", "my", "th", "id",
                "bu", "ph", "la", "pathet-lao", "kh", "mn", "un"}
DOT = "·・•‧"


@lru_cache(maxsize=1)
def table_of_readings():
    p = os.path.join(store.ROOT, *READINGS)
    out = {}
    if not os.path.exists(p):
        return out
    for line in open(p, encoding="utf-8"):
        if line.startswith("#") or line.startswith("char\t"):
            continue
        f = line.rstrip("\n").split("\t")
        f += [""] * (7 - len(f))
        out[f[0]] = {"mandarin": f[1].split(), "on": f[2].split(), "kun": f[3].split(), "hangul": f[4].split(),
                     "viet": f[5].split(), "trad": f[6]}
    return out


def plain(s):
    """Marks, case, spaces, hyphens and apostrophes off: the form two spellings are compared in."""
    s = unicodedata.normalize("NFKD", str(s)).replace("đ", "d").replace("Đ", "d")
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z]", "", s)


# ---------------------------------------------------------------- Pinyin and Wade-Giles
WG_WHOLE = {"zhi": "chih", "chi": "ch'ih", "shi": "shih", "ri": "jih", "zi": "tzu", "ci": "tz'u", "si": "ssu",
            "er": "erh", "you": "yu", "yan": "yen", "ye": "yeh", "yong": "yung", "yu": "yü", "yue": "yüeh",
            "yuan": "yüan", "yun": "yün", "e": "o", "ge": "ko", "ke": "k'o", "he": "ho", "guo": "kuo", "kuo": "k'uo",
            "gui": "kuei", "kui": "k'uei", "duo": "to", "tuo": "t'o", "nuo": "no", "luo": "lo", "zuo": "tso",
            "cuo": "ts'o", "suo": "so", "zhuo": "cho", "chuo": "ch'o", "ruo": "jo", "lüe": "lüeh", "nüe": "nüeh",
            "yo": "yo", "ou": "ou", "ai": "ai", "an": "an", "ang": "ang", "ao": "ao", "en": "en", "eng": "eng",
            "a": "a", "o": "o", "lian": "lien", "jian": "chien", "qian": "ch'ien", "xian": "hsien", "bian": "pien",
            "pian": "p'ien", "mian": "mien", "dian": "tien", "tian": "t'ien", "nian": "nien"}
INITIALS = [("zh", "ch"), ("ch", "ch'"), ("sh", "sh"), ("b", "p"), ("p", "p'"), ("m", "m"), ("f", "f"), ("d", "t"),
            ("t", "t'"), ("n", "n"), ("l", "l"), ("g", "k"), ("k", "k'"), ("h", "h"), ("j", "ch"), ("q", "ch'"),
            ("x", "hs"), ("r", "j"), ("z", "ts"), ("c", "ts'"), ("s", "s"), ("y", "y"), ("w", "w")]


def toneless(syl):
    s = unicodedata.normalize("NFD", syl)
    s = "".join(c for c in s if c not in "\u0300\u0301\u0304\u030c")
    return unicodedata.normalize("NFC", s).lower().replace("v", "ü")


def wade_giles(syl):
    """One toneless Pinyin syllable in Wade-Giles: 'zhou' -> 'chou', 'xiao' -> 'hsiao', 'qing' -> "ch'ing"."""
    s = toneless(syl)
    if s in WG_WHOLE:
        return WG_WHOLE[s]
    for p, w in INITIALS:
        if s.startswith(p):
            ini, fin, pin = w, s[len(p):], p
            break
    else:
        ini, fin, pin = "", s, ""
    if pin in ("j", "q", "x") and fin.startswith("u"):
        fin = "ü" + fin[1:]
    if pin in ("j", "q", "x") and fin == "ün":
        fin = "ün"
    fin = re.sub(r"ong$", "ung", fin)
    fin = re.sub(r"ian$", "ien", fin)
    fin = re.sub(r"ie$", "ieh", fin)
    fin = re.sub(r"üe$", "üeh", fin)
    fin = re.sub(r"ue$", "üeh", fin)
    if fin == "e" and pin in ("g", "k", "h"):
        fin = "o"
    if fin == "uo" and pin not in ("g", "k", "h", "sh"):
        fin = "o"
    if fin == "ui" and pin in ("g", "k"):
        fin = "uei"
    if fin == "i" and pin in ("zh", "ch", "sh", "r"):
        fin = "ih"
    if fin == "i" and pin in ("z", "c", "s"):
        return {"z": "tzu", "c": "tz'u", "s": "ssu"}[pin]
    return ini + fin


COMPOUND = {"欧阳", "歐陽", "司马", "司馬", "诸葛", "諸葛", "上官", "司徒", "东方", "東方", "夏侯", "皇甫", "尉迟",
            "公孙", "慕容", "长孙", "宇文", "令狐", "端木", "澹台", "南宫", "西门", "鲜于", "申屠"}


def _split(chars):
    hs = HAN.findall(chars)
    if len(hs) >= 3 and "".join(hs[:2]) in COMPOUND:
        return hs[:2], hs[2:]
    return hs[:1], hs[1:]


def _first(ch, kind):
    r = table_of_readings().get(ch) or {}
    v = r.get(kind) or []
    return v[0] if v else ""


def pinyin(chars):
    """'毛泽东' -> 'Mao Zedong'; '' where a character has no reading."""
    if not HAN.search(chars) or KANA.search(chars) or HANGUL.search(chars) or any(d in chars for d in DOT):
        return ""
    sur, given = _split(chars)
    ss = [toneless(_first(c, "mandarin")) for c in sur]
    gs = [toneless(_first(c, "mandarin")) for c in given]
    if not all(ss + gs):
        return ""
    g = ""
    for i, x in enumerate(gs):
        g += ("'" if i and x[0] in "aoe" else "") + x
    return " ".join(w.capitalize() for w in ["".join(ss), g] if w).replace("ü", "ü")


def wade(chars):
    """'毛泽东' -> 'Mao Tse-tung'."""
    if not pinyin(chars):
        return ""
    sur, given = _split(chars)
    s = "".join(wade_giles(toneless(_first(c, "mandarin"))) for c in sur)
    g = "-".join(wade_giles(toneless(_first(c, "mandarin"))) for c in given)
    return " ".join(w[:1].upper() + w[1:] for w in [s, g] if w)


# ---------------------------------------------------------------- Hepburn (a guide only)
def _hep(r):
    r = r.lower()
    for a, b in (("ou", "ō"), ("uu", "ū"), ("oo", "ō")):
        r = r.replace(a, b)
    return r


def hepburn(chars):
    hs = HAN.findall(chars)
    if not hs or any(d in chars for d in DOT) or HANGUL.search(chars):
        return ""
    rs = [_first(c, "on") for c in hs]
    if not all(rs):
        return ""
    cut = 2 if len(hs) == 4 else 1 if len(hs) <= 3 else len(hs) // 2
    return " ".join(w.capitalize() for w in ["".join(_hep(x) for x in rs[:cut]), "".join(_hep(x) for x in rs[cut:])] if w)


# ---------------------------------------------------------------- McCune-Reischauer
MR_I = ["k", "kk", "n", "t", "tt", "r", "m", "p", "pp", "s", "ss", "", "ch", "tch", "ch'", "k'", "t'", "p'", "h"]
MR_V = ["a", "ae", "ya", "yae", "ŏ", "e", "yŏ", "ye", "o", "wa", "wae", "oe", "yo", "u", "wŏ", "we", "wi", "yu", "ŭ",
        "ŭi", "i"]
MR_F = ["", "k", "k", "k", "n", "n", "n", "t", "l", "k", "m", "l", "l", "l", "p", "l", "m", "p", "p", "t", "t", "ng",
        "t", "t", "k", "t", "p", "t"]
MR_SURNAME = {"이": "Yi", "리": "Ri", "박": "Pak", "최": "Ch'oe", "노": "No", "류": "Ryu", "유": "Yu", "임": "Im",
              "림": "Rim"}
VOICED = {"k": "g", "t": "d", "p": "b", "ch": "j"}


def _jamo(syl):
    n = ord(syl) - 0xAC00
    return n // 588, (n % 588) // 28, n % 28


def mr_syllables(hs, given=False):
    out, prev_final = [], None
    for i, h in enumerate(hs):
        a, b, c = _jamo(h)
        ini = MR_I[a]
        if given and i and ini in VOICED and (prev_final in ("", "n", "m", "ng", "l")):
            ini = VOICED[ini]
        if given and i and ini == "r" and prev_final in ("", "n"):
            ini = "r" if prev_final == "" else "n"
        out.append(ini + MR_V[b] + MR_F[c])
        prev_final = MR_F[c]
    return out


def hangul_of(chars):
    hs = []
    for ch in chars:
        if HANGUL.match(ch):
            hs.append(ch)
        elif HAN.match(ch):
            v = (table_of_readings().get(ch) or {}).get("hangul") or []
            if not v:
                return []
            hs.append(v[0])
    return hs


def mr(chars):
    """'金日成' -> 'Kim Il-sŏng' (each character's Korean reading, romanized)."""
    if any(d in chars for d in DOT) or KANA.search(chars):
        return ""
    hs = hangul_of(chars)
    if not hs:
        return ""
    sur = MR_SURNAME.get(hs[0]) or "".join(mr_syllables(hs[:1])).capitalize()
    given = "-".join(mr_syllables(hs[1:], given=True))
    return " ".join(w for w in [sur, given[:1].upper() + given[1:]] if w)


# ---------------------------------------------------------------- Vietnamese
def vietnamese(chars):
    hs = HAN.findall(chars)
    if not hs or any(d in chars for d in DOT) or KANA.search(chars) or HANGUL.search(chars):
        return ""
    rs = [_first(c, "viet") for c in hs]
    if not all(rs):
        return ""
    return " ".join(r[:1].upper() + r[1:] for r in rs)


def readings(chars):
    return {"pinyin": pinyin(chars), "wade_giles": wade(chars), "hepburn": hepburn(chars), "mr": mr(chars),
            "vietnamese": vietnamese(chars)}


# ---------------------------------------------------------------- does a Latin form read the characters?
def _korean_loose(s):
    s = plain(s).replace("eo", "o").replace("eu", "u").replace("oo", "u").replace("ee", "i").replace("sh", "s")
    s = s.replace("ng", "N").replace("j", "ch").replace("g", "k").replace("d", "t").replace("b", "p").replace("l", "r")
    s = s.replace("o", "u").replace("rr", "r")
    return re.sub(r"(.)\1+", r"\1", s)


def _cands(ch, system):
    r = table_of_readings().get(ch) or {}
    if system == "Pinyin":
        return {plain(toneless(x)) for x in r.get("mandarin", [])}
    if system == "Wade-Giles":
        return {plain(wade_giles(toneless(x))) for x in r.get("mandarin", [])}
    if system == "Vietnamese":
        return {plain(x) for x in r.get("viet", [])} | learned_viet().get(ch, set())
    if system == "Korean":
        out = set()
        for h in r.get("hangul", []) + ([ch] if HANGUL.match(ch) else []):
            for given in (False, True):
                syl = mr_syllables([h])[0]
                out.add(_korean_loose(syl))
                a, b, c = _jamo(h)
                if MR_I[a] in VOICED:
                    out.add(_korean_loose(VOICED[MR_I[a]] + MR_V[b] + MR_F[c]))
            if h in MR_SURNAME:
                out.add(_korean_loose(MR_SURNAME[h]))
                out |= {"i", "ri", "rhi", "ri", "yi"} if h in ("이", "리") else set()
        return out
    return set()


VN = {"drv", "rvn", "nlf", "srv"}


@lru_cache(maxsize=1)
def learned_viet():
    """Sino-Vietnamese readings Unihan lacks (胡 hồ, 范 phạm), learned from the register's Vietnamese rows whose
    name has as many words as characters: each character the word in its place (STYLE 2)."""
    from . import lives
    out = {}
    for r in lives.register().values():
        if not isinstance(r, dict) or r.get("polity") not in VN:
            continue
        ch = [c for c in str(r.get("chars") or "") if HAN.match(c)]
        ws = str(r.get("name") or "").replace("-", " ").split()
        if ch and len(ch) == len(ws) and not any(d in str(r.get("chars")) for d in DOT):
            for c, w in zip(ch, ws):
                out.setdefault(c, set()).add(plain(w))
    return out


def _segment(target, cands):
    """Can `target` be cut into one candidate of each set, in order?"""
    ok = {0}
    for cs in cands:
        nxt = set()
        for i in ok:
            for c in cs:
                if c and target.startswith(c, i):
                    nxt.add(i + len(c))
        if not nxt:
            return False
        ok = nxt
    return len(target) in ok


def reads_as(chars, latin):
    """The system in which the Latin form reads the characters (STYLE 2), or ''."""
    if any(d in chars for d in DOT) or KANA.search(chars):
        return ""
    chs = [c for c in chars if HAN.match(c) or HANGUL.match(c)]
    if not chs or not latin:
        return ""
    t = plain(latin)
    for system in ("Pinyin", "Wade-Giles", "Vietnamese"):
        if _segment(t, [_cands(c, system) for c in chs]):
            return system
    if _segment(_korean_loose(latin), [_cands(c, "Korean") for c in chs]):
        return "Korean"
    return ""


# ---------------------------------------------------------------- true CJK names
@lru_cache(maxsize=1)
def transcribing():
    """The characters the calendar's dotted transcriptions of foreign names use (阿, 尔, 德 ...: each run of
    characters holding the name dot in lists/cal), five times at least and eight times as often as in the register's
    Chinese names (those its characters read as: 马, 陈, 李 stay out)."""
    import glob
    from collections import Counter
    dotted, opening = Counter(), Counter()
    from . import lives
    run = re.compile(r"[㐀-䶿一-鿿]+(?:[·・][㐀-䶿一-鿿]+)+")
    for p in glob.glob(os.path.join(store.ROOT, "lists", "cal", "*.yaml")):
        for m in run.finditer(open(p, encoding="utf-8").read()):
            dotted.update(c for c in m.group(0) if HAN.match(c))
    for r in lives.register().values():
        ch = str((r or {}).get("chars") or "") if isinstance(r, dict) else ""
        if ch and not any(d in ch for d in DOT) and reads_as(ch, r.get("name", "")):
            opening.update(HAN.findall(ch))
    return frozenset(c for c, n in dotted.items() if n >= 5 and n > 8 * opening[c])


def true_cjk(name, chars, polity=None):
    """'yes', 'no' or '?' (STYLE 3), with the system the name reads the characters in where it does."""
    chars = str(chars or "")
    if not chars:
        return "", ""
    if any(d in chars for d in DOT):
        return "no", ""
    nm = re.sub(r'^"|"$', "", str(name or ""))
    sys_ = reads_as(chars, nm)
    if sys_:
        return "yes", sys_
    if polity == "jp" or KANA.search(chars) or (str(name).startswith('"') and polity in ("jp", "rok", "dprk")):
        return "yes", ""
    if polity and polity not in CJK_POLITIES:
        return "no", ""
    hs = HAN.findall(chars)
    if not polity and hs and sum(c in transcribing() for c in hs) * 3 >= len(hs) * 2:
        return "no", ""
    if not polity and hs and any(c in transcribing() for c in hs) and not romanized(nm) and not _segment(plain(nm.split()[0]) if nm.split() else "",
                                                                 [_cands(hs[0], "Pinyin")]):
        return "no", ""
    return "?", ""


@lru_cache(maxsize=1)
def syllables():
    """Every toneless Pinyin syllable the readings give, and its Wade-Giles form, folded."""
    out = set()
    for r in table_of_readings().values():
        for x in r.get("mandarin", []):
            t = toneless(x)
            out |= {plain(t), plain(wade_giles(t))}
    return frozenset(x for x in out if x)


def romanized(name):
    """Whether each word of a name cuts into Pinyin or Wade-Giles syllables, or the name has Vietnamese marks: a name
    that may be a CJK name's romanization. 'Trotsky', 'Safronov', 'Yudin' do not."""
    if re.search(r"[ăâđêôơưạ-ỹ]", name.lower()):
        return True
    words = [w for w in re.split(r"[\s'’-]+", name) if w]
    if not words:
        return False
    syl = syllables()
    for w in words:
        t = plain(w)
        ok = {0}
        for i in range(len(t)):
            if i in ok:
                for j in range(i + 1, min(len(t), i + 6) + 1):
                    if t[i:j] in syl:
                        ok.add(j)
        if len(t) not in ok:
            return False
    return True


# ---------------------------------------------------------------- the table and check's rule
def table_path():
    return os.path.join(store.ROOT, *TABLE)


@lru_cache(maxsize=1)
def _table(_stamp):
    p = table_path()
    with open(p, encoding="utf-8") as f:
        lines = [l for l in f if not l.startswith("#")]
    return list(csv.DictReader(lines, delimiter="\t", quoting=csv.QUOTE_NONE))    # written raw: '"Benle"' keeps its marks


def table():
    p = table_path()
    if not os.path.exists(p):
        return []
    return _table(os.stat(p).st_mtime_ns)


_VERDICTS = {}


def verdicts():
    """({(person key, run): its verdicts}, {person key: the verdicts of all his runs}, {run: the verdicts of its rows})
    of the table's rows in characters."""
    rows = table()
    if _VERDICTS.get("rows") is not rows:
        own, his, runs = {}, {}, {}
        for r in rows:
            if r.get("true_cjk"):
                if r["key"]:
                    own.setdefault((r["key"], r["form"]), set()).add(r["true_cjk"])
                    his.setdefault(r["key"], set()).add(r["true_cjk"])
                runs.setdefault(r["form"], set()).add(r["true_cjk"])
        _VERDICTS.update(rows=rows, got=(own, his, runs))
    return _VERDICTS["got"]


def transcribed(chars, key=None, name=""):
    """Whether a run of characters only transcribes a foreign name (STYLE 5). key: the person's; name: his Latin form."""
    own, his, runs = verdicts()
    v = own.get((key, chars)) if key else None
    if v:
        return v == {"no"} or (v == {"?"} and "no" in his[key] and "yes" not in his[key])
    if chars in runs:
        return runs[chars] == {"no"}
    from . import lives
    row = lives.register().get(key) if key else None
    row = row if isinstance(row, dict) else {}
    return true_cjk(row.get("name") or name, chars, row.get("polity"))[0] == "no"


def fixes():
    """{person key: {form: the series' form}}: the forms the table gives as another spelling of a person, to be
    written in the series' form (STYLE 4)."""
    out = {}
    for r in table():
        if r.get("fix"):
            out.setdefault(r["key"], {})[r["form"]] = r["fix"]
    return out


QUOTED = re.compile(r'"[^"\n]*"|“[^”\n]*”|\*[^*\n]+\*|\[[^\]\n]*\]\([^)\n]*\)|\[\[[^\]\n]*\]\]')


def bare(text):
    """The line without what is quoted, in italics or a link: a name there stays as printed (C13)."""
    return QUOTED.sub(lambda m: " " * len(m.group(0)), text)


def form_re(form):
    return re.compile(r"(?<![\w'’-])" + re.escape(form) + r"(?![\w-])")


def line_problems(e, fx):
    keys = [str(t)[5:] for t in e.get("tags") or [] if str(t).startswith("name:")]
    c = e.get("c")
    if not isinstance(c, str) or not keys:
        return
    b = bare(c)
    for k in keys:
        for form, to in (fx.get(k) or {}).items():
            if form_re(form).search(b):
                yield f"writes {form!r} for {to!r} (name:{k}; sources/name-table.tsv): the series' form (C13)"


@lru_cache(maxsize=1)
def reader_verdicts():
    """A reader's verdicts, {(key, characters): 'yes' | 'no'}, sources/cjk-verdicts.tsv (STYLE 6)."""
    path = os.path.join(store.ROOT, "sources", "cjk-verdicts.tsv")
    if not os.path.exists(path):
        return {}
    with open(path, encoding="utf-8") as f:
        rows = csv.DictReader((ln for ln in f if not ln.startswith("#")), delimiter="\t")
        return {(r["key"], r["characters"]): r["true_cjk"] for r in rows}


def problems(series):
    from . import lives
    rows = lives.register()
    for k, r in rows.items():
        if not isinstance(r, dict) or not r.get("chars"):
            continue
        if re.search(r"-[2-9]$", str(k)) or f"{k}-2" in rows:
            continue
        verdict, _ = true_cjk(r.get("name"), r.get("chars"), r.get("polity"))
        if verdict == "no":
            yield "sources/people.yaml", f"{k}: chars {r['chars']} for a name not written in characters: the Latin alone (the names table)"
    fx = fixes()
    if not fx:
        return
    for lst in series.lists.values():
        if lst.kind != "calendar":
            continue
        for _, e in lst.entries():
            for msg in line_problems(e, fx):
                yield e.get("id", "?"), msg
