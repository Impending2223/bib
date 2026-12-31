"""Characters (漢字, kana, hangul) out of the line; in the citation block the notes' own in full and the 'Names:'
persons' (the owner, Nov. 19, 2026: "I've changed my mind on writing CJK after place, personal names, and titles in
the body text. Drop them. Keep them in the citation block."; "Names in 'Names:' should have their CJK given on their
first appearance on a page."; and, asked of the label "Characters:", about 10:45 a.m.: "What? I'm just saying that the
substantive notes in the citation block should give the full CJK, and that Names in 'Names:' should as well."; of a
quoted original with its English, "Move them, keep English").

STYLE
1. The data keeps the characters wherever a reader wrote them, after the romanized word, a space between:
   "fentian dangan 分田单干", "Tian Jiaying 田家英", "*Hongqi* 红旗", "(the "buying-out," 赎买)"
   (notes/guide/entries.md, "Characters"). The display moves them; nothing in the data changes, and the move is undone
   by changing this file alone.
2. The line (`c`): a run of characters glossing the word or words before it (split: a romanized name, place, term, an
   italic title, a quoted phrase; _label finds them) is dropped with its joining space; so too a parenthesis holding
   characters alone ("... one side" (工商业者应当下决心...)"), and the comma of "(Mai Ye, 麦耶)" or "("Victory
   Goddess," 胜利女神)" with its run; a second script in parentheses goes with the first ("Kim Il Sung 김일성
   (金日成)"). Inside a translated quotation a romanized name's or title's gloss goes too ("Why Xifeng 西馮 brigade");
   the quotation's own words in characters stay ("三面红旗万岁"). Kept where they are: characters standing as the
   sentence's own words, after a preposition, an article or a verb ("led by 莫纳·孟杜", "the 呷咖公", "the book names
   him 阿夫扎尔", "a note headed 关于"), after a plain noun that introduces them ("the slogan 三面红旗", "the line
   不到长城非好汉"; a term of its own words is glossed: "the general line 总路线"), after a comma ("the departing
   Romanian ambassador, 乔治乌"), after no word. Vietnamese is not touched (it is Latin script).
2a. A Japanese, Korean or other non-Chinese name the source gives only in characters, read in Pinyin, stands in roman
   in quotation marks with its characters after it, and the characters stay in the line ('led by "Zhunei Meng"
   竹内猛'; the owner, Nov. 23, 2026: "the CJK must also be given, and the transliteration ... without italics").
2b. The same where the characters hold the name dot (阿卜杜勒·埃尼·易卜拉欣: a foreign name the Chinese source
   transliterates, of any length): quoted, its characters stay; written in italics, as the readers of Nov. 21, 2026
   wrote them ("*Abudule Aini Yibulaxin* 阿卜杜勒·埃尼·易卜拉欣"), it is shown in roman in quotation marks with its
   characters (the data is not changed). A transliterated name with no dot in its characters cannot be told from
   an italic title (*Hongqi* 红旗) by rule: it is quoted in the data (STYLE 2a).
2c. A title in its long form, '"Kailu" 开路 ("Opening the Road")' (L7; in the calendar's lines since Dec. 22, 2026), is
   taken before any other rule. The line shows its English alone, in its quotation marks ('"Opening the Road"'), as it
   showed a title before the lines took the long form: L7's three parts are for a citation. Where the parenthesis
   holds more than the English ('("A certain gentleman weeps three times": Khrushchev ...)'), the pinyin and the
   parenthesis stay, and the characters are a term's (8b). It is a title, not a name of STYLE 2a or an
   original of STYLE 7.
3. A dropped run's characters are not collected (no "Characters:" sentence: the owner, above); a person's in the
   note's "Names:" sentence are given after his name at their first appearance on the page (a calendar half, as
   tools/bib/works.py FIRST CITE counts pages; the entries in the page's order, a day's as the day lays them out:
   dayorder.page_rows): "Names: Liu Shaoqi 刘少奇, Deng Xiaoping 邓小平.", inside his link with the name where the line
   links him, both underlined (build.Linker.names_markup; the owner, Dec. 16, 2026). The person is the one the Names: line
   links (build.Linker, by the entry's name: tags); his characters the line's whose label is his token ("Mao
   Zedong"), else those his name entry records, else his surname's alone where no other unmatched token has it
   ("Mao"), else his token's with words before it ("Vice-Premier Li Xiannian") or after it where the Linker finds it
   the same man ("Nosaka Sanzō" for "Nosaka"; never "Mao Yuanxin" for "Mao"); never a given name's ("Xiaoping"), a
   term's or title's holding his name ("Mao Zedong Thought", "Learn from Comrade Lei Feng"). Failing those, his name
   entry's where its subject line records them ("Huang Hua 黄华"), never another's of his surname. Not given again
   later on the page, nor where a card's full cite prints them in the same block (works.py FIRST CITE). A foreign
   name the Chinese source only transcribes is given in Latin letters alone, its characters shown nowhere ("Names:
   Badr." where the line has "Badr 巴德尔"; the owner, Dec. 16, 2026: "other names should display Latin alone or Latin
   and their primary script"); a true Chinese, Japanese, Korean or Vietnamese name keeps them; the names table says
   which is which (nameforms.transcribed, its STYLE 5).
4. The note (`n`, its footnotes too) keeps all its own characters, as written, every time: the documents and titles
   it cites, "To check:", the witnesses, "The words:" (nothing of the note is dropped).
5. A work's characters are its card's (`script`), given at its first cite (works.py FIRST CITE), not here.
6. The claims' units (claims.py), the footnotes' marks (footnotes.py) and the visibility spans (vispage.py) are found
   in the line as rendered: their units are rendered through drop() too (build._unit_renderer), and drop() of a line
   already dropped changes nothing. So too every other place a calendar line is shown: the lives' calendar sentences
   (lives.calendar_sentences), the standing conditions' register (standing.register_html).
7. A quoted original in characters with its English beside it ('"中央决定进行反击战役" (the Center has decided on a
   counterattack)'; 'respond positively ("积极响应")'): the line keeps the English, in the quotation marks
   ('"the Center has decided on a counterattack"'); the original goes to the entry's own citation block, as
   written, in the note's form, "The words: 中央决定进行反击战役." before "Names:", in every entry (not at a first
   appearance only); not where the note already gives it. A quotation with no English beside it stays on the line.
8. Chinese in the line (L4 [5232]; the owner, Dec. 21, 2026: "If we have translations from Chinese in the line, we
   should give the Pinyin and CJK in the citation. If we have Chinese itself in the line, we should give the Pinyin
   and CJK with it."). Each run of characters that words of the line go with is one of four kinds (_kind):
   a. `cite`, a translation: the line shows its English alone, and the citation block gives the pinyin and the
      characters in "The words:" (STYLE 7's sentence, the one the notes use; joined to the note's own where it has
      one): "The words: Yinshua gongren zhi ge 印刷工人之歌." Where there are several, each names its English:
      '... 印刷工人之歌 ("Printing Workers' Songs"); ...'. In every entry; not where the note gives both already
      (given), or a card's full cite in the block the characters. So: a title in its long form (2c), a quoted
      original (7), a quoted or italic English phrase, a document in 《》, a word in lower case ("the sentry 哨兵"), a
      capitalized term or document by its last characters (TERM).
   b. `term`, Chinese the line keeps as Chinese ("fentian dangan 分田单干"; a quoted slogan or article's title in
      pinyin): its characters stay after it, at its first appearance on the page (term_firsts; FIRST_ON_PAGE).
   c. None, a name (a person, a place, an organ, a periodical, a book in pinyin): its characters go, as before (2, 3).
      An organ's English name ("the State Council 国务院") is one of these; CITE_BODIES would send it to the citation.
   d. `?`, what the code cannot tell: as before, and listed for a reader (tools/works/zh_line.py), who settles it by a
      `kind` in the table.
   e. A run with the dot is a name (莫纳·孟杜), unless a reader's `kind` in the table says otherwise: a poem's title
      has the dot after its tune's name ("念奴娇·鸟儿问答", `cite`).
   A word is Chinese where the words before the characters are the characters' own pinyin (_says), by the table: never
   by the look of the letters ("sale" and "meeting" can be read as pinyin). An English phrase in quotation marks was
   once taken for a name's reading ('"Double Ten Points" 双十条', 2a): it is a translation now.
9. Characters standing alone in the line, a quotation, a title in 《》 or words after "the slogan" and the like (INTRO),
   take their pinyin before them: '"Bixu you po you li 必须有破有立"'. A name in characters alone does not.
10. The table: sources/zh-line-pinyin.tsv, characters, pinyin, kind, by; written by tools/works/zh_line.py with
   tools/works/zh_pinyin.py, so that the build needs neither jieba nor pypinyin; a reader's row is never overwritten.
   A term is in lower case and a title in sentence case, capitals for proper names only (zh_line.py, STYLE 2a).
   Characters with no row are shown without pinyin.
11. No line is changed for its length here: those the characters take past about 100 words (C9) are listed for a
   reader (tools/works/zh_line.py), who gives the term in translation (L4 [5232]).
12. The note's own "The words:" (L4; of any length: the owner, Dec. 21, 2026): a run a reader wrote there in characters alone
   takes its pinyin before them, from the table, the data unchanged: "The words: xiawu 下午 (IV, 94)." Not a run
   with English words in it. Characters elsewhere in a note stay as written.
13. Chinese only: a run with kana or hangul is treated as before.
"""
import contextlib
import functools
import os
import re

CH = "㐀-䶿一-鿿豈-﫿々〇぀-ヿ가-힯"
PUNCT = "、。，：；·・“”「-』（）—"
_B = r"《[^》\n]*》|〈[^〉\n]*〉|「[^」\n]*」|『[^』\n]*』"
# a word of characters: it opens with a character (or numerals run into one, "23条") and closes with one; numerals,
# brackets and the like inside ("依靠95%干部", "中發[60]364號"); a hyphen inside ("乔治乌-德治", "伊尔-18"), a name's
# ×× ("张××"), a parenthesis of characters at its end ("日中友好协会(正统)")
_X = (rf"(?:{_B}|[{CH}]|\d+(?=[{CH}]))(?:(?:{_B}|[{CH}{PUNCT}\d\[\]×%％-])*"
      rf"(?:{_B}|[{CH}”）×]|(?<=-)\d+|\([{CH}]+\)))?")
CJK_RUN = rf"{_X}(?: {_X})*"                       # a run: characters, their punctuation, a space between words
HAS = re.compile(rf"[{CH}《〈]")
LINE = re.compile(rf"(?P<paren> \((?P<pin>{CJK_RUN}(?:, {CJK_RUN})*)\))|(?P<sp> )(?P<run>{CJK_RUN})")
AFTER_OK = re.compile(r"(?:[\s,.;:!?)\]*'\"’”–]|$)")
WORD = re.compile(rf"^(?![{CH}])[^\W\d_](?:(?![{CH}])[^\W_]|['’–-])*$")   # a word in Latin script
FUNC = {"him", "her", "me", "us", "them", "it", "as", "is", "was", "are", "were", "be", "called", "named", "titled",
        "reads", "read", "says", "said", "writes", "wrote", "word", "words", "name", "names", "and", "or", "but",
        "headed", "entitled", "quotes", "quoted", "reading",
        # a verb of meeting: the characters after it are a person the source names only in characters, the sentence's
        # own words ("Liu Shaoqi meets 埃尔南"; the owner's queue, Nov. 21, 2026: characters dropped after a verb)
        "receives", "received", "meets", "met", "sees", "cables", "greets", "welcomes", "thanks", "congratulates",
        "invites", "accompanies"}
# a plain noun that introduces words rather than glossing them ("the slogan 三面红旗", "the line 不到长城非好汉"): no
# label alone; a term of its own words keeps it ("the general line 总路线")
INTRO = {"slogan", "slogans", "line", "lines", "inscription", "phrase", "motto", "banner", "title", "text", "verse",
         "couplet", "characters"}
HONOR = {"Comrade", "Comrades"}     # "Comrade Lei Feng 雷锋": the label the name
STOP = {"the", "a", "an", "of", "on", "in", "at", "to", "for", "by", "with", "from", "and", "or", "his", "her", "its",
        "their", "our", "my", "as", "is", "was", "are", "were", "into", "about", "against", "under", "over", "after",
        "before", "this", "that", "these", "those", "some", "any", "no", "not", "each", "every", "all", "both", "than",
        "then", "also", "he", "she", "it", "they", "we", "him", "them", "who", "which", "whom", "whose", "where", "when",
        "but", "so", "if", "at", "upon", "via", "per", "between", "among", "through", "during", "until", "since",
        "why", "what", "how"}
CAPSTOP = {w.capitalize() for w in STOP} - {"He", "An"}   # He Long 贺龙, An Ziwen 安子文: a surname, not the word
CONNECT = {"of", "for", "de", "du", "la", "van", "von", "der", "bin", "al"}
POSS = re.compile(r"['’]s$")


def _quoted(before):
    """The quoted phrase `before` ends with ('"buying-out"', its start), quotes chained by 'and' taken whole; or None."""
    m = re.search(r"(?:^|(?<=[\s(\[]))(\"[^\"]+\"|“[^”]+”|'[^']+'|‘[^’]+’)$", before)
    if not m:
        return None
    start = m.start()
    while True:
        m2 = re.search(r"(?:^|(?<=[\s(\[]))(\"[^\"]+\"|“[^”]+”) and $", before[:start])
        if not m2:
            break
        start = m2.start()
    return before[start:], start


READING = re.compile(r"^[\"“][A-Z][a-z'’]+(?: [A-Z][a-z'’]+){0,3}[\"”]$")   # "Zhunei Meng", "Wa'erwanni" (STYLE 2a)
READING_DOT = re.compile(r"^[\"“][A-Z][A-Za-z'’-]*(?: [A-Za-z'’-]+){0,6}[\"”]$")   # "Abudule Aini Yibulaxin" (STYLE 2b)
ITALIC_NAME = re.compile(r"^\*[A-Z][A-Za-z'’-]*(?: [A-Za-z'’-]+){0,6}\*$")      # *Abudule Aini Yibulaxin* (STYLE 2b)
OPEN = "([\"“'‘"


def _label(before, joined=False):
    """The romanized word or words a run glosses: the end of `before` (STYLE 2); None where the run glosses nothing.
    joined: names joined by "and" taken together (a parenthesis of several names' characters)."""
    if not before:
        return None
    it = re.search(r"\*[^*]+\*(?=(?:['’]s)?$)", before)       # an italic title, its possessive aside, without
    if it:                                                      # the glosses inside it
        return split(it.group(0))[0] if HAS.search(it.group(0)) else it.group(0)
    if before.endswith("*"):
        return None
    if before[-1] in "\"”'’" and not POSS.search(before):
        q = _quoted(before)
        if q:
            return q[0]
        if before[-1] not in "'’":
            return None
        before = before[:-1]                         # a plural's possessive ("the Anshan Steel Works' 鞍钢")
    xx = re.search(r" (×+)$", before)                 # "Zhang ×× 张××": the name's ×× with it
    if xx:
        lab = _label(before[:xx.start()], joined)
        return f"{lab} {xx.group(1)}" if lab and lab[0].isupper() and " " not in lab else None
    toks = before.split(" ")
    if "–" in toks[-1] and HAS.search(toks[-1]):     # "Guiyang 贵阳–Kunming 昆明": the word after the dash
        toks = [toks[-1].rsplit("–", 1)[1]]
    last = toks[-1]
    opened = last[:1] in OPEN                    # "(Mai Ye, 麦耶)": the parenthesis opens the label
    last = last.lstrip(OPEN)
    if not last or not WORD.match(last):
        return None
    low = last.lower()
    if last[0].islower() and (low in FUNC or low in STOP):
        return None                              # "led by 莫纳·孟杜": the sentence's own words, not a gloss
    if last in CAPSTOP:
        return None                              # "The 23条": no word to gloss
    got = [last]
    cap = last[0].isupper()
    in_title = before.count("*") % 2 == 1        # "*Selected Works of Mao Zedong 毛泽东*": the name in the title
    for t in ([] if opened else reversed(toks[:-1])):
        stop = t[:1] in OPEN
        t = t.lstrip(OPEN)
        if not t or not WORD.match(t) or len(got) >= 8:
            break
        if cap:
            if t[0].isupper() and t not in CAPSTOP:
                got.append(t)
            elif (t in CONNECT or (joined and t == "and")) and not stop and not in_title:
                got.append(t)
            else:
                break
        else:
            if t.lower() in STOP or t.lower() in FUNC or t.lower() in INTRO or len(got) >= 5:
                break                            # "the phrase dazibao 大字报": the term, not the phrase
            got.append(t)
        if stop:
            break
    while got and (got[-1] in CONNECT or got[-1] == "and"):
        got.pop()
    if len(got) == 1 and got[0] in INTRO:
        return None                              # "the slogan 三面红旗": the words themselves, not a gloss
    while len(got) > 1 and got[-1] in HONOR:
        got.pop()                                # "Comrade Lei Feng": the name
    return POSS.sub("", " ".join(reversed(got)))


def _inside_quote(before):
    return before.count('"') % 2 == 1 or before.count("“") > before.count("”")


def _quote_open(before):
    """Where the quotation `before` is inside opens (the index after its mark)."""
    a = before.rfind('"') if before.count('"') % 2 == 1 else -1
    b = before.rfind("“") if before.count("“") > before.count("”") else -1
    return max(a, b) + 1


def _namey(label):
    """A label a quotation's gloss may have (STYLE 2): a name or title, its glossed (last) word capitalized, or
    italic, or a term in pinyin."""
    words = label.strip("*").split()
    return bool(words) and (words[-1][0].isupper() or label[0] == "*" or all(PINYIN.match(w) for w in words))


def _script(run):
    return "hangul" if re.search("[가-힯]", run) else "kana" if re.search("[぀-ヿ]", run) else "han"


SECOND = re.compile(rf" \(({CJK_RUN})\)")
# a quoted original in characters and its English after it, '"中央决定进行反击战役" (the Center has decided on a
# counterattack)'; or the English and the original after it in parentheses, 'respond positively ("积极响应")'
_ORIG = rf"[^\"“”A-Za-z]*[{CH}][^\"“”A-Za-z]*"
Q_AFTER = re.compile(rf"(?P<q>[\"“])(?P<orig>{_ORIG})[\"”] \((?P<eng>[^()]*(?:\([^()]*\)[^()]*)*)\)")
Q_BEFORE = re.compile(rf" \([\"“](?P<orig>{_ORIG})[\"”]\)")
NOT_EN = re.compile(r"^(?:so printed|sic|as printed|the (?:nianpu|book|diary|editors?)|in the |p\. |\d)", re.I)


TITLE = re.compile(rf"(?P<py>\"(?![{CH}])[^\"]+\") (?P<zh>(?=[^A-Za-z]*[{CH}])(?:[^\"()A-Za-z]|\"[^\"A-Za-z]*\"|\([^()A-Za-z]*\))+)"
                   rf"(?= \(\"(?=[^\"]*[A-Za-z]))")


ENGLISH = re.compile(r" \((\"[^\"]*[A-Za-z][^\"]*\")\)")


def titles(text, long=None):
    """(the text with each title in the long form given as the line shows it, [(what is shown, the characters)])
    (STYLE 2c). `long`: a list that takes (the English, its pinyin as the line has it, the characters)."""
    out, pairs, pos = [], [], 0
    for m in TITLE.finditer(text):
        if m.start() < pos:
            continue
        en = ENGLISH.match(text, m.end())
        if not en:
            continue                                 # the pinyin stays in the line: a run as any other (STYLE 8b)
        shown = en.group(1)
        out += [text[pos:m.start()], shown]
        pairs.append((shown, m.group("zh")))
        if long is not None:
            long.append((shown, m.group("py").strip('"'), m.group("zh")))
        pos = en.end()
    return "".join(out) + text[pos:], pairs


# ---------------------------------------------------------------- Chinese in the line (STYLE 8-13)

FIRST_ON_PAGE = True      # a term's characters at its first on the page only (STYLE 8b); False: every time
CITE_BODIES = False       # an organ's English name takes its pinyin and characters in the citation (STYLE 8c)
TABLE = os.path.join("sources", "zh-line-pinyin.tsv")
# a capitalized English label's run, by its last characters: a term or a document; an organ
TERM = re.compile("(?:条|條|条例|條例|运动|運動|革命|思想|主义|主義|跃进|躍進|战役|戰役|报告|報告|指示|决定|決定|通知|规定|規定|方案|纲要|綱要"
                  "|计划|計劃|草案|公报|公報|宣言|声明|聲明|社论|社論|路线|路線|政策|方针|方針)$")
BODY = re.compile("(?:委员会|委員會|委|部|局|处|處|司|科|组|組|室|院|校|学|學|会|會|社|团|團|队|隊|军|軍|师|師|党|黨|厂|廠|矿|礦|公司|所|站|中央"
                  "|政府|厅|廳|人大|政协|政協|会议|會議|书记处|書記處|文革|联|聯|法院|银行|銀行|班|营|營|连|連|总部|總部)$")
PERIODICAL = re.compile("(?:[报報刊]|周刊|月刊|杂志|雜誌|新闻|新聞)$")


@functools.lru_cache(None)
def table():
    """{characters, their outer marks off: (pinyin, kind)} (STYLE 10); empty where the file is not there."""
    from . import store
    path = os.path.join(store.ROOT, TABLE)
    if not os.path.exists(path):
        return {}
    out = {}
    with open(path, encoding="utf-8") as fh:
        for ln in fh:
            r = ln.rstrip("\n").split("\t")
            if len(r) >= 3 and HAS.search(r[0]):
                out[r[0]] = (r[1], r[2])
    return out


def core(run):
    """A run without the marks that enclose it: the table's key."""
    r = run.strip()
    while len(r) > 1 and r[0] in "《〈「『" and r[-1] == "》〉」』"["《〈「『".index(r[0])] and r[0] not in r[1:-1]:
        r = r[1:-1]
    return r.strip(' "').rstrip(".,;:")


def key(run):
    """A run's row in the table: its core, a wide space (U+3000) in it as a plain one."""
    return re.sub(r"\s+", " ", core(run))


def pinyin(run):
    return table().get(key(run), ("", ""))[0]


def _letters(s):
    from . import store
    return re.sub(r"[^a-z0-9]", "", store.fold(s))


def _says(before, run):
    """The words `before` ends with where they are the run's own pinyin (its marks and spaces aside), else None."""
    want = _letters(pinyin(run))
    if not want:
        return None
    toks, got, n = before.split(" "), "", 0
    while n < len(toks) and len(got) < len(want):
        n += 1
        got = _letters(toks[-n]) + got
    return " ".join(toks[-n:]) if got == want else None


def _like(a, b):
    """Whether two spellings are near enough that one may be the other's pinyin, written otherwise."""
    import difflib
    a, b = _letters(a), _letters(b)
    return bool(a and b) and (a in b or b in a and len(b) > 3 or difflib.SequenceMatcher(None, a, b).ratio() >= 0.6)


def _english(label):
    """Whether a label has a word in plain Latin letters that cannot be pinyin."""
    return label.isascii() and any(not PINYIN.match(w) for w in re.findall(r"[A-Za-z']+", label))


def _locate(before, label, run):
    """The English a translation is found by in "The words:": its label; for a long title glossed after words of the
    line, the words before it ("rural mess halls", not "halls")."""
    if label[0] in "*\"“'‘" or len(core(run)) < 8 or len(label.split()) > 2:
        return label
    tail = re.split(r"[,;:.()\"“”] ?", before)[-1].split()[-5:]
    while len(tail) > 1 and tail[0].lower() in STOP:
        tail.pop(0)
    t = " ".join(tail)
    return t if t and not HAS.search(t) else label


def _alone_at(before, said):
    """Whether pinyin stands where STYLE 9 writes it: at a quotation's opening, or after a noun of INTRO."""
    rest = before[:len(before) - len(said)].split()
    return said[:1] in "\"“" or bool(rest) and rest[-1].lower() in INTRO


def _kind(before, label, run):
    """A glossing run's kind (STYLE 8): "cite", "term", None (a name) or "?" (the code cannot tell)."""
    k = core(run)
    if _script(k) != "han":
        return None
    row = table().get(k)
    if row and row[1]:                               # a reader's kind, before the dot: a poem's title (STYLE 8e)
        return None if row[1] == "name" else row[1]
    if "·" in k:
        return None
    label = label.replace("’", "'").replace("–", "-").replace("“", '"').replace("”", '"').replace("‘", "'")
    inner, quoted = label.strip("*\"'"), label[0] in "\"'"
    if inner == "nianpu":                            # "(the nianpu: 黄文旦)": a name as the book prints it
        return None
    said = _says(before, run)
    if said:
        start = said.lstrip(OPEN + "*")[:1]
        if start.islower():
            return "term"
        if label[0] == "*":
            return None                              # a periodical or a book in pinyin
        if quoted:
            return "term" if len(k) > 5 else "?"     # a slogan or an article; a short one may be an organ's name
        # as STYLE 9 writes it: a second pass changes nothing (STYLE 6)
        return "term" if len(k) > 3 and (run[0] in "《〈" or _alone_at(before, said)) else None
    if not inner.isascii():
        return None                                  # "Lê Duẩn", "Zëri i Popullit": not English
    if label[0] == "*":
        return "cite" if _english(inner) and not PERIODICAL.search(k) else None
    if not _english(inner):                          # it may be pinyin by its letters: "sale", "dang de zuofeng"
        if inner[:1].isupper() and not quoted:
            return None
        return "cite" if row and not _like(inner, row[0]) else "?"
    if quoted or label[0].islower() or run[0] in "《〈" or TERM.search(k):
        return "cite"
    return "cite" if CITE_BODIES and BODY.search(k) else None


ALONE_Q = re.compile(rf"(?P<q>[\"“])(?P<run>[^\"“”A-Za-z]*[{CH}][^\"“”A-Za-z]*)(?=[\"”])")
ALONE_T = re.compile(rf"(?:[,;:]|\b(?:{'|'.join(sorted(INTRO))}|in|a)) (?P<run>《[^》\n]+》|〈[^〉\n]+〉)")
ALONE_I = re.compile(rf"\b(?:{'|'.join(sorted(INTRO))}) (?P<run>{CJK_RUN})")


def alone(text):
    """The characters that stand alone in a line as shown: [(the run, where it starts)] (STYLE 9)."""
    if not HAS.search(text):
        return []
    out = {}
    for rx in (ALONE_Q, ALONE_T, ALONE_I):
        for m in rx.finditer(text):
            run = m.group("run")
            if rx is ALONE_Q and _inside_quote(text[:m.start()]):
                continue                             # the mark closes a quotation
            if "·" in run or run[0] == " " or _script(run) != "han" or len(re.findall(f"[{CH}]", run)) < 4:
                continue
            out.setdefault(m.start("run"), run)
    return sorted(((run, at) for at, run in out.items()), key=lambda x: x[1])


def _with_pinyin(text):
    """The line with the pinyin before the characters that stand alone in it (STYLE 9)."""
    for run, at in reversed(alone(text)):
        py = pinyin(run).rstrip(" .,;")
        if py:
            text = text[:at] + py + " " + text[at:]
    return text


def quotes(text):
    """(the line with each quoted original that has its English beside it out, the English in its quotation marks;
    [the originals, as written]) (STYLE 7)."""
    text, words = _quotes(text)
    return text, [w for _, w in words]


def _quotes(text):
    """quotes(), each original with its English: [(English, original)]."""
    if not text or not HAS.search(text):
        return text, []
    words = []

    def after(m):
        eng = m.group("eng").strip()
        if not re.search("[A-Za-z]", eng) or HAS.search(eng) or NOT_EN.match(eng):
            return m.group(0)
        eng = eng[1:-1] if len(eng) > 1 and eng[0] in "\"“" and eng[-1] in "\"”" else eng
        words.append((eng, m.group("orig")))
        return f'{m.group("q")}{eng}{"”" if m.group("q") == "“" else chr(34)}'

    def before(m):
        b = text[:m.start()].rstrip()
        if not b or not re.search(r"[A-Za-z][\"”']?$", b):
            return m.group(0)
        words.append((_label(b) or "", m.group("orig")))
        return ""
    text = Q_AFTER.sub(after, text)
    text = Q_BEFORE.sub(before, text)
    return text, words


def split(text, later=frozenset()):
    """(the line without its glossing runs, [(label, characters)]) (STYLE 2); its quoted originals out first
    (quotes, STYLE 7). `later`: the terms' characters not shown, given earlier on the page (STYLE 8b)."""
    w = walk(text, later)
    return w.line, list(w.pairs)


class Walk:
    """A line read once: `line` as shown, `pairs` the glossing runs taken out, `cites` the translations [(English,
    pinyin, characters)] (STYLE 8a), `terms` the runs of STYLE 8b, `unsure` [(label, run)] (8d)."""

    def __init__(self, line, pairs=(), cites=(), terms=(), unsure=()):
        self.line, self.pairs, self.cites = line, tuple(pairs), tuple(cites)
        self.terms, self.unsure = tuple(terms), tuple(unsure)


@functools.lru_cache(4096)
def walk(text, later=frozenset()):
    if not text or not HAS.search(text):
        return Walk(text)
    cites, terms, unsure = [], [], []
    text, named = titles(text, cites)
    text, words = _quotes(text)
    cites += [(eng, pinyin(w), w) for eng, w in words]
    if not HAS.search(text):
        return Walk(text, named, cites)

    def sort_out(before, label, run):
        """The run by its kind; True where it stays in the line."""
        kind = _kind(before, label, run)
        if kind == "cite":
            cites.append((_locate(before, label, run), pinyin(run), core(run)))
        elif kind == "term":
            terms.append(core(run))
            return core(run) not in later
        elif kind == "?":
            unsure.append((label, run))
        return False
    out, pairs, pos = [], [], 0
    for m in LINE.finditer(text):
        if m.start() < pos:
            continue                                 # taken with the run before (a second script)
        before = text[:m.start()]
        if not AFTER_OK.match(text, m.end()):
            continue
        if _inside_quote(before):                    # a translated quotation: a name's gloss in it goes too, the
            q = _quote_open(before)                  # quotation's own words in characters stay (STYLE 2)
            inner = _label(before[q:]) if before[q:].strip() else None
            if m.group("paren") or not inner or not _namey(inner):
                continue
        if m.group("paren"):
            chars = m.group("pin").split(", ")
            if pairs and m.start() == pos:           # "Liu Shaoqi 刘少奇 and Deng Xiaoping 邓小平 (刘邓)": the line as
                lab = _label("".join(out), joined=True)   # shown labels it, as a second pass would ("drop" twice)
            else:
                lab = _label(before, joined=len(chars) > 1)
            if lab is None:
                continue
            if len(chars) == 1 and sort_out(before, lab, m.group("pin")):
                continue
            out.append(text[pos:m.start()])
            labs = [re.sub(r"^\S+['’]s ", "", x) for x in re.split(r",? and |, ", lab)]
            if len(chars) > 1 and len(labs) == len(chars):     # "Phạm Hùng and Lê Trọng Tấn (范雄, 黎仲迅)": each its own
                pairs += list(zip(labs, chars))
            else:
                pairs.append((lab, m.group("pin")))
            pos = m.end()
            continue
        cut = m.start()
        b = before
        comma = re.search(r",([\"”'’]?)$", b)
        if comma:                                    # "(Mai Ye, 麦耶)": a gloss only where the parenthesis closes
            if text[m.end():m.end() + 1] != ")":
                continue
            b = b[:comma.start()] + comma.group(1)
        lab = _label(b) if b else None
        if lab is None and m.group("run")[0] in "《〈" and re.search(r"\d$", b):
            lab = " ".join(b.split()[-4:])           # "the draft budget for 1960 《关于...》": a document's title
        if lab is None or (m.group("run")[0] in "「『" and lab[0] not in "\"“'‘"):
            continue                                 # words quoted in corner brackets gloss only a quotation
        if not comma and READING.match(lab) and len(m.group("run")) <= 6 and _kind(before, lab, m.group("run")) != "cite":
            continue                                 # a non-Chinese name read in Pinyin, quoted: its characters stay (STYLE 2a)
        dot = not comma and "·" in m.group("run") and _kind(before, lab, m.group("run")) != "cite"      # STYLE 8e
        if dot and READING_DOT.match(lab):
            continue                                 # the same, a name with its dot (STYLE 2b)
        if dot and ITALIC_NAME.match(lab):
            k = text.rfind(lab, pos, m.start())      # written in italics: shown in roman, quoted, the characters kept
            if k >= 0:
                out.append(text[pos:k] + '"' + lab[1:-1] + '"' + text[k + len(lab):m.end()])
                pos = m.end()
                continue
        if comma:                                    # ... and only where the label is all it holds ("the" aside)
            inner = re.search(r"\(([^()]*)$", b)
            if not inner or re.sub(r"^(?:the|a|an) ", "", inner.group(1)).rstrip("\"”'’").lstrip("\"“'‘") \
                    != lab.strip("\"”'’“‘"):
                continue
            if sort_out(b, lab, m.group("run")):
                continue
            out.append(text[pos:comma.start()] + comma.group(1))
        else:
            if sort_out(before, lab, m.group("run")):
                continue
            out.append(text[pos:cut])
        run, pos = m.group("run"), m.end()
        s2 = SECOND.match(text, pos)                 # "Kim Il Sung 김일성 (金日成)": a second script with the first
        if s2 and _script(s2.group(1)) != _script(run) and AFTER_OK.match(text, s2.end()):
            run, pos = f"{run} ({s2.group(1)})", s2.end()
        pairs.append((lab, run))
    out.append(text[pos:])
    return Walk(_with_pinyin("".join(out)), named + pairs, cites, terms, unsure)


def drop(text, later=frozenset()):
    """The line as shown: its glossing runs dropped (STYLE 2), a term's kept but for those of `later` (STYLE 8b)."""
    return walk(text, later).line


def held_terms(series, e):
    """The entry's terms' characters (STYLE 8b; firsts.py, STYLE 1)."""
    return [t for c in store_list(e.get("c")) for t in walk(str(c or "")).terms]


def term_firsts(series):
    """{(entry id, characters)}: a term's characters at their first appearance on each page (STYLE 8b)."""
    from . import firsts as F
    return F.table(series, "_first_terms")


def later(series, e):
    """The entry's terms whose characters an earlier entry of the page has given: drop()'s `later`."""
    terms = {t for c in store_list(e.get("c")) for t in walk(str(c or "")).terms}
    if not terms or not FIRST_ON_PAGE:
        return frozenset()
    first = term_firsts(series)
    return frozenset(t for t in terms if (e["id"], t) not in first)


# ---------------------------------------------------------------- pinyin

# a word in pinyin, toneless, syllables joined or hyphenated
SYL = (r"(?:zh|ch|sh|[bpmfdtnlgkhjqxrzcsyw])?(?:iang|iong|uang|ueng|ang|eng|ing|ong|ian|iao|uai|uan|ai|ei|ao|ou|an|en"
       r"|in|un|ia|ie|iu|ua|uo|ui|ue|üe|er|a|o|e|i|u|ü|v)r?")
PINYIN = re.compile(rf"(?i)^(?:{SYL})+(?:[-'’](?:{SYL})+)*$")


# ---------------------------------------------------------------- the page (STYLE 3)

def _linker(series):
    """The series' Linker, once (build.Linker: who a 'Names:' token means)."""
    if getattr(series, "_cjk_linker", None) is None:
        from .build import Linker
        series._cjk_linker = Linker(series)
    return series._cjk_linker


def _name_chars(series):
    """{name entry's address: characters}, from the person entries' subject lines that record them ("Huang Hua 黄华"):
    a person's own, found as the 'Names:' line finds him (build.Linker), never by a surname or given name alone."""
    if getattr(series, "_cjk_names", None) is None:
        from . import namelinks
        from .markup import plain
        lk, out = _linker(series), {}
        for lst in series.lists.values():
            if lst.kind == "calendar":
                continue
            for sec, e in lst.entries():
                if not e.get("s") or not HAS.search(str(e["s"])) or not lk.refs.is_person(lst, sec, e):
                    continue
                for s in re.split(r";\s*", plain(str(e["s"]))):
                    m = re.match(rf"^(.+?) ({CJK_RUN})$", s.strip())
                    if not m or HAS.search(m.group(1)):
                        continue
                    hits = lk._named_hits(m.group(1))   # his name entry: the one this entry is, or the name's own
                    us = [u for u, x in hits.items() if x is e] or [namelinks.url(series, m.group(1))]
                    for u in us:
                        if u:
                            out.setdefault(_key(u), m.group(2))
        from . import lives                     # the register's (sources/people.yaml): his characters, its chars
        for k, r in lives.register().items():
            if isinstance(r, dict) and r.get("chars"):
                out.setdefault(k, r["chars"])
        from . import nametip                   # and those Wikidata gives (sources/names-native.tsv)
        for k, (n, lang) in nametip.native().items():
            if lang in nametip.CJK_LANGS:
                out.setdefault(k, n.replace(" ", ""))
        series._cjk_names = out
    return series._cjk_names


def _key(u):
    """A name entry's address as its key ('zhou-enlai'): the tags' and the Linker's forms alike."""
    return str(u).rsplit("#", 1)[-1]


def _surname(token, east):
    """The token's surname: its first word for a name in East Asian order (`east`: its person's characters are known,
    or every word is pinyin), else its last."""
    w = token.split()
    return w[0] if east or all(PINYIN.match(x) for x in w) else w[-1]


def _fits(label, token, east=False):
    """Whether a pair's label names the person of a 'Names:' token: the token itself, or its surname alone ('Mao' for
    'Mao Zedong'); never a given name ('Xiaoping'), a label running on past the token ('Mao Yuanxin' for 'Mao', 'Mao
    Zedong Thought'), or a title in quotation marks or italics (STYLE 3). A label longer than the token is _longer's."""
    from . import store
    if not label or label[0] in "*\"“'‘":
        return False
    a, b = store.fold(label).split(), store.fold(token).split()
    if not a or not b or len(a) > len(b):
        return False
    return a == b or (len(a) == 1 and a[0] == store.fold(_surname(token, east)))


def _longer(label, token):
    """How a pair's label holds a 'Names:' token, its words capitalized and not in quotation marks or italics:
    'after', the whole token after other words (a title, a given name, a stray word: 'Vice-Premier Li Xiannian',
    'Sékou Touré'); 'before', the token followed by more ('Nosaka Sanzō' for 'Nosaka'; 'Mao Yuanxin' for 'Mao', a
    different man, which plan rejects unless the Linker finds the two one person); else None."""
    from . import store
    if not label or label[0] in "*\"“'‘":
        return None
    a, b = store.fold(label).split(), store.fold(token).split()
    if len(a) <= len(b) or not all(w[:1].isupper() for w in label.split()):
        return None
    return "after" if a[-len(b):] == b else "before" if a[:len(b)] == b else None


def _names(n):
    """The note's 'Names:' tokens, bare."""
    from .build import names_line, names_tokens
    from .markup import plain
    parts = names_line(plain(n or ""))
    return [peel(t)[0] for t, _ in names_tokens(parts[1])] if parts else []


def peel(token):
    """A 'Names:' token and the characters after it: ('Liu Shaoqi', ' 刘少奇'), or (token, '')."""
    m = re.match(rf"^(.*?)( {CJK_RUN})$", token)
    return (m.group(1), m.group(2)) if m and m.group(1) else (token, "")


def plan(series, e):
    """The entry's characters for its citation block, before the page has a say: ([(token, characters)] for 'Names:',
    [(label, characters)] the line's other pairs, not shown: STYLE 3), each characters once."""
    cache = series.__dict__.setdefault("_cjk_plan", {})
    if e.get("id") in cache and cache[e["id"]][0] is e:
        return cache[e["id"]][1]
    pairs = []
    for c in (e.get("c") if isinstance(e.get("c"), list) else [e.get("c")]):
        pairs += split(str(c or ""))[1]
    toks = _names(e.get("n"))
    known = _name_chars(series)
    from . import store
    own = [None] * len(toks)                     # each token's person's characters, where his entry records them
    who = [None] * len(toks)                     # each token's person (his name entry's key)
    tags = {str(x)[5:] for x in e.get("tags") or [] if str(x).startswith("name:")}
    if toks:
        words = series.__dict__.get("_cjk_words")
        if words is None:                        # once a series
            words = series._cjk_words = {w for u in known for w in u.split("-")}
        if pairs or any(w in words for t in toks for w in store.fold(t).split()):
            for k, hit in enumerate(_linker(series).names_resolved(toks, tags)):
                who[k] = _key(hit[1]) if hit and hit[1] else None
                own[k] = known.get(who[k]) if who[k] else None

    def same(label, k):
        """Whether the Linker finds the label the token's person (None: it finds no one)."""
        hit = _linker(series).who_named(label, tags)
        return None if not hit or not hit[1] else (who[k] is not None and _key(hit[1]) == who[k])
    pick, used = [None] * len(toks), set()

    def take(k, i):
        pick[k] = i
        used.add(i)
    for k, t in enumerate(toks):                 # the token itself first ("Mao Zedong 毛泽东")
        i = next((i for i, (lab, _) in enumerate(pairs) if i not in used and store.fold(lab) == store.fold(t)
                  and lab[:1] not in "*\"“'‘"), None)
        if i is not None:
            take(k, i)
    for k, t in enumerate(toks):                 # then his own characters, however the line labels them
        if pick[k] is None and own[k]:
            i = next((i for i, (lab, ch) in enumerate(pairs) if i not in used and ch == own[k]
                      and lab[:1] not in "*\"“'‘"), None)
            if i is not None:
                take(k, i)
    for k, t in enumerate(toks):                 # then his surname alone, where no other token has it
        if pick[k] is not None:
            continue
        east = bool(own[k])
        sur = store.fold(_surname(t, east))
        if sum(1 for j, x in enumerate(toks) if pick[j] is None and store.fold(_surname(x, east)) == sur) > 1:
            continue                             # two unmatched tokens with the surname: neither takes it
        i = next((i for i, (lab, ch) in enumerate(pairs) if i not in used and _fits(lab, t, east)), None)
        if i is not None:
            take(k, i)
    for k, t in enumerate(toks):                 # then a longer label: words before the token, unless the Linker
        if pick[k] is not None:                  # finds them another man; words after it, only where it finds him
            continue
        befores = [lab for lab, _ in pairs if _longer(lab, t) == "before"]
        for i, (lab, ch) in enumerate(pairs):
            how = None if i in used else _longer(lab, t)
            if not how:
                continue
            s = same(lab, k)
            if (s is not False) if how == "after" else (s is True or (s is None and who[k] is None
                                                                       and len(befores) == 1)):
                take(k, i)                   # ('Nosaka Sanzō' for 'Nosaka', neither with a name entry: the one
                break                        # such label the line has)
    names, seen = [], set()
    from . import nameforms
    for k, t in enumerate(toks):
        ch = pairs[pick[k]][1] if pick[k] is not None else own[k]
        if ch and nameforms.transcribed(ch, who[k], t):
            seen.add(ch)                     # 巴德尔 for Badr: the Latin alone
            continue
        if ch and ch not in seen:
            seen.add(ch)
            names.append((t, ch))
    rest = []
    for i, (lab, ch) in enumerate(pairs):
        if i in used:
            if ch not in seen:          # a second token's: shown with the first's
                seen.add(ch)
            continue
        if ch not in seen:
            seen.add(ch)
            rest.append((lab, ch))
    cache[e.get("id")] = (e, (names, rest))
    return names, rest


def held_names(series, e):
    """The entry's 'Names:' persons' characters (STYLE 3; firsts.py, STYLE 1)."""
    return [r for _, r in plan(series, e)[0]]


def firsts(series):
    """{(entry id, characters)}: a 'Names:' person's characters at their first appearance on each page of each
    calendar (STYLE 3)."""
    from . import firsts as F
    return F.table(series, "_first_cjk")


first_runs = firsts


def page_rows(series, lst):
    """dayorder.page_rows, once a series."""
    cache = series.__dict__.setdefault("_page_rows", {})
    if lst.key not in cache:
        from . import dayorder
        cache[lst.key] = dayorder.page_rows(lst)
    return cache[lst.key]


_FIRSTS = ("_page_rows", "_first_cites", "_stat_firsts", "_first_cjk", "_first_zh", "_first_terms", "_first_full",
           "_first_docs", "_first_archives")


@contextlib.contextmanager
def as_page(series, lst, entries, name):
    """While a page outside the calendar's parts is built from its entries (a thread's, tools/bib/threads.py,
    STYLE 2): the calendar's page rows are that page's entries alone, in their order, so that the firsts on it are its
    own (a work's full cite, works.first_cites; a statute's, footnotes._line_firsts; a person's characters, firsts).
    The calendar's are put back after."""
    saved = {k: series.__dict__[k] for k in _FIRSTS if k in series.__dict__}
    for k in _FIRSTS:
        series.__dict__.pop(k, None)
    series._page_rows = {lst.key: [(name, e) for e in entries]}
    try:
        yield
    finally:
        for k in _FIRSTS:
            series.__dict__.pop(k, None)
        series.__dict__.update(saved)


class Entry:
    """One entry's characters in its citation block: claim() the 'Names:' persons' it gives at their first on the
    page, then tail() the note: their characters after the names, the line's quoted originals in "The words:"."""

    def __init__(self, series, e):
        self.series, self.e = series, e
        self.names = plan(series, e)[0]
        self.words = [w for c in store_list(e.get("c")) for w in walk(str(c or "")).cites]

    def claim(self, done):
        first = firsts(self.series)
        eid = self.e["id"]

        def keep(ch):
            if (eid, ch) in first and ch not in done:
                done.add(ch)
                return True
            return False
        self.names = [(t, ch) for t, ch in self.names if keep(ch)]
        return self

    def tail(self, n, printed=frozenset()):
        """The note with its 'Names:' persons' characters after the names (STYLE 3), those a card's full cite in the
        same block prints not given again (`printed`: printed_by, works.py FIRST CITE); and the pinyin and characters
        of what the line gives in translation in "The words: ..." before "Names:" (STYLE 7, 8a). Nothing of the note's
        own is dropped (STYLE 4)."""
        n = words_pinyin(n or "")
        names = [(t, ch) for t, ch in self.names if ch not in printed]
        if names and "Names:" in n:
            n = with_names(n, dict(names))
        own = f'{n} {words_pinyin(str(self.e.get("n") or ""))}'         # the note as written, its footnotes' text too
        sent = words_sentence([w for w in self.words if not given(w, own) and not any(core(w[2]) in p for p in printed)])
        if sent:
            m = re.search(r"(?:^|(?<=[.;)] ))The words: ", n)
            k = n.rfind("Names:")
            if k < 0:                                # before a last "Check: ...", so as not to be read as part of it
                k = next((x.start() for x in re.finditer(r"(?:^|(?<=[.;)] ))Check: ", n)), -1)
            if m:                                    # the note's own sentence takes them first
                n = f"{n[:m.end()]}{sent}; {n[m.end():]}"
            elif k >= 0:
                n = f"{n[:k]}The words: {sent}. {n[k:]}"
            else:
                n = f"{n.rstrip()} The words: {sent}." if n.strip() else f"The words: {sent}."
        return n


WORDS = re.compile(r"(?:^|(?<=[.;)\]] ))The words: ")
WORDS_END = re.compile(r"\.(?: [A-Z\[*\"“(]|\s*$)")


def words_runs(n):
    """The runs of characters in a note's "The words:" sentences: [(start, end, run)], what stands in parentheses
    aside, the runs divided by the parentheses and the semicolons."""
    out = []
    for m in WORDS.finditer(n or ""):
        depth, at, i = 0, m.end(), m.end()

        def close(j):
            run = n[at:j]
            a = at + len(run) - len(run.lstrip(" ,，、。；"))
            run = run.strip(" ,，、。；")
            if HAS.search(run) and _script(run) == "han" and not re.search("[A-Za-z]{2}", run.replace("CC", "")):
                out.append((a, a + len(run), run))
        while i < len(n):
            ch = n[i]
            if depth == 0 and (ch in "(;" or ch == "." and WORDS_END.match(n, i)):
                close(i)
                at = i + 1
                if ch == ".":
                    break
            depth += (ch == "(") - (ch == ")" and depth > 0)
            if ch == ")" and depth == 0:
                at = i + 1
            i += 1
        else:
            if depth == 0:
                close(len(n))
    return out


def size(run):
    """How many characters a run has, its marks and figures aside."""
    return len(re.findall(f"[{CH}]", run))


def words_pinyin(n):
    """The note with the pinyin before the characters of its own "The words:" (STYLE 12)."""
    if not n or "The words: " not in n:
        return n
    for a, _, run in reversed(words_runs(n)):
        py = pinyin(run).rstrip(" .,;")
        if py:
            n = f"{n[:a]}{py} {n[a:]}"
    return n


def given(word, note):
    """Whether a note gives a translation's characters and, somewhere, its pinyin: the characters alone, or within a
    longer passage ("The words: 上午参观子弹厂"), do not say how they read."""
    _, py, zh = word
    return core(zh) in note and _letters(py) in _letters(note)


def words_sentence(words):
    """What "The words:" gives: each translation's pinyin and characters, each once; its English after it where there
    are several (STYLE 8a)."""
    once = {}
    for eng, py, zh in words:
        once.setdefault(core(zh), (eng, py))
    out = []
    for zh, (eng, py) in once.items():
        t = f"{py} {zh}" if py else zh
        eng = eng.strip("\"“”'‘’ ")
        if len(once) > 1 and eng:
            if not (eng[0] == "*" == eng[-1]):
                eng = '"' + eng.replace('"', "'") + '"'
            t += f" ({eng})"
        out.append(t)
    return "; ".join(out)


def store_list(v):
    return v if isinstance(v, list) else [v]


RUNS = re.compile(CJK_RUN)


def printed_by(before, after):
    """The runs of characters `after` (a text with its cards' full cites) has that `before` (the text as written) has
    not: those the cites print."""
    had = set(RUNS.findall(before or ""))
    return frozenset(r for r in RUNS.findall(after or "") if r not in had)


def with_names(n, chars):
    """The note's 'Names:' line with each named person's characters after the name."""
    from .build import names_line
    parts = names_line(n)
    if not parts:
        return n
    head, body, tail = n[:parts[0]], parts[1], parts[2]

    out = []
    for k, part in enumerate(re.split(r"(,\s*|;\s*|\s+and\s+)", body)):
        bare, own = peel(part.strip())
        if k % 2 == 0 and not own and bare in chars:
            part = part.rstrip() + " " + chars[bare] + part[len(part.rstrip()):]
        out.append(part)
    return head + "".join(out) + tail
