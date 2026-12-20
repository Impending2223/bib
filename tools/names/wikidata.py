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
persons with a name entry). What is asked: the Wikidata Query Service, https://query.wikidata.org/sparql (POST, the
User-Agent "bib-names/0.1", 50 names a query at most).

Writes notes/names/wikidata-matches.tsv: one row a hit, tab-separated: the characters; the form the entries now write
beside them; the entry ids; the Check(s); the status; the Wikidata item (Q-id); its English label; its Japanese label;
born; died; its English description. A name with no hit has one row, its hit fields blank.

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
 6. A hit: an item that is a human (P31 Q5) and has one of the forms as its label or alias. Taken from it: its English
    and Japanese labels, English description, dates of birth and death (P569, P570, written to their precision:
    1913-02-10, 1913-02, 1913; several values joined by " / "). A hit born after 1955 (every birth value) is dropped.
 7. Status: "match", one person left; "several", more than one (a row each); "none", no one.
 8. A Check none of whose names (rule 2) is left has no row; their number is printed.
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
OUT = os.path.join(ROOT, "notes", "names", "wikidata-matches.tsv")
ENDPOINT = "https://query.wikidata.org/sparql"
UA = "bib-names/0.1"
LANGS = ("ja", "zh", "zh-hans", "zh-hant", "zh-cn", "zh-tw", "ko")
BATCH = 50
BORN_AFTER = 1955
COLUMNS = ("characters", "written", "entries", "check", "status", "qid", "en", "ja", "born", "died", "description")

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


# --- the answers -----------------------------------------------------------------------------------------------------

def fmt_date(value, precision):
    m = re.match(r"([+-]?\d+)-(\d\d)-(\d\d)", value or "")
    if not m:
        return "", None
    y, mo, d = int(m.group(1)), m.group(2), m.group(3)
    p = int(precision or 9)
    ys = str(y) if y > 0 else "%d BC" % (1 - y)
    return (f"{ys}-{mo}-{d}" if p >= 11 else f"{ys}-{mo}" if p == 10 else ys), y


def parse_results(data, back):
    """The hits by name as written: {name: {qid: hit}}. `back` maps each form asked to the names written so."""
    found = {}
    for b in data.get("results", {}).get("bindings", []):
        v = lambda k: b.get(k, {}).get("value", "")
        qid = v("item").rsplit("/", 1)[-1]
        for name in back.get(v("name"), ()):
            hit = found.setdefault(name, OrderedDict()).setdefault(
                qid, {"qid": qid, "en": "", "ja": "", "description": "", "born": [], "died": [], "years": []})
            for k in ("en", "ja"):
                if v(k) and not hit[k]:
                    hit[k] = v(k)
            if v("desc") and not hit["description"]:
                hit["description"] = v("desc")
            for k, p in (("born", "bornp"), ("died", "diedp")):
                s, y = fmt_date(v(k), v(p))
                if s and s not in hit[k]:
                    hit[k].append(s)
                    if k == "born":
                        hit["years"].append(y)
    return found


def keep_hit(hit):
    return not (hit["years"] and all(y > BORN_AFTER for y in hit["years"]))


def status(hits):
    return "none" if not hits else "match" if len(hits) == 1 else "several"


def sparql(forms):
    lits = " ".join('"%s"@%s' % (f.replace("\\", "\\\\").replace('"', '\\"'), lang) for f in forms for lang in LANGS)
    return ("SELECT ?name ?item ?en ?ja ?desc ?born ?bornp ?died ?diedp WHERE {\n"
            "  VALUES ?name { %s }\n"
            "  ?item rdfs:label|skos:altLabel ?name .\n"
            "  ?item wdt:P31 wd:Q5 .\n"
            '  OPTIONAL { ?item rdfs:label ?en . FILTER(LANG(?en) = "en") }\n'
            '  OPTIONAL { ?item rdfs:label ?ja . FILTER(LANG(?ja) = "ja") }\n'
            '  OPTIONAL { ?item schema:description ?desc . FILTER(LANG(?desc) = "en") }\n'
            "  OPTIONAL { ?item p:P569/psv:P569 [ wikibase:timeValue ?born ; wikibase:timePrecision ?bornp ] }\n"
            "  OPTIONAL { ?item p:P570/psv:P570 [ wikibase:timeValue ?died ; wikibase:timePrecision ?diedp ] }\n"
            "}" % lits)


class Asker:
    def __init__(self, pause, cache):
        self.pause, self.cache, self.last = pause, cache, 0.0

    def ask(self, query):
        path = None
        if self.cache:
            os.makedirs(self.cache, exist_ok=True)
            path = os.path.join(self.cache, hashlib.sha1(query.encode()).hexdigest() + ".json")
            if os.path.exists(path):
                with open(path, encoding="utf-8") as f:
                    return json.load(f)
        for attempt in range(8):
            wait = self.last + self.pause - time.time()
            if wait > 0:
                time.sleep(wait)
            self.last = time.time()
            req = urllib.request.Request(ENDPOINT, data=urllib.parse.urlencode({"query": query}).encode(),
                                         headers={"User-Agent": UA, "Accept": "application/sparql-results+json",
                                                  "Content-Type": "application/x-www-form-urlencoded"})
            try:
                with urllib.request.urlopen(req, timeout=120) as r:
                    body = r.read().decode("utf-8")
                break
            except urllib.error.HTTPError as e:
                if e.code in (429, 500, 502, 503, 504) and attempt < 7:
                    after = e.headers.get("Retry-After", "")
                    self.pause = max(self.pause, float(after) if after.isdigit() else 60.0)
                    print(f"  {e.code}; waiting {self.pause:.0f} s", file=sys.stderr)
                    continue
                raise
        data = json.loads(body)
        if path:
            with open(path, "w", encoding="utf-8") as f:
                f.write(body)
        return data


# --- the run ---------------------------------------------------------------------------------------------------------

def gather():
    """{name: {"written": [...], "entries": [...], "checks": [...]}} in the file's order; the Checks left nameless;
    the number of Checks taken."""
    sys.path.insert(0, os.path.join(ROOT, "tools"))
    from bib import store
    series = store.Series()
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
        for name in found:
            d = names.setdefault(name, {"written": [], "entries": [], "checks": []})
            w = written_form(text, name) or written_form(check, name)
            for k, val in (("written", w), ("entries", r["id"]), ("checks", check)):
                if val and val not in d[k]:
                    d[k].append(val)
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
            print(n, " ".join(variants(n, trad)), "; ".join(names[n]["written"]), sep="\t")
        return 0
    asker, hits = Asker(a.pause, a.cache), {}
    for i in range(0, len(todo), BATCH):
        chunk = todo[i:i + BATCH]
        back = {}
        for n in chunk:
            for f in variants(n, trad):
                back.setdefault(f, []).append(n)
        print(f"  names {i + 1}-{i + len(chunk)} of {len(todo)}", file=sys.stderr)
        for n, h in parse_results(asker.ask(sparql(list(back))), back).items():
            hits.setdefault(n, OrderedDict()).update(h)
    counts = {"match": 0, "several": 0, "none": 0}
    with open(OUT + ".tmp", "w", encoding="utf-8", newline="") as f:
        f.write("\t".join(COLUMNS) + "\n")
        for n in todo:
            d = names[n]
            kept = [h for h in hits.get(n, {}).values() if keep_hit(h)]
            st = status(kept)
            counts[st] += 1
            head = [n, "; ".join(d["written"]), " ".join(d["entries"]), " | ".join(d["checks"]), st]
            for h in kept or [None]:
                tail = ([h["qid"], h["en"], h["ja"], " / ".join(h["born"]), " / ".join(h["died"]), h["description"]]
                        if h else [""] * 6)
                f.write("\t".join(re.sub(r"\s+", " ", x).strip() for x in head + tail) + "\n")
    os.replace(OUT + ".tmp", OUT)
    print(f"match {counts['match']}, several {counts['several']}, none {counts['none']}: {os.path.relpath(OUT, ROOT)}",
          file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
