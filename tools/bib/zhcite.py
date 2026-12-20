"""Chinese-language citations of the periodicals' items (C23 [748a]; notes/guide/reading.md, "Citation forms"; the
owner, Dec. 9 and Dec. 16, 2026; queue item "Chinese-language citations"): their forms, the short form the build
prints after an item's first citation on a page, and the check that holds the data to the long form.

STYLE
1. The data keeps every citation in the long form (tools/works/zh_cites.py wrote them, Dec. 17, 2026); the build
   shortens. The paper is its card (C21 [86a4]: `[[w.renmin-ribao]]`, `[[w.cankao-xiaoxi]]`), whose citation is
   the paper's long form, '*Renmin ribao* 人民日报 (*People's Daily*)', and whose short form is '*Renmin ribao*':
   works.py's FIRST CITE prints the one at the paper's first citation on a page and the other after, so that the
   paper is shortened on its own (C23: "A periodical or compilation and its item are each cited, and shortened, on
   their own"). The item, a true or collective author first where there is one:
       "Wujiang zuida de xiantan datong" 乌江最大的险滩打通 ("The biggest rapids of the Wu River are cleared"),
       [[w.renmin-ribao]], [Jan. 8, 1960, 1](https://cn.govopendata.com/...)
       Guanchajia 观察家 [Observer], "Ruci 'heping yitu'" 如此“和平意图” ("Such 'Peaceful Intentions'"),
       [[w.renmin-ribao]], [Jan. 7, 1960, 1](...)
   the pinyin title in quotation marks (a quotation inside it in single marks), the characters as the source prints
   them with no 《》 or 〈〉 round them, the English in parentheses, in quotation marks where it is a title's
   translation; then the paper's card, the date and the page, linked to the page's copy where there is one.
2. The short form of an item cited again on the page (C23: "every later citation on that page gives the
   transliteration alone"): '"Wujiang zuida de xiantan datong," [[w.renmin-ribao]], [Jan. 8, 1960, 1](...)', its
   author's characters and translation dropped ('Guanchajia, "Ruci 'heping yitu',"' ...).
3. A page is the calendar's page as works.first_cites counts it (cjk.page_rows: a half of the calendar, the entries
   in the page's order); a thread's or a place's page has its own firsts (cjk.as_page resets `_first_zh`). An item
   is one paper, one date, one pinyin title.
4. The check (`./bib check`, rule [zh-cite]): an error where a calendar note or gloss cites one of PAPERS in an old
   form (by name, not by its card, with a date after it: "[*Renmin ribao* 人民日报, Jan. 7, 1960](...)", "*Renmin
   ribao*, May 25, 1969"; a title in 《》 or 〈〉 just before the paper; a dispatch's "Xinhua," just before it); a
   warning, item by item, where the item has no English: a reader supplies it (the list:
   notes/cjk/zh-cites-for-reader.tsv), never translated by eye in a script.
5. The page prints the pinyin title in italics, without its quotation marks (`italic`, from page_form): '*Wujiang
   zuida de xiantan datong* 乌江最大的险滩打通 ("The biggest rapids of the Wu River are cleared")', short
   '*Wujiang zuida de xiantan datong*,'. Either paper's name, date and page print as one link to the page's
   copy (markup.py, WHOLE LINK).
"""
import re

# The periodicals whose items are cited in the long form: their cards, characters and English. The English is the
# tree's own (the guide's example for the *Renmin ribao*; "Cankao xiaoxi (Reference News)" in the calendar).
PAPERS = {
    "Renmin ribao": ("w.renmin-ribao", "人民日报", "People's Daily"),
    "Cankao xiaoxi": ("w.cankao-xiaoxi", "参考消息", "Reference News"),
}
PAPER_ALT = {"Cankao Xiaoxi": "Cankao xiaoxi", "Renmin Ribao": "Renmin ribao"}   # read as PAPERS' form
PZ_ALT = {"人民日報": "人民日报", "參考消息": "参考消息"}
CARDS = {v[0]: k for k, v in PAPERS.items()}

CJK_CH = r"\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff"
CJK = re.compile(f"[{CJK_CH}]")
PNAMES = "|".join(re.escape(p) for p in list(PAPERS) + list(PAPER_ALT))
CARD_RE = r"\[\[(?P<card>" + "|".join(re.escape(c) for c in CARDS) + r")\]\]"
MON = r"(?:Jan\.|Feb\.|Mar\.|Apr\.|May|June|July|Aug\.|Sept\.|Oct\.|Nov\.|Dec\.)"
DATE = MON + r" \d{1,2}, \d{4}"
PIN = r"\d{1,2}(?:[–-]\d{1,2})?(?:, \d{1,2}(?:[–-]\d{1,2})?)*"

# The item's title in the long form, just before its paper's card: '"pinyin" 字 ("English"), ' (English optional).
ITEM = re.compile(r'"(?P<py>[^"]+)" (?P<zh>(?![《〈])[^"()\[\]]*?[' + CJK_CH + r'][^"()\[\]]*?(?<![》〉]))'
                  r'(?: \((?P<tr>(?:[^()]|\([^()]*\))*)\))?, (?=' + CARD_RE + ")")
CARD = re.compile(CARD_RE)
AFTER_CARD = re.compile(r", \[?(?P<date>" + DATE + r")")
# an author's characters and translation, dropped in the short form: ' 观察家 [Observer]', ' 杜若湘'
AU_GLOSS = re.compile(r" [" + CJK_CH + r"·]+(?: \[[^\]]+\])?")


def _boundary(text, i):
    """Where the author before an item at i may begin: after the last sentence's or cite's end, or a bracket."""
    j = max(text.rfind(". ", 0, i), text.rfind("; ", 0, i), text.rfind("(", 0, i), text.rfind(": ", 0, i))
    return 0 if j < 0 else j + (1 if text[j] == "(" else 2)


def items(text):
    """[(match, key)]: each item in its long form, in order; key ('item', card, date, pinyin)."""
    out = []
    for m in ITEM.finditer(text or ""):
        c = CARD.match(text, m.end())
        a = AFTER_CARD.match(text, c.end())
        out.append((m, ("item", c.group("card"), a.group("date") if a else "", m.group("py"))))
    return out


def keys(text):
    return [k for _, k in items(text)]


def short(text, seen):
    """The text with each item already in `seen` in its short form; one not yet in it is added as it is met, and
    stays long (STYLE 2)."""
    if not text or "[[w." not in text:
        return text
    out, k = [], 0
    for m, key in items(text):
        if key not in seen:
            seen.add(key)
            continue
        b = max(_boundary(text, m.start()), k)
        out.append(text[k:b])
        out.append(AU_GLOSS.sub("", text[b:m.start()]))
        out.append(f'"{m.group("py")}," ')                 # italicized by page_form (STYLE 5)
        k = m.end()
    out.append(text[k:])
    return "".join(out)


def firsts(series):
    """{(entry id, key)}: each item's first citation on each page of the calendar (STYLE 3)."""
    if getattr(series, "_first_zh", None) is None:
        from . import cjk
        out = set()
        for lst in series.lists.values():
            if lst.kind != "calendar":
                continue
            seen = set()
            for h, e in cjk.page_rows(series, lst):
                for key in keys(e.get("n") or ""):
                    if (h, key) not in seen:
                        seen.add((h, key))
                        out.add((e["id"], key))
        series._first_zh = out
    return series._first_zh


def page_form(series, e, text, done):
    """The note as the page prints it: an item in its long form at its first citation on the page, short after
    (STYLE 2, 3). `done`: the keys the entry has printed so far (its footnotes, then the rest of its note)."""
    if not text or not any(c in text for c in CARDS):
        return text
    first = firsts(series)
    found = keys(text)
    out = short(text, {k for k in found if (e["id"], k) not in first} | set(done))
    done |= set(found)
    return italic(out)


# STYLE 5: the page prints an item's pinyin title in italics, without quotation marks (the owner, Dec. 19, 2026:
# "the transliterated title is given in italics, without quotation marks"); a quotation inside it takes double marks.
SHORT_ITEM = re.compile(r'"(?P<py>[^"]+)," (?=' + CARD_RE + ")")
INNER_Q = re.compile(r"(?<![\w'])'([^']+)'(?![\w'])")


def _ital(py):
    return "*" + INNER_Q.sub(r'"\1"', py) + "*"


def italic(text):
    """The text with each item's pinyin title, long or short, in italics (STYLE 5). The data keeps the quotation
    marks (STYLE 1); only the page changes."""
    if not text or "[[w." not in text:
        return text
    text = ITEM.sub(lambda m: _ital(m.group("py")) + m.group(0)[len(m.group("py")) + 2:], text)
    return SHORT_ITEM.sub(lambda m: _ital(m.group("py")) + ", ", text)


# ---------------------------------------------------------------- the check (STYLE 4)

PZS = "|".join(re.escape(x) for x in [v[1] for v in PAPERS.values()] + list(PZ_ALT))
BY_NAME = re.compile(r"\[?\*(?:" + PNAMES + r")\*(?: 《?(?:" + PZS + r")》?)?(?: \(\*[^*]+\*\))?\]?,? \[?" + DATE)
BRACKETS = re.compile(r"(?:^|[\s\"(])[《〈](?:[^《〈》〉]|[《〈][^《〈》〉]*[》〉])*[》〉](?: \((?:[^()]|\([^()]*\))*\))?,? "
                      r"(?:\[?\*(?:" + PNAMES + r")\*|" + CARD_RE + ")")
GLOSSED = re.compile(r'" [《〈]')
XINHUA = re.compile(r"(?:^|[.;(] |\), |\" )Xinhua, (?:\[?\*(?:" + PNAMES + r")\*|" + CARD_RE + ")")


def text_problems(text):
    """[(level, message)] for one note or gloss text."""
    out = []
    if not text or not (any(p in text for p in list(PAPERS) + list(PAPER_ALT)) or any(c in text for c in CARDS)):
        return out
    if BY_NAME.search(text):
        out.append(("error", "a Chinese paper cited by name: by its card, '[[w.renmin-ribao]], [Jan. 8, 1960, 1](url)' "
                             "(C21, C23)"))
    if BRACKETS.search(text):
        out.append(("error", "a title in 《》 or 〈〉 before a Chinese paper: no marks round a title (C23)"))
    if XINHUA.search(text):
        out.append(("error", "a dispatch's \"Xinhua,\" before a Chinese paper: dropped (C23)"))
    if GLOSSED.search(text) and not BRACKETS.search(text):
        out.append(("warn", "a Chinese title glossed in 《》 or 〈〉 after a quoted title: '\"pinyin\" 字 (\"English\")' "
                            "(C23; python3 tools/works/zh_cites.py --write, or by hand where it cannot)"))
    for m, key in items(text):
        before = text[m.start() - 1:m.start()] if m.start() else ""
        if before and (before.isalnum() or before in ":,"):
            out.append(("error", f"a quotation inside an item's title in double marks, so that only \"{m.group('py')}\" "
                                 "reads as the title: single marks inside it, in the English too (C24; the owner, "
                                 "Dec. 20, 2026)"))
        if not m.group("tr"):
            out.append(("warn", f"no English for the item \"{m.group('py')}\": a reader adds it"))
    return out


# A corporate author in a language other than English (C23): by the words such names are made of. Pinyin, as the
# cards write them ("Zhonggong Zhongyang Wenxian Yanjiushi", "'Peng Dehuai zhuan' bianxiezu"), Vietnamese, German,
# French, Russian.
CORP = re.compile(r"(?i:\b(?:bianxiezu|bianjizu|bianjibu|bianjishi|bianweihui|bianzuan|bianxiu|yanjiushi|yanjiusuo|"
                  r"yanjiuyuan|yanjiuhui|yanjiu zhongxin|weiyuanhui|danganguan|dang'anguan|dang'anju|bangongting|"
                  r"bangongshi|zongbu|zhengzhibu|xuanchuanbu|xuanchuanzu|zuzhibu|lianluobu|ziliaozu|ziliaoshi|xiaozu|"
                  r"bingtuan|zaofantuan|zaofandui|lianluozhan|hongweibing|xueyuan|tongjiju|tongjisi|zonghesi|zhongxin|"
                  r"jiaoyanshi|chubanshe|zhandoudui|zhandoutuan|silingbu|chouweihui|chouweihui|choubeichu|xuexiban|"
                  r"gemingpai|hongfanjun|hongdaihui|dazibao|dangshizu|dangshi|shiwei|shengwei|sanju|jihuasi|"
                  r"guanlisi|jingji faguiju|hongse|dongfanghong)\b)|"
                  r"\b(?:Viện|Ban|Bộ|Đảng|Tổng cục|Cục|Hội|Sở|Ủy ban|Học viện|Nhà xuất bản|Bundesbank|Bundestag|"
                  r"Bundesministerium|Ministère|Comité|Institut(?! of)|Ministerstvo|Komitet|Akademiya)\b")


def card_problems(series):
    """[(card id, the name)] for each non-English corporate author or editor of a card with no translation in
    square brackets after it (C23 [748a]: "Viện Lịch sử Quân sự Việt Nam [Military History Institute of
    Vietnam]"). A reader supplies the translation (notes/cjk/corporate-authors-for-reader.tsv); a card gives it
    once, for every citation (notes/guide/reading.md, "Citation forms")."""
    out = []
    cat = series.works
    for cid, c in cat.cards.items():
        names = [str(a) for r in ("author", "editor") for a in (c.get(r) or [])]
        if c.get("c") and not str(c["c"]).startswith("*"):
            names.append(str(c["c"]).split(", *")[0])
        for a in names:
            if CORP.search(a) and "[" not in a:
                out.append((cid, a))
    return out


def problems(series):
    """[(level, entry id, message)] for every calendar note and gloss (STYLE 4)."""
    out = []
    for lst in series.lists.values():
        for _, e in lst.entries():
            g = e.get("gloss")
            gl = [g] if isinstance(g, dict) else (g if isinstance(g, list) else [])
            texts = [e.get("n")] + [x.get("text") if isinstance(x, dict) else x for x in gl]
            for t in texts:
                for tt in (t if isinstance(t, list) else [t]):
                    if isinstance(tt, str):
                        for lvl, msg in text_problems(tt):
                            out.append((lvl, e.get("id"), msg))
    return out


# ---------------------------------------------------------------- cards in Chinese (STYLE 6)
# 6. A card whose title is in pinyin gives its title in characters (`script`) and in English (`trans`, or the old
#    forms: a translation in parentheses in the title, "Translation of the title:" in its note), and each author and
#    editor in characters after the pinyin (C24 [748a]; the owner, Dec. 20, 2026: "a flag for CJK citations that
#    don't accord with our threefold transliteration-CJK-translation mandate"). A warning, card by card: the
#    characters come from a source that prints them (works.py, the `script` field), never from the pinyin. A title is
#    pinyin when nearly every word of it splits into pinyin syllables; Japanese and Korean titles are not tested.

_INI = "b p m f d t n l g k h j q x zh ch sh r z c s y w".split()
_FIN = ("a o e i u v ai ei ao ou an en ang eng ong er ia ie iao iu ian in iang ing iong ua uo uai ui uan un uang ue "
        "ve uen").split()
SYLLABLES = set(_FIN) | {i + f for i in _INI for f in _FIN} | {"lü", "nü", "lüe", "nüe", "lv", "nv"}


def _syllables(w, memo=None):
    w = w.lower()
    memo = {} if memo is None else memo
    if not w:
        return True
    if w in memo:
        return memo[w]
    ok = any(w[:k] in SYLLABLES and _syllables(w[k:].lstrip("'’"), memo) for k in range(min(6, len(w)), 0, -1))
    memo[w] = ok
    return ok


def is_pinyin(text, least=2):
    """True where the words of text (numbers and abbreviations aside) are pinyin, nearly all of them (STYLE 6)."""
    words = [w for w in re.findall(r"[A-Za-züÜ'’]+", text or "") if len(w) > 1 or w.lower() in "aeo"]
    words = [w.strip("'’") for w in words if w not in ("No", "Vol", "vol", "eds", "ed")]
    if len(words) < least:
        return False
    good = sum(1 for w in words if w and all(_syllables(p) for p in w.split("-") if p))
    return good >= max(least, round(0.85 * len(words)))


def pinyin_card_problems(series):
    """[(card id, message)] for each card in pinyin short of the three parts (STYLE 6)."""
    out = []
    for cid, c in series.works.cards.items():
        title = str(c.get("title") or "")
        main = title.split(" (")[0]
        if CJK.search(title) or not is_pinyin(main, 2):
            continue
        if not CJK.search(str(c.get("script") or "")):
            out.append((cid, "a title in pinyin without its characters (`script`, from a source that prints them)"))
        if not c.get("trans") and " (" not in title and "Translation of the title" not in str(c.get("n") or ""):
            out.append((cid, "a title in pinyin without its English (`trans`)"))
        for role in ("author", "editor"):
            for a in c.get(role) or []:
                a = str(a)
                if not CJK.search(a) and is_pinyin(a, 2) and len(a.split()) <= 3:
                    out.append((cid, f"{role} {a!r} without characters, after the pinyin"))
    return out
