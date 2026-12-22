"""The machine pinyin of a Chinese title or name (L7 [775c]; works.py, STYLE 10: Hanyu Pinyin without tones, the
words divided as GB/T 16159 divides them, as near as dictionaries come). Used by tools/works/zh_cites.py; the script
of the pinyin put right on Dec. 22, 2026 (the queue, "Chinese-language citations": "nihelu", "Meiguowuyuan").

    python3 tools/works/zh_pinyin.py 尼赫鲁同岸信介会谈        the pinyin of each argument (for a reader, or a test)

Needs pypinyin (requirements-dev.txt) and jieba 0.42.1; zhconv 1.4.3, where installed, lets jieba divide traditional
characters as well. Not run with -I where they are unpacked on PYTHONPATH.

STYLE
1. A name is known, never guessed from its characters' look where a list knows it. In this order, the longest first:
   a. sources/zh-pinyin-words.tsv, kept by hand: `name` rows, the characters and the pinyin they always take
      (岸信介 "An Xinjie", 美国务院 "Mei Guowuyuan", 桂林 "Guilin"), and `common` rows, words jieba takes for a
      person or a place and which are neither (三国, 陆军, 贵宾): written lower-case;
   b. sources/name-table.tsv: a foreign person's transcription (`true_cjk` no), each part between name dots: one
      word, capitalized ("Nihelu", "Heluxiaofu", never "nihelu" or "He Luxiaofu");
   c. sources/people.yaml: a person whose name the register gives in quoted pinyin, a reader's, as it gives it
      ("Yeban Cansan" 野坂参三); another Japanese (`polity: jp`), the first two characters the surname; every other
      person of the register, surname apart ("Mao Zedong").
   A name of two characters from b. or c. is only told to jieba, which weighs it against the words around it; one of
   three or more is taken out of the text before jieba sees it.
2. Nations by one character. Two or more side by side are capitalized and joined by hyphens (中印 "Zhong-Yin",
   日美 "Ri-Mei": PAIR); one alone is capitalized and stands apart (美报 "Mei bao", 访美 "fang Mei", 反华 "fan
   Hua"), save where the character is a word of its own there: 日 after a numeral or 月 (the day), 中 (in), 越 ...
   越 (the more), 朝 (toward), 法 (law), 老 (old) and the like, which need a nation's context (ALONE, WITH_VERB).
3. The rest is jieba's division. A word it makes up (not in its dictionary) that begins or ends with a nation's
   character is divided again without the making-up (印驻苏 "Yin zhu Su"). A word of four or more characters is
   divided again into the dictionary's words, each by its own tag. What jieba tags a place is capitalized; a body is
   not ("renmin gongshe", "zhongyang", "shengwei"), but for the states, parties and organs the hand's list names
   ("Guowuyuan"; the coordinator, Dec. 22, 2026: capitals for proper names only); what it tags a person is written as one where its first character is a common surname, unless its other characters are those
   that spell foreign names (FOREIGN: 杜伯曼 "Duboman"), when it is one word. A person jieba makes up with a
   preposition before a given name (由少奇, 同伯钊: BEFORE_NAME) is divided there. 时 after a numeral is the hour, 半
   after it the half (8时半去 "8 shi ban qu", never "Shi Banqu"); so 年, 月, 日, 分. 地 after an adverb is "de". A noun's
   suffix of one character joins the word before it (战斗组 "zhandouzu", 贸易局 "maoyiju": SUFFIX).
4. Each word's syllables from pypinyin, joined; an apostrophe before a, o or e inside a word ("Xi'an"); ü written ü.
   The first word capitalized, but in a term (`title` "term": 马帮 "mabang", 六十条 "liushitiao"; a term of three
   characters with no name in it is one word), and the first of a title inside the title (《》, 〈〉) or of a
   newspaper's name in quotation marks (“新闻纪事报” "'Xinwen jishibao'"); a text that opens with a figure
   takes no capital. A year in four numerals is one word before "nian" (一九六一年 "yijiuliuyi nian"). Half-width
   marks are read as full-width ones. The dot after a tune's name (TUNES) is a colon. Marks: 「」『』 《》 “” become single quotation marks, ，、 a comma, ：a colon, ；a
   semicolon, ！？ themselves, （） round brackets, the name dot a space, a dash an em dash, the space between a
   headline's parts a semicolon.
5. Provisional (L2): a reader may better any of it, and what a reader writes is kept (zh_cites.py, STYLE 2). A fault
   found is mended by a row in sources/zh-pinyin-words.tsv, not here.
"""
import csv
import functools
import math
import os
import re
import sys

import yaml

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
WORDS = os.path.join(REPO, "sources", "zh-pinyin-words.tsv")

CJK_CH = r"\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff"
HAN = re.compile(f"[{CJK_CH}]")

SURNAMES = set("王李张刘陈杨黄赵吴周徐孙马朱胡郭何高林罗郑梁谢宋唐许韩冯邓曹彭曾肖田董袁潘于蒋蔡余杜叶程苏魏吕丁任沈姚卢姜崔钟谭陆汪范金石廖贾夏韦付方白邹孟熊秦邱江尹薛闫段雷侯龙史陶黎贺顾毛郝龚邵万钱严覃武戴莫孔向汤"
               "张劉陳楊黃趙吳孫馬羅鄭謝韓馮鄧蕭葉蘇呂盧鍾譚陸閻賀顧龔萬錢嚴湯張康聂聶粟乔喬廖荣榮伍柯柳"
               "焦包左文庞樊兰殷施翟安颜倪牛温芦季俞章鲁葛申尤毕丛邢岳齐梅庄辛管祝涂谷祁时舒耿牟卜詹关苗凌费纪靳盛童"
               "甄项曲成游阳裴席卫查屈鲍位霍翁隋甘景薄单司柏宁阮桂闵解强柴华车冉房边胥饶虞巩聂黎鄢易蒙应宫杭洪")
COMPOUND = {"欧阳", "司马", "诸葛", "上官", "东方", "皇甫", "司徒", "夏侯", "令狐", "端木", "歐陽", "司馬", "諸葛", "東方"}
# the characters that spell foreign names in the span's press (STYLE 3)
FOREIGN = set("阿埃艾奥巴贝比伯勃博布查茨达戴当德登迪蒂丁杜厄恩尔法菲费佛弗夫福盖冈戈格古哈赫亨霍基吉加杰捷卡凯柯科克库拉莱朗勒里利列卢鲁伦罗洛迈麦曼蒙米密摩莫姆穆纳内尼涅诺帕佩皮普奇恰乔切萨塞桑沙舍施史斯索塔泰特提托瓦威韦维沃乌西希夏谢休雅亚耶伊尤约泽扎詹兹")

# --- nations by one character (STYLE 2) ---
NATION = {"中": "Zhong", "美": "Mei", "苏": "Su", "英": "Ying", "法": "Fa", "德": "De", "日": "Ri", "印": "Yin",
          "越": "Yue", "朝": "Chao", "韩": "Han", "蒙": "Meng", "缅": "Mian", "泰": "Tai", "巴": "Ba", "阿": "A",
          "尼": "Ni", "锡": "Xi", "柬": "Jian", "老": "Lao", "捷": "Jie", "匈": "Xiong", "波": "Bo", "罗": "Luo",
          "保": "Bao", "意": "Yi", "澳": "Ao", "加": "Jia", "伊": "Yi", "葡": "Pu", "荷": "He", "古": "Gu", "华": "Hua",
          "台": "Tai", "蒋": "Jiang", "渥": "Wo", "京": "Jing", "沪": "Hu", "津": "Jin", "欧": "Ou", "非": "Fei",
          "亚": "Ya", "藏": "Zang", "港": "Gang", "以": "Yi", "刚": "Gang"}
CORE = "中美苏英法德日印越朝"
_ALL = "中美苏英法德日印越朝韩蒙缅泰巴阿尼锡柬老捷匈波澳加葡荷古非"
# not a pair where the second nation's character opens a longer word: 中印度 no, 中印边界 yes
_LONGER = (r"(?!国|度|尼西|尼(?!边|两|友|关)|本|洲|共(?!同)|帝|联(?!合)|西斯|郎|里|意志|内瓦|雄|好|丽|南(?!边)|甸|鲜|基|黎|西|尔|拉|富|"
           r"拿|强|紧|纳|快|大|入|古|泊|赫|非|维埃|班|加诺|蒂|报道|人|百|兰|度支|报导|元|术|来|过|多|少|式|小|上|下|前|后|"
           r"埔|寨|挝|牙|典|利|展|律|令|院|军陆|军舰|军事基)")
PAIR = re.compile(rf"(?:中[{_ALL}]+|[{CORE}][{_ALL}]*(?:中|美|苏|英|印|日|法|越|加|巴)){_LONGER}")
NOT_PAIR = re.compile(r"^(?:中古|中老|中非|中波|中加|老中)$")       # words of their own: settled by a list row, or jieba
ALONE = set("美苏英印缅柬匈捷葡澳渥")                   # capitalized whatever the tag
BEFORE_NAME = "由同与和约向对到在跟给请陪听从后了"      # 由少奇, 同伯钊: a preposition, or a verb, and a given name
SUFFIX = set("组局厅厂场团社院科队兵病派粮者员们室馆站校树塔")           # joins the noun before it (STYLE 3)
CLOCK = re.compile("(?<=[0-9一二三四五六七八九十])(?:时半|时|點半|点半|分|刻|月|年|日)(?!间|期|苦|薄|代|本|候|常|光|析|配|别|子|轻|度|共|内|钟|鐘|为|清|散|别|校|局|组|队|工|析|裂|歧|田)")
ORDINAL = re.compile("第([一二三四五六七八九十百]+)")           # 第二 "di'er", 第一百三十五 "di yibai sanshiwu"
SUGONG = re.compile("苏共(?!同)")              # the Soviet party, but not in 美苏共同
CLOCKPY = {"时半": "shi ban", "时": "shi", "点半": "dian ban", "點半": "dian ban", "分": "fen", "刻": "ke", "月": "yue", "年": "nian", "日": "ri"}
SURNAME_READ = {"曾": "zeng", "单": "shan", "仇": "qiu", "查": "zha", "薄": "bo", "盖": "ge", "解": "xie", "区": "ou"}
TAGGED = ("ns", "j", "nr", "nrt")                       # capitalized where jieba tags it so
WITH_VERB = "访訪反对援驻来侵排旅抵赴离亲抗在向联拉帮"     # 访美, 反华, 援越: a verb and a nation
VERB_NATION = re.compile(rf"^[{WITH_VERB}][{''.join(NATION)}]$")

OPENS = set("同和与跟对向在驻从及使让与访反") | {"反对", "要求", "关于", "支持"}      # what stands before 日, Japan

MARKS = {"「": "'", "」": "'", "『": "'", "』": "'", "《": "'", "》": "'", "〈": "'", "〉": "'", "“": "'", "”": "'",
         "‘": "'", "’": "'", "，": ",", "、": ",", "：": ":", "；": ";", "！": "!", "？": "?", "（": "(", "）": ")",
         "·": " ", "・": " ", "%": "%", "─": "—", "—": "—", "——": "—", "。": ".", "…": "…"}
HALFWIDTH = {",": "，", ":": "：", ";": "；", "!": "！", "?": "？", "(": "（", ")": "）", '"': "“"}
TUNES = "浣溪沙|蝶恋花|水调歌头|念奴娇|满江红|鹦鹉曲|七律|虞美人|沁园春|菩萨蛮|清平乐|西江月|忆秦娥|卜算子|采桑子|渔家傲|贺新郎"
PAPER = re.compile("[“「『]([^“”「」『』《》，。！？]{2,9}[报報])[”」』]")         # a newspaper in a headline's quotation marks
YEAR = re.compile("[〇零一二三四五六七八九]{4}(?=年|、[〇零一二三四五六七八九]{4}年)")
DIGIT = dict(zip("〇零一二三四五六七八九", "ling ling yi er san si wu liu qi ba jiu".split()))
FULLWIDTH = {chr(0xFF10 + i): str(i) for i in range(10)} | {"％": "%", "Ａ": "A", "Ｂ": "B", "Ｃ": "C"}


# --- the lists (STYLE 1) ------------------------------------------------------------------------------------------

def simplified(t):
    """Traditional characters read as simplified, for the division alone (zhconv, where installed). Where the
    conversion changes the length, as written."""
    try:
        import zhconv
    except ImportError:
        return t
    s = zhconv.convert(t, "zh-hans")
    return s if len(s) == len(t) else t


def _is_person(w):
    return 2 <= len(w) <= 3 and (w[0] in SURNAMES or w[:2] in COMPOUND) or len(w) == 4 and w[:2] in COMPOUND


def syllables(word, foreign=False):
    """The syllables of a word; `foreign`: a transcription, its characters read as transcriptions read them."""
    from pypinyin import lazy_pinyin
    out = lazy_pinyin(word, v_to_u=True, errors=lambda x: list(x))
    if foreign and len(out) == len(word):
        out = [{"卜": "bu", "什": "shi", "蒂": "di", "伽": "jia"}.get(ch, s) for ch, s in zip(word, out)]
    return out


def join(sylls):
    out = ""
    for s in sylls:
        if out and s[:1] in "aoe" and HAN.search(s) is None and out[-1].isalpha():
            out += "'"
        out += s
    return out


def _cap(s):
    return s[:1].upper() + s[1:]


def person(zh, k=None):
    """A personal name in pinyin: surname (k characters) apart, given name joined ("Mao Zedong", "Ouyang Hai")."""
    zh = zh.strip()
    k = k or (2 if zh[:2] in COMPOUND else 1)
    sur, given = SURNAME_READ.get(zh[:k]) or join(syllables(zh[:k])), join(syllables(zh[k:]))
    return (_cap(sur) + (" " + _cap(given) if given else "")).strip()


class Lists:
    """The names and common words known, read once: `fixed` {characters: pinyin} taken out of the text before jieba,
    `told` {characters: pinyin} told to jieba, `common` a set."""

    def __init__(self, root=REPO):
        self.fixed, self.told, self.common = {}, {}, set()
        with open(os.path.join(root, "sources", "zh-pinyin-words.tsv"), encoding="utf-8") as fh:
            hand = [r for r in csv.reader(fh, delimiter="\t", quoting=csv.QUOTE_NONE) if r and not r[0].startswith("#")]
        for r in hand[1:]:
            if r[1] == "common":
                self.common.add(r[0])
        try:
            reg = yaml.load(open(os.path.join(root, "sources", "people.yaml"), encoding="utf-8"),
                            Loader=getattr(yaml, "CSafeLoader", yaml.SafeLoader)) or {}
        except OSError:
            reg = {}
        for row in reg.values():
            ch = simplified(str(row.get("chars") or "")) if isinstance(row, dict) else ""
            if not re.fullmatch(f"[{CJK_CH}]{{2,6}}", ch) or ch in self.common:
                continue
            name = str(row.get("name") or "")
            if re.fullmatch(r"\"[A-Z][A-Za-zü' ]+\"", name):        # a reader's pinyin: "Yeban Cansan"
                py = name.strip('"')
            elif row.get("polity") == "jp":
                py = person(ch, 2) if len(ch) > 2 else _cap(join(syllables(ch)))
            elif _is_person(ch):
                py = person(ch)
            else:
                continue
            (self.fixed if len(ch) > 2 else self.told)[ch] = py
        try:
            table = open(os.path.join(root, "sources", "name-table.tsv"), encoding="utf-8").read().split("\n")
        except OSError:
            table = []
        for ln in table:
            r = ln.split("\t")
            if len(r) < 6 or not r[0] or r[2] != "Han" or r[5] != "no":
                continue
            for part in re.split(r"[·・\-—－]", simplified(r[1])):
                if re.fullmatch(f"[{CJK_CH}]{{2,8}}", part) and part not in self.common and part not in self.fixed:
                    (self.fixed if len(part) > 2 else self.told).setdefault(part, _cap(join(syllables(part, True))))
        for r in hand[1:]:                            # the hand's rows win
            if r[1] == "name":
                self.told.pop(r[0], None)
                self.fixed[r[0]] = r[2]
        keys = sorted(self.fixed, key=len, reverse=True)
        self.rx = re.compile("|".join(map(re.escape, keys))) if keys else re.compile(r"(?!)")


@functools.lru_cache(None)
def lists():
    return Lists()


@functools.lru_cache(None)
def seg():
    import logging
    import warnings
    warnings.filterwarnings("ignore", category=SyntaxWarning)
    import jieba
    import jieba.posseg
    jieba.setLogLevel(logging.ERROR)
    jieba.initialize()
    for w in lists().told:
        jieba.add_word(w, tag="nr")
    for w in lists().common:
        if not jieba.dt.FREQ.get(w):
            jieba.add_word(w, tag="n")
    return jieba.posseg


def split_long(word):
    """A word of four or more characters divided into dictionary words of two or more, the fewest (STYLE 3):
    钢铁工人 into 钢铁 工人; kept whole where no such division is found."""
    if len(word) < 4:
        return [word]
    freq = seg().dt.tokenizer.FREQ
    best = {0: (0, 0.0, [])}
    for i in range(len(word)):
        if i not in best:
            continue
        n, f, parts = best[i]
        for j in range(i + 2, len(word) + 1):
            w = word[i:j]
            if (i, j) == (0, len(word)) or not freq.get(w):
                continue
            cand = (n + 1, f + math.log(freq[w]), parts + [w])
            if j not in best or (cand[0], -cand[1]) < (best[j][0], -best[j][1]):
                best[j] = cand
    if len(word) not in best:
        return [word]
    return [x for part in best[len(word)][2] for x in split_long(part)]


# --- the division (STYLE 1-3) --------------------------------------------------------------------------------------

def _pieces(text):
    """The text cut at the names the lists know and at the pairs of nations: [(piece, its pinyin or None)]."""
    out, k = [], 0
    text = re.sub(f"({TUNES})[·・]", r"\1：", text)
    spans = [(m.start(), m.end(), lists().fixed[m.group(0)]) for m in lists().rx.finditer(text)]
    spans += [(m.start(), m.end(), join([DIGIT[ch] for ch in m.group(0)])) for m in YEAR.finditer(text)]
    for m in PAIR.finditer(text):
        if NOT_PAIR.match(m.group(0)) or any(a < m.end() and m.start() < b for a, b, _ in spans):
            continue
        if text[max(0, m.start() - 1):m.start()] in ("集", "其", "空"):
            continue
        spans.append((m.start(), m.end(), "-".join(NATION[ch] for ch in m.group(0))))
    for m in CLOCK.finditer(text):
        if not any(a < m.end() and m.start() < b for a, b, _ in spans):
            spans.append((m.start(), m.end(), CLOCKPY[m.group(0)]))
    spans += [(m.start(), m.end(), "Sugong") for m in SUGONG.finditer(text)
              if not any(a < m.end() and m.start() < b for a, b, _ in spans)]
    for m in ORDINAL.finditer(text):
        if not any(a < m.end() and m.start() < b for a, b, _ in spans):
            hundreds, _, rest = m.group(1).rpartition("百")
            parts = ([join(syllables(hundreds + "百"))] if hundreds else []) + ([join(syllables(rest))] if rest else [])
            spans.append((m.start(), m.end(), " ".join(["di"] + parts) if hundreds else join(["di"] + parts)))
    for a, b, py in sorted(spans):
        if a < k:
            continue
        if a > k:
            out.append((text[k:a], None))
        out.append((text[a:b], py))
        k = b
    if k < len(text):
        out.append((text[k:], None))
    return out


def _words(text):
    """[(word, tag)] by jieba, a word it made up divided again where a nation's character opens or closes it."""
    freq = seg().dt.tokenizer.FREQ
    for w in seg().cut(text):
        word, flag = w.word, w.flag
        if len(word) == 2 and VERB_NATION.match(word) and word not in lists().common:
            yield word[0], "v"
            yield word[1], "ns"
        elif len(word) == 3 and flag in ("nr", "nrt") and word[0] in BEFORE_NAME and not freq.get(word):
            yield word[0], "p"
            yield word[1:], "nr0"                    # a given name
        elif len(word) > 1 and HAN.search(word) and not freq.get(word) and (word[0] in ALONE or word[-1] in ALONE):
            for x in seg().cut(word, HMM=False):
                yield x.word, x.flag
        else:
            yield word, flag


def _one(word, flag, before, last=False):
    """One word's pinyin, capitalized where it is a name (STYLE 2, 3). `before`: the word before it; `last`: nothing
    follows it but a mark."""
    ls = lists()
    if word in ls.told:
        return ls.told[word]
    py = join(syllables(word))
    if word in ls.common:
        return py
    if len(word) == 1:
        if word == "日":                          # the day, but where a nation can stand
            return NATION[word] if before == "" or before in OPENS else py
        if word == "段" and before[-1:].isdigit():
            return py
        if word == "法" and (last or before in ("爆破", "深翻")):        # a way of doing it, not France
            return py
        if word in ALONE or word in NATION and flag in TAGGED:
            return NATION[word]
        return py if flag not in ("nr", "nrt") else _cap(py)
    if flag in ("nr", "nrfg", "nrt") or flag in ("t", "nz") and len(word) == 3 and _is_person(word):
        if len(word) >= 3 and all(ch in FOREIGN for ch in word[1:]) or flag == "nrt" or not _is_person(word):
            return _cap(py) if flag != "nr" or len(word) > 1 else py
        return person(word)
    if flag in ("ns", "nr0"):
        return _cap(py)
    return "de" if word == "地" and flag == "uv" else py


def _tokens(part):
    """[(kind, text)]: each word's pinyin ("word") and each mark ("mark")."""
    toks, before = [], ""
    tags = seg().dt.word_tag_tab
    for piece, known in _pieces(simplified(part)):
        if known is not None:
            toks.append(("word", known))
            before = piece
            continue
        words = list(_words(piece))
        for wi, (word, flag) in enumerate(words):
            last = wi + 1 == len(words) or all(ch in MARKS and ch not in "“「『《〈" for ch in words[wi + 1][0])
            if all(ch in MARKS for ch in word):
                toks += [("open" if ch in "《〈" else "mark", MARKS.get(ch, ch)) for ch in word]
            elif not HAN.search(word):
                toks.append(("word", word))
            else:
                subs = [word] if flag in ("nrt", "nrfg") or flag == "nr" and len(word) <= 3 or word in lists().told \
                    else split_long(word)
                for sw in subs:
                    if len(subs) == 1:
                        f2 = flag
                    elif sw in lists().common:
                        f2 = "n"
                    else:
                        f2 = tags.get(sw, "")
                    if len(sw) == 2 and VERB_NATION.match(sw) and sw not in lists().common:
                        toks += [("word", join(syllables(sw[0]))), ("word", NATION[sw[1]])]
                    else:
                        toks.append(("word", _one(sw, f2, before, last), sw))
                    before = sw
            before = word
    return toks


def _suffixes(toks):
    """The tokens with a noun's suffix joined to the word before it (STYLE 3). Each word token carries its own
    characters as its third part."""
    out = []
    for t in toks:
        if (out and len(t) > 2 and t[2] in SUFFIX and out[-1][0] == "word" and len(out[-1]) > 2 and len(out[-1][2]) > 1
                and out[-1][1].islower() and HAN.search(out[-1][2])):
            out[-1] = ("word", join([out[-1][1], t[1]]), out[-1][2] + t[2])
        else:
            out.append(t)
    return out


def pinyin(zh, title=True):
    """A title in pinyin (STYLE 4); `title` "term": a term, or False: words from a sentence, with no capital but a name's."""
    capital = title is True
    term = title == "term"
    text = "".join(FULLWIDTH.get(ch, ch) for ch in zh.strip())
    text = re.sub(r"(?<=\d) (?=[\d%])", "", text)
    text = re.sub(r"(?<!\d)[,:]|[;!?()\"]|[,:](?!\d)", lambda m: HALFWIDTH[m.group(0)], text)
    text = PAPER.sub(r"《\1》", text)
    out = []
    for part in re.split(r"[\u3000 ]+", text):
        s, quote_open, title = "", False, False
        for kind, t in ((x[0], x[1]) for x in _suffixes(_tokens(part))):
            if kind in ("mark", "open"):
                title = kind == "open"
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
                s += _cap(t) if title else t
                title = False
        out.append(s.strip())
    s = "; ".join(x for x in out if x)
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"—+", "—", s)
    s = re.sub(r"(?<=[^\W\d_]\. )[a-zü]", lambda m: m.group(0).upper(), s)          # a new sentence
    if not capital:
        if term and not re.search("[的了过過]", zh) and len(zh.strip()) == 3 and HAN.fullmatch(zh.strip()[0]) and s.islower() and re.fullmatch("[a-zü' ]+", s):
            return join(s.split())
        return s
    for i, ch in enumerate(s):                 # the first letter capitalized
        if ch.isalnum():
            return s[:i] + ch.upper() + s[i + 1:]
    return s


if __name__ == "__main__":
    for a in sys.argv[1:]:
        print(pinyin(a))
