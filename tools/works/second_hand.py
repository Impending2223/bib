"""Every work the calendar cites through another work ("..., 115 (cited by [[w.qian-xiangli-lishi-de-bianju]], 46 n.53)")
and that has no card, found and counted: the first step of the queue item "Works cited second-hand, carded" (the owner,
Dec. 19, 2026, rules/owner-words/2026-12.md, "works cited second-hand, uncarded"). It reads; it changes no entry and no
card.

    python3 tools/works/second_hand.py              the counts
    python3 tools/works/second_hand.py --write      and notes/works/second-hand-works.tsv, a row a work
    python3 tools/works/second_hand.py --sample N   N rows drawn at random (the same ones each time), with a cite of each

STYLE
1. A cite is an item of a note (`n`, a gloss, a variant) that a parenthesis says is "cited by", "cited in", "quoted by"
   or "quoted in" another work. In "To check:" an item with none of its own takes the next one's ("A; B; C (cited by
   X)"), and "A; B, all in C" puts A in C too. Elsewhere only the item the parenthesis stands on is taken. An item of
   "To check:" that no "cited by" follows is not counted.
2. Kinds. A work: a book (a collection, a gazetteer, a chronicle printed as a book), an article in a named journal or
   magazine, a chapter (a piece in a collection; the collection is a work too, unless it has a card), a thesis. Not one work, and
   only counted: a newspaper or magazine item (a headline with no writer in a news magazine too), an internal bulletin's
   item (the Neibu cankao), a press-translation item (SCMP, FBIS), an archive file, a telegram or letter, an interview,
   a speech, memorandum or other record, a broadcast, a paper of Congress, a court or the government, a FRUS document.
   An online post is not one work either, but one with a title has a row, kind "online post", for whoever cards them.
   What the script cannot tell has a row of kind "?": a short cite with no year ("Raines, My Soul, 133"), a titled piece
   with no journal named. An item whose work is a card is "carded" and has no row; a piece in a carded collection or
   journal has one, the card in `in`.
3. One work, however written: the characters simplified (sources/unihan-readings.tsv and VARIANT), the marks dropped;
   the pinyin without spaces or marks; a pinyin title is the same as characters it can be read from; a subtitle may be
   lacking; an English title may be shortened under the same surname. Two titles alike under two different authors are
   two works. Two editions of one work are one row, with both years. A yearbook is one row a year.
4. The parts are those the cites give, the commonest form of each; nothing is looked up and nothing worked out. No pinyin
   is made from characters.
5. `card`: a card that seems to be the work under another form (characters, pinyin, or the author's surname and the
   title's words); with "?", the title is alike but the author is another or not given. A guess for a reader.
6. `lacks`: the parts a card needs that no cite gives: a title; for a Chinese work its pinyin, characters and English
   (L7 [775c]); a year; for an article its journal; for all but a book with none named, its author ("author?" on a book:
   it may have none, as a gazetteer has none). Place and publisher are kept on the card, not shown, so they are counted
   apart and never "lacking".
"""
import argparse
import collections
import csv
import glob
import io
import os
import re
import sys
import unicodedata

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(REPO, "tools"))

from bib import works as catalogue  # noqa: E402

LOADER = getattr(yaml, "CSafeLoader", yaml.SafeLoader)

HAN = r"㐀-䶿一-鿿豈-﫿𠀀-𪛟"
OPEN, CLOSE = "([{《〈「『“【", ")]}》〉」』”】"

# ------------------------------------------------------------------------------------------- finding the cites

CITED = re.compile(r"\b(?:cited|quoted) (?:by|in) (?=\[\[w\.|\[?FRUS\b|\*|(?:the )?[A-Z])")
LABEL = re.compile(r"(?:^|(?<=[.?!)\]'\"”] ))(To check|Made public|Check|Names|Circulated in China|"
                   r"Printed for internal circulation|See|Released|The words|Not in|Also|[A-Z][a-z]+(?: [a-z]+){0,4})"
                   r"(?::| (?=\[\[)) ?")


def strings(entry, eid):
    """(entry id, text) for every note of an entry: its `n`, its glosses, its variants, its parts' notes."""
    for k, v in entry.items():
        if k in ("src", "c", "tags", "conflict"):
            continue
        if isinstance(v, str):
            yield eid, v
        elif isinstance(v, dict):
            yield from strings(v, v.get("id") or eid)
        elif isinstance(v, list):
            for x in v:
                if isinstance(x, dict):
                    yield from strings(x, x.get("id") or eid)
                elif isinstance(x, str):
                    yield eid, x


def levels(t):
    """The depth of each character: inside brackets, double quotation marks or italics it is over 0."""
    out, depth, quote, star = [], 0, False, False
    for i, ch in enumerate(t):
        if ch in OPEN:
            out.append(depth + quote + star)
            depth += 1
            continue
        if ch in CLOSE:
            depth = max(0, depth - 1)
        elif ch == '"':
            if quote:
                quote = False
            elif t.find('"', i + 1) >= 0:
                quote = True
                out.append(depth + star)
                continue
        elif ch == "*":
            if star:
                star = False
            elif re.match(r"\*[^\s.,;:)*]", t[i:]) and t.find("*", i + 1) >= 0:      # not a note's star, "845 & n.*"
                star = True
                out.append(depth + quote)
                continue
        out.append(depth + quote + star)
    return out


def sections(t):
    """[(label, text)]: a note cut at its labels ("To check:", "Made public:", "See [[...]]") that stand outside
    brackets and quotations; the first has no label."""
    lv, cuts = levels(t), [("", 0, 0)]
    for m in LABEL.finditer(t):
        if lv[m.start()] == 0 or m.group(1) in ("To check", "Made public"):
            cuts.append((m.group(1), m.start(), m.end()))
    for k, (name, _, b) in enumerate(cuts):
        yield name, t[b:cuts[k + 1][1] if k + 1 < len(cuts) else len(t)].strip()


def split_items(t):
    """The items between semicolons; the end of a "(cited by ...)" ends one whatever stands open before it (a stray
    quotation mark or bracket in the note)."""
    for m in CITED.finditer(t):
        e, d = m.end(), 1
        while e < len(t) and d:
            d += (t[e] == "(") - (t[e] == ")")
            e += 1
        if t[e:e + 2] == "; " and "(" in t[:m.start()]:
            return split_items(t[:e]) + split_items(t[e + 1:])
    lv, out, a = levels(t), [], 0
    for i, ch in enumerate(t):
        if ch == ";" and lv[i] == 0:
            out.append(t[a:i])
            a = i + 1
    return [x.strip() for x in out + [t[a:]] if x.strip()]


def citer(t):
    """(item without its 'cited by', the citing works) or None."""
    ms = list(CITED.finditer(t))
    if not ms:
        return None
    m, lv = ms[0], levels(t)
    # the parenthetical that holds it, or the text's end where it stands in none
    d = lv[m.start()]
    if d:
        a = m.start()
        while a > 0 and not (t[a] == "(" and lv[a] < d):
            a -= 1
        b = m.start()
        while b < len(t) and not (t[b] == ")" and lv[b] < d):
            b += 1
        inner, by = t[a + 1:m.start()], t[m.start():b]
        inner = re.sub(r"[;,]?\s*(?:both|all|as|and)?\s*$", "", inner)
        item = t[:a].rstrip() + (f" ({inner})" if inner.strip() else "") + t[b + 1:]
    else:
        item, by = re.sub(r"[;,]?\s*(?:both|all|as|and)?\s*$", "", t[:m.start()]), t[m.start():]
    works = re.findall(r"\[\[(w\.[^\]|]+)\]\]", by)
    if not works:
        x = re.match(r"(?:cited|quoted) (?:by|in) \[?\*?([^,*\]]+)", by)
        works = [x.group(1).strip()] if x else []
    return item.strip(), works


def cites(t):
    """[(item, citing works)] for one note. In "To check:" an item with no "cited by" of its own takes the next
    one's ("A; B; C (cited by X)")."""
    for label, text in sections(t):
        if not CITED.search(text):
            continue
        held = []
        for it in split_items(text):
            c = citer(it)
            if c is None:
                if label == "To check":
                    held.append(it)
                continue
            box = re.search(r",? \b(?:all|both) in (?=[*《A-Z\[])(.*)$", c[0])
            for h in held:
                yield (h.rstrip(". ") + ", in " + box.group(1) if box else h), c[1]
            held = []
            if c[0]:
                yield c


# --------------------------------------------------------------------------------------- characters and pinyin

HANC = re.compile(f"[{HAN}]")
KANA = re.compile("[\u3041-\u3096\u30a1-\u30fa]")
# Variants, and the traditional characters the tree's Unihan table gives no simplified form for (zhconv 1.4.3's zh-hans
# table, Dec. 22, 2026).
VARIANT = str.maketrans(
    "誌於著爲復複覆臺台鑑鑒歷曆裡裏後乾幹藉祕衆羣峯姪嶽喫瞭髮髒鬍"
    "亂佈佔併俠個側傘傭價儀兒兩剋劃劇劉動勞勢勳勸區厲參啟喬單嘗囑園圖塊塚墊壓壞壩壯夠夥奐嫻孫實寧"
    "寶對屍屩屬崍崙巖師幫幾廚廟廠廣廬彙從徵惡慣慾憑應懲懷戰戲採擋擔據擠敘數斃斷時曬會桿棄椏極榘構"
    "樂樓標樸機權欒歲氣沖況涼淨淩淺減準溫滬潰澀濛濤濱瀋灑灘灣無煙熱燈爐爭爾猶獎獨獻環瓊産畫當癡癲"
    "盡眾瞞碕確磚禮種稱穩窮窰竊筆筍築簫籬籲糧紮線緣縝繳罵罷羅羨義聯聲職聽腳膽膿臘臥舘莊萬葉蓋薊藥"
    "蘆蘇蘊號虧蝦蟲術衝補製訐註証誇謎謨豐豬賓贓趕蹤辦這週過遜遠適遷選還邊鄭酈醜醞醫釁鉆錄鎧鏑鐘锺"
    "開閒閭闕陜隕際隨隻雙難雲電靜響頭頻颳飢餓餘饑駭騰體鬥鬱鳳麵麼點黨齋齣龎",
    "志于着为复复复台台鉴鉴历历里里后干干借秘众群峰侄岳吃了发脏胡"
    "乱布占并侠个侧伞佣价仪儿两克划剧刘动劳势勋劝区厉参启乔单尝嘱园图块冢垫压坏坝壮够伙奂娴孙实宁"
    "宝对尸𪨗属崃仑岩师帮几厨庙厂广庐汇从征恶惯欲凭应惩怀战戏采挡担据挤叙数毙断时晒会杆弃桠极矩构"
    "乐楼标朴机权栾岁气冲况凉净凌浅减准温沪溃涩蒙涛滨沈洒滩湾无烟热灯炉争尔犹奖独献环琼产画当痴癫"
    "尽众瞒埼确砖礼种称稳穷窑窃笔笋筑箫篱吁粮扎线缘缜缴骂罢罗羡义联声职听脚胆脓腊卧馆庄万叶盖蓟药"
    "芦苏蕴号亏虾虫术冲补制讦注证夸谜谟丰猪宾赃赶踪办这周过逊远适迁选还边郑郦丑酝医衅钻录铠镝钟钟"
    "开闲闾阙陕陨际随只双难云电静响头频刮饥饿余饥骇腾体斗郁凤面么点党斋出厐")


def _table():
    """(traditional -> simplified, character -> its toneless readings, every syllable), from the tree's own table of
    Unihan (sources/unihan-readings.tsv)."""
    simp, reads, syll = {}, {}, set()
    for line in open(os.path.join(REPO, "sources", "unihan-readings.tsv"), encoding="utf-8"):
        row = line.rstrip("\n").split("\t")
        if line.startswith("#") or len(row) < 7 or row[0] == "char":
            continue
        reads[row[0]] = {letters(r) for r in row[1].split()}
        syll |= reads[row[0]]
        for t in row[6]:
            simp.setdefault(t, row[0])
    return simp, reads, syll - {""}


def fold(t):
    return "".join(c for c in unicodedata.normalize("NFD", t.replace("đ", "d").replace("Đ", "D"))
                   if not unicodedata.combining(c)).lower()


def letters(t):
    return re.sub(r"[^a-z]", "", fold(t))


SIMP, READS, SYLL = _table()


def simplify(t):
    """The characters and figures of a title alone, simplified: two printings of one title come out the same."""
    t = t.translate(VARIANT)
    return "".join(SIMP.get(c, c) for c in t if HANC.match(c) or KANA.match(c) or c.isalnum()).lower()


def reads_as(pinyin, chars):
    """Whether the pinyin can be read from the characters ("Mubei" from 墓碑)."""
    want = letters(pinyin)
    at = {0}
    for c in chars:
        if not HANC.match(c):
            continue
        rs = READS.get(c, set())
        at = {i + len(r) for i in at for r in rs if r and want.startswith(r, i)}
        if not at:
            return False
    return len(want) in at


ENGLISHY = {"june", "medicare", "time", "today", "change", "china", "women", "dance", "range", "hanoi", "peking", "women", "tone", "gene",
            "one", "man", "men", "song", "long", "gang", "shame", "sane", "bang", "nine", "line", "fine", "mine"}


def syllables(word):
    """How many pinyin syllables a word divides into, or 0. A syllable that opens with a vowel inside a word takes an
    apostrophe ("Xi'an"), so "Reagan" is no pinyin."""
    if re.search("['’]", word):
        ns = [syllables(p) for p in re.split("['’]", word) if letters(p)]
        return sum(ns) if ns and all(ns) else 0
    w, best = letters(word), {0: 0}
    for i in range(len(w)):
        if i in best and not (i and w[i] in "aeo"):
            for n in range(1, 7):
                if w[i:i + n] in SYLL and i + n <= len(w):
                    best[i + n] = max(best.get(i + n, 0), best[i] + 1)
    return best.get(len(w), 0) if w else 0


def is_pinyin(t):
    ws = [w for w in re.split(r"[^\w'’]+", re.sub(r"[\d_]+", " ", t)) if letters(w)]
    if not ws or fold(t) != t.lower().replace("ü", "u"):
        return False
    n = [syllables(w) for w in ws]
    return all(n) and sum(n) >= 2 and not all(w.lower() in ENGLISHY for w in ws)


RU = re.compile(r"\b(?:SSSR|KPSS|TsK|istori\w+|dokument[yo]\w*|materialy|voyn\w+|krizis|vlast'?|sudimy|politik[ai]|"
                r"\w+(?:skiy|skoy|skogo|skaya|skie|ovye|yye|ennyy|naya))\b", re.I)


def language(title, script):
    if KANA.search(script + title):
        return "Japanese"
    if HANC.search(script + title) or is_pinyin(title):
        return "Chinese"
    if re.search("[ăđơưĂĐƠƯạảấầẩẫậắằẳẵặẹẻẽếềểễệỉịọỏốồổỗộớờởỡợụủứừửữựỳỵỷỹ]", title):
        return "Vietnamese"
    if re.search("[а-яА-Я]", title) or RU.search(title):
        return "Russian"
    if re.search(r"\b(?:der|die|das|und|im|zur|zum|für|Dokumente|Frühling)\b", title) and " the " not in title:
        return "German"
    if re.search(r"\b(?:les|des|du|et|la|une|français|révolution)\b", title, re.I) and not re.search(r"\bthe\b|\band\b", title, re.I):
        return "French"
    return "English"


# ----------------------------------------------------------------------------------------- what an item is

NEWS = re.compile(
    r"(?:ribao|wanbao|kuaibao|zhanbao|qingnian bao|gongren bao|jun ?bao|wenhui bao|wenyi bao|wenhuibao|xinbao|zhoubao|"
    r"Hongqi bao|日報|日报|晚報|晚报|戰報|战报|快報|快报|青年報|青年报|軍報|军报|文匯報|文汇报|文藝報|"
    r"\b(?:Times|Post|Tribune|Herald|Gazette|Star|Journal|News|Sun|Constitution|Globe|Defender|Courier|Democrat|Appeal|"
    r"Monitor|Advertiser|World|Register|Chronicle|Enquirer|Inquirer|Dispatch|Post-Dispatch|Tennessean|Clarion-Ledger|"
    r"Times-Picayune|Plain Dealer|Free Press|American|Telegraph|State|Light|Sentinel|Telegram|Bulletin|Courant|Bee|"
    r"Commercial|Observer|Press-Scimitar|Examiner|Record|Call and Post|Press|Eagle|Item|Banner|Leader|Union|Statesman|"
    r"Times-Union|Star-Telegram|Star-Bulletin|Union-Star|Times-Journal|World-Telegram(?: (?:&|and) Sun)?|Republican))$")
NEWS_NAMES = {"pravda", "izvestia", "izvestiya", "le monde", "nhan dan", "nanfang zhoumo", "newsday", "afro-american",
              "baltimore afro-american", "scinteia", "politika", "trud", "neues deutschland", "xin beida",
              "wall street journal", "new york times magazine", "sunday times", "zhongguo qingnian", "variety", "harvard crimson", "village voice",
              "southern courier", "chicago's american", "peking review", "beijing review", "l'unita", "borba",
              "frankfurter allgemeine zeitung", "times (london)", "l'humanite", "guardian", "independent", "militant",
              "nationalguardian", "national guardian", "philadelphia bulletin", "washington star", "wenhui bao"}
# works a cite names by a short name no rule can match to its card, and the card
ALIAS = [
    (re.compile(r"\*?\b(?:United States|U\.S\.)[-–]Vietnam Relations\b"), "United States–Vietnam Relations, 1945–1967",
     "w.united-states-vietnam-relations"),
    (re.compile(r"\bPentagon Papers\b(?!.*\d{4}\))"), "The Pentagon Papers", "w.pentagon-papers"),
    (re.compile(r"\bMACV,? (?:\*)?Command History\b"), "MACV Command History", "w.macv-command-history"),
    (re.compile(r"\*wengao\*"), "Jianguo yilai Mao Zedong wengao", "w.jianguo-yilai-mao-zedong"),
    (re.compile(r"^(?:the )?\*?Wenku\b|, (?:in )?(?:the )?\*Wenku\*"), "Wenku", "w.song-yongyi-zhongguo-wenhua-dageming-wenku"),
]
BOOKISH_NEWS = {"the river of no return", "bill moyers journal", "current digest of the soviet press"}
NEWSMAG = {"time", "newsweek", "jet", "u.s. news & world report", "u.s. news and world report", "business week",
           "us news & world report", "cq weekly report", "congressional quarterly weekly report", "cq", "newsweek magazine"}
MAGS = {"life", "look", "nation", "the nation", "new republic", "the new republic", "reporter", "the reporter", "esquire",
        "national review", "ripon forum", "new yorker", "the new yorker", "ebony", "ramparts", "commentary", "fortune",
        "saturday evening post", "atlantic monthly", "harper's", "harper's magazine", "new leader", "the new leader",
        "commonweal", "the commonweal", "christianity and crisis", "christian century", "dissent", "freedomways", "advance",
        "liberation", "hongqi", "hong qi", "kaifang", "zhengming", "yanhuang chunqiu", "jiyi", "zuotian", "wangshi",
        "tianya", "bainian chao", "bainianchao", "zhonghua ernu", "ershiyi shiji", "dangshi bolan", "zongheng",
        "cangsang", "zhonggong dangshi ziliao", "zhonggong dangshi yanjiu", "dangdai zhongguoshi yanjiu", "dangshi yanjiu",
        "dangshi yanjiu ziliao", "dang de wenxian", "dangde wenxian", "dangshi tiandi", "dangshi tongxun", "wenshi tiandi",
        "junshi shilin", "nongcun gongzuo qingkuang", "lingdaozhe", "huanghuagang zazhi", "dangdai zhongguo yanjiu",
        "modern china studies", "american heritage", "chinese law and government", "china quarterly", "the china quarterly", "china journal", "the china journal",
        "issues and studies", "issues & studies", "australian journal of chinese affairs", "far eastern affairs",
        "cold war international history project bulletin", "cwihp bulletin", "journal of cold war studies",
        "diplomatic history", "journal of american history", "studies in intelligence", "foreign affairs", "science",
        "reader's digest", "good housekeeping", "nation's business", "new york review of books", "texas observer",
        "columbia journalism review", "i. f. stone's weekly", "i. f. stone's bi-weekly", "new york", "encounter",
        "social security bulletin", "air force magazine", "harvard magazine", "national geographic", "new guard", "listener",
        "hoc tap", "tuyen huan", "xin yusi", "shehui", "xinhua yuebao", "minzu xuebao", "meizhou wenhui zhoukan",
        "southern exposure", "new south", "wenwu", "kommunist", "mirovaia ekonomika i mezhdunarodnye otnosheniia", "asian survey", "china news analysis", "shafr newsletter", "the economist", "economist",
        "novoye vremya", "l'express", "extreme-orient, extreme-occident", "public culture", "eastern horizon"}
MAG_SIGN = re.compile(r"(?:zazhi|yuekan|zhoukan|xuebao|chunqiu|yanjiu|shilin|雜誌|杂志|月刊|週刊|周刊|學報|学报|春秋|研究|"
                      r"\bQuarterly|\bReview|\bMagazine|Newsletter|Journal of .+|\bStudies)$")
INTERNAL = re.compile(r"^(?:Neibu cankao|Cankao ziliao|Cankao xiaoxi|Lingxun|Dongtai|Hongqi zazhi)$|(?:jianbao|jianxun|dongtai|"
                      r"huibao|jianbian|dongtai bao|qingkuang|qingkuang ziliao|tongxun)$|^Bulletin of the (?:national conf|comm)|"
                      r"內部參考|内部参考|簡報$|简报$|動態$|动态$|情況資料$|^Qingkuang ziliao$")
BROADCAST = re.compile(r"^(?:Meet the Press|Face the Nation|Today|Issues and Answers|Bill Moyers Journal|CBS Reports|"
                       r"The Tonight Show|Tonight|Firing Line)$")
GOVT = re.compile(r"\b[Hh]earings\b|\bHearing\b|[a-z.]\*? v\. \*?[A-Z]|(?:Senate|House) (?:Committee on|Armed Services|Foreign Relations|Judiciary|Appropriations)|Appropriations Committee|Contract Investigation|Cong\. Rec\.|Congressional Record|\bSubcomm|\bComm\. on|Select Comm|Joint Economic Comm|"
                  r"\bCong\., |\bH\.R\.|\bS\. Rep|U\.S\., (?:House|Senate)|\bU\.S\. Congress|\bAct of \d|\bStat\. \d|\bF\. ?(?:2d|Supp)|"
                  r"Fed\. Reg|\d U\.S\. \d|Exec(?:utive|\.) Order|\bAppropriations for \d|(?:Annual|Final|Interim) Report\b|"
                  r"Executive Sessions of the Senate|U\.N\. doc|\bStaff Report|Warren (?:Commission|Report)|Assassination Plots")
SERIAL = re.compile(r"\b(?:Survey of (?:the )?China Mainland Press|SCMP|SWB|FBIS|NCNA|JPRS|Selections from China Mainland|"
                    r"Current Background|SCMM|Extracts from China Mainland|ECMM|Union Research Service|Survey of World Broadcasts)\b")
INTERVIEW = re.compile(r"\b[Ii]nt\. (?=[A-Z])|\b(?:[Ii]nterview(?:s|ed|er|ing)?|OHI?|[Oo]ral [Hh]istor(?:y|ies)|author's conversation|"
                       r"communication to the author|personal communication|told the author|conversation with the author)\b|訪談|访谈")
WIRE = re.compile(r"\b(?:[Tt]elegrams?|[Cc]ables?|[Cc]ablegrams?|[Mm]sgs?|[Mm]essages?|[Ll]etters?|[Ll]trs?|airgrams?|despatch\w*|"
                  r"dispatch\w*|Dept[ae]l|Embtel|Polto|Topol|Secto|Tosec|NUSUP|Supnu|\d{6}Z|JCS \d+|MAC \d+|JCSM\S*|CINCPAC|"
                  r"COMUSMACV)\b|^[A-Z][\w.'’ -]+ to (?:the )?[A-Z]|\d{6}Z")
RECORD = re.compile(r"\b(?:[Mm]emo(?:randum|randa|s)?|[Mm]emcons?|MFR|[Mm]inutes|[Nn]otes?|[Dd]iar(?:y|ies)|[Jj]ournal|[Ss]peech(?:es)?|"
                    r"[Tt]alks?|[Rr]emarks|[Rr]eports?|[Rr]pt|[Rr]ecords?|[Tt]ranscripts?|[Ss]tenogram|[Rr]esolution|[Dd]irectives?|"
                    r"[Ii]nstructions?|[Nn]otices?|[Dd]ecisions?|[Cc]omments?|[Aa]ddress|[Tt]estimony|[Ss]tatements?|[Dd]raft|"
                    r"[Rr]evisions?|manuscript|[Cc]onversations?|[Mm]eeting|[Ss]ession|[Pp]rotocol|recording|tape|hist|histor(?:y|ies) of|"
                    r"[Dd]aily [Dd]iary|[Pp]ress (?:release|conference)|[Bb]riefing|LHM|NSAM|NSC|SNIE|NIE|[Dd]epartment|[Cc]hronology|"
                    r"[Aa]genda|[Ss]ummary|[Ss]urvey|[Rr]equest|[Ss]elf-criticism|examination|[Pp]oll|[Aa]ffidavits?|"
                    r"[Oo]rders?|[Rr]eply|[Dd]ecrees?|[Ii]tinerary|[Nn]ews [Rr]elease|[Ss]tudy|OPSUMs?|MONEVALs?|[Ff]act [Ss]heet|"
                    r"[Ll]og|[Aa]nalysis|[Nn]otebook|[Ll]ist|[Pp]rogram|[Pp]rogramme|[Dd]ispositions?|[Pp]lan|poster|[Pp]oem|[Bb]ulletin|"
                    r"[Aa]rticles? of|[Nn]ews|materials|papers?|[Cc]ircular|[Ii]nformation|[Aa]ccount|[Nn]ote|[Pp]etition|[Aa]ppeal|[Oo]pinions?)\b|"
                    r"手稿|记录|記錄")
ARCHIVE = re.compile(r"\b(?:Archives?|[Aa]rchives|Papers|Library|RG[ -]?\d+|[Bb]ox \d|[Ff]older|Files?|Lot \d|RGANI|RGASPI|AVPRF|APRF|GARF|"
                     r"TsKhSD|SAPMO\S*|PREM \d+|FO \d+|FCO \d+|CAB \d+|fldr|DF \d+|DV \d+|MfAA|CFMA|MFA|NARA|MHI|CMH|OSD|PRO|NA|LBJL?|JFKL?|FBNH\S*|Collection|"
                     r"Center for|[Cc]ollection|Bundesarchiv|receipt|f\. ?\d+,? ?(?:o|op)\. ?\d+)\b|檔案館|档案馆|FBI .*\d-\d{3,}|, [A-Z]{2,4}-(?:[A-Z]{1,3}\b|\d)|, [AF]/?[A-Z]{1,2}\d*\b")
TAPE = re.compile(r"\bTapes?\b|\bConversations? WH|\btelcon|\b(?:tele)?phone (?:call|conversation)|\bTPR\b|intercepts?\b|wiretap")
ONLINE = re.compile(r"\bonline\b|\bweb\b|\bwww\.|https?://|\bblog|\b[Ww]ebsite|\bnet edition|網上|网上|博客|\.(?:com|org|net|cn)\b")
DOCTITLE = re.compile("(?:通知|報告|报告|講話|讲话|指示|決定|决定|紀要|纪要|批示|意見|意见|的信|電報|电报|檢查|检查|發言|发言|通報|通报|指示信|"
                      "決議|决议|草案|規定|规定|請示|请示|批語|批语|公報|公报|談話|谈话|社論|社论)(?:（[^）]*）|\\([^)]*\\))?$")
PRESS = re.compile(r"chubanshe|chubanjituan|chuban jituan|shuju|shudian|yinshu|\bPress\b|Publish|Books\b|Verlag|出版|書局|书局|書店|书店|"
                   r"印書館|印书馆|\bCo\.|\bInc\b|House\b|Atheneum|Knopf|Doubleday|Harper|Norton|Macmillan|Viking|Simon|Random")
PLACES = {"Beijing", "Peking", "Hong Kong", "Taipei", "Shanghai", "Guangzhou", "New York", "London", "Moscow", "Moskva",
          "Berkeley", "Cambridge", "Chengdu", "Wuhan", "Nanjing", "Tianjin", "Xi'an", "Hanoi", "Hà Nội", "Changsha", "Jinan",
          "Hefei", "Fuzhou", "Kunming", "Guiyang", "Nanning", "Hangzhou", "Shenyang", "Harbin", "Zhengzhou", "Lanzhou",
          "Taiyuan", "Yinchuan", "Xining", "Paris", "Washington", "Washington, D.C.", "Chicago", "Boston", "Stanford",
          "Köln", "Berlin", "Bonn", "Singapore", "Tokyo", "Urumqi", "Hohhot", "Nanchang", "Shijiazhuang", "Haikou"}
ROMAN = r"[A-ZÀ-ɏḀ-ỿ\"“‘][^\s,;()]*"


def tidy(t):
    """The item with its links and lead-in words off: "[*New York Times*, Jan. 6, 1960](url), at 3" is its text."""
    t = re.sub(r"\[((?:[^\[\]]|\[[^\[\]]*\])*)\]\((?:https?:|#)[^()\s]*(?:\([^()\s]*\)[^()\s]*)*\)", r"\1", t)
    t = re.sub(r"\s*\((?:[^()]*; )?(?:cited|quoted) (?:by|in) \[\[[^()]*(?:\([^()]*\)[^()]*)*\)", "", t)
    t = re.sub(r"^(?:(?:and|also|perhaps|or|then|see|e\.g\.,?|in Hong Kong,|in China,|in Taiwan,|abroad,|in part,|the text(?:,|\b in)|"
               r"the article(?:,|\b)|the book,?|the original(?:,| in)|all in|in)\s+)+", "", t.strip())
    return t.strip().rstrip(".").strip()


def tokens(t):
    """The titles an item writes, in order: [(kind, romanized or English, characters, English gloss, start, end, depth)];
    kind I (italic), G (《》), A (〈〉), Q (quotation marks)."""
    lv, out, i = levels(t), [], 0
    while i < len(t):
        ch, a = t[i], i
        text = script = ""
        if ch == "*":
            b = t.find("*", i + 1)
            if b < 0 or not re.match(r"[^\s.,;:)*]", t[i + 1:]):
                i += 1
                continue
            kind, text, i = "I", t[i + 1:b], b + 1
        elif ch in "《〈":
            d, b = 0, i
            while b < len(t):
                d += (t[b] in "《〈") - (t[b] in "》〉")
                if d == 0:
                    break
                b += 1
            kind, script, i = ("G" if ch == "《" else "A"), t[a + 1:b], b + 1
            pre = re.split(rf"[{HAN}][,;]?\s|[;(]|\bin\s", t[:a])[-1]
            if kind == "G" and pre.endswith(" ") and "*" not in pre:
                run = pre.strip()
                while run and not is_pinyin(run):
                    run = run.partition(" ")[2]
                if run and len(letters(run)) > 5 and not run.endswith("'"):
                    text, a = run, a - 1 - len(run)
        elif ch in '"“':
            b = t.find('"' if ch == '"' else "”", i + 1)
            if b < 0:
                i += 1
                continue
            kind, text, i = "Q", t[i + 1:b].strip(" ,."), b + 1
        else:
            i += 1
            continue
        if not script:
            m = re.match(rf"[,.]?\s*(?=[{HAN}《〈「\d])", t[i:])
            if m:
                j = i + m.end()
                if t[j] in "《〈":
                    d, b = 0, j
                    while b < len(t):
                        d += (t[b] in "《〈") - (t[b] in "》〉")
                        if d == 0:
                            break
                        b += 1
                    script, i = t[j + 1:b], b + 1
                else:
                    r = re.match(rf"[\d「『“·.–-]*[{HAN}][{HAN}\d「」『』“”《》〈〉·：:，、？！——（）()–\-•]*(?:\s[{HAN}][{HAN}\d：——]+)*", t[j:])
                    if r:
                        script = r.group(0).rstrip("（(，、:：")
                        i = j + len(r.group(0).rstrip("（(，、:："))
        gloss = ""
        g = re.match(r"\s*(?:\(\"([^\"]+)\"\)|\[([^\]\[]+)\](?!\())", t[i:])
        if g:
            gloss, i = g.group(1) or g.group(2), i + g.end()
        elif script and text and not is_pinyin(text) and kind == "Q":
            gloss = text                                   # '"English" 《字》': the English is no romanization
            text = ""
        out.append((kind, text.strip(), script, gloss, a, i, lv[min(a, len(lv) - 1)]))
    return out


INSTITUTION = re.compile(r"^(?=[A-Z])[^\d'’\"]*\b(?:Committee|Institute|Commission|Council|University|Office|Center|Association|"
                         r"Conference|Foundation|Bureau|Ministry|Academy)\b[^\d'’\"]*$")
NOT_AUTHOR = re.compile(r"\d|\b(?:the|his|her|a|an|on|of the|at|for|with|as|from|words|text|edition|draft|cited|quoted|report|speech|"
                        r"interviewed|interview|record|telegram|letter|notice|directive|circular|comment|review|chart|see|vol|"
                        r"preface|foreword|editorial|column|photograph|[Rr]eport|[Ss]peech|[Ii]nterview|[Rr]ecord|[Tt]elegram|[Ll]etter|[Nn]otice|"
                        r"[Cc]omment|See|Vol|Words|Text|The)\b|['’]s [a-z]|[\"“”]")


def authors(t):
    """The names before a title: [(romanized, characters)], and whether they are its editors."""
    t = re.sub(r"^.*;\s", "", t.strip()).strip(" ,:：，")
    t = re.sub(r"\s*\bin$", "", t).strip(" ,")
    ed = bool(re.search(r"\b(?:eds?|comps?)\.?$|主編$|主编$|編$|编$", t))
    t = re.sub(r",?\s*\b(?:eds?|comps?|trans)\.?$|\s*(?:主編|主编|編|编)$", "", t).strip(" ,")
    t = re.sub(r",?\s*et al\.?$|\s+and others$|等$", "", t)
    if not t or len(t) > 160:
        return [], ed
    t = re.sub(r", (?:as told to|interviewed by) | with (?=[A-Z])", " and ", t)
    if NOT_AUTHOR.search(t) and INSTITUTION.match(t) and not re.search(r"\b(?:report|speech|record|telegram|letter|notice|directive|to)\b", t, re.I):
        han = "".join(re.findall(f"[{HAN}]+", t))
        return [(re.sub(rf"\s*[{HAN}].*$", "", t), han)], ed
    if NOT_AUTHOR.search(t):
        t = re.sub(r"^.*?,\s(?=[A-Z][\w'’.-]+(?:\s[A-Z][\w'’.-]+){0,4}(?:\s[" + HAN + r"]+)?$)", "", t)
        if NOT_AUTHOR.search(t) and not HANC.search(t):
            return [], ed
    out = []
    for p in re.split(rf",\s+(?:and\s+)?|\s+and\s+(?=[A-Z{HAN}])|\s*&\s*|、|，", t):
        p = p.strip(" ,")
        if not p or p in ("Jr.", "Sr.", "eds.", "ed."):
            continue
        han = "".join(re.findall(rf"[{HAN}·\d]+", p)) if HANC.search(p) else ""
        rom = re.sub(rf"[{HAN}·]+.*$", "", p).strip() if han else p
        if re.search(r"\d|轉引|转引", han):
            continue
        if rom and not re.match(r"[A-ZÀ-ɏḀ-ỿ]", rom):
            if not han:
                return [], ed
            rom = ""
        if len(rom.split()) > 14:
            return [], ed
        out.append((rom, han))
    return out[:8], ed


def printing(t):
    """Place, publisher and year from what follows a title: "(Zhengzhou: Henan renmin chubanshe, 1983), 115";
    ",江蘇人民出版社,1990年"."""
    place = pub = year = ""
    m = re.search(r"\(([^()]*(?:\([^()]*\)[^()]*)*)\)", t)
    seg = m.group(1).split(";")[0] if m and re.search(r"\b(?:1[89]|20)\d\d\b|chubanshe|出版社", m.group(1)) else ""
    if not seg:
        z = re.match(rf"\s*[,，]?\s*((?:[{HAN}]+[：:])?[{HAN}\d]*(?:出版社|書局|书局|書店|书店)[^,，]*)[,，]\s*(\d{{4}})年", t)
        if z:
            place, _, pub = z.group(1).rpartition("：") if "：" in z.group(1) else z.group(1).rpartition(":")
            return place, pub, z.group(2)
        y = re.search(r"(?<!at )(?<!pp\. )(?<!–)\b((?:1[89]|20)\d\d)(?:\b(?!–)|年)", t)
        return "", "", y.group(1) if y else ""
    ys = re.findall(r"\b((?:1[89]|20)\d\d)\b", seg)
    year = ys[-1] if ys else ""
    if re.match(r"^[^:,]{2,40}: ", seg):
        place, seg = seg.split(": ", 1)
    for p in [x.strip() for x in seg.split(",")]:
        if p in PLACES and not place:
            place = p
        elif PRESS.search(p) and not pub:
            pub = re.sub(r"\s*(?:1[89]|20)\d\d.*$", "", p)
    return place, pub, year


def blank(**kw):
    w = {"kind": "", "authors": [], "ed": False, "pinyin": "", "script": "", "english": "", "title": "", "journal": "",
         "jscript": "", "issue": "", "place": "", "publisher": "", "year": "", "in": "", "text": "", "card": ""}
    w.update(kw)
    return w


def named(tok):
    """(pinyin, title in another Latin-letter language, characters, English gloss) of a title token."""
    _, text, script, gloss, *_ = tok
    if script or is_pinyin(text):
        return text, "", script, gloss
    return "", text, "", gloss


def periodical(tok, after):
    """What a title token is as a container: "news", "newsmag", "mag", "internal", "broadcast", or "" (a book)."""
    name = tok[1] or tok[2]
    key = fold(name).strip()
    bare = re.sub(r"^the ", "", key)
    if re.search(r"(?:[a-z] bao|[報报])$", name) or re.search(r"[報报]$", tok[2]):
        return "news" if not INTERNAL.search(name) else "internal"
    paper = NEWS.search(name) and not re.search(r"Magazine$", name) or key in NEWS_NAMES or bare in NEWS_NAMES
    if tok[0] == "I" and not paper and len(name.split()) < 7 and (re.match(r"\s*\d+ \((?:[A-Z][a-z]+\.? (?:\d+, )?)?\d{4}\)", after) or not tok[2] and re.match(
            r",? (?:Jan|Feb|Mar|Apr|May|June?|July?|Aug|Sept?|Oct|Nov|Dec|Spring|Summer|Fall|Autumn|Winter)[a-z]*\.? \d{4}\b", after)):
        return "mag"
    if INTERNAL.search(name) or (tok[2] and INTERNAL.search(tok[2])):
        return "internal"
    if BROADCAST.match(name):
        return "broadcast"
    if key in NEWSMAG or bare in NEWSMAG:
        return "newsmag"
    if key in MAGS or bare in MAGS:
        return "mag"
    if key in BOOKISH_NEWS or key.startswith("current digest"):
        return "news" if key.startswith("current") else ""
    if re.search(r"(?:ribao|wanbao|kuaibao|zhanbao|日報|日报|晚報|晚报)$", name):
        return "news"
    if paper and re.match(r",? (?:Jan|Feb|Mar|Apr|May|June?|July?|Aug|Sept?|Oct|Nov|Dec)[a-z]*\.? \d{4}\b", after):
        return "news"
    dated = re.match(r"\s*,?\s*(?:\[)?(?:Jan|Feb|Mar|Apr|May|June?|July?|Aug|Sept?|Oct|Nov|Dec)[a-z]*\.? \d{1,2}\b|\s*,?\s*\d{4}年\d+月\d+日", after)
    if key in NEWS_NAMES or bare in NEWS_NAMES or (NEWS.search(name) or NEWS.search(tok[2] or "-")) and (dated or not re.match(r"\s*(?:,[^,]*)?\(", after)):
        return "news"
    if MAG_SIGN.search(name) or MAG_SIGN.search(tok[2] or "-"):
        return "mag"
    if re.match(r"\s*,?\s*(?:\d{4},? )?(?:[Nn]os?\. ?\d|vol\. \d+, no|\d+:\d+|\d+, nos?\. \d|\d{4}年第|第\d+期)", after):
        return "mag"
    if dated:
        return "news"
    return ""


def issue(after):
    m = re.match(r"\s*,?\s*(.*)$", after)
    s = re.sub(r"\s*\((?:marking|no year|Yang|speech)[^)]*\)", "", m.group(1)).strip()
    s = re.split(r"\s*(?:\band )?\[\[", s)[0]
    s = re.split(r"[,:]?\s(?:at|pp?\.)\s?\d|, (?!(?:19|20)\d\d\b)\d+(?:–\d+)?(?:, \d+(?:–\d+)?)*$|(?<=\)), ?\d|(?<=\)): ?\d|, for ", s)[0]
    return s[:60].strip(" ,")


def record(t):
    """The kind of an item that prints no work's title."""
    if re.match(r"(?:the )?FRUS\b|.*\bFRUS[ ,]", t):
        return "FRUS document"
    if INTERVIEW.search(t):
        return "interview"
    if TAPE.search(t):
        return "telephone recording or intercept"
    if GOVT.search(t):
        return "Congress, court or government document"
    if SERIAL.search(t):
        return "press-translation item"
    if WIRE.search(t):
        return "telegram or letter"
    if ONLINE.search(t):
        return "online post"
    if ARCHIVE.search(t):
        return "archive file"
    if RECORD.search(t):
        return "speech, memorandum or other record"
    return ""


def read(item):
    """(kind, [works]) of one cited item: a kind that is no work gives none; a work's kind is "work"; "?" gives the
    item, unread, for the list."""
    t = tidy(item)
    if not t or len(t) < 4:
        return "other", []
    toks = [k for k in tokens(t) if k[6] == 0]
    card = re.search(r"\[\[(w\.[^\]|]+)", t)
    heads = [k for k in toks if k[0] in "IG"]
    arts = [k for k in toks if k[0] in "AQ"]
    if card:
        piece = next((k for k in toks if k[5] <= card.start()), None)
        named_piece = piece and (piece[0] in "AQG") and (piece[2] or re.search(r"^[A-Z]", piece[1] or "")) \
            and not RECORD.search(t[:piece[4]]) and not WIRE.search(t[:piece[4]]) and not INTERVIEW.search(t[:piece[4]]) \
            and not DOCTITLE.search(piece[2] or "-")
        if not named_piece:
            return "carded", []
        au, ed = authors(t[:piece[4]])
        if not au:
            return "carded", []
        cid = card.group(1)
        p, ti, s, g = named(piece)
        per = CARD_KIND.get(cid) == "periodical"
        if per and (NEWS.search(CARD_TITLE.get(cid, "")) or fold(CARD_TITLE.get(cid, "")) in NEWS_NAMES | NEWSMAG):
            return "newspaper or magazine item", []
        tail = re.sub(r"^\]\]", "", t[card.end():])
        return "work", [blank(kind="article" if per else "chapter", authors=au, ed=ed, pinyin=p, title=ti, script=s,
                              english=g, year=(re.search(r"\b(?:19|20)\d\d\b", tail) or [""])[0] if per else "",
                              issue=issue(tail) if per else "", text=t, **{"in": cid})]
    if re.search(r"\bFRUS\b", t):
        return "FRUS document", []
    if GOVT.search(t):
        return "Congress, court or government document", []
    m = re.search(r"\b(?:CQ|Congressional Quarterly) Almanac\b(.*)", t)
    if m:
        y = re.search(r"\b19\d\d\b", m.group(1)) or re.search(r"\b19\d\d\b", t)
        return "work", [blank(kind="book", title="CQ Almanac", year=y.group(0) if y else "", text=t)]
    for pat, name, cid in ALIAS:
        if pat.search(t):
            return "work", [blank(kind="book", title=name, text=t, card=cid)]
    if not toks:
        inner = [k for k in tokens(t) if k[0] == "I"]              # "1999 (Luo Diandian, *Hongse jiazu dang'an*, 166)"
        if inner and not record(t):
            m = re.search(r"\(([^()]*\*[^()]*(?:\([^()]*\)[^()]*)*)\)", t)
            if m:
                return read(m.group(1))
        return untitled(t)
    if re.search(r"\b(?:dissertation|M\.A\. thesis|master's thesis)\b|博士論文|碩士論文", t) and toks[0][0] in "QAIG":
        w = blank_piece(t, toks[0], "thesis")
        return "work", [w]
    if re.match(r"Quarterly Chronicle", toks[0][1]):
        return "newspaper or magazine item", []
    if not heads:                                                  # a piece with no container named
        k = arts[0]
        kind = record(re.sub(r'"[^"]*"|〈[^〉]*〉', "", t))
        tail = t[k[5]:]
        v = re.match(r"\s*,?\s*(\d+) ([A-Z][A-Za-z.'’ &]+?) (\d+)(?:, \d+)? \((?:\w+\.? )?(\d{4})\)", tail)
        if v:                                                      # '"Title," 40 Foreign Aff. 553 (1962)'
            w = blank_piece(t, k, "article")
            w["journal"], w["issue"], w["year"] = v.group(2), f"{v.group(1)}:{v.group(3)}", v.group(4)
            return "work", [w]
        j = re.match(r"\s*,?\s*(?:in )?(?:the )?([A-Z][^\d,()\"]{2,50}?),? (?=\(?\d{1,4}\b|[Nn]os?\.|[Vv]ol\.|(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s|(?:Spring|Summer|Fall|Autumn|Winter)\b)", tail)
        if j and not kind.startswith(("Congress", "press")):
            per = periodical(("I", j.group(1), "", "", 0, 0, 0), tail[j.end(1):])
            if per in ("news", "internal", "newsmag"):
                return ("newspaper or magazine item" if per != "internal" else "internal bulletin"), []
            if per == "mag" and authors(t[:k[4]])[0]:
                w = blank_piece(t, k, "article")
                w["journal"], w["issue"] = j.group(1), issue(tail[j.end(1):])
                return "work", [w]
        if ONLINE.search(t) and (k[2] or k[1]):
            kind = "online post"
        if kind == "online post":
            return kind, [blank_piece(t, k, "online post")]
        if kind:
            return kind, []
        if k[0] == "Q" and not k[2]:
            if DATED.search(tail) or DOCNAME.match(k[1]):
                return "speech, memorandum or other record", []
            au, _ = authors(t[:k[4]])
            plain_u = untitled(re.sub(r'"', "", t))
            if plain_u[0] == "work":
                return "?", [blank_piece(t, k, "?")]
            return ("?", [blank_piece(t, k, "?")]) if au and len(k[1].split()) > 2 else ("speech, memorandum or other record", [])
        if DOCTITLE.search(k[2]) or RECORD.search(t[:k[4]]) or DATED.search(tail):
            return "speech, memorandum or other record", []
        return "?", [blank_piece(t, k, "?")]
    out, first = [], toks[0]
    for n, k in enumerate(heads):
        after = t[k[5]:(heads[n + 1][4] if n + 1 < len(heads) else len(t))]
        prev = toks[toks.index(k) - 1] if toks.index(k) else None
        per = periodical(k, after)
        if per in ("news", "internal", "broadcast"):
            if out:
                continue
            return {"news": "newspaper or magazine item", "internal": "internal bulletin",
                    "broadcast": "broadcast"}[per], []
        if per:
            piece = prev if prev and prev is not None and prev not in heads or (prev and prev[0] == "G") else None
            lead = t[:piece[4]] if piece else t[:k[4]]
            au, ed = authors(lead)
            if piece is None and not (au and per == "mag" and len(lead) < 60) or per == "newsmag" and not au:
                if out:
                    continue
                return "newspaper or magazine item", []
            p, ti, s, g = named(piece) if piece else ("", "", "", "")
            if s and DOCTITLE.search(s) and not au:
                return "speech, memorandum or other record", []
            y = re.search(r"(?:19|20)\d\d", after)
            jp, jt, js, _ = named(k)
            out = [w for w in out if w["text"] != t or w["kind"] != "book"]
            out.append(blank(kind="article", authors=au, ed=ed, pinyin=p, title=ti, script=s, english=g,
                             journal=jp or jt, jscript=js, issue=issue(after), year=y.group(0) if y else "", text=t))
            continue
        # a book or a collection
        if k[0] == "G" and n + 1 < len(heads) and re.match(r"\s*(?:\([^)]*\))?\s*[,，]?\s*(?:all )?(?:in\s)?", after) \
                and (periodical(heads[n + 1], t[heads[n + 1][5]:]) or re.search(r"\bin\b[^,]*,?[^,]*$", after)):
            nxt = heads[n + 1]
            if periodical(nxt, t[nxt[5]:]) or re.search(r"\bin\b", after):
                if not periodical(nxt, t[nxt[5]:]):
                    out.append(blank_piece(t, k, "chapter", nxt))
                continue
        p, ti, s, g = named(k)
        lead = t[:k[4]]
        piece = prev if prev and prev[0] in "AQ" and re.search(r"\bin\b|^\s*,", t[prev[5]:k[4]]) else None
        if piece and re.search(r"\bin\b", t[piece[5]:k[4]]) or piece and k[0] in "IG" and (piece[2] or piece[1][:1].isupper()):
            lead = t[piece[5]:k[4]]
            au0, _ = authors(t[:piece[4]])
            if (au0 or piece[2]) and not DOCTITLE.search(piece[2] or "-") and not RECORD.search(t[:piece[4]]):
                out.append(blank_piece(t, piece, "chapter", k))
            lead = re.sub(r"^\s*(?:\([^)]*\))?\s*,?\s*(?:trans\.[^,]*,)?\s*(?:printed |reprinted |translated )?(?:in\b)?", "", lead)
        elif re.search(r"\bin\s+[^,]*(?:,? eds?\.,?)?\s*$|\bin\s+[A-Z].{0,120}$", lead):
            lead = re.sub(r"^.*\bin\s+", "", lead)
        elif n:
            lead = re.sub(r"^.*(?:;|\band\b|\))\s*", "", t[heads[n - 1][5]:k[4]])
        place, pub, year = printing(after)
        au, ed = authors(lead)
        if k[0] == "G" and not k[1] and not pub and not au and len(re.findall(r"\b[a-z]{3,}\b", lead)) > 2:
            return "speech, memorandum or other record", []        # a description, then the paper's own heading
        desc = t[:k[4]]
        if INTERVIEW.search(k[1]):
            return "interview", []
        if re.search(r"\bdocumentary\b|\btelevision\b|\bfilm\b", after):
            return "broadcast", []
        if re.search(r"manuscript|手稿|原件", after) or re.match(r"Nghị quyết|Chỉ thị", k[1]) or DOCTITLE.search(s or "-") and DATED.search(after) and not pub:
            return "speech, memorandum or other record", []
        if not pub and k[0] == "G" and not k[1] and (DOCTITLE.search(s) or re.search(r"manuscript|手稿", after)
                                                    or RECORD.search(desc) or WIRE.search(desc)):
            if DOCTITLE.search(s) or not year or RECORD.search(desc):
                return "speech, memorandum or other record", []
        if not pub and DOCTITLE.search(s or "-") and re.search(r"\b[A-Z][a-z]+\. \d", after):
            return "speech, memorandum or other record", []
        if ONLINE.search(after) and not pub:
            return "online post", [blank_piece(t, k, "online post")]
        if len(letters(p + ti)) + len(s) < 3 or re.match(r"(?:Jan|Feb|Mar|Apr|May|June?|July?|Aug|Sept?|Oct|Nov|Dec)[a-z]*\.? \d{4}$", ti):
            continue
        out.append(blank(kind="book", authors=au, ed=ed, pinyin=p, title=ti, script=s, english=g, place=place,
                         publisher=pub, year=year, text=t))
    if not out:
        return record(t) or "speech, memorandum or other record", []
    return "work", out


def blank_piece(t, k, kind, container=None):
    p, ti, s, g = named(k)
    au, ed = authors(t[:k[4]])
    after = t[k[5]:]
    y = re.search(r"\b(?:19|20)\d\d\b", after)
    w = blank(kind=kind, authors=au, ed=ed, pinyin=p, title=ti, script=s, english=g, year=y.group(0) if y else "", text=t)
    if container:
        cp, ct, cs, _ = named(container)
        w["journal"], w["jscript"] = cp or ct, cs
    return w


DATED = re.compile(r"\b(?:Jan|Feb|Mar|Apr|May|June?|July?|Aug|Sept?|Oct|Nov|Dec)[a-z]*\.? \d{1,2}\b")
DOCNAME = re.compile(r"(?:Report|Opinions?|Instructions?|Notice|Minutes|Summary|Some opinions|Proposal|Directive|Letter|Guanyu .*(?:baogao|huibao|"
                     r"qingkuang|tongzhi|yijian))\b")
BOOK_PLAIN = re.compile(rf"^(?P<au>{ROMAN}(?:[ ,]+(?:{ROMAN}|and|&|et|al\.|eds?\.,?|de|van|von))*?), (?P<ti>[A-Z\"'][^()]{{6,160}}?),? "
                        r"\((?P<pa>[^()]*\b(?:1[89]|20)\d\d)\)(?P<rest>.*)$")
SHORT = re.compile(r"^(?P<au>[A-Z][\w'’-]+(?: [A-Z][\w'’-]+)?(?: (?:and|&) [A-Z][\w'’-]+)?(?:, eds?\.)?), (?P<ti>(?:[A-Z][\w'’:-]*|of|the|and|in|to|a|for|on)(?: (?:[A-Z][\w'’:-]*|of|the|and|in|to|a|for|on)){0,7}),?"
                   r"(?: [IVX]+,)? (?:pp?\.? ?)?\d{1,4}(?:[–-]\d+)?(?:, \d+(?:[–-]\d+)?)*(?: ?ff?\.?)?(?: n+\.? ?\d+\S*)?$")
PIN_PLAIN = re.compile(r"^(?:(?P<au>[^,()]+), )?(?P<pi>[A-Z][a-zü'’ A-Z-]+?)(?: \((?P<en>[A-Z][^()]+)\))?(?P<rest>,? \d.*|,? pp?\..*|,? \(.*|)$")


def untitled(t):
    """An item with no title marked: a work where it has a book's shape, else a record, else "?" or nothing."""
    kind = record(t)
    m = re.match(r"([A-Z][\w '’&.-]{3,40}?)(?: \([^()]*\)){0,2},? (?:[Nn]os?\. ?\d|(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.? |\d{4})", t)
    if m:
        per = periodical(("I", m.group(1), "", "", 0, 0, 0), t[m.end(1):])
        if per and (per != "news" or NEWS.search(m.group(1)) or fold(m.group(1)) in NEWS_NAMES) and \
                (per != "mag" or fold(m.group(1)) in MAGS):
            return ("internal bulletin" if per == "internal" else "newspaper or magazine item"), []
    m = BOOK_PLAIN.match(t)
    if m and not re.search(r"\b(?:19|20)\d\d\b", re.sub(r"^.*? ", "", m.group("ti").split(":")[0])[:-5]) and kind in ("", "speech, memorandum or other record", "archive file") \
            and not NOT_AUTHOR.search(m.group("au")) and (not kind or not ARCHIVE.search(m.group("rest"))) \
            and not re.search(r"\b(?:Jan|Feb|Mar|Apr|May|June|July|Aug|Sept|Oct|Nov|Dec)\w*\.? \d", m.group("pa")):
        au, ed = authors(m.group("au"))
        place, pub, year = printing("(" + m.group("pa") + ")")
        ti = m.group("ti").strip(' "')
        pin = is_pinyin(ti)
        return "work", [blank(kind="book", authors=au, ed=ed, title="" if pin else ti, pinyin=ti if pin else "", place=place,
                              publisher=pub, year=year, text=t)]
    m = SHORT.match(t)
    if m and kind in ("", "speech, memorandum or other record") and not re.match(r"(?:the|a) ", m.group("ti")):
        pin = is_pinyin(m.group("ti"))
        return "?", [blank(kind="?", authors=authors(m.group("au"))[0], title="" if pin else m.group("ti"),
                           pinyin=m.group("ti") if pin else "", text=t)]
    m = PIN_PLAIN.match(t)
    if m and is_pinyin(m.group("pi")) and len(m.group("pi").split()) > 2 and kind in ("", "speech, memorandum or other record"):
        _, pub, year = printing(m.group("rest"))
        return ("work" if pub or year and m.group("en") else "?"), \
            [blank(kind="book" if pub or year and m.group("en") else "?", authors=authors(m.group("au") or "")[0],
                   pinyin=m.group("pi"), english=m.group("en") or "", publisher=pub, year=year, text=t)]
    return kind or "other", []


CARD_KIND, CARD_TITLE = {}, {}


# ------------------------------------------------------------------------------------------- one work, one row

def main_title(t):
    return re.split(r"\s*(?:[:：]|——|—|──|\s-\s)\s*", t.strip("《》「」 "), maxsplit=1)[0]


STOP = {"the", "a", "an", "of", "and", "in", "to", "for", "on", "de", "la", "le", "les", "der", "die", "das"}


def words(t):
    return [w for w in re.findall(r"[a-z0-9]+", fold(t).replace("'", "")) if w not in STOP]


YEARBOOK = r"年鑑|年鉴|nianjian|Almanac|Yearbook|Statistical Abstract"
CJK_RUN = re.compile(f"[{HAN}·]+")


def keys(w):
    """What two rows are compared by."""
    sc = w["script"]
    w["_s"], w["_sm"] = simplify(sc), simplify(main_title(sc))
    w["_p"], w["_pm"] = letters(w["pinyin"]), letters(main_title(w["pinyin"]))
    w["_t"], w["_tm"] = words(w["title"]), words(main_title(w["title"]))
    w["_a"] = [(simplify(h), letters(r), fold(catalogue.surname(r.replace(",", " "))) if r else "") for r, h in w["authors"]]
    w["_g"] = {"article": "a", "chapter": "a", "book": "b", "thesis": "b"}.get(w["kind"], "")
    y = re.search(YEARBOOK, w["script"] + w["pinyin"] + w["title"])
    w["_y"] = w["year"] if y else ""
    return w


def same_person(a, b):
    if a[0] and b[0]:
        return a[0] == b[0]
    if a[0] or b[0]:
        h, r = (a, b) if a[0] else (b, a)
        return bool(h[1]) and (h[1] == r[1] or h[2] == r[2]) or bool(r[1]) and reads_as(r[1], h[0])
    return a[1] == b[1] or bool(a[2]) and a[2] == b[2]


def compatible(a, b, need=False):
    """Whether two rows may have one author: where both name one, one in common; `need`: both must name it."""
    if not a["_a"] or not b["_a"]:
        return not need
    return any(same_person(x, y) for x in a["_a"] for y in b["_a"])


def run_in(short, long):
    return any(long[i:i + len(short)] == short for i in range(len(long) - len(short) + 1))


def same_title(a, b):
    if a["_s"] and b["_s"]:
        x, y = sorted((a["_s"], b["_s"]), key=len)
        if x == y or len(x) >= 5 and y.startswith(x):
            return True
        return a["_sm"] == b["_sm"] and len(a["_sm"]) >= 4 and compatible(a, b, True)
    if a["_p"] and b["_p"]:
        x, y = sorted((a["_p"], b["_p"]), key=len)
        if x == y or len(x) >= 12 and y.startswith(x):
            return True
        return a["_pm"] == b["_pm"] and len(a["_pm"]) >= 8 and compatible(a, b, True)
    for x, y in ((a, b), (b, a)):
        if x["_p"] and y["_s"] and not y["_p"]:
            return reads_as(x["_p"], y["_s"]) or len(x["_pm"]) > 7 and reads_as(x["_pm"], y["_sm"])
    if a["_t"] and b["_t"]:
        x, y = sorted((a["_t"], b["_t"]), key=len)
        if x == y:
            return len(x) > 2 or bool(a["year"]) and a["year"] == b["year"] or len("".join(x)) > 11 or compatible(a, b, True)
        if len(x) > 3 and y[:len(x)] == x:
            return True
        if compatible(a, b, True):
            return a["_tm"] == b["_tm"] or run_in(x, y) and (len(x) > 1 or len(x[0]) > 4)
        return False
    return False


def same(a, b):
    if a["_g"] and b["_g"] and a["_g"] != b["_g"] or a["_y"] != b["_y"]:
        return False
    if not compatible(a, b):
        return False
    bare = [not (w["_s"] or w["_p"] or w["_t"]) for w in (a, b)]
    if any(bare):                              # an article cited with no title: the author, journal and year
        return all(bare) and compatible(a, b, True) and letters(a["journal"]) == letters(b["journal"]) and a["year"] == b["year"]
    return same_title(a, b)


def gather(found):
    """[(entry, work, citing works)] -> [[(entry, work, citing works), ...]], a list a work."""
    forms = {}
    for row in found:                          # the cites written alike first
        w = keys(row[1])
        k = (w["_g"], w["kind"] == "online post", w["_s"], w["_p"], tuple(w["_t"]), tuple(w["_a"]), w["_y"], w["in"],
             (letters(w["journal"]), w["year"]) if not (w["_s"] or w["_p"] or w["_t"]) else "")
        forms.setdefault(k, []).append(row)
    ks = list(forms)
    up = list(range(len(ks)))

    def root(i):
        while up[i] != i:
            up[i] = up[up[i]]
            i = up[i]
        return i
    ws = [forms[k][0][1] for k in ks]
    for i in range(len(ws)):
        for j in range(i):
            if root(i) != root(j) and same(ws[i], ws[j]):
                up[root(i)] = root(j)
    out = collections.defaultdict(list)
    for i, k in enumerate(ks):
        out[root(i)] += forms[k]
    return list(out.values())


def commonest(vals):
    c = collections.Counter(v for v in vals if v)
    return max(c, key=lambda v: (c[v], len(v))) if c else ""


def merged(rows):
    """One work's parts from all its cites."""
    ws = [r[1] for r in rows]
    w = {k: commonest(x[k] for x in ws) for k in ("pinyin", "script", "english", "title", "journal", "jscript", "issue",
                                                 "place", "publisher", "in", "card")}
    order = {"book": 0, "article": 1, "chapter": 2, "thesis": 3, "online post": 4, "?": 5}
    w["kind"] = min((x["kind"] for x in ws), key=lambda k: order[k])
    w["year"] = "; ".join(sorted({x["year"] for x in ws if x["year"]}))
    best = max(ws, key=lambda x: (sum(bool(r) + bool(h) for r, h in x["authors"]), sum(len(r) for r, h in x["authors"])))
    w["authors"], w["ed"] = best["authors"], best["ed"]
    w["language"] = language(w["pinyin"] or w["title"] or w["journal"], w["script"])
    if w["language"] == "English" and language(w["journal"], "") == "Vietnamese" and not re.search(
            r"\b(?:the|of|and|in|to|is|must|we|our|on|for)\b", w["title"], re.I):
        w["language"] = "Vietnamese"
    if w["title"] and not (w["script"] or w["pinyin"]) and w["language"] == "English" and (
            is_pinyin(w["journal"]) or HANC.search(w["jscript"]) or not w["journal"] and not w["in"] and any(h for _, h in w["authors"])):
        w["language"], w["english"], w["title"] = "Chinese", w["english"] or w["title"], ""      # the note's own English
    entries = sorted({r[0] for r in rows})
    w["cites"], w["entries"] = len(rows), entries
    w["citing"] = [k for k, _ in collections.Counter(c for r in rows for c in r[2]).most_common()]
    w["text"] = max((x["text"] for x in ws), key=len)
    return w


def lacks(w):
    out = []
    if not (w["pinyin"] or w["script"] or w["title"] or w["english"]):
        out.append("title")
    elif w["language"] in ("Chinese", "Japanese"):
        out += [n for n, k in (("pinyin", "pinyin"), ("characters", "script"), ("English", "english")) if not w[k]]
    elif w["language"] != "English" and not w["english"]:
        out.append("English")
    if not w["year"]:
        out.append("year")
    if w["kind"] in ("article", "?") and not w["journal"] and not w["jscript"] and not w["in"]:
        out.append("journal" if w["kind"] == "article" else "kind")
    if not w["authors"]:
        out.append("author?" if w["kind"] == "book" else "author")
    return out


# ------------------------------------------------------------------------------------------- the cards

def card_rows():
    cat = catalogue.Catalogue(REPO)
    out = []
    for cid in cat.cards:
        f, card = cat.fields(cid) or {}, cat.cards[cid]
        t = str(f.get("title") or "")
        CARD_KIND[cid], CARD_TITLE[cid] = card.get("kind") or "", t
        names = []
        for a in list(f.get("author") or []) + list(f.get("editor") or []):
            han = "".join(re.findall(f"[{HAN}]+", a))
            names.append((re.sub(f"[{HAN}].*$", "", a).strip(), han))
        pin = is_pinyin(t)
        w = blank(kind={"article": "article", "chapter": "chapter"}.get(card.get("kind"), ""), authors=names,
                  pinyin=t if pin else "", title="" if pin else t, script=str(card.get("script") or ""),
                  year=str(f.get("year") or ""))
        out.append((cid, card.get("kind"), keys(w)))
    return out


def card_for(w, cards):
    probe, maybe = keys(dict(w)), ""
    for cid, kind, c in cards:
        if kind in ("periodical", "film"):
            continue
        if c["_g"] and probe["_g"] and c["_g"] != probe["_g"]:
            continue
        if not (probe["_s"] or probe["_p"] or probe["_t"]) or probe["_y"] and probe["_y"] != c["year"]:
            continue
        if probe["_g"] == "a" and not c["_g"] and len(probe["_s"] or probe["_p"] or probe["_t"]) < 4:
            continue
        if same_title(probe, c):
            if compatible(probe, c):
                return cid
            full = (probe["_s"] and probe["_s"] == c["_s"]) or (probe["_p"] and len(probe["_p"]) > 7 and
                                                             (c["_p"].startswith(probe["_p"]) or probe["_p"].startswith(c["_p"] or "-")))
            maybe = maybe or (cid + "?" if full else "")
        elif len(probe["_tm"]) > 1 and probe["_tm"] == c["_tm"] and (not probe["_a"] or probe["year"] and probe["year"] == c["year"]):
            maybe = maybe or cid + "?"
        elif probe["_p"] and len(probe["_pm"]) > 9 and probe["_pm"] == c["_pm"] and probe["year"] == c["year"]:
            maybe = maybe or cid + "?"
    return maybe


# ------------------------------------------------------------------------------------------- the run

def survey(root=REPO):
    """(works merged, a count of cites by kind, a count of the different items by kind)."""
    cards = card_rows()
    found, tally, distinct = [], collections.Counter(), collections.defaultdict(set)
    memo = {}
    for path in sorted(glob.glob(os.path.join(root, "lists", "cal", "*.yaml"))):
        for e in (yaml.load(open(path, encoding="utf-8"), LOADER) or {}).get("entries") or []:
            for eid, text in strings(e, e.get("id")):
                if "cited" not in text and "quoted" not in text:
                    continue
                for item, by in cites(text):
                    if item not in memo:
                        memo[item] = read(item)
                    kind, ws = memo[item]
                    tally[kind] += 1
                    distinct[kind].add(re.sub(r"\W+", " ", tidy(item)))
                    for w in ws:
                        found.append((eid, dict(w), by))
    rows = [merged(g) for g in gather(found)]
    for w in rows:
        w["card"] = w["card"] or card_for(w, cards)
        w["lacks"] = lacks(w)
    rows.sort(key=lambda w: (-w["cites"], w["kind"], fold(w["pinyin"] or w["title"] or w["script"])))
    return rows, tally, {k: len(v) for k, v in distinct.items()}


WORK = ("book", "article", "chapter", "thesis")
COLUMNS = ("kind", "cites", "language", "author", "author_characters", "pinyin", "characters", "title", "english", "journal",
           "journal_characters", "issue", "in", "place", "publisher", "year", "lacks", "card", "citing_works", "entries", "as_cited")


def table(rows):
    buf = io.StringIO()
    out = csv.writer(buf, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, quotechar=None, escapechar=None)
    out.writerow(COLUMNS)
    clean = lambda s: re.sub(r"[\t\n]+", " ", str(s))  # noqa: E731
    for w in rows:
        out.writerow([clean(x) for x in (
            w["kind"], w["cites"], w["language"], "; ".join(r for r, h in w["authors"] if r) + (" (ed.)" if w["ed"] and w["authors"] else ""),
            "; ".join(h for r, h in w["authors"] if h), w["pinyin"], w["script"], w["title"], w["english"], w["journal"],
            w["jscript"], w["issue"], w["in"], w["place"], w["publisher"], w["year"], ", ".join(w["lacks"]), w["card"],
            " ".join(c.replace(" ", "_") for c in w["citing"]), " ".join(w["entries"]), w["text"][:300])])
    return buf.getvalue()


def show(w):
    a = "; ".join(f"{r} {h}".strip() for r, h in w["authors"])
    j = f" | in {w['journal']} {w['jscript']} {w['issue']} {w['in']}" if w["journal"] or w["in"] else ""
    return (f"{w['kind']} x{w['cites']} {w['language']} | {a}{' (ed.)' if w['ed'] else ''} | {w['pinyin']} {w['script']} {w['title']} [{w['english']}]{j}"
            f" | {w['place']}: {w['publisher']}, {w['year']} | lacks {', '.join(w['lacks'])} | {w['card']}\n      {w['text'][:260]}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--sample", type=int, default=0)
    ap.add_argument("--seed", type=int, default=1968)
    a = ap.parse_args(argv)
    rows, tally, distinct = survey()
    print("cites by kind (each item as written once in brackets):")
    for k, n in tally.most_common():
        print(f"  {k}: {n} ({distinct[k]})")
    works = [w for w in rows if w["kind"] in WORK]
    fresh = [w for w in works if not w["card"]]
    print(f"works: {len(works)}, {len(works) - len(fresh)} seeming to have a card, {len(fresh)} without")
    for name, sel in (("all", works), ("without a card", fresh)):
        print(name, dict(collections.Counter(w["kind"] for w in sel)), dict(collections.Counter(w["language"] for w in sel)))
    for lang, ws in [("all", fresh)] + [(x, [w for w in fresh if w["language"] == x]) for x in sorted({w["language"] for w in fresh})]:
        full = [w for w in ws if not [x for x in w["lacks"] if x != "author?"]]
        print(f"without a card, {lang}: {len(ws)}, every part in {len(full)}; lacking:",
              dict(collections.Counter(x for w in ws for x in w["lacks"]).most_common()))
    books = [w for w in fresh if w["kind"] == "book"]
    print(f"of {len(books)} books without a card: place in {sum(bool(w['place']) for w in books)}, "
          f"publisher in {sum(bool(w['publisher']) for w in books)}")
    print("cites of works without a card:", sum(w["cites"] for w in fresh), "in", len({e for w in fresh for e in w["entries"]}), "entries")
    print("the most cited without a card:")
    for w in fresh[:20]:
        print("  ", show(w).split("\n")[0])
    print("other rows:", dict(collections.Counter(w["kind"] for w in rows if w not in works)))
    if a.sample:
        import random
        for w in random.Random(a.seed).sample(rows, min(a.sample, len(rows))):
            print("-", show(w))
    if a.write:
        path = os.path.join(REPO, "notes", "works", "second-hand-works.tsv")
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(table(rows))


if __name__ == "__main__":
    main()
