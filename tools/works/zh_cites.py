"""The citations of the Chinese periodicals' items in the lists' notes, rewritten in the long form of C23 [748a]
(notes/guide/reading.md, "Citation forms"; the owner, Dec. 9 and 16, 2026; queue item "Chinese-language citations").
The build prints the short form after an item's or a paper's first citation on a page (tools/bib/zhcite.py); the
check holds the form ([zh-cite]). Nothing is read from a source: the characters and the English are the tree's own,
the pinyin is made from the characters by script.

    python3 tools/works/zh_cites.py                 a dry run: the counts, and each change (--quiet: the counts)
    python3 tools/works/zh_cites.py --write         the files rewritten in place, and the list for a reader written
    --root DIR                                      another checkout, or a copy

Needs pypinyin (requirements-dev.txt) and jieba 0.42.1 (word division; `pip install jieba==0.42.1`, or an unpacked
copy on PYTHONPATH); zhconv 1.4.3, if installed, lets jieba divide traditional characters as well. Scope: every entry's `n` and every gloss's text in lists/<key>/*.yaml; never `c`.

STYLE
1. A citation is found by its paper (zhcite.PAPERS: the *Renmin ribao*, the *Cankao xiaoxi*), named or by its card:
   '[*Renmin ribao* 人民日报, Jan. 7, 1960](url), at 1', unlinked '*Renmin ribao* 人民日报, Jan. 7, 1960, at 1',
   '(printed in the *Renmin ribao* Oct. 2, 1964)', '[[w.renmin-ribao]], [Oct. 8, 1963, 1](url)'. The paper becomes
   its card (C21 [86a4]; the card's citation is the paper's long form, '*Renmin ribao* 人民日报 (*People's
   Daily*)', its short form '*Renmin ribao*': zhcite.py, STYLE 1), the date and the page inside the link, the page
   without "at" or "p.": '[[w.renmin-ribao]], [Jan. 7, 1960, 1](url)'. A paper named with no date after it (the
   "*Renmin ribao* editorial") is left alone. A citation of the paper with no item before it is listed for a reader
   (the item's title, STYLE 5).
2. The item before it, read back from the paper, in any of the forms the readers wrote:
       "English" 《字》,              "字" ("English"),            "English" (字),
       "pinyin" 〈字〉 ("English"),    "字,"                        and an author or byline before any of them;
   its characters are the 字 (the outer 《》 or 〈〉 dropped; marks inside a headline kept as written), its English
   the reader's, its pinyin made afresh from the characters (STYLE 4), the pinyin a reader wrote set aside so that
   every title is divided the same way. Written: '"pinyin" 字 ("English"), '. English inside a title's quotation
   marks loses its own double marks for single ones ("The 'Cyprus Question' Conference Opens"), as American usage
   nests them; English in parentheses that is not one quoted title ("A Successful On-the-Spot Conference,"
   editorial) is kept as it stands.
3. The author. A dispatch's "Xinhua," is dropped (before the item, or between it and the paper). A person
   written in characters alone takes the pinyin of the name (STYLE 4) before them ("Wu Yikuang 吴一匡"); two names
   in characters separated by a space are two authors ("Yang Xu 杨诩 and Lin Hai 林海"). A name the reader wrote in
   roman keeps the reader's form (the author's preferred form, else pinyin). A collective byline: "*Renmin ribao*
   observer 观察家" becomes "Guanchajia 观察家 [Observer]" (BYLINES: the English the tree gives; one with none
   goes to the list for a reader).
4. Pinyin by script: the words divided by jieba's dictionary (GB/T 16159's word division as near as a dictionary
   comes: "Wujiang zuida de xiantan datong"), each word's syllables from pypinyin, joined, an apostrophe before a
   syllable that opens with a, o or e inside a word ("Xi'an"), ü written ü, no tones (works.py STYLE 10); a word of
   four or more characters divided again into the dictionary's words ("gangtie gongren", not "gangtiegongren"). The
   first word capitalized, and a word jieba tags a place or a body (ns, nrt, nt); a person (the register's
   characters, sources/people.yaml, or a word jieba tags a name) of two or three characters whose first is a common
   surname written surname apart ("Mao Zedong"). Marks: 「」
   『』 《》 “” become single quotation marks, ，、 a comma, ：a colon, ；a semicolon, ！？ themselves, （） round
   brackets, the name dot a space, a dash an em dash, the space between a headline's parts a semicolon. Provisional
   (C23): a reader may better it.
5. What the script cannot do goes to notes/cjk/zh-cites-for-reader.tsv, a row each (entry, field, what is wanting,
   the citation): an item with no English (the reader translates; nothing is translated by eye here), an item with
   English and no characters, an author in roman with no characters, a byline with no English, an item the parser
   cannot read, and a citation of the paper with no item's title. The citation is rewritten as far as the script
   can. A later run adds its rows to the list and drops none: a row a reader has settled is deleted by the reader.
6. The claim map (`src`) is kept: a change that would leave a row naming nothing (claims.resolve) is not made, and
   is listed.
7. `--corporate`: the cards' non-English corporate authors and editors with no English in square brackets after
   them (zhcite.card_problems) are written to notes/cjk/corporate-authors-for-reader.tsv, for a reader to translate
   (C23: "Viện Lịch sử Quân sự Việt Nam [Military History Institute of Vietnam]"); the tree held the English of one
   (the guide's own example), set by hand on Dec. 17, 2026, and of none of the Chinese ones. works.py drops the
   translation from the short form and the heading.
8. Any other Chinese title in a note glossed the old way, the characters in 《》 or 〈〉 after a quoted title, a
   document's or a book's ('"Notice on ..." 《中共中央关于...的通知》'), is written as the items are (STYLE 2):
   '"pinyin" 字 ("English")', the reader's pinyin set aside where it is one (most of its letters those of the
   script's pinyin). Marks a headline holds inside, and 《》 standing in prose alone ("the book 《毛选》"), are kept.
   A title with brackets of its own inside a parenthetical is listed for a hand: a third level of brackets hides
   the pinpoint after it from the notes' parser (cal.1961-06-15.china-leadership-2).
"""
import argparse
import collections
import glob
import os
import re
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(REPO, "tools"))
sys.path.insert(0, HERE)

from bib import zhcite  # noqa: E402
from newspaper_cites import emit, values  # noqa: E402

CJK_CH = zhcite.CJK_CH
CJK = zhcite.CJK
HAN = re.compile(f"[{CJK_CH}]")

# Collective bylines and their English, as the tree gives them (notes/guide/reading.md, "Citation forms").
BYLINES = {
    "观察家": "Observer", "評論員": "Commentator", "评论员": "Commentator",
    "人民日报编辑部": "Editorial Department of the People's Daily",
}
SURNAMES = set("王李张刘陈杨黄赵吴周徐孙马朱胡郭何高林罗郑梁谢宋唐许韩冯邓曹彭曾肖田董袁潘于蒋蔡余杜叶程苏魏吕丁任沈姚卢姜崔钟谭陆汪范金石廖贾夏韦付方白邹孟熊秦邱江尹薛闫段雷侯龙史陶黎贺顾毛郝龚邵万钱严覃武戴莫孔向汤"
               "張劉陳楊黃趙吳孫馬羅鄭謝韓馮鄧蕭葉蘇呂盧鍾譚陸閻賀顧龔萬錢嚴湯康聂聶粟乔喬廖荣榮伍柯柳"
               "焦包左文庞樊兰殷施翟安颜倪牛温芦季俞章鲁葛申尤毕丛邢岳齐梅庄辛管祝涂谷祁时舒耿牟卜詹关苗凌费纪靳盛童"
               "甄项曲成游阳裴席卫查屈鲍位霍翁隋甘景薄单司柏宁阮桂闵解强柴华车冉房边胥饶虞巩聂黎鄢易蒙应宫杭洪")
COMPOUND = {"欧阳", "司马", "诸葛", "上官", "东方", "皇甫", "司徒", "夏侯", "令狐", "端木", "歐陽", "司馬", "諸葛", "東方"}

_jieba = None


def _seg():
    global _jieba
    if _jieba is None:
        import logging
        import warnings
        warnings.filterwarnings("ignore", category=SyntaxWarning)
        import jieba
        import jieba.posseg
        jieba.setLogLevel(logging.ERROR)
        _jieba = jieba.posseg
        path = os.path.join(REPO, "sources", "people.yaml")      # the register's persons, known as names
        try:
            reg = yaml.safe_load(open(path, encoding="utf-8")) or {}
        except OSError:
            reg = {}
        for row in reg.values():
            ch = str((row or {}).get("chars") or "") if isinstance(row, dict) else ""
            if re.fullmatch(f"[{CJK_CH}]{{2,4}}", ch):
                NAMES.add(ch)
                jieba.add_word(ch, tag="nr")
    return _jieba


NAMES = set()


def _simplified(t):
    """Traditional characters read as simplified, for the word division alone (zhconv 1.4.3, where installed; the
    pinyin is the same): jieba's dictionary is simplified. Where the conversion changes the length, as written."""
    try:
        import zhconv
    except ImportError:
        return t
    s = zhconv.convert(t, "zh-hans")
    return s if len(s) == len(t) else t


def _is_person(w):
    return 2 <= len(w) <= 3 and (w[0] in SURNAMES or w[:2] in COMPOUND) or len(w) == 4 and w[:2] in COMPOUND


def _syllables(word):
    from pypinyin import lazy_pinyin
    return lazy_pinyin(word, v_to_u=True, errors=lambda x: list(x))


def _join(sylls):
    out = ""
    for s in sylls:
        if out and s[:1] in "aoeāáǎàōóǒòēéěè" and HAN.search(s) is None and out[-1].isalpha():
            out += "'"
        out += s
    return out


def person(zh):
    """A Chinese personal name in pinyin: surname apart, given name joined ("Mao Zedong", "Ouyang Hai")."""
    zh = zh.strip()
    k = 2 if zh[:2] in COMPOUND else 1
    sur, given = _join(_syllables(zh[:k])), _join(_syllables(zh[k:]))
    return (sur.capitalize() + (" " + given.capitalize() if given else "")).strip()


MARKS = {"「": "'", "」": "'", "『": "'", "』": "'", "《": "'", "》": "'", "〈": "'", "〉": "'", "“": "'", "”": "'",
         "‘": "'", "’": "'", "，": ",", "、": ",", "：": ":", "；": ";", "！": "!", "？": "?", "（": "(", "）": ")",
         "·": " ", "・": " ", "%": "%", "─": "—", "—": "—", "——": "—", "。": ".", "…": "…"}


FULLWIDTH = {chr(0xFF10 + i): str(i) for i in range(10)} | {"％": "%", "Ａ": "A", "Ｂ": "B", "Ｃ": "C"}


def split_long(word):
    """A word of four or more characters divided into dictionary words of two or more, the fewest (STYLE 4):
    钢铁工人 into 钢铁 工人, 毛泽东思想 into 毛泽东 思想; kept whole where no such division is found."""
    if len(word) < 4:
        return [word]
    freq = _seg().dt.tokenizer.FREQ
    best = {0: (0, 0.0, [])}
    for i in range(len(word)):
        if i not in best:
            continue
        n, f, parts = best[i]
        for j in range(i + 2, len(word) + 1):
            w = word[i:j]
            if (i, j) == (0, len(word)) or not freq.get(w):
                continue
            cand = (n + 1, f + __import__("math").log(freq[w]), parts + [w])
            if j not in best or (cand[0], -cand[1]) < (best[j][0], -best[j][1]):
                best[j] = cand
    if len(word) not in best:
        return [word]
    return [x for part in best[len(word)][2] for x in split_long(part)]


def pinyin(zh):
    """A title in pinyin (STYLE 4)."""
    text = "".join(FULLWIDTH.get(ch, ch) for ch in zh.strip())
    text = re.sub(r"(?<=\d) (?=[\d%])", "", text)
    parts = re.split(r"[\u3000 ]+", text)
    tags = _seg().dt.word_tag_tab
    out = []
    for pi, part in enumerate(parts):
        toks = []
        for w in _seg().cut(_simplified(part)):
            word, flag = w.word, w.flag
            if word in MARKS or all(ch in MARKS for ch in word):
                toks.append(("mark", "".join(MARKS.get(ch, ch) for ch in word)))
                continue
            if not HAN.search(word):
                toks.append(("word", word))
                continue
            if word in NAMES or flag in ("nr", "nrfg") and _is_person(word) or flag in ("t", "nz") and len(word) == 3 \
                    and _is_person(word):
                toks.append(("word", person(word) if _is_person(word) else _join(_syllables(word)).capitalize()))
                continue
            subs = [word] if flag in ("nrt", "nrfg") or flag == "nr" and len(word) <= 3 else split_long(word)
            for sw in subs:
                f2 = flag if len(subs) == 1 else tags.get(sw, "")
                if sw in NAMES or f2 == "nr" and _is_person(sw):
                    toks.append(("word", person(sw) if _is_person(sw) else _join(_syllables(sw)).capitalize()))
                    continue
                py = _join(_syllables(sw))
                if f2 in ("ns", "nrt", "nt") or (len(subs) > 1 and flag in ("ns", "nt")):
                    py = py[:1].upper() + py[1:]
                toks.append(("word", py))
        s = ""
        quote_open = False
        for kind, t in toks:
            if kind == "mark":
                if t == "'":
                    if quote_open:
                        s = s.rstrip() + "'"
                    else:
                        s += (" " if s and not s.endswith(("(", " ")) else "") + "'"
                    quote_open = not quote_open
                elif t in ",:;!?.)…%":
                    s = s.rstrip() + t
                elif t == "(":
                    s += (" " if s and not s.endswith(" ") else "") + "("
                elif t == "—":
                    s = s.rstrip() + "—"
                else:
                    s += t
            else:
                if s and not s.endswith((" ", "(", "—")) and not (s.endswith("'") and quote_open):
                    s += " "
                s += t
        out.append(s.strip())
    s = "; ".join(x for x in out if x)
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"—+", "—", s)
    for i, ch in enumerate(s):                 # the first letter capitalized
        if ch.isalpha():
            s = s[:i] + ch.upper() + s[i + 1:]
            break
    return s


# --- reading a note ------------------------------------------------------------------------------------------------

PNAME = r"(?P<paper>" + zhcite.PNAMES + r")"
PZS = "|".join(re.escape(x) for x in [v[1] for v in zhcite.PAPERS.values()] + list(zhcite.PZ_ALT))
PIN = r"(?:at |p\. |pp\. )?(?P<pin>\d{1,2}(?:[–-]\d{1,2})?(?:,? (?:and )?\d{1,2}(?:[–-]\d{1,2})?)*)"
END = r"(?=[.;:)]|,? and |, |\s\(|\s|$)"
# the paper and its citation, old or new
CITE = re.compile(
    r"(?:(?P<the>the )?(?P<open>\[)?\*" + PNAME + r"\*(?: 《?(?P<pz>" + PZS + r")》?)?"
    r"(?: \(\*(?:People's Daily|Reference News)\*\))?"
    r"|" + zhcite.CARD_RE + ")"
    r"(?:,? (?P<lopen>\[)?(?P<date>" + zhcite.DATE + r")(?:, (?P<pin_in>" + zhcite.PIN + r"))?)"
    r"(?:(?(open)\]\((?P<url>[^)\s]+)\)|(?(lopen)\]\((?P<url2>[^)\s]+)\))))"
    r"(?:(?:,? " + PIN + ")" + END + ")?")


def _quote_start(s, end):
    """The opening quotation mark of the quotation whose closing mark is at s[end] (inner marks nested)."""
    depth = 0
    i = end
    while i >= 0:
        if s[i] == '"':
            prev = s[i - 1] if i > 0 else " "
            nxt = s[i + 1] if i + 1 < len(s) else " "
            closing = i == end or (prev not in " ([" and nxt in " ,.;:)!?'\"") and not (prev in " ([" or i == 0)
            if i == end:
                depth = 1
            elif closing:
                depth += 1
            else:
                depth -= 1
                if depth == 0:
                    return i
        i -= 1
    return -1


def _paren_start(s, end):
    depth = 0
    for i in range(end, -1, -1):
        if s[i] == ")":
            depth += 1
        elif s[i] == "(":
            depth -= 1
            if depth == 0:
                return i
    return -1


def _is_zh(t):
    t = t.strip().strip('"')
    han = len(HAN.findall(t))
    lat = len(re.findall(r"[A-Za-z]", t))
    return han > 0 and han >= lat


def _nest(t):
    """Double quotation marks inside a quoted title made single (STYLE 2)."""
    return t.replace('"', "'")


UNIT = (r"(?:[A-Z][\w'’\-]*(?: [A-Z][\w'’\-]*){0,3}(?: [" + CJK_CH + r"·]{2,12})?|[" + CJK_CH + r"·]{2,12})"
        r"(?: \((?:poem|drawing|photo|photograph|photographs|cartoon|text|words|music|woodcut|painting|"
        r"calligraphy|picture)\))?")
AUTHORS = re.compile(r"(?:^|(?<=[.;:] )|(?<=\()|(?<=^))(?P<au>" + UNIT + r"(?:(?:, | and |, and | )" + UNIT + r")*), $")
COLLECTIVE = re.compile(r"(?:^|(?<=[.;:] )|(?<=\())(?P<au>\*(?:" + zhcite.PNAMES + r")\* (?P<en>observer|commentator) "
                        r"(?P<zh>[" + CJK_CH + r"]+)), $")
XINHUA_END = re.compile(r"(?:^|(?<=[.;:] )|(?<=\())Xinhua, $")


COLLECTIVE_ZH = re.compile(r"(?:评论员|評論員|观察家|觀察家|编辑部|編輯部|记者|記者|通讯员|通訊員|短评|短評|社论|社論)$")
COLLECTIVE_EN = re.compile(r"^(?:(?:Special |Staff |Our )?(?:Commentator|Observer|Correspondent|Reporter)s?|"
                           r"Editorial Department.*|Short Commentary)$")


def one_name(zh, want):
    """A name in characters alone (STYLE 3): a byline, a Chinese person, or as written with a want."""
    if zh in BYLINES or COLLECTIVE_ZH.search(zh):
        en = BYLINES.get(zh)
        if en is None:
            want.append(f"the English of the byline {zh}")
            return f"{pinyin(zh)} {zh}"
        return f"{pinyin(zh)} {zh} [{en}]"
    if 2 <= len(zh) <= 3 and (zh[0] in SURNAMES or zh[:2] in COMPOUND) or len(zh) == 4 and zh[:2] in COMPOUND:
        return f"{person(zh)} {zh}"
    want.append(f"the transliteration of the author {zh}")
    return zh


def author_text(au, want):
    """The author as the long form writes it (STYLE 3); `want` collects what a reader must supply."""
    units = re.split(r"(, and |, | and )(?=[A-Z" + CJK_CH + r"])", au)
    out = []
    for u in units:
        if u in (", and ", ", ", " and "):
            out.append(u)
            continue
        m = re.match(r"^(?P<name>.*?)(?P<role> \([a-z ]+\))?$", u)
        name, role = m.group("name"), m.group("role") or ""
        if name == "Xinhua":                                   # a dispatch's credit: dropped (C23)
            continue
        if HAN.search(name) and not re.search(r"[A-Za-z]", name):
            names = name.split()
            if len(names) > 1 and all(2 <= len(x) <= 3 and (x[0] in SURNAMES) for x in names):
                out.append(" and ".join(one_name(x, want) for x in names) + role)
            elif len(names) > 1:
                want.append(f"the transliteration of the author {name}")
                out.append(name + role)
            else:
                out.append(one_name(name, want) + role)
        else:
            mm = re.match(r"^(?P<en>[A-Z][A-Za-z ]+?) (?P<zh>[" + CJK_CH + r"]+)$", name)
            if mm and COLLECTIVE_EN.match(mm.group("en")):     # 'Commentator 本报评论员': the reader's English
                out.append(f"{pinyin(mm.group('zh'))} {mm.group('zh')} [{mm.group('en')}]{role}")
                continue
            if not HAN.search(name):
                want.append(f"the characters of the author {name}")
            out.append(name + role)
    t = "".join(out)
    t = re.sub(r"^(?:, and |, | and )|(?:, and |, | and )$", "", t)
    t = re.sub(r"(?:, and |, | and )(?=(?:, and |, | and ))", "", t)
    return t


class Item:
    def __init__(self):
        self.zh = self.tr = self.tr_raw = None
        self.author = ""
        self.want = []


def _title(t):
    """The item's title at the end of t (t ends just before ', ' and the paper): (its start, Item) or None."""
    it = Item()
    if t.endswith(',"'):                                   # '"字," *Renmin ribao*': one quoted element
        q0 = _quote_start(t, len(t) - 1)
        if q0 < 0:
            return None
        inner = t[q0 + 1:-2]
        if _is_zh(inner):
            it.zh = inner
        else:
            it.tr = inner
        return q0, it
    body = t
    m = re.search(r"(?:^|, )Xinhua$", body)                # '"字" ("English"), Xinhua, *Renmin ribao*'
    if m:
        body = body[:m.start()]
    if body.endswith(")"):
        p0 = _paren_start(body, len(body) - 1)
        if p0 < 1 or body[p0 - 1] != " ":
            return None
        inner = body[p0 + 1:-1]
        body = body[:p0 - 1]
        if _is_zh(inner) and not inner.startswith('"'):
            it.zh = inner
        elif inner.startswith('"') and inner.endswith('"') and _quote_start(inner, len(inner) - 1) == 0:
            it.tr = inner[1:-1]
        else:
            it.tr_raw = inner
    if body.endswith(("〉", "》")):
        b0 = body.rfind("〈" if body.endswith("〉") else "《")
        if b0 < 0 or it.zh is not None:
            return None
        it.zh = body[b0 + 1:-1]
        body = body[:b0].rstrip()
        if not body.endswith('"'):                         # '胡錦濤, 〈字〉, *Renmin ribao*': the characters alone
            return (b0 + 0, it) if (not body or body.endswith(",")) else None
    if not body.endswith('"'):
        return None
    q0 = _quote_start(body, len(body) - 1)
    if q0 < 0:
        return None
    inner = body[q0 + 1:-1]
    if _is_zh(inner):
        if it.zh is not None:
            return None
        it.zh = inner
    elif it.tr is None and it.tr_raw is None:
        it.tr = inner                                       # the English, or a pinyin title (item_text tells)
    # else: a pinyin title a reader wrote before 〈字〉 ("English"): set aside (STYLE 2)
    if it.zh is None and it.tr is None and it.tr_raw is None:
        return None
    return q0, it


def read_item(s):
    """The item before a paper, s ending just before it: (index where the item and its author begin, Item) or
    (len(s), None) where there is no item (STYLE 2)."""
    t = s
    m = XINHUA_END.search(t)
    if m:
        t = t[:m.start()]
    if t.endswith(", "):
        r = _title(t[:-2])
    elif t.endswith(',"' + " "):
        r = _title(t[:-1])
    else:
        r = None
    if r is None:
        return len(s), None
    start, it = r
    # the author
    head = t[:start]
    m = COLLECTIVE.search(head)
    if m:
        zh = m.group("zh")
        en = BYLINES.get(zh)
        if en is None:
            it.want.append(f"the English of the byline {zh}")
            it.author = f"{pinyin(zh)} {zh}, "
        else:
            it.author = f"{pinyin(zh)} {zh} [{en}], "
        return m.start("au"), it
    m = XINHUA_END.search(head)
    if m:
        return m.start(), it
    m = AUTHORS.search(head)
    if m and not re.match(r"^(?:See|Also|Cf|And|The|In|On|From|By|To|Check|Names|Made|Compare|Both|Its|His|Her)\b",
                          m.group("au")):
        it.author = author_text(m.group("au"), it.want) + ", "
        return m.start("au"), it
    return start, it


def item_text(it):
    """The item's long form, to the paper (STYLE 2)."""
    out = it.author
    if it.zh is None:
        it.want.append("the characters of the title")
        return None
    zh = it.zh.strip()
    py = pinyin(zh)
    if it.tr is not None and re.sub(r"[^a-z]", "", it.tr.lower()) == re.sub(r"[^a-z]", "", py.lower()):
        it.tr = None                       # a pinyin title the reader gave as its English: no English
    out += f'"{_nest(py)}" {zh}'
    if it.tr is not None:
        out += f' ("{_nest(it.tr.rstrip(","))}")'
    elif it.tr_raw is not None:
        out += f" ({it.tr_raw})"
    else:
        it.want.append("the English of the title")
    return out + ", "


def card_of(m):
    if m.group("card"):
        return m.group("card")
    return zhcite.PAPERS[zhcite.PAPER_ALT.get(m.group("paper"), m.group("paper"))][0]


def paper_text(m):
    card = card_of(m)
    url = m.group("url") or m.group("url2")
    pin = m.group("pin_in") or m.group("pin")
    when = m.group("date") + (f", {pin}" if pin else "")
    return f"[[{card}]], " + (f"[{when}]({url})" if url else when)


def transform(v):
    """(the text rewritten, [(kind, detail)], [wants]) (STYLE 1-3)."""
    log, wants = [], []
    out, k = [], 0
    for m in CITE.finditer(v):
        if m.start() < k:
            continue
        new_paper = paper_text(m)
        pre = v[k:m.start()]
        if re.search(r"(?<=[)\"], )Xinhua, $", pre):                  # a dispatch's credit after a byline: dropped
            pre = pre[:-len("Xinhua, ")]
        desc = re.search(r', \*(?:' + zhcite.PNAMES + r')\* (?P<d>editorial|commentary|commentator\'s article), $', pre)
        if desc and pre[:desc.start()].endswith(")"):                 # '("English"), *Renmin ribao* editorial, '
            pre = pre[:desc.start()] + ", "
        done = [x for x in zhcite.ITEM.finditer(pre + f"[[{card_of(m)}]]") if x.end() == len(pre)]
        i, it = (len(pre), None) if done else read_item(pre)
        if desc and it is not None:
            if it.tr is not None:
                it.tr_raw, it.tr = f'"{_nest(it.tr.rstrip(","))}," {desc.group("d")}', None
            elif it.tr_raw is not None:
                it.tr_raw += f", {desc.group('d')}"
        if done and not done[0].group("tr"):
            wants.append(("the English of the title", v[done[0].start() + k:m.end()]))
        if it is not None:
            body = item_text(it)
            if body is None:
                for w in it.want:
                    wants.append((w, v[max(k, m.start() - 160):m.end()]))
                out.append(pre)
            else:
                out.append(pre[:i] + body)
                for w in it.want:
                    wants.append((w, body + new_paper))
                log.append(("item", card_of(m)))
        else:
            out.append(pre)
            if not done and re.search(r"[》〉]\)?,? $|\)\s*,? $", pre) and re.search(f"[{CJK_CH}]", pre[-80:]):
                wants.append(("an item the script cannot read", v[max(k, m.start() - 160):m.end()]))
            elif not done:
                wants.append(("the item's title (the paper is cited without it)", v[max(k, m.start() - 120):m.end()]))
            log.append(("paper", card_of(m)))
        out.append(new_paper)
        k = m.end()
    out.append(v[k:])
    return "".join(out), log, wants


def _close(s, i):
    """The index of the bracket closing the 《 or 〈 at s[i] (one level of nesting)."""
    o = s[i]
    c = {"《": "》", "〈": "〉"}[o]
    depth = 0
    for j in range(i, len(s)):
        if s[j] in "《〈":
            depth += 1
        elif s[j] in "》〉":
            depth -= 1
            if depth == 0:
                return j if s[j] == c else -1
    return -1


def _like(a, b):
    import difflib
    f = lambda t: re.sub(r"[^a-z]", "", t.lower().replace("ü", "u").replace("v", "u"))
    return difflib.SequenceMatcher(None, f(a), f(b)).ratio() >= 0.8


def titles(v):
    """Any other Chinese title glossed in 《》 or 〈〉 after a quoted title (STYLE 8): '"English" 《字》' and
    '"pinyin" 〈字〉 ("English")' become '"pinyin" 字 ("English")'. (the text, [wants])."""
    wants, out, k, n = [], [], 0, 0
    for m in re.finditer(r'" (?=[《〈])', v):
        if m.start() < k:
            continue
        b0 = m.end()
        b1 = _close(v, b0)
        if b1 < 0:
            continue
        q0 = _quote_start(v, m.start())
        if q0 < 0 or q0 < k:
            continue
        q, zh = v[q0 + 1:m.start()], v[b0 + 1:b1]
        if _is_zh(q) or not HAN.search(zh):
            continue
        end = b1 + 1
        tr = None
        py = pinyin(zh)
        pm = re.match(r' \("(?P<e>[^"]*(?:"[^"]*"[^"]*)*)"\)', v[end:])
        if _like(q, py):                                      # the reader's pinyin: set aside
            if pm:
                tr, end = pm.group("e"), end + pm.end()
        else:
            tr = q
        new = f'"{_nest(py)}" {zh}' + (f' ("{_nest(tr.rstrip(","))}")' if tr else "")
        if v[:q0].count("(") > v[:q0].count(")") and "(" in (py + (tr or "")):
            wants.append(("a title in 《》 inside a parenthetical, with brackets of its own: by hand", v[q0:end]))
            continue                              # a third level of brackets: the notes' parser reads two
        if tr is None:
            wants.append(("the English of the title", new))
        out.append(v[k:q0])
        out.append(new)
        k = end
        n += 1
    out.append(v[k:])
    return "".join(out), wants, n


def relevant(t):
    return any(p in t for p in list(zhcite.PAPERS) + list(zhcite.PAPER_ALT) + list(zhcite.CARDS))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--root", default=REPO)
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--list", default="notes/cjk/zh-cites-for-reader.tsv")
    ap.add_argument("--corporate", action="store_true", help="write the cards' corporate authors list alone (STYLE 7)")
    a = ap.parse_args()
    if a.corporate:
        from bib import store
        rows = sorted(set(zhcite.card_problems(store.Series())), key=lambda r: (r[1], r[0]))
        path = os.path.join(a.root, "notes", "cjk", "corporate-authors-for-reader.tsv")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("card\tname\twanting\n")
            for cid, name in rows:
                fh.write(f"{cid}\t{name}\tthe English, in square brackets after the name\n")
        print(f"{len(rows)} cards' corporate authors without their English: {os.path.relpath(path, a.root)}")
        return
    from bib import claims
    kinds, wants_n = collections.Counter(), collections.Counter()
    rows, nvals, nfiles = [], 0, 0
    for f in sorted(glob.glob(os.path.join(a.root, "lists", "*", "*.yaml"))):
        text = open(f, encoding="utf-8").read()
        if not relevant(text) and "《" not in text and "〈" not in text:
            continue
        lines = text.split("\n")
        changed = False
        ents = None
        for i, pre, raw, eid, fld in values(lines):
            if not relevant(raw) and "《" not in raw and "〈" not in raw:
                continue
            try:
                v = yaml.safe_load(raw)
            except yaml.YAMLError:
                continue
            if not isinstance(v, str):
                continue
            new1, log, wants = transform(v)
            new, w2, nt = titles(new1) if ("《" in new1 or "〈" in new1) else (new1, [], 0)
            if new != v and fld == "n":
                if ents is None:
                    d = yaml.safe_load(text)
                    ents = {e.get("id"): e for e in (d.get("entries") or [])} if isinstance(d, dict) else {}
                e = ents.get(eid)

                def kept(t):
                    if e is None or not e.get("src"):
                        return True
                    ok = lambda n: {r for r, kind, *_, item in claims.resolve(dict(e, n=n)) if kind and item is not None}
                    return ok(v) <= ok(t)
                if not kept(new):
                    if new1 != new and kept(new1):
                        w2, nt = [("the claim map would break: the titles in 《》 by hand", v[:300])], 0
                        new = new1
                    else:
                        wants, w2, nt = [("the claim map would break: rewrite by hand", v[:300])], [], 0
                        new, log = v, []
            wants += w2
            log += [("title", "")] * nt
            for kd, d in log:
                kinds[kd] += 1
            for w, cite in wants:
                wants_n[re.sub(r" [^ ]*[" + CJK_CH + r"].*", "", w) if w.startswith("the characters of the author")
                        else w] += 1
                rows.append((eid, fld, w, cite))
            if new == v:
                continue
            line = emit(pre, raw, new)
            assert yaml.safe_load(line[len(pre):]) == new, (f, i + 1)
            if not a.quiet:
                print(f"{eid} ({fld}) {os.path.relpath(f, a.root)}:{i + 1}\n  before: {v}\n  after:  {new}")
            lines[i] = line
            changed = True
            nvals += 1
        if changed:
            nfiles += 1
            if a.write:
                open(f, "w", encoding="utf-8").write("\n".join(lines))
    print(f"\n{nvals} values changed in {nfiles} files" + ("" if a.write else " (dry run)"))
    for kd, n in kinds.most_common():
        print(f"  {kd}: {n}")
    print(f"for a reader: {len(rows)}")
    for w, n in wants_n.most_common():
        print(f"  {n:5d} {w}")
    if a.write:
        path = os.path.join(a.root, a.list)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        rows = [tuple(str(x).replace("\t", " ").replace("\n", " ") for x in r) for r in rows]
        if os.path.exists(path):                 # a later run adds to the list; it never drops a row (STYLE 5)
            old = [tuple(ln.rstrip("\n").split("\t")) for ln in open(path, encoding="utf-8")][1:]
            have = collections.Counter(tuple(r[:3]) for r in old)
            more = []
            for r in rows:                       # a row a run finds again is not added twice
                if have[tuple(r[:3])] > 0:
                    have[tuple(r[:3])] -= 1
                else:
                    more.append(r)
            rows = old + more
        with open(path, "w", encoding="utf-8") as fh:
            fh.write("entry\tfield\twanting\tcitation\n")
            for r in rows:
                fh.write("\t".join(str(x).replace("\t", " ").replace("\n", " ") for x in r) + "\n")


if __name__ == "__main__":
    main()
