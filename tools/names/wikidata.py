"""Names in characters matched to their Latin forms through Wikidata: for the Check notes that ask for a name's Latin
form, its romanization, reading or given names. The owner, Dec. 19, 2026 (rules/owner-words/2026-12.md, about 4:20
p.m.): Wikipedia and its sister projects may be used for matching CJK names to their Latin forms, and for nothing
else; about 4:35 p.m.: each Latin form so matched names its authority (the Wikidata item), to be replaced when a
better one is found (C14). It reads and writes one file; it changes no entry and no register row.

    python3 -I tools/names/wikidata.py [--cache DIR] [--pause SECONDS] [--limit N] [--dry]

    --cache DIR     keep each query's raw answer in DIR (a directory of the scratchpad, never the repository) and read
                    it back on a second run, so that a run cut short need not ask again
    --pause S       the seconds between two queries (default 1); a 429 answer's Retry-After raises it for the rest
                    of the run
    --limit N       the first N names only (a trial)
    --dry           no network: print the names and their forms, write nothing

What is read: notes/names/check-notes-names.tsv (a row an entry: its id, the Check, the characters the entry writes,
its name tags); the calendar's entries (lists/cal/, through store.Series), for the Latin form written beside the
characters; sources/unihan-readings.tsv, its traditional column; sources/name-table.tsv (key and characters of the
persons with a name entry); sources/polities.yaml (the threads' polities, the organizations); sources/people.yaml (the
register's chars and polity). What is asked, with the User-Agent "bib-names/0.1" and a pause between two requests:
the Wikidata Query Service, https://query.wikidata.org/sparql (POST; 50 names or 50 items a query); the Chinese and
the Japanese Wikipedia's API, https://zh.wikipedia.org/w/api.php and https://ja.wikipedia.org/w/api.php (50 titles a
request).

Writes notes/names/wikidata-matches.tsv: one row a hit, tab-separated: the characters; the form the entries now write
beside them; the entry ids; the Check(s); the status; the Wikidata item (Q-id); its English label; its Japanese label;
born; died; its English description; how it was found (label, alias, zhwiki title, zhwiki redirect, jawiki title,
jawiki redirect; several joined by ", "); its citizenship (P27, the English labels); what the citizenship was compared
with. A name with no hit has one row, its hit fields blank.

STYLE
 1. The Checks taken: those whose text asks for a name's Latin form or spelling, its romanization, its reading (the
    Korean, Mandarin, Japanese or Sino-Vietnamese reading, or "the reading(s) of" a name), its given, first or full
    name or surname, its Pinyin, its transliteration, its Latin letters, or says the Latin form is back-converted
    (ASKS). "Reading" in any other sense (a reading of a letter, of a document) is not taken.
 2. The names of a Check: the runs of characters in the Check's own text (CJK runs, joined by the dots and dashes of
    a transliterated name), titles in 〈〉 and 《》 and links in [[ ]] left out. Where the Check's text holds none, the
    names are the tokens of the `characters` column, its titles left out, and of them only those the entry writes
    with a quoted or italic Latin form before them (a form not yet settled) or with none; a token the entry writes
    after a plain Latin form (Zhu De 朱德, Peking 北京) is left out, and so is a token that is the characters of a
    person the entry tags (sources/name-table.tsv): those have their Latin form already.
 3. A token is a name when it is 2 to 6 characters, or to 24 when it holds a dot or dash (these not counted), holds
    nothing but CJK characters, dots and dashes, is no time word (今天, 上午 ...), no date (十月二十九日) and no
    phrase of the text (NOT_NAME: 在..., 据报道, ...讲话..., ...宴会...), and does not end, at 3 characters or more,
    in a character of a paper, a body or a place (报 社 党 部 会 团 院 局 厅 处 县 省 市 委 所 馆 校; 消息). A trailing
    夫人, 同志, 先生 or 女士 is taken off.
 4. The form the entries now write: the Latin text just before the characters (a space between) in the entry's `c`
    or `n` (or in the Check): a quoted form ("Kutian Lijian"), an italic one (*Ben Haji*), or a run of up to six
    capitalized words and name particles (de, da, bin, al- ...), but not the one word Chinese, Japanese, Korean,
    Vietnamese, Pinyin or Latin ("from the Chinese 王雨田"). Written as found, marks kept, distinct forms joined by
    "; ".
 5. The forms asked for, each in the languages ja, zh, zh-hans, zh-hant, zh-cn, zh-tw and ko, as an item's label
    or alias (exactly): the name as written; its traditional form; its Japanese form; and, for a name with a dot,
    each of those with the dot written · (U+00B7), ・ (U+30FB) and ‧ (U+2027); a dash ─ or — is written -.
    - The traditional form: each character by the traditional column of sources/unihan-readings.tsv (Unihan's
      kTraditionalVariant), except where Unihan's first variant is wrong for a name (NAME_TRAD: 苏 蘇, 范 范, 谷 谷,
      里 里, 系 系, 干 干, 叶 葉, 万 萬, 历 歷, 钟 鍾, 云 雲, 后 后, 余 余, 郁 郁, 朴 朴, 卜 卜, 姜 姜, 胡 胡, 周 周,
      家 家, 当 當, 恶 惡, 蒙 蒙, 药 藥, 涂 涂, 致 致, 舍 舍, 荡 蕩, 采 采, 纤 纖), and where the column is blank for a
      character that has one (联 聯, 战 戰, 势 勢, 种 種, 划 劃).
    - The Japanese form: each character by JA, a table of the Japanese standard forms (shinjitai) where they differ
      from the traditional (见 見, 园 園, 岛 島, 藏 蔵, 黑 黒, 泽 沢, 广 広, 边 辺, 荣 栄, 龙 竜, 东 東, 长 長, 门 門,
      马 馬, 关 関, 发 発, 实 実, 战 戦, 铁 鉄, 钱 銭, 滨 浜, 樱 桜, 泷 滝, 濑 瀬, 赖 頼, 聪 聡, 总 総, 惠 恵, 德 徳, 步 歩,
      冰 氷, 斋 斎, 齐 斉, 济 済, 举 挙, 龟 亀, 县 県, 团 団, 图 図, 亚 亜, 儿 児, 恶 悪, 乐 楽, 药 薬, 气 気, 严 厳, 庄 荘,
      传 伝, 转 転, 剑 剣, 险 険, 验 験, 检 検, 览 覧, 观 観, 权 権, 欢 歓, 处 処, 摄 摂, 涩 渋, 样 様, 归 帰, 岁 歳,
      稻 稲, 奖 奨, 卖 売, 读 読, 续 続, 继 継, 经 経, 轻 軽, 绘 絵, 绳 縄, 单 単, 弹 弾, 满 満, 两 両, 变 変, 压 圧,
      历 歴, 围 囲, 释 釈, 择 択, 译 訳, 驿 駅, 营 営, 扫 掃, 帅 帥, 铸 鋳, 涉 渉, 静 静, 争 争 ...), or where the
      Japanese form is the simplified one (国 学 会 来 万 与 礼 台 体 声 数 区 医 号 旧 双 写 尽 昼 点 党 宝 誉 状 壮 装
      条 炉 灯 芦 恒 称 寿 浅 残 径 茎 将 湾 恋 岩 谷 里: each to itself); any other character by its traditional form.
 6. A hit, first: an item that has one of the forms as its label or alias ("label", "alias"), and is a human (P31 Q5).
    Taken from it: its English and Japanese labels, English description, dates of birth and death (P569, P570,
    written to their precision: 1913-02-10, 1913-02, 1913; several values joined by " / "), citizenship (P27).
    Dropped: a hit born after 1955 (every birth value); a hit who died before 1950 (every death value; with no date
    of death, every birth value before 1850), the series being of 1960-74; a hit whose citizenship differs (rule 7).
 7. The nations of a name: of each entry whose Check gave it (rule 2), the polities (sources/polities.yaml) of its
    thread and its `also` threads (a subthread not listed there takes its parent's; a thread marked `region` gives
    none) and its `polity:` tags; and the polity of the register row whose chars are the name (sources/people.yaml).
    Organizations (`org: true`: the UN, NATO ...) are no nation. A hit's citizenship is compared with them through
    CIT, a table of each polity's Wikidata items (jp: Japan, the Empire of Japan; prc: the People's Republic, China,
    the Republic of China of 1912-49; ddr: East Germany, Germany and the German states before 1945; ussr: the Soviet
    Union, the Russian Empire, Russia and the other republics ...). The hit is dropped where its citizenship is none
    of the nations' items; kept, and "not compared", where it has no citizenship, the name no nation, or a nation is
    not in CIT. The last column says which: "agrees with" or "not compared: ...", and the nations with what gave each
    (thread china, tag polity:jp, register KEY). A thread's polities are where it happens: most of these names are
    in the threads of China (prc, us, roc), and the comparison drops only a hit of none of them or of the tags.
 8. A name with no hit left after rules 6 and 7: its form as written (a dash ─ or — written -) looked up as a title
    on the Chinese Wikipedia (redirects=1, converttitles=1: the simplified and traditional forms both reach a page);
    and a Japanese name (one with kana, or one whose entries have the nation jp, or whose Check says "Japanese"; no
    name with a dot) also on the Japanese Wikipedia, as written and in its Japanese form (rule 5). A page's Wikidata
    item (pageprops wikibase_item) is a hit by rules 6 and 7, found as "zhwiki title" or "zhwiki redirect" (the
    title a redirect), "jawiki title" or "jawiki redirect". A disambiguation page's item is no human and drops.
 9. Status: "match", one person left; "several", more than one (a row each); "none", no one.
10. A Check none of whose names (rule 2) is left has no row; their number is printed, and the counts by status, by
    how found and of the hits dropped by reason.
"""
import argparse
import csv
import hashlib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CHECKS = os.path.join(ROOT, "notes", "names", "check-notes-names.tsv")
UNIHAN = os.path.join(ROOT, "sources", "unihan-readings.tsv")
NAMETABLE = os.path.join(ROOT, "sources", "name-table.tsv")
POLITIES = os.path.join(ROOT, "sources", "polities.yaml")
PEOPLE = os.path.join(ROOT, "sources", "people.yaml")
OUT = os.path.join(ROOT, "notes", "names", "wikidata-matches.tsv")
ENDPOINT = "https://query.wikidata.org/sparql"
WIKI = {"zh": "https://zh.wikipedia.org/w/api.php", "ja": "https://ja.wikipedia.org/w/api.php"}
UA = "bib-names/0.1"
LANGS = ("ja", "zh", "zh-hans", "zh-hant", "zh-cn", "zh-tw", "ko")
BATCH = 50
ATTEMPTS = 40          # tries of one request, each after the wait its 429 asks for
BORN_AFTER = 1955
DIED_BEFORE = 1950
BORN_LONG_AGO = 1850
COLUMNS = ("characters", "written", "entries", "check", "status", "qid", "en", "ja", "born", "died", "description",
           "found", "citizenship", "compared")
KANA = re.compile(r"[\u3040-\u30ff]")
_CIT = (
    "us Q30; prc Q148 Q29520 Q13426199; roc Q865 Q13426199 Q29520; jp Q17 Q188712; dz Q262; dprk Q423 Q18097; "
    "rok Q884 Q18097; "
    "ussr Q15180 Q159 Q34266 Q2184 Q212 Q133356 Q184 Q230 Q399 Q227 Q232 Q265 Q211 Q37 Q191 Q813 Q863 Q874 Q217; "
    "id Q252 Q188161; drv Q881 Q172640 Q180573; rvn Q881 Q172640 Q180573; al Q222; ma Q1028; uk Q145 Q174193; "
    "in Q668 Q129286; be Q31; bu Q836; cu Q241; np Q837; pk Q843 Q129286; gh Q117; uar Q79 Q170468; ro Q218; fr Q142; "
    "br Q155; mx Q96; ml Q912; mn Q711; ye Q805; cl Q298; gn Q1006; pl Q36; sa Q851; nz Q664; "
    "ddr Q16957 Q183 Q7318 Q43287 Q41304; zr Q974; tz Q924; cg Q971; sy Q858; iq Q796; se Q34; lk Q854; ke Q114; "
    "it Q38; ve Q717; la Q819; af Q889; kh Q424; de Q183 Q713750 Q7318 Q43287 Q41304; bi Q967; ug Q1036; so Q1045; "
    "fi Q33; et Q115; ca Q16; ch Q39; gr Q41; no Q20; sd Q1049; cs Q33946 Q213 Q214; dk Q35; nl Q55; au Q408; gy Q734; "
    "cf Q929; dy Q962; bj Q962; mr Q1025; sn Q1041; rw Q1037; ni Q811; hn Q783; cr Q800; cy Q229; tr Q43; my Q833; "
    "th Q869; hu Q28; bo Q750; do Q786")
CIT = {p[0]: set(p[1:]) for p in (x.split() for x in _CIT.split(";"))}

ASKS = re.compile(
    r"latin forms?|latin spellings?|latin letters|in latin|romani[sz]|given names?|first names?|full names?|surname"
    r"|pinyin|transliterat|back-convert|spellings? of|own spelling|calendar's spelling"
    r"|(?:korean|mandarin|japanese|sino-vietnamese|vietnamese) (?:reading|form)"
    r"|readings? of (?:the (?:two |four )?names?|[\"“\u3400-\u9fff])", re.I)

HAN = "\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff\U00020000-\U0002a6df"
DOTS = "·・‧•"
DASHES = "─—-"
RUN = re.compile(rf"[{HAN}](?:[{HAN}{DOTS}{DASHES}]*[{HAN}])?")
BRACKETS = re.compile(r"〈[^〉]*〉|《[^》]*》|\[\[[^\]]*\]\]")
TIME_WORDS = {"今天", "昨天", "明天", "前天", "今晚", "昨晚", "上午", "下午", "晚上", "中午", "早晨", "凌晨", "当天",
              "当晚", "同日", "日前", "近日", "最近", "本月", "今年", "去年", "晚", "今日"}
NOT_NAME = re.compile(r"^(?:在|据|也|指出|同时|同一天)|星期|期间|报道|讲话|宴会|午宴|抵京|回国")
DATE = re.compile(r"[〇零一二三四五六七八九十百两\d０-９]+[年月日号时]")
NOT_PERSON_END = set("报社党部会团院局厅处县省市委所馆校")
TITLES_AFTER = ("夫人", "同志", "先生", "女士")
PARTICLES = {"de", "da", "do", "dos", "das", "del", "della", "di", "du", "van", "von", "der", "den", "bin", "ibn",
             "ben", "bint", "el", "al", "la", "le", "y", "e", "ul", "ud"}

NOT_FORMS = {"Chinese", "Japanese", "Korean", "Vietnamese", "Pinyin", "Latin", "Check"}  # "from the Chinese 王雨田"

NAME_TRAD = {"苏": "蘇", "范": "范", "谷": "谷", "里": "里", "系": "系", "干": "干", "叶": "葉", "万": "萬", "历": "歷",
             "钟": "鍾", "云": "雲", "后": "后", "余": "余", "郁": "郁", "朴": "朴", "卜": "卜", "姜": "姜", "胡": "胡",
             "周": "周", "家": "家", "当": "當", "恶": "惡", "蒙": "蒙", "药": "藥", "涂": "涂", "致": "致", "舍": "舍",
             "荡": "蕩", "采": "采", "纤": "纖", "联": "聯", "战": "戰", "势": "勢", "种": "種", "划": "劃"}

_JA_DIFF = ("见見 园園 岛島 藏蔵 黑黒 泽沢 广広 边辺 荣栄 龙竜 东東 长長 门門 马馬 关関 发発 实実 战戦 铁鉄 钱銭 滨浜 樱桜 "
            "泷滝 濑瀬 赖頼 聪聡 总総 惠恵 德徳 步歩 冰氷 斋斎 齐斉 济済 举挙 龟亀 县県 团団 图図 亚亜 儿児 恶悪 乐楽 药薬 "
            "气気 严厳 庄荘 传伝 转転 剑剣 险険 验験 检検 览覧 观観 权権 欢歓 处処 摄摂 涩渋 样様 归帰 岁歳 稻稲 奖奨 卖売 "
            "读読 续続 继継 经経 轻軽 绘絵 绳縄 单単 弹弾 满満 两両 变変 压圧 历歴 围囲 释釈 择択 译訳 驿駅 营営 扫掃 帅帥 "
            "铸鋳 涉渉 静静 争争 拂払 佛仏 戏戯 价価 应応 蚕蚕 艺芸 讲講 劳労 鸡鶏 圆円 泪涙 晓暁 冲沖 弥弥 狭狭 峡峡 "
            "挟挟 层層 增増 赠贈 骚騒 粹粋 醉酔 杂雑 隐隠 稳穏 欧欧 殴殴 枢枢 驱駆 闲閑 间間 简簡 丰豊 艳艶")
_JA_SAME = "国学会来万与台体声数医号旧双写尽昼点党宝誉状壮装条炉灯芦恒称寿浅残径茎将湾岩谷里"
JA = {p[0]: p[1] for p in _JA_DIFF.split()}
JA.update({c: c for c in _JA_SAME})


# --- the forms of a name -------------------------------------------------------------------------------------------

def load_trad(path=UNIHAN):
    trad = {}
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.startswith("#"):
                continue
            row = line.rstrip("\n").split("\t")
            if row[0] == "char" or len(row) < 7:
                continue
            if row[6]:
                trad[row[0]] = row[6].split()[0]
    return trad


def traditional(name, trad):
    return "".join(NAME_TRAD.get(c, trad.get(c, c)) for c in name)


def japanese(name, trad):
    return "".join(JA.get(c, NAME_TRAD.get(c, trad.get(c, c))) for c in name)


def variants(name, trad):
    """The forms asked for (STYLE 5), the name as written first, without repeats."""
    base = re.sub(r"[─—]", "-", name)
    forms = [name, base, traditional(base, trad), japanese(base, trad)]
    out = []
    for f in forms:
        if any(d in f for d in DOTS):
            for d in "·・‧":
                out.append(re.sub(f"[{DOTS}]", d, f))
        else:
            out.append(f)
    return list(OrderedDict.fromkeys(out))


# --- the names of a Check ------------------------------------------------------------------------------------------

def asks(check):
    return bool(ASKS.search(check))


def clean(tok):
    for t in TITLES_AFTER:
        if tok.endswith(t) and len(tok) > len(t) + 1:
            tok = tok[:-len(t)]
    return tok


def is_name(tok):
    core = re.sub(f"[{DOTS}{DASHES}]", "", tok)
    if not 2 <= len(core) <= (24 if core != tok else 6) or not re.fullmatch(f"[{HAN}{DOTS}{DASHES}]+", tok):
        return False
    if tok in TIME_WORDS or DATE.search(tok) or NOT_NAME.search(tok) or tok[:2] in TIME_WORDS and len(tok) <= 4:
        return False
    if len(core) >= 3 and (core[-1] in NOT_PERSON_END or core.endswith("消息")):
        return False
    return True


def check_names(check):
    """The names in the Check's own text (STYLE 2, 3)."""
    text = BRACKETS.sub(" ", check)
    out = []
    for m in RUN.finditer(text):
        tok = clean(m.group(0))
        if is_name(tok) and tok not in out:
            out.append(tok)
    return out


def column_tokens(chars):
    text = BRACKETS.sub(" ", chars)
    out = []
    for tok in text.split():
        tok = clean(tok)
        if is_name(tok) and tok not in out:
            out.append(tok)
    return out


def written_form(text, chars):
    """The Latin form written just before the characters (STYLE 4), or ''."""
    for m in re.finditer(re.escape(chars), text or ""):
        before = text[:m.start()].rstrip(" ")
        q = re.search(r'"([^"]{1,80})"$', before) or re.search(r"“([^”]{1,80})”$", before)
        if q:
            return '"%s"' % q.group(1)
        q = re.search(r"\*([^*]{1,80})\*$", before)
        if q:
            return "*%s*" % q.group(1)
        words = before.split()
        run = []
        while words and len(run) < 6:
            w = words.pop()
            bare = w.strip("'’")
            if not bare or not bare[0].isalpha():
                break
            if not (bare[0].isupper() or bare.lower() in PARTICLES or re.match(r"(?:al|el|ul|ud)-", bare)):
                break
            if w.endswith((",", ";", ":", ")")) or w.endswith(".") and len(w) > 4:
                break  # the end of a clause or sentence, not part of the name
            run.insert(0, w)
        while run and run[0].lower() in PARTICLES:
            run.pop(0)
        if run and run[-1][0].isupper() and not (len(run) == 1 and run[0] in NOT_FORMS):
            return " ".join(run)
    return ""


# --- the nations -----------------------------------------------------------------------------------------------------

def nations_of(entry, thread_line, thread_pol, region, orgs):
    """{polity: [what gave it]} for one entry (STYLE 7): its thread's and its `also` threads' polities (a subthread
    not listed takes its parent's; a regional thread gives none), and its polity:* tags."""
    out = OrderedDict()
    threads = [entry.get("thread")] + list(entry.get("also") or [])
    for t in [t for t in threads if t]:
        for slug in thread_line(t):
            if slug in thread_pol:
                if slug not in region:
                    for p in thread_pol[slug]:
                        if p not in orgs:
                            out.setdefault(p, []).append("thread " + slug)
                break
    for tag in entry.get("tags") or []:
        if str(tag).startswith("polity:"):
            p = str(tag)[7:]
            if p not in orgs:
                out.setdefault(p, []).append("tag " + str(tag))
    return out


def compare(hit, nations):
    """(kept, what was compared) for a hit's citizenship against the nations of its name (STYLE 7)."""
    if not nations:
        return True, "not compared: no nation"
    if not hit["cit"]:
        return True, "not compared: no citizenship"
    unknown = [p for p in nations if p not in CIT]
    if unknown:
        return True, "not compared: no item for " + ", ".join(unknown)
    allowed = set().union(*(CIT[p] for p in nations))
    said = "; ".join("%s (%s)" % (p, ", ".join(OrderedDict.fromkeys(nations[p]))) for p in nations)
    if set(hit["cit"]) & allowed:
        return True, "agrees with " + said
    return False, "differs from " + said


# --- the answers -----------------------------------------------------------------------------------------------------

def fmt_date(value, precision):
    m = re.match(r"([+-]?\d+)-(\d\d)-(\d\d)", value or "")
    if not m:
        return "", None
    y, mo, d = int(m.group(1)), m.group(2), m.group(3)
    p = int(precision or 9)
    ys = str(y) if y > 0 else "%d BC" % (1 - y)
    return (f"{ys}-{mo}-{d}" if p >= 11 else f"{ys}-{mo}" if p == 10 else ys), y


def new_hit(qid):
    return {"qid": qid, "en": "", "ja": "", "description": "", "born": [], "died": [], "years": [], "dyears": [],
            "cit": OrderedDict(), "how": []}


def parse_items(data):
    """The persons of an answer: ({qid: hit}, [(the form asked, qid, how)])."""
    items, pairs = OrderedDict(), []
    for b in data.get("results", {}).get("bindings", []):
        v = lambda k: b.get(k, {}).get("value", "")
        qid = v("item").rsplit("/", 1)[-1]
        hit = items.setdefault(qid, new_hit(qid))
        for k in ("en", "ja"):
            if v(k) and not hit[k]:
                hit[k] = v(k)
        if v("desc") and not hit["description"]:
            hit["description"] = v("desc")
        for k, p, yk in (("born", "bornp", "years"), ("died", "diedp", "dyears")):
            s, y = fmt_date(v(k), v(p))
            if s and s not in hit[k]:
                hit[k].append(s)
                hit[yk].append(y)
        if v("cit"):
            c = v("cit").rsplit("/", 1)[-1]
            if c not in hit["cit"] or v("citen"):
                hit["cit"][c] = v("citen") or hit["cit"].get(c, "")
        if v("name") and (v("name"), qid, v("how")) not in pairs:
            pairs.append((v("name"), qid, v("how")))
    return items, pairs


def parse_found(data):
    """[(the form asked, qid, how)] from an answer to sparql()."""
    out = []
    for b in data.get("results", {}).get("bindings", []):
        v = lambda k: b.get(k, {}).get("value", "")
        t = (v("name"), v("item").rsplit("/", 1)[-1], v("how"))
        if t not in out:
            out.append(t)
    return out


def parse_results(pairs, back, items):
    """The hits by name as written: {name: {qid: hit}}, each hit's `how` the ways it was found. `pairs` are
    parse_found's; `back` maps each form asked to the names written so; `items` are the humans (parse_items)."""
    found = {}
    for form, qid, how in pairs:
        if qid not in items:
            continue
        for name in back.get(form, ()):
            hit = found.setdefault(name, OrderedDict()).setdefault(qid, dict(items[qid], how=[]))
            if how and how not in hit["how"]:
                hit["how"].append(how)
    return found


def wiki_items(data, titles):
    """{title asked: (qid, how)} from a MediaWiki query answer (formatversion 2): each title, normalized, converted
    between the scripts, followed through a redirect ("redirect") or not ("title"), to its page's Wikidata item."""
    q = data.get("query", {})
    maps = [{x["from"]: x["to"] for x in q.get(k, [])} for k in ("normalized", "converted")]
    redirects = {x["from"]: x["to"] for x in q.get("redirects", [])}
    pages = {p["title"]: p.get("pageprops", {}).get("wikibase_item") for p in q.get("pages", []) if "missing" not in p}
    out = {}
    for t in titles:
        cur, how = t, "title"
        for m in maps:
            cur = m.get(cur, cur)
        if cur in redirects:
            cur, how = redirects[cur], "redirect"
        if pages.get(cur):
            out[t] = (pages[cur], how)
    return out


def ask_wiki(asker, lang, titles):
    """{title: (qid, how)} for titles looked up on the Wikipedia of `lang`, 50 a request."""
    out = {}
    for i in range(0, len(titles), BATCH):
        chunk = titles[i:i + BATCH]
        data = asker.get(WIKI[lang], {"action": "query", "format": "json", "formatversion": "2", "redirects": "1",
                                      "converttitles": "1", "prop": "pageprops", "ppprop": "wikibase_item",
                                      "titles": "|".join(chunk)})
        out.update(wiki_items(data, chunk))
    return out


def dead_before(hit):
    """Died before 1950 (STYLE 6): every death year before it; with no death date, every birth year before 1850."""
    if hit["dyears"]:
        return all(y < DIED_BEFORE for y in hit["dyears"])
    return bool(hit["years"]) and all(y < BORN_LONG_AGO for y in hit["years"])


def keep_hit(hit, nations=None):
    """(kept, why, what was compared)."""
    if hit["years"] and all(y > BORN_AFTER for y in hit["years"]):
        return False, "born after %d" % BORN_AFTER, ""
    if dead_before(hit):
        return False, "died before %d" % DIED_BEFORE, ""
    ok, said = compare(hit, nations or {})
    return ok, "" if ok else "citizenship", said


def status(hits):
    return "none" if not hits else "match" if len(hits) == 1 else "several"


DETAILS = ("  ?item wdt:P31 wd:Q5 .\n"
           '  OPTIONAL { ?item rdfs:label ?en . FILTER(LANG(?en) = "en") }\n'
           '  OPTIONAL { ?item rdfs:label ?ja . FILTER(LANG(?ja) = "ja") }\n'
           '  OPTIONAL { ?item schema:description ?desc . FILTER(LANG(?desc) = "en") }\n'
           "  OPTIONAL { ?item p:P569/psv:P569 [ wikibase:timeValue ?born ; wikibase:timePrecision ?bornp ] }\n"
           "  OPTIONAL { ?item p:P570/psv:P570 [ wikibase:timeValue ?died ; wikibase:timePrecision ?diedp ] }\n"
           '  OPTIONAL { ?item wdt:P27 ?cit . OPTIONAL { ?cit rdfs:label ?citen . FILTER(LANG(?citen) = "en") } }\n'
           "}")
SELECT = "SELECT ?name ?how ?item ?en ?ja ?desc ?born ?bornp ?died ?diedp ?cit ?citen WHERE {\n"


def sparql(forms):
    """The items with a form as label or alias; the humans among them are sorted out by sparql_items (a join with
    P31 in one query runs out of time)."""
    lits = " ".join('"%s"@%s' % (f.replace("\\", "\\\\").replace('"', '\\"'), lang) for f in forms for lang in LANGS)
    return ("SELECT ?name ?how ?item WHERE {\n  VALUES ?name { %s }\n"
            '  { ?item rdfs:label ?name . BIND("label" AS ?how) } UNION\n'
            '  { ?item skos:altLabel ?name . BIND("alias" AS ?how) }\n}' % lits)


def sparql_items(qids):
    return SELECT + "  VALUES ?item { %s }\n" % " ".join("wd:" + q for q in qids) + DETAILS


class Asker:
    def __init__(self, pause, cache):
        self.pause, self.cache, self.last = pause, cache, 0.0

    def sparql(self, query):
        return self.get(ENDPOINT, {"query": query}, post=True)

    def get(self, url, params, post=False):
        path = None
        body = urllib.parse.urlencode(params)
        if self.cache:
            os.makedirs(self.cache, exist_ok=True)
            path = os.path.join(self.cache, hashlib.sha1((url + "?" + body).encode()).hexdigest() + ".json")
            if not os.path.exists(path) and url == ENDPOINT:      # the first run's files, keyed by the query alone
                old = os.path.join(self.cache, hashlib.sha1(params["query"].encode()).hexdigest() + ".json")
                path = old if os.path.exists(old) else path
            if os.path.exists(path):
                with open(path, encoding="utf-8") as f:
                    return json.load(f)
        for attempt in range(ATTEMPTS):
            wait = self.last + self.pause - time.time()
            if wait > 0:
                time.sleep(wait)
            self.last = time.time()
            headers = {"User-Agent": UA, "Accept": "application/sparql-results+json" if post else "application/json"}
            if post:
                req = urllib.request.Request(url, data=body.encode(), headers=dict(
                    headers, **{"Content-Type": "application/x-www-form-urlencoded"}))
            else:
                req = urllib.request.Request(url + "?" + body, headers=headers)
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
                    text = r.read().decode("utf-8")
                break
            except urllib.error.HTTPError as e:
                if e.code in (429, 500, 502, 503, 504) and attempt < ATTEMPTS - 1:
                    after = e.headers.get("Retry-After", "")
                    self.pause = max(self.pause, float(after) if after.isdigit() else 60.0)
                    print(f"  {e.code}; waiting {self.pause:.0f} s", file=sys.stderr)
                    continue
                raise
        data = json.loads(text)
        if path:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
        return data


# --- the run ---------------------------------------------------------------------------------------------------------

def details(asker, qids):
    """{qid: hit} for the humans among the items, 50 a query."""
    items = OrderedDict()
    for i in range(0, len(qids), BATCH):
        print(f"  Wikidata: items {i + 1}-{i + len(qids[i:i + BATCH])} of {len(qids)}", file=sys.stderr)
        items.update(parse_items(asker.sparql(sparql_items(qids[i:i + BATCH])))[0])
    return items


def is_japanese(name, d):
    """A Japanese name (STYLE 5): kana in it, or a nation of its entries is Japan, or its Check calls it Japanese."""
    if KANA.search(name):
        return True
    if re.search(f"[{DOTS}{DASHES}]", name):
        return False
    return "jp" in d["nations"] or any(re.search(r"\bJapanese\b", c) for c in d["checks"])


def gather():
    """{name: {"written", "entries", "checks", "nations"}} in the file's order; the Checks left nameless; the number
    of Checks taken."""
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    from bib import store
    series = store.Series()
    pol = store.load_yaml(POLITIES)
    orgs = {k for k, v in pol["polities"].items() if isinstance(v, dict) and v.get("org")}
    thread_pol, region = {}, set()
    for slug, v in pol["threads"].items():
        thread_pol[slug] = v.get("polities", []) if isinstance(v, dict) else (v or [])
        if isinstance(v, dict) and v.get("region"):
            region.add(slug)
    cal = series.lists["cal"]
    register = {}
    for key, row in store.load_yaml(PEOPLE).items():
        if isinstance(row, dict) and row.get("chars") and row.get("polity"):
            for c in str(row["chars"]).split():
                register.setdefault(c, []).append((key, row["polity"]))
    tagged_forms = {}
    with open(NAMETABLE, encoding="utf-8") as f:
        for line in f:
            row = line.rstrip("\n").split("\t")
            if len(row) > 2 and not line.startswith("#") and row[0] != "key":
                tagged_forms.setdefault(row[0], set()).add(row[1])
    names, nameless, taken = OrderedDict(), [], 0
    with open(CHECKS, encoding="utf-8") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    for r in rows:
        check = r["check"]
        if not asks(check):
            continue
        taken += 1
        got = series.get(r["id"])
        e = got[2] if got else {}
        text = " ".join(" ".join(str(x) for x in store.as_list(e.get(k)) if x) for k in ("c", "n"))
        tags = r["tags"].split()
        found = check_names(check)
        if not found:
            known = set().union(*(tagged_forms.get(t, set()) for t in tags)) if tags else set()
            for tok in column_tokens(r["characters"]):
                form = written_form(text, tok)
                if tok in known or form and form[0] not in '"*':
                    continue
                found.append(tok)
        if not found:
            nameless.append(r["id"])
        here = nations_of(e, cal.thread_line, thread_pol, region, orgs)
        for name in found:
            d = names.setdefault(name, {"written": [], "entries": [], "checks": [], "nations": OrderedDict()})
            w = written_form(text, name) or written_form(check, name)
            for k, val in (("written", w), ("entries", r["id"]), ("checks", check)):
                if val and val not in d[k]:
                    d[k].append(val)
            for p, why in here.items():
                d["nations"].setdefault(p, []).extend(x for x in why if x not in d["nations"].get(p, []))
            for key, p in register.get(name, []):
                if p not in orgs:
                    d["nations"].setdefault(p, []).append("register " + key)
    return names, nameless, taken


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--cache")
    ap.add_argument("--pause", type=float, default=1.0)
    ap.add_argument("--limit", type=int)
    ap.add_argument("--dry", action="store_true")
    a = ap.parse_args(argv)
    trad = load_trad()
    names, nameless, taken = gather()
    todo = list(names)[:a.limit] if a.limit else list(names)
    print(f"{taken} Checks taken; {len(names)} names; {len(nameless)} Checks with no name left", file=sys.stderr)
    if a.dry:
        for n in todo:
            d = names[n]
            print(n, " ".join(variants(n, trad)), "; ".join(d["written"]),
                  "; ".join("%s (%s)" % (p, ", ".join(w)) for p, w in d["nations"].items()),
                  "ja" if is_japanese(n, d) else "", sep="\t")
        return 0
    asker, hits = Asker(a.pause, a.cache), {}

    def take(name, items):
        for qid, hit in items.items():
            old = hits.setdefault(name, OrderedDict()).get(qid)
            if old:
                old["how"] += [h for h in hit["how"] if h not in old["how"]]
            else:
                hits[name][qid] = hit

    # 1. the labels and aliases
    found = []                                       # (back, pairs) a query
    for i in range(0, len(todo), BATCH):
        chunk = todo[i:i + BATCH]
        back = {}
        for n in chunk:
            for f in variants(n, trad):
                back.setdefault(f, []).append(n)
        print(f"  Wikidata: names {i + 1}-{i + len(chunk)} of {len(todo)}", file=sys.stderr)
        found.append((back, parse_found(asker.sparql(sparql(list(back))))))
    items = details(asker, list(OrderedDict.fromkeys(q for _, pairs in found for _, q, _ in pairs)))
    for back, pairs in found:
        for n, h in parse_results(pairs, back, items).items():
            take(n, h)

    def kept(n):
        return [h for h in hits.get(n, {}).values() if keep_hit(h, names[n]["nations"])[0]]

    # 2. the names with no hit left: the Chinese Wikipedia, and the Japanese for a Japanese name
    rest = [n for n in todo if not kept(n)]
    wanted = {}                                      # qid -> [(name, how)]
    for lang in ("zh", "ja"):
        asked = {}
        for n in rest:
            if lang == "ja" and not is_japanese(n, names[n]):
                continue
            forms = [re.sub(r"[─—]", "-", n)] + ([japanese(n, trad)] if lang == "ja" else [])
            for f in OrderedDict.fromkeys(forms):
                asked.setdefault(f, []).append(n)
        print(f"  {lang}wiki: {len(asked)} titles", file=sys.stderr)
        for t, (qid, how) in ask_wiki(asker, lang, list(asked)).items():
            for n in asked[t]:
                wanted.setdefault(qid, []).append((n, f"{lang}wiki {how}"))
    items = details(asker, list(wanted))
    for qid, hit in items.items():
        for n, how in wanted[qid]:
            take(n, {qid: dict(hit, how=[how])})

    # 3. the file
    counts, by_how, dropped = {"match": 0, "several": 0, "none": 0}, {}, {}
    with open(OUT + ".tmp", "w", encoding="utf-8", newline="") as f:
        f.write("\t".join(COLUMNS) + "\n")
        for n in todo:
            d = names[n]
            rows = []
            for h in hits.get(n, {}).values():
                ok, why, said = keep_hit(h, d["nations"])
                if ok:
                    rows.append((h, said))
                else:
                    dropped[why] = dropped.get(why, 0) + 1
            st = status(rows)
            counts[st] += 1
            head = [n, "; ".join(d["written"]), " ".join(d["entries"]), " | ".join(d["checks"]), st]
            if st != "none":
                how = "wiki" if all(not set(h["how"]) & {"label", "alias"} for h, _ in rows) else "label or alias"
                by_how.setdefault((st, how), 0)
                by_how[(st, how)] += 1
            for h, said in rows or [(None, "")]:
                tail = ([h["qid"], h["en"], h["ja"], " / ".join(h["born"]), " / ".join(h["died"]), h["description"],
                         ", ".join(h["how"]), ", ".join(v or k for k, v in h["cit"].items()), said]
                        if h else [""] * 9)
                f.write("\t".join(re.sub(r"\s+", " ", x).strip() for x in head + tail) + "\n")
    os.replace(OUT + ".tmp", OUT)
    print(f"match {counts['match']}, several {counts['several']}, none {counts['none']}: {os.path.relpath(OUT, ROOT)}",
          file=sys.stderr)
    print("  by how found: " + "; ".join(f"{st} {how} {c}" for (st, how), c in sorted(by_how.items())),
          file=sys.stderr)
    print("  hits dropped: " + "; ".join(f"{why} {c}" for why, c in sorted(dropped.items())), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
