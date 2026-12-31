"""The citations of the Chinese periodicals' items in the lists' notes, rewritten in the long form of L7 [775c]
(notes/guide/reading.md, "Citation forms"; the owner, Dec. 9 and 16, 2026; queue item "Chinese-language citations").
The build prints the short form after an item's or a paper's first citation on a page (tools/bib/zhcite.py); the
check holds the form ([zh-cite]). Nothing is read from a source: the characters and the English are the tree's own,
the pinyin is made from the characters by script.

    python3 tools/works/zh_cites.py                 a dry run: the counts, and each change (--quiet: the counts)
    python3 tools/works/zh_cites.py --write         the files rewritten in place, and the list for a reader written
    python3 tools/works/zh_cites.py --uncarded      STYLE 13 alone, the counts (with --write, the list)
    python3 tools/works/zh_cites.py --italics       STYLE 12 alone, a dry run (with --write, written; --quiet)
    --root DIR                                      another checkout, or a copy

Needs pypinyin (requirements-dev.txt) and jieba 0.42.1 (word division; `pip install jieba==0.42.1`, or an unpacked
copy on PYTHONPATH); zhconv 1.4.3, if installed, lets jieba divide traditional characters as well. Scope: every
entry's `n` and every gloss's text in lists/<key>/*.yaml, and the titles in the calendar's lines (STYLE 10).

STYLE
1. A citation is found by its paper (zhcite.PAPERS: the *Renmin ribao*, the *Cankao xiaoxi*), named or by its card:
   '[*Renmin ribao* 人民日报, Jan. 7, 1960](url), at 1', unlinked '*Renmin ribao* 人民日报, Jan. 7, 1960, at 1',
   '(printed in the *Renmin ribao* Oct. 2, 1964)', '[[w.renmin-ribao]], [Oct. 8, 1963, 1](url)'. The paper becomes
   its card (C21 [86a4]; the card's citation is the paper's long form, '*Renmin ribao* 人民日报 (*People's
   Daily*)', its short form '*Renmin ribao*': zhcite.py, STYLE 1), the date and the page inside the link, the page
   without "at" or "p.": '[[w.renmin-ribao]], [Jan. 7, 1960, 1](url)'. A paper named with no date after it (the
   "*Renmin ribao* editorial") is left alone. A citation of the paper with no item before it is listed for a reader
   (the item's title, STYLE 5).
   a. The *Hongqi* and the *Guangming ribao* too, since Dec. 22, 2026: '*Hongqi* 1966, no. 14 (Nov. 1, 1966), 1–3',
      '*Hongqi* no. 14, Nov. 1, 1966' become '[[w.hongqi]], no. 14 (Nov. 1, 1966), 1–3'; with the year alone, 'no. 24
      (1960)' (zhcite.py, STYLE 7). `--write` adds the *Guangming ribao*'s card and the *Hongqi*'s English and short
      form, once (`cards`).
2. The item before it, read back from the paper, in any of the forms the readers wrote:
       "English" 《字》,              "字" ("English"),            "English" (字),
       "pinyin" 〈字〉 ("English"),    "字,"                        and an author or byline before any of them;
   its characters are the 字 (the outer 《》 or 〈〉 dropped; marks inside a headline kept as written), its English
   the reader's, its pinyin the reader's where a reader wrote one (most of its letters those of the script's), else made
   from the characters (STYLE 4). Written: '"pinyin" 字 ("English"), '. English inside a title's quotation
   marks loses its own double marks for single ones ("The 'Cyprus Question' Conference Opens"), as American usage
   nests them; English in parentheses that is not one quoted title ("A Successful On-the-Spot Conference,"
   editorial) is kept as it stands.
3. The author. A dispatch's "Xinhua," is dropped (before the item, or between it and the paper). A person
   written in characters alone takes the pinyin of the name (STYLE 4) before them ("Wu Yikuang 吴一匡"); two names
   in characters separated by a space are two authors ("Yang Xu 杨诩 and Lin Hai 林海"). A name the reader wrote in
   roman keeps the reader's form (the author's preferred form, else pinyin). A collective byline: "*Renmin ribao*
   observer 观察家" becomes "Guanchajia 观察家 [Observer]" (BYLINES: the English the tree gives; one with none
   goes to the list for a reader).
4. Pinyin by script: tools/works/zh_pinyin.py, its STYLE. Provisional (L2): a reader may better it, and what a
   reader wrote is never remade.
5. What the script cannot do goes to notes/cjk/zh-cites-for-reader.tsv, a row each (entry, field, what is wanting,
   the citation): an item with no English (the reader translates; nothing is translated by eye here), an item with
   English and no characters, an author in roman with no characters, a byline with no English, an item the parser
   cannot read, and a citation of the paper with no item's title. The citation is rewritten as far as the script
   can. A later run adds its rows to the list and drops none: a row a reader has settled is deleted by the reader.
6. The claim map (`src`) is kept: a change that would leave a row naming nothing (claims.resolve) is not made, and
   is listed.
7. `--corporate`: the cards' non-English corporate authors and editors with no English in square brackets after
   them (zhcite.card_problems) are written to notes/cjk/corporate-authors-for-reader.tsv, for a reader to translate
   (L2: "Viện Lịch sử Quân sự Việt Nam [Military History Institute of Vietnam]"); the tree held the English of one
   (the guide's own example), set by hand on Dec. 17, 2026, and of none of the Chinese ones. works.py drops the
   translation from the short form and the heading.
8. Any other Chinese title in a note glossed the old way, the characters in 《》 or 〈〉 after a quoted title, a
   document's or a book's ('"Notice on ..." 《中共中央关于...的通知》'), is written as the items are (STYLE 2):
   '"pinyin" 字 ("English")', the reader's pinyin kept where it is one. Marks a headline holds inside, and 《》 standing in prose alone ("the book 《毛选》"), are kept.
   A title with brackets of its own inside a parenthetical is listed for a hand: a third level of brackets hides
   the pinpoint after it from the notes' parser (cal.1961-06-15.china-leadership-2). So is one whose quoted words
   are not the title's English: they hold characters, or give a part of the title alone ("five winds"), or the
   closing mark is followed by more characters.
9. The script's own pinyin is told from a reader's by a ledger, notes/cjk/machine-pinyin-2026-12.tsv: the characters
   and the pinyin of each title the script made. When the rule is mended (zh_pinyin.py and its lists), the next run
   makes those again and renews the ledger; a pair not in the ledger is a reader's and is left. The ledger's first
   rows, 847, are the titles of the run of Dec. 17, 2026: the pinyin in the tree on Dec. 22 that equalled the old
   rule's output for its characters and that stood in no reader's patch in inbox/.
10. The calendar's lines (`c`): a title in 《》 or 〈〉 after a quoted title takes the form of STYLE 8. Nothing else in a
   line is touched. The cuts' marks stay with their words; the claim map's hash of the line (`src`, `c`) is renewed
   with it; a line whose units would change in number is listed, not changed.
11. The Xinhua credit goes from *Renmin ribao* items (zhcite.py, STYLE 8). Its dateline's place becomes the entry's
   `place` where the entry has none, is not tagged ok:fields-place, and its line names no place of its own
   (place_of); else the entry is listed. The dateline goes to the dating record (DATING), unless a dating record has
   the entry's dateline's day already. What the parser does not read whole goes, unchanged, to
   notes/cjk/xinhua-credits-unsure.tsv (`--unsure` writes that list alone).
12. `--italics` (a run of its own: nothing else is changed): the 《》 or 〈〉 round a title's characters after the title in
   italics, '*Gaosong tu* 《高松图》', '*Tall Pines* (《高松图》)', goes: '*Gaosong tu* 高松图' (L7 [775c]: "No brackets or
   guillemets enclose a title"), in the calendar's notes, glosses and lines. Only the two marks go. Not where any of
   these is so (_italic_why); then it is a row of notes/cjk/italic-titles-for-reader.tsv, which `--write` writes
   afresh: the words in italics are pinyin and not the characters' own, or open in lower case ("the *ci* 《满江红》":
   a kind of poem, not the title); the characters open or close with a title's mark of their own, have no Chinese
   character, or run on after the closing mark ("《红旗》杂志"); in a line, the line or its citation would print
   otherwise than now (cjk.walk); the claim map would break.
13. `--uncarded`: the Chinese works the calendar's notes cite in words, with no card, page by page, against L7 [775c]:
   the list notes/cjk/uncarded-cites-for-reader.tsv, written afresh with `--write` (without it, the counts); no entry
   is changed. A carded work needs no such check: its card has the long form and the build shortens it (works.py).
   a. What is read (`uncarded_cites`): in a note (not its "Names:", its "The words:" or its "Check: the Latin form
      ..."), a title in italics that is pinyin (whole syllables, two words or more, a capital first), or that has characters after it; a quoted title
      with characters after it, its pinyin or six characters or more; a title in 《》 or 〈〉 with nothing before it.
      Not a paper of PAPERS or its item (the [zh-cite] check has them), nor a quoted name (every word a capital).
      A gloss is not read.
   b. The page is the page of the calendar, its entries in the page's order (cjk.page_rows). One work is one pinyin,
      its letters alone; a title given in characters or in English is matched by the script's pinyin of its characters.
   c. A row for each work on each page whose first cite there lacks any of the title's pinyin, characters or English,
      or its author's characters or transliteration (AUTHORS), or keeps 《》 round it. With it: how many later cites on
      the page repeat the characters (L7 gives there the transliteration alone; a card makes the build do so), and
      what the tree has of the title in another cite, or the script's pinyin, marked "(script)", for a reader to
      check. The English is only what a reader wrote.
   d. A title that a card has already (by its `title` or `script`) says so: the cite wants the card's link, no more.
   e. The rows are sorted by the work, so that a reader settles a work once for all its pages.
"""
import argparse
import collections
import functools
import glob
import os
import re
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(REPO, "tools"))
sys.path.insert(0, HERE)

from bib import cjk, claims, cuts, zhcite  # noqa: E402
from newspaper_cites import emit, values  # noqa: E402
from zh_pinyin import COMPOUND, HAN, SURNAMES, person, pinyin  # noqa: E402

CJK_CH = zhcite.CJK_CH
CJK = zhcite.CJK

# Collective bylines and their English, as the tree gives them (notes/guide/reading.md, "Citation forms").
BYLINES = {
    "观察家": "Observer", "評論員": "Commentator", "评论员": "Commentator",
    "人民日报编辑部": "Editorial Department of the People's Daily",
}
MADE = os.path.join("notes", "cjk", "machine-pinyin-2026-12.tsv")                  # STYLE 9
UNSURE = os.path.join("notes", "cjk", "xinhua-credits-unsure.tsv")                 # STYLE 11
DATING = os.path.join("notes", "nyt", "dating-2026-12-22-xinhua-credits.tsv")      # STYLE 11
# --- reading a note ------------------------------------------------------------------------------------------------

PNAME = r"(?P<paper>" + zhcite.PNAMES + r")"
PZS = "|".join(re.escape(x) for x in [v[1] for v in zhcite.PAPERS.values()] + list(zhcite.PZ_ALT))
PIN = r"(?:at |p\. |pp\. )?(?P<pin>\d{1,2}(?:[–-]\d{1,2})?(?:,? (?:and )?\d{1,2}(?:[–-]\d{1,2})?)*)"
END = r"(?=[.;:)]|,? and |, |\s\(|\s|$)"
# the paper and its citation, old or new
CITE = re.compile(
    r"(?:(?P<the>the )?(?P<open>\[)?\*" + PNAME + r"\*(?: 《?(?P<pz>" + PZS + r")》?)?"
    r"(?: \(\*(?:People's Daily|Reference News|Red Flag|Guangming Daily)\*\))?"
    r"|" + zhcite.CARD_RE + ")"
    r"(?:,? (?P<lopen>\[)?(?P<date>" + zhcite.WHEN + r")(?:, (?P<pin_in>" + zhcite.PIN + r"))?)"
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


MADE_NOW = set()                   # (characters, pinyin) the script has made since it was last cleared (STYLE 9)


def _made(zh, py):
    MADE_NOW.add((zh, _nest(py)))
    return py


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
        if name == "Xinhua":                                   # a dispatch's credit: dropped (L7)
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
        self.zh = self.tr = self.tr_raw = self.py = None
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
    else:
        it.py = inner                                       # a pinyin title before 〈字〉 ("English"), a reader's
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
    if it.tr is not None and _like(it.tr, py):
        it.py, it.tr = it.tr, None         # a pinyin title the reader gave in the English's place: no English
    if it.py is not None and _like(it.py, py):
        py = it.py.rstrip(",")             # the reader's pinyin, kept (STYLE 2)
    else:
        _made(zh, py)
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
    v = zhcite.HQ_CITE.sub(zhcite.hongqi, zhcite.GM_CITE.sub("*Guangming ribao*, ", v))      # STYLE 1a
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
    """True where `a` is the pinyin `b`, or nearly: not where it has a word no pinyin has ("On Hai Rui")."""
    if re.search(r"\b(?:on|to|the|of|and|in|for|at|with)\b", a.lower()):
        return False
    import difflib
    f = lambda t: re.sub(r"[^a-z]", "", t.lower().replace("ü", "u").replace("v", "u"))
    return difflib.SequenceMatcher(None, f(a), f(b)).ratio() >= 0.8


def _letters(t):
    return re.sub(r"[^a-z]", "", t.lower().replace("ü", "u").replace("v", "u"))


def _not_the_title(tr, zh, after):
    """Why the words quoted before a title in 《》 are not its English, or None."""
    n = len(HAN.findall(zh))
    if HAN.match(after):
        return "the title in 《》 is part of a longer quotation in characters: by hand"
    if HAN.search(tr):
        return "characters inside the English of a title in 《》: by hand"
    if tr[:1].islower() and len(re.findall(r"[\w']+", tr)) < 0.38 * n:
        return "the words before a title in 《》 give only a part of it: by hand"
    return None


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
        run = re.match(r"[^\"()\[\]]*", v[b0:]).group(0)
        if HAN.match(v[b1 + 1:b1 + 2]) and _like(q, pinyin(run)):
            continue                                          # in the form already: the title opens with a title
        end = b1 + 1
        more = re.match(f"（[{CJK_CH}]+）", v[end:])            # 《...的决定》（草案）: the draft's mark is the title's
        if more:
            zh, end = zh + more.group(0), end + more.end()
        tr = None
        py = pinyin(zh)
        pm = re.match(r' \("(?P<e>[^"]*(?:"[^"]*"[^"]*)*)"\)', v[end:])
        if _like(q, py):                                      # the reader's pinyin: kept
            py = q.rstrip(",")
            if pm:
                tr, end = pm.group("e"), end + pm.end()
        elif not pm and len(_letters(q)) > 7 and _letters(q) in _letters(py):
            _made(zh, py)                                     # a part of the title in pinyin: no English
        else:
            tr = q
            why = _not_the_title(tr, zh, v[end:end + 1])
            if why:
                wants.append((why, v[q0:end + 12]))
                continue
            _made(zh, py)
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


# --- the pinyin the script made (STYLE 9) --------------------------------------------------------------------------

def load_made(root):
    """{(characters, pinyin)}: each title's pinyin the script wrote, from the ledger."""
    try:
        with open(os.path.join(root, MADE), encoding="utf-8") as fh:
            return {tuple(ln.rstrip("\n").split("\t")[:2]) for ln in fh if not ln.startswith(("#", "characters\t"))}
    except OSError:
        return set()


def write_made(root, pairs):
    path = os.path.join(root, MADE)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("# The pinyin tools/works/zh_cites.py made for a title from its characters (its STYLE 9), so that a later run can\n"
                 "# mend it, and never a reader's. Written by the script; do not edit.\ncharacters\tpinyin\n")
        for zh, py in sorted(pairs):
            fh.write(f"{zh}\t{py}\n")


PAIR = re.compile(r'"(?P<py>[^"\n]+)" (?=(?P<zh>[^"()\[\]\n]*[' + CJK_CH + r"]))")


def repin(v, by):
    """(the text with the script's own pinyin made afresh, [(characters, was, is)]). `by`: {pinyin: [characters]}."""
    done = []

    def one(m):
        rest = v[m.end():]
        for zh in by.get(m.group("py"), ()):
            if rest.startswith(zh) and not HAN.match(rest[len(zh):len(zh) + 1]):
                new = _nest(pinyin(zh))
                if new != m.group("py"):
                    done.append((zh, m.group("py"), new))
                    return f'"{new}" '
        return m.group(0)
    return PAIR.sub(one, v), done


# --- the credits (STYLE 11) ----------------------------------------------------------------------------------------

_MONTHS = "Jan. Feb. Mar. Apr. May June July Aug. Sept. Oct. Nov. Dec.".split()


def dateline_day(day, text):
    """The dateline's day as the dating record writes it ("Sept. 7"), a bare number read against the paper's day."""
    if day is None or isinstance(day, str):
        return day or ""
    m = re.search(r"\[\[w\.renmin-ribao\]\], \[?(?P<m>" + zhcite.MON + r") (?P<d>\d+), \d{4}", text)
    k = _MONTHS.index(m.group("m"))
    return f"{_MONTHS[k if day <= int(m.group('d')) else k - 1]} {day}"


def uncredit(v):
    """(the note without its Xinhua credits, the credits: zhcite.credits)."""
    found = zhcite.credits(v)
    for a, b, new, *_ in reversed(found):
        v = v[:a] + new + v[b:]
    return v, found


def gazetteer(root):
    """{name: key} of the places whose name one place has."""
    out = collections.defaultdict(set)
    for r in yaml.load(open(os.path.join(root, "sources", "places.yaml"), encoding="utf-8"), Loader=LOADER) or []:
        out[r["name"]].add(r["key"])
    return {n: next(iter(k)) for n, k in out.items() if len(k) == 1}


def place_of(e, name, places):
    """(the key to set as the entry's place, or None; why not, or None): the dateline's place, where the entry has no
    place and nothing in it names another (STYLE 11)."""
    if name is None or e.get("place"):
        return None, None
    tags = e.get("tags") or []
    if "ok:fields-place" in tags:
        return None, "the entry is tagged ok:fields-place: a reader left the place out"
    key = places.get(name)
    if key is None:
        return None, "the gazetteer has no one place of that name"
    c = str(e.get("c") or "")
    if any(t.startswith("a:place:") and t != "a:place:" + key for t in tags) or \
            re.match(r"(?:In |Off |Over )|[A-Z][\w'’-]*(?: [A-Z][\w'’-]*){0,3}(?: [" + CJK_CH + r"]+)?(?:\.|,) ", c):
        return None, "the line names a place of its own"
    return key, None


# --- the data ------------------------------------------------------------------------------------------------------

LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
CARD_GM = """  - id: w.guangming-ribao
    kind: periodical
    script: 光明日报
    trans: Guangming Daily
    c: '*Guangming ribao* 光明日报 (*Guangming Daily*)'
    short: '*Guangming ribao*'
    n: Cited by date and page.
"""


def cards(root, write):
    """The two later papers' cards in the papers' form (STYLE 10): [what changes]."""
    done = []
    path = os.path.join(root, "works", "h.yaml")
    t = open(path, encoding="utf-8").read()
    new = t.replace("    c: '*Hongqi* 红旗'\n", "    c: '*Hongqi* 红旗 (*Red Flag*)'\n    short: '*Hongqi*'\n", 1)
    if new != t:
        done.append("w.hongqi: its English and its short form")
        if write:
            open(path, "w", encoding="utf-8").write(new)
    path = os.path.join(root, "works", "g.yaml")
    t = open(path, encoding="utf-8").read()
    if "  - id: w.guangming-ribao\n" not in t:
        done.append("w.guangming-ribao: a new card")
        at = next((m.start() for m in re.finditer(r"^  - id: (\S+)$", t, re.M) if m.group(1) > "w.guangming-ribao"), len(t))
        if write:
            open(path, "w", encoding="utf-8").write(t[:at] + CARD_GM + t[at:])
    return done


def relevant(t):
    return any(p in t for p in list(zhcite.PAPERS) + list(zhcite.PAPER_ALT) + list(zhcite.CARDS))


def add_rows(path, header, rows):
    """The rows added to a list; a row it has already (its first three columns) is not added twice, and none is
    dropped (STYLE 5)."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    rows = [tuple(str(x).replace("\t", " ").replace("\n", " ") for x in r) for r in rows]
    old = []
    if os.path.exists(path):
        old = [tuple(ln.rstrip("\n").split("\t")) for ln in open(path, encoding="utf-8")][1:]
    have = collections.Counter(tuple(r[:3]) for r in old)
    more = []
    for r in rows:
        if have[tuple(r[:3])] > 0:
            have[tuple(r[:3])] -= 1
        else:
            more.append(r)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\t".join(header) + "\n")
        for r in old + more:
            fh.write("\t".join(r) + "\n")
    return len(more)


class File:
    """One list file: its lines, and each entry's data as it stands."""

    def __init__(self, path):
        self.path = path
        self.text = open(path, encoding="utf-8").read()
        self.lines = self.text.split("\n")
        self.changed = False
        self._ents = None
        self.after = {}                        # line index -> a line to put before it

    @property
    def ents(self):
        if self._ents is None:
            d = yaml.load(self.text, Loader=LOADER)
            self._ents = {e.get("id"): e for e in (d.get("entries") or [])} if isinstance(d, dict) else {}
        return self._ents

    def span(self, eid):
        """(first, end) of the entry's lines."""
        a = self.lines.index(f"  - id: {eid}")
        b = next((j for j in range(a + 1, len(self.lines)) if re.match(r"  - |\S", self.lines[j])), len(self.lines))
        return a, b

    def set(self, i, prefix, raw, new):
        line = emit(prefix, raw, new)
        assert yaml.safe_load(line[len(prefix):]) == new, (self.path, i)
        self.lines[i] = line
        self.changed = True

    def write(self):
        out = []
        for i, ln in enumerate(self.lines):
            if i in self.after:
                out.append(self.after[i])
            out.append(ln)
        open(self.path, "w", encoding="utf-8").write("\n".join(out))


def _resolves(e):
    return {r for r, kind, *_, item in claims.resolve(e) if kind and item is not None}


def the_note(v, by, note):
    """A note's or a gloss's text rewritten: (the text, [kinds], [wants], [credits], [(characters, was, is)])."""
    new1, log, wants = transform(v)
    new, w2, nt = titles(new1) if ("《" in new1 or "〈" in new1) else (new1, [], 0)
    kinds = [k for k, _ in log] + ["title"] * nt
    new, repinned = repin(new, by)
    new, found = uncredit(new) if note else (new, [])
    kinds += ["pinyin made afresh"] * len(repinned) + ["Xinhua credit"] * len(found)
    return new, kinds, wants + w2, found, repinned


def run(root, write, show=None):
    """The whole of it: the counts and the rows for the lists (STYLE 1-11). `show`(id, field, was, is, [kinds])."""
    made = load_made(root)
    by = collections.defaultdict(list)
    for zh, py in made:
        by[py].append(zh)
    places = gazetteer(root)
    res = {"kinds": collections.Counter(), "rows": [], "unsure": [], "dating": [], "values": 0, "files": 0,
           "made": set(made), "cards": cards(root, write)}
    dated = set()
    for f in glob.glob(os.path.join(root, "notes", "nyt", "dating-*.tsv")):
        head, *more = [ln.rstrip("\n").split("\t") for ln in open(f, encoding="utf-8")] or [[]]
        k = next((i for i, h in enumerate(head) if h.lower().replace("_", " ") == "dateline day"), None)
        dated |= {r[0] for r in more if k is not None and len(r) > k and r[k].strip()}
    for path in sorted(glob.glob(os.path.join(root, "lists", "*", "*.yaml"))):
        text = open(path, encoding="utf-8").read()
        if not relevant(text) and "《" not in text and "〈" not in text:
            continue
        f = File(path)
        cal = os.path.basename(os.path.dirname(path)) == "cal"
        for i, pre, raw, eid, fld in list(values(f.lines)):
            if not relevant(raw) and "《" not in raw and "〈" not in raw and not CJK.search(raw):
                continue
            try:
                v = yaml.safe_load(raw)
            except yaml.YAMLError:
                continue
            if not isinstance(v, str):
                continue
            MADE_NOW.clear()
            new, kinds, wants, found, repinned = the_note(v, by, fld == "n")
            e = f.ents.get(eid) if fld == "n" else None
            if new != v and e is not None and e.get("src"):
                was = _resolves(dict(e, n=v))
                if not was <= _resolves(dict(e, n=new)):
                    steps = [("the claim map would break: the titles in 《》 by hand", transform(v)[0]), (None, v)]
                    for why, t in steps:
                        t, rp = repin(t, by)
                        t, fd = uncredit(t)
                        if was <= _resolves(dict(e, n=t)):
                            break
                    else:
                        why, t, fd, rp = None, v, [], []
                    wants = [w for w in wants if t != v] + [(why or "the claim map would break: rewrite by hand", v[:300])]
                    new, found, repinned = t, fd, rp
                    kinds = ["pinyin made afresh"] * len(rp) + ["Xinhua credit"] * len(fd) + (["cites"] if why else [])
                    MADE_NOW.clear()
            res["kinds"].update(kinds)
            res["rows"] += [(eid, fld, w, cite) for w, cite in wants]
            for zh, was_py, is_py in repinned:
                res["made"].discard((zh, was_py))
                res["made"].add((zh, is_py))
            res["made"] |= {(zh, py) for zh, py in MADE_NOW if f'"{py}" {zh}' in new}
            if fld == "n" and cal:
                res["unsure"] += [(eid, why, words, "") for words, why in zhcite.mentions(v)]
            for a, b, _, name, day, words in found:
                dd = dateline_day(day, v)
                if (name or dd) and eid not in dated:
                    m = re.search(zhcite.RMRB, v)
                    w = re.search(r"The words: ([^()]{1,60}?) \(", v)
                    res["dating"].append((eid, name or "", dd, w.group(1) if w else "", "yes" if re.search(r", \d{4}, \d", m.group(0)) else "no"))
                key, why = place_of(e, name, places)
                if key:
                    res["kinds"]["place set"] += 1
                    a0, b0 = f.span(eid)
                    at = next(j for j in range(a0, b0) if f.lines[j].startswith("    thread: "))
                    f.after[at] = f"    place: {key}"
                elif why:
                    res["unsure"].append((eid, "the place: " + why, words, str(e.get("c") or "")[:200]))
            if new != v:
                f.set(i, pre, raw, new)
                res["values"] += 1
                if show:
                    show(eid, fld, v, new, kinds)
        if cal:
            the_lines(f, res, show)
        if f.changed:
            res["files"] += 1
            if write:
                f.write()
    if write:
        write_made(root, res["made"])
        add_rows(os.path.join(root, "notes", "cjk", "zh-cites-for-reader.tsv"), ("entry", "field", "wanting", "citation"),
                 res["rows"])
        add_rows(os.path.join(root, UNSURE), UNSURE_HEAD, res["unsure"])
        if res["dating"]:
            add_rows(os.path.join(root, DATING), ("id", "dateline place", "dateline day", "paper time words", "page shown"),
                     res["dating"])
    return res


# --- 《》 after italics (STYLE 12) -------------------------------------------------------------------------------------

ITALIC = os.path.join("notes", "cjk", "italic-titles-for-reader.tsv")
ITALIC_HEAD = ("entry", "field", "why the script leaves it", "the words")
EMPH = re.compile(r"\*(?P<lab>[^*\n]+)\*")
ITALIC_AT = re.compile(r" (?P<paren>\()?(?=[《〈])")


def _italic_why(lab, zh, after, paren):
    """Why the marks round zh, after the words lab in italics, are left, or None (STYLE 12)."""
    if not HAN.search(zh):
        return "no Chinese characters in the marks"
    if zh[0] in "《〈" or zh[-1] in "》〉":
        return "a title that opens or closes with a title's marks"
    if paren and after[:1] != ")":
        return "more than the title in the parenthesis"
    if re.match(r" ?[" + CJK_CH + r"《〈“「『\d]", after):
        return "characters run on after the title"
    if lab.lstrip("\"'“‘")[:1].islower():
        return "the words in italics open in lower case: perhaps not the title"
    if zhcite.is_pinyin(lab, 1) and not _like(lab, pinyin(zh)):
        return "the words in italics are not the characters' pinyin"
    return None


def unmark(v):
    """(the text with the marks round a title after its italics gone, how many, [(why, the words)] left) (STYLE 12)."""
    out, k, n, left = [], 0, 0, []
    for m in EMPH.finditer(v):                       # the emphases in their order, so that no closing * opens one
        a = ITALIC_AT.match(v, m.end())
        if not a:
            continue
        b0 = a.end()
        b1 = _close(v, b0)
        if b1 < 0:
            continue
        zh = v[b0 + 1:b1]
        why = _italic_why(m.group("lab"), zh, v[b1 + 1:], a.group("paren"))
        if why:
            left.append((why, v[m.start():b1 + 12]))
            continue
        out += [v[k:b0], zh]
        k, n = b1 + 1, n + 1
    return "".join(out) + v[k:], n, left


def _shown(c):
    w = cjk.walk(cuts.strip(c)[0])
    return w.line, w.cites, w.terms


def run_italics(root, write, show=None):
    """STYLE 12 over the calendar: (the titles freed, values, files, rows for a reader)."""
    n = nv = nf = 0
    rows = []
    for path in sorted(glob.glob(os.path.join(root, "lists", "cal", "*.yaml"))):
        text = open(path, encoding="utf-8").read()
        if "《" not in text and "〈" not in text:
            continue
        f, eid = File(path), None
        todo = [(i, pre, raw, e, fld) for i, pre, raw, e, fld in values(f.lines)]
        for i, ln in enumerate(f.lines):
            m = re.match(r"^  - id: (\S+)", ln)
            eid = m.group(1) if m else eid
            if ln.startswith("    c: "):
                todo.append((i, "    c: ", ln[len("    c: "):], eid, "c"))
        for i, pre, raw, eid, fld in sorted(todo):
            if "《" not in raw and "〈" not in raw:
                continue
            v = yaml.safe_load(raw)
            if not isinstance(v, str):
                continue
            new, k, left = unmark(v)
            rows += [(eid, fld, *x) for x in left]
            if new == v:
                continue
            e, why = f.ents[eid], None
            if fld == "c":
                old_c, new_c = cuts.strip(v)[0], cuts.strip(new)[0]
                if _shown(v) != _shown(new):
                    why = "the page would print the line otherwise"
                elif len(claims.units(old_c)) != len(claims.units(new_c)):
                    why = "the claim map would break"
            if e.get("src") and fld in ("c", "n"):
                was, now = (dict(e, **{fld: cuts.strip(x)[0] if fld == "c" else x}) for x in (v, new))
                if not _resolves(was) <= _resolves(now):
                    why = "the claim map would break"
            if why:
                rows.append((eid, fld, why, v[:300]))
                continue
            f.set(i, pre, raw, new)
            if fld == "c":
                rehash(f, eid, old_c, new_c)
                e["c"] = new
            elif fld == "n":
                e["n"] = new
            n, nv = n + k, nv + 1
            if show:
                show(eid, fld, v, new, ["marks after italics"])
        if f.changed:
            nf += 1
            if write:
                f.write()
    if write:
        with open(os.path.join(root, ITALIC), "w", encoding="utf-8") as fh:
            fh.write("\n".join("\t".join(re.sub(r"\s+", " ", x) for x in r) for r in [ITALIC_HEAD, *rows]) + "\n")
    return n, nv, nf, rows


def rehash(f, eid, old_c, new_c):
    """The claim map was made against the line: its hash goes with it (claims, STYLE 4)."""
    a, b = f.span(eid)
    for j in range(a, b):
        if f.lines[j] == "    src:" and f.lines[j + 1].strip().strip("'").endswith(claims.chash(old_c)):
            f.lines[j + 1] = f.lines[j + 1].replace(claims.chash(old_c), claims.chash(new_c))


# --- the works cited with no card, page by page (STYLE 13) ----------------------------------------------------------

UNCARDED = os.path.join("notes", "cjk", "uncarded-cites-for-reader.tsv")
UNCARDED_HEAD = ("the work", "what is wanting", "page", "entry", "cites on the page", "later cites there with characters",
                 "pinyin", "characters", "English", "the words")
NOT_CITES = re.compile(r"(?:The words|Names|Check: the Latin forms?\b[^:.]*):?.*?"
                       r"(?=(?:To check|Check|Made public|Printed for internal circulation|Circulated in China|See|Names|The words)\b|$)")
ENGLISH_WORD = re.compile(r"\b(?:the|of|and|in|to|a|for|on|with|from|by|at)\b", re.I)
_MARKED = r"(?P<m>《(?:[^《》]|《[^《》]*》)*》|〈(?:[^〈〉]|〈[^〈〉]*〉)*〉)"
_BARE = r"(?P<zh>[" + CJK_CH + r"「『“][^A-Za-z(){}\[\]*\"《》〈〉;,.]*(?:\([" + CJK_CH + r"、，]+\))?)"
TITLE_CITE = re.compile(r"(?:\*(?P<i>[^*\n]+)\*|\"(?P<q>[^\"\n]+)\")(?: \(?(?:" + _MARKED + "|" + _BARE + r"))?"
                        r"|(?<![" + CJK_CH + r"「『“”」』》〉])" + _MARKED.replace("<m>", "<alone>"))
NOT_PINYIN = {"One Canada", "Long Time Coming"}        # English titles whose words are all pinyin syllables
GIVEN_EN = re.compile(r"\)? ?(?:\(\"(?P<e>[^\"]*[A-Za-z][^\"]*)\"|\(\*(?P<f>[^*]*[A-Za-z][^*]*)\*|\[(?P<g>[A-Z][^\]]+)\](?!\())")


@functools.lru_cache(None)
def _syllable_rx():
    """A word of whole pinyin syllables, by pypinyin's own table: a name with no characters to tell it by (STYLE 13a)."""
    from pypinyin import lazy_pinyin
    from pypinyin.constants import PINYIN_DICT
    known = {s for k in PINYIN_DICT for s in lazy_pinyin(chr(k), v_to_u=True) if re.fullmatch("[a-zü]+", s)}
    known -= {"n", "ng", "m", "hm", "hng", "ê", "o", "io", "yo"}
    return re.compile("(?:" + "|".join(sorted(known, key=len, reverse=True)) + ")+")


def _all_pinyin(name):
    if name in NOT_PINYIN or not re.fullmatch(r"[A-Za-zü0-9\s'’\"“”.,:;()!?·•–—-]+", name):
        return False
    return all(_syllable_rx().fullmatch(w) for w in re.findall("[a-zü]+", name.lower()))


class Cite:
    def __init__(self, py, zh, en, wants, words):
        self.py, self.zh, self.en, self.wants, self.words = py, zh, en, wants, words
        self.key = _letters(py or pinyin(zh))


def uncarded_cites(note):
    """The Chinese works a note cites in words: [Cite] (STYLE 13a)."""
    v = NOT_CITES.sub(lambda m: "\0" * len(m.group(0)), note or "")
    papers = [(m.start(), m.end()) for m, _ in zhcite.items(v)]
    out = []
    for m in TITLE_CITE.finditer(v):
        if "\0" in m.group(0) or any(a <= m.start() < b for a, b in papers):
            continue
        name, marked = m.group("i") or m.group("q"), m.group("m") or m.group("alone")
        zh = (marked[1:-1] if marked else m.group("zh") or "").strip()
        after = v[m.end():]
        if zh and (not HAN.search(zh) or HAN.match(after)):
            continue
        if name and (name in zhcite.PAPERS or name in zhcite.PAPER_ALT):
            continue
        is_py = bool(name) and not ENGLISH_WORD.search(name) and zhcite.is_pinyin(name, 1 if zh else 2)
        if name and not zh and (m.group("q") or not is_py or name[:1].islower() or not _all_pinyin(name)):
            continue
        if m.group("q") and (len(HAN.findall(zh)) < 6 and not (is_py and _like(name, pinyin(zh)))
                             or name[:1].islower() or (is_py or len(name.split()) < 4)
                             and all(w[:1].isupper() for w in name.split())):
            continue
        if is_py and zh and not _like(name, pinyin(zh)):
            is_py = False
        en = GIVEN_EN.match(after) if zh or is_py else None
        en = next((x for x in en.groups() if x), None) if en else None
        if name and not is_py:
            en = en or name
        wants = [w for w, no in (("pinyin", not is_py), ("characters", not zh), ("English", not en),
                                 ("the marks taken off", bool(marked))) if no]
        au = AUTHORS.search(v[:m.start()].rsplit("\0", 1)[-1])
        if au and not re.match(r"(?:In|On|See|The|As|From|By|Also|Check|Made|To|At|After|Before|" + zhcite.MON + r")\b",
                               au.group("au")):
            aw = []
            author_text(au.group("au"), aw)
            wants += [re.sub(r"^the (characters|transliteration) of the author", r"\1 of the author", w) for w in aw]
        out.append(Cite(name if is_py else "", zh, en or "", wants, v[max(0, m.start() - 40):m.end() + 50].replace("\0", " ").strip()))
    return out


def run_uncarded(series):
    """The rows of the list (STYLE 13c to e)."""
    carded = {}
    for cid, c in series.works.cards.items():
        for x in (c.get("title"), c.get("script")):
            if isinstance(x, str) and x:
                k = _letters(pinyin(x)) if HAN.search(x) else _letters(x) if zhcite.is_pinyin(x, 1) else ""
                if len(k) > 5:
                    carded.setdefault(k, cid)
    pages, dates, given = {}, collections.defaultdict(list), collections.defaultdict(lambda: ["", "", ""])
    for lst in series.lists.values():
        if lst.kind != "calendar":
            continue
        for h, e in cjk.page_rows(series, lst):
            dates[h].append(str(e.get("date") or "")[:7])
            for v in cjk.store_list(e.get("n")):
                for x in uncarded_cites(v) if isinstance(v, str) else ():
                    pages.setdefault((x.key, h), []).append((e["id"], x))
                    g = given[x.key]
                    for i, val in enumerate((x.py, x.zh, x.en)):
                        g[i] = g[i] or val
    rows = []
    for (key, h), cites in pages.items():
        eid, x = cites[0]
        py, zh, en = given[key]
        months = sorted(d for d in dates[h] if len(d) == 7)
        card = carded.get(key)
        wants = [f"the link to its card, {card}"] if card else x.wants
        if wants:
            rows.append((py or zh, "; ".join(wants), "–".join(dict.fromkeys((months[0], months[-1]))) if months else str(h),
                         eid, str(len(cites)), str(sum(1 for _, y in cites[1:] if y.zh)),
                         py or f"{pinyin(zh)} (script)", zh, en, x.words))
    return sorted(rows, key=lambda r: (_letters(r[6]), r[2], r[3])), len(pages), len({k for k, _ in pages})


UNSURE_HEAD = ("entry", "what is unsure", "the credit, in its place", "the line's opening")


def the_lines(f, res, show):
    """The calendar's lines (`c`) of a file: a title glossed in 《》 or 〈〉 after a quoted title, in the form of the
    items (STYLE 8, 10)."""
    eid = None
    for i, ln in enumerate(f.lines):
        m = re.match(r"^  - id: (\S+)", ln)
        if m:
            eid = m.group(1)
            continue
        if not ln.startswith("    c: ") or not zhcite.GLOSSED.search(ln):
            continue
        raw = ln[len("    c: "):]
        v = yaml.safe_load(raw)
        MADE_NOW.clear()
        new, wants, n = titles(v)
        res["rows"] += [(eid, "c", w, cite) for w, cite in wants]
        if new == v:
            continue
        old_c, new_c = cuts.strip(v)[0], cuts.strip(new)[0]
        e = f.ents[eid]
        if len(claims.units(old_c)) != len(claims.units(new_c)) or \
                e.get("src") and not _resolves(dict(e, c=old_c)) <= _resolves(dict(e, c=new_c)):
            res["rows"].append((eid, "c", "the claim map would break: rewrite by hand", v[:300]))
            continue
        f.set(i, "    c: ", raw, new)
        rehash(f, eid, old_c, new_c)
        res["made"] |= {(zh, py) for zh, py in MADE_NOW if f'"{py}" {zh}' in new}
        res["kinds"]["title in a line"] += n
        res["values"] += 1
        if show:
            show(eid, "c", v, new, ["title in a line"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--root", default=REPO)
    ap.add_argument("--quiet", action="store_true")
    ap.add_argument("--unsure", action="store_true", help="write the list of unsure credits alone (STYLE 11)")
    ap.add_argument("--corporate", action="store_true", help="write the cards' corporate authors list alone (STYLE 7)")
    ap.add_argument("--italics", action="store_true", help="the marks round a title after its italics, alone (STYLE 12)")
    ap.add_argument("--uncarded", action="store_true", help="the works cited with no card, page by page, alone (STYLE 13)")
    a = ap.parse_args()
    if a.italics:
        n, nv, nf, rows = run_italics(a.root, a.write, None if a.quiet else lambda eid, fld, was, now, kinds: print(
            f"{eid} [{fld}]\n  - {was}\n  + {now}"))
        print(f"{n} titles after italics lose their marks, in {nv} values of {nf} files" + ("" if a.write else " (dry run)"))
        for w, k in collections.Counter(r[2] for r in rows).most_common():
            print(f"  {k:5d} left: {w}")
        return
    if a.uncarded:
        from bib import store
        rows, n, works = run_uncarded(store.Series())
        if a.write:
            path, why = os.path.join(a.root, UNCARDED), {}
            if os.path.exists(path):                     # a reader's "why left" stays with its work and entry
                with open(path, encoding="utf-8") as fh:
                    why = {(r[0], r[3]): r[10] for r in (x.rstrip("\n").split("\t") for x in fh) if len(r) > 10 and r[10]}
            rows = [(*r, why.get((re.sub(r"\s+", " ", r[0]), r[3]), "")) for r in rows]
            with open(path, "w", encoding="utf-8") as fh:
                fh.write("\n".join("\t".join(re.sub(r"\s+", " ", x) for x in r)
                                   for r in [(*UNCARDED_HEAD, "why left"), *rows]) + "\n")
        print(f"{works} works with no link to a card, first cited {n} times on a page; {len(rows)} of these lack something, "
              f"of {len({_letters(r[6]) for r in rows})} works" + (f": {UNCARDED}" if a.write else " (nothing written)"))
        for w, k in collections.Counter(re.sub(r" (?:the author .*|w\..*)$", lambda m: " an author" if "author" in m.group(0)
                                                else "", w) for r in rows for w in r[1].split("; ")).most_common():
            print(f"  {k:5d} {w}")
        print(f"  {sum(int(r[5]) for r in rows):5d} later cites on a page that repeat the characters")
        return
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

    def show(eid, fld, was, now, kinds):
        print(f"{eid} [{fld}] {', '.join(sorted(set(kinds)))}\n  - {was}\n  + {now}")
    res = run(a.root, a.write, None if a.quiet or a.unsure else show)
    if a.unsure:
        n = add_rows(os.path.join(a.root, UNSURE), UNSURE_HEAD, res["unsure"])
        print(f"{n} rows added to {UNSURE}")
        return
    print(f"\n{res['values']} values changed in {res['files']} files" + ("" if a.write else " (dry run)"))
    for c in res["cards"]:
        print(f"  card {c}")
    for kd, n in res["kinds"].most_common():
        print(f"  {kd}: {n}")
    print(f"for a reader: {len(res['rows'])}")
    for w, n in collections.Counter(r[2] for r in res["rows"]).most_common():
        print(f"  {n:5d} {w}")
    print(f"credits unsure: {len(res['unsure'])}; rows for the dating record: {len(res['dating'])}")


if __name__ == "__main__":
    main()
