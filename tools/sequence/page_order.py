"""The order on the page, by script (queue item 22b, the second script; the owner, Nov. 29, 2026: "Do everything by
script that can be done by script. Then do the rest by hand."; owner-rulings 93). The first script
(tools/sequence/printed_order.py) ordered two entries of a day by the pages a chronology or a diary prints them on, and
left to the hand list every pair whose two entries cite one page. This one reads that page: it finds each entry's item
in the copy's text (a text layer, or the OCR of the scan) and, where both are found once each, the later follows the
earlier. It also settles "the text's date not given" where the page shows the item under the entry's dated heading.

    python3 -I tools/sequence/page_order.py pages [--hand T]                  the pages each volume needs
    python3 -I tools/sequence/page_order.py ocr KEY PDF --texts DIR [--jobs 4] OCR (or text layer) of those pages
    python3 -I tools/sequence/page_order.py sweep --texts DIR [--stats]       the patch and the shorter hand list

Reads the tree, the first script's hand list (notes/sequence/printed-hand-2026-11-29.tsv) and the page texts in DIR
(a scratch directory: copies and their texts never go in the repository); writes the patch
(inbox/2026-11-29-sequence-page-order.yaml) and the hand list that remains
(notes/sequence/printed-hand-2-2026-11-29.tsv). Merges nothing.

STYLE
1. The volumes (VOLUMES): each card and volume of the first script's WORKS whose pairs the hand list leaves on one
   page, with the key of its copy and the copy's page offset (the PDF page less the printed page, from the work's
   book-check file in notes/book-checks/, which also gives the copy's Drive id; no id is written here or in any
   note). A copy with a text layer is read with `pdftotext -layout`; a scan is rendered at 200 dpi and read by
   tesseract (`chi_sim`, `--psm 6`), one PDF page at a time.
2. The page. The printed page is checked on the copy's own folio (a number standing alone in the page's first or
   last two lines); where the folio differs, the offset is moved by the difference and the page read again, three
   times at most (Yang Shangkun's diary, II, drifts). A page whose folio is not read is taken where the nearest page
   whose folio was read has the same offset; otherwise it is not used. The running head, a folio line and the
   notes at the foot ("[1] 老柯，指柯庆施。") are dropped: a name in a note is not the item's place on the page.
3. The day on the page. A dated heading opens a line after a line that closes a sentence: "1月6日", "6日" (Chinese);
   "Friday, November 22" (English). The day's part of the text runs from the first heading of the entry's day to the
   next heading of another day; where the day has no heading on the page and the page's first heading is of a later
   day, from the top of the page (the day carried over). A heading's month is taken as read where OCR drops a digit
   ("1月23日" for 11月23日). For "the text's date not given" the heading itself must be on the page (STYLE 6).
4. An entry's words (terms). From the line (`c`), the parenthetical of its cite of the work, and the note's sentences
   that give the source's words ("The words: ..."): every run of Chinese characters (two or more; split at
   punctuation and at "·"; a run of more than six characters also by its four-character pieces); for a romanized
   name or place written beside its characters anywhere in the series ("Ke Qingshi 柯庆施", GLOSSARY, read from
   every list), those characters, and for a name of three characters in two or three words, its last two (a diary's
   "伯钊"); the countries and peoples of COUNTRIES; dates named in the line ("Oct. 30": "10月30日", "十月三十日"),
   other than the entry's own day; clock hours ("5 p.m.": "5时", "五时"; "9:30": "9时半"); numbers of two or more
   digits; the parts of the day (morning 上午, noon 中午, afternoon 下午, evening 晚上). In English: the line's names
   (capitalized words not opening a sentence and not in STOP), its numbers, and its quoted words. A term shared by two
   entries of the day citing the page, or held within another's term, says nothing of either and is dropped.
5. Finding the item. A term counts where it is found exactly once in the day's part of the text (digits and Chinese
   numerals not run on into others). An entry is found where two or more of its terms count, or one of four or more
   Chinese characters (or, in English, a quoted phrase of three words or more). The text is cut into units: in a
   chronology (a nianpu, a dashiji) and a collection, the items (a dated heading, or a mark opening a line, "△",
   which the OCR reads "会"; "同日"); in a diary, the sentences as well. A is printed before B where every unit
   holding one of A's terms comes before every unit holding one of B's: in a chronology two entries in one item
   are left (the item's order is not two items' order). Anything else (not found, a term found twice, the units
   interleaved) leaves the pair.
6. "The text's date not given" (a diary or a collection whose cite gives no date: the first script's STYLE 3). Where
   the cite's page carries the entry's dated heading and the entry is found under it (STYLE 5, the units of that day
   alone), the cite takes part as if dated; the pair is then ordered by the pages or, on one page, by STYLE 5.
7. The links. The first script's own sweep (printed_order.day) is run again over every day with the page's order
   added to the pages' order, so that all its other tests stand: the entries' times or parts of the day against the
   order (the pair, and for that work the whole day, to the hand list), another volume printing them the other way,
   a link in the tree, the months the audit of group c swept, the days a note of the re-ruling leaves unlinked, a
   note on the order, a subentry. The op: `follows: {id: B, add: [A], basis: 'the printed order alone ([[w.card]],
   II, 482, its order on the page)'}`, and for a diary "the diary's order alone (...)", the first script's words
   (owner-rulings 55, the third default). A held link (the first script's STYLE 6) the page's text orders the same
   way goes in like a link of two pages.
8. The hand list that remains: the first script's columns, every pair the second sweep leaves, its reason; a pair of
   one page that the text could not settle says why ("one page: an item not found", "one page: one item",
   "one page: the order unclear", "one page: no text"), and a pair the text settled the other way from a held link
   says so. Pairs that the new links order are dropped, as in the first script.
"""
import argparse
import bisect
import collections
import concurrent.futures
import json
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from tools.sequence import printed_order as po  # noqa: E402

HAND_IN = os.path.join("notes", "sequence", "printed-hand-2026-11-29.tsv")
HAND_OUT = os.path.join("notes", "sequence", "printed-hand-2-2026-11-29.tsv")
PATCH = os.path.join("inbox", "2026-11-29-sequence-page-order.yaml")

# STYLE 1: (card, volume) -> (key, PDF page less printed page, language); the offsets from notes/book-checks/.
VOLUMES = {
    ("w.yang-shangkun-riji", "I"): ("yang1", 6, "zh"),
    ("w.yang-shangkun-riji", "II"): ("yang2", 5, "zh"),
    ("w.chen-yi-nianpu", None): ("chenyi", 13, "zh"),
    ("w.zhou-enlai-waijiao-huodong", None): ("wjhd", 13, "zh"),
    ("w.zhou-enlai-nianpu-1949", "II"): ("zhou2", 3, "zh"),
    ("w.zhou-enlai-nianpu-1949-2020", "III"): ("zhou3", 4, "zh"),
    ("w.peng-zhen-nianpu-1902", "IV"): ("pengzhen", 4, "zh"),
    ("w.deng-xiaoping-nianpu-1904", "III"): ("deng", -1328, "zh"),
    ("w.zhu-de-nianpu-xinbian", "III"): ("zhude", 6, "zh"),
    ("w.zhonghua-renmin-gongheguo-waijiao-2001", None): ("wj2", 9, "zh"),
    ("w.zhonghua-renmin-gongheguo-waijiao", None): ("wj3", 8, "zh"),
    ("w.shaoqi-liu-shaoqi-nianpu-chronology", "II"): ("liu", 5, "zh"),
    ("w.liu-jixian-ye-jianying-nianpu", "II"): ("ye", -553, "zh"),
    ("w.chen-yun-nianpu-xiuding", "III"): ("chenyun", 5, "zh"),
    ("w.peng-dehuai-nianpu", None): ("pengdh", 7, "zh"),
    ("w.johnson-white-house-diary", None): ("lbj", 14, "en"),
    ("w.schlesinger-journals", None): ("schles", 18, "en"),
    ("w.taking-charge", None): ("taking", 2, "en"),
    ("w.macmillan-diaries", None): ("macm", 58, "en"),
}
KEYS = {v[0]: k for k, v in VOLUMES.items()}
SETTLE = ("same page", "pages overlap", "the text's date not given")
MAXSPAN = 3          # the most pages one pair's text may run to
BACK = 3             # the most pages before a cited page read back for the day's heading (STYLE 3)

# --------------------------------------------------------------------------------------------------------------------
# STYLE 1-2: the pages and their text


def pin_cite(card, pin):
    """A Cite from the hand list's pinpoint ("II, 468–69"), or None."""
    if not pin or pin == "?":
        return None
    p = po.pages(", " + pin)
    if not p:
        return None
    vol, a, b, text, spans = p
    return po.Cite(card, vol, a, b, text, "", spans)


def needed(hand_path):
    """{key: sorted printed pages} the hand list's settleable pairs need (STYLE 1)."""
    import csv
    out = collections.defaultdict(collections.Counter)
    with open(hand_path, encoding="utf-8") as f:
        rows = list(csv.reader(f, delimiter="\t"))[1:]
    for r in rows:
        if not r[4].startswith(SETTLE):
            continue
        card, pins = r[3].split(": ", 1)
        for pin in pins.split(" | "):
            c = pin_cite(card, pin)
            if not c or (card, c.vol) not in VOLUMES or c.last - c.first >= MAXSPAN:
                continue
            out[VOLUMES[(card, c.vol)][0]].update(range(c.first, c.last + 1))
    return {k: sorted(v) for k, v in out.items()}


FOLIO = re.compile(r"(?<![\d.])(\d{1,4})(?![\d.年月日周时号期%])")


def read_folio(text, expected):
    """The page's own number, from its first or last two lines (STYLE 2): the number standing alone nearest the page
    expected, within sixty; None where none."""
    lines = [x for x in text.splitlines() if x.strip()]
    cands = []
    for x in lines[:2] + lines[-2:]:
        cands += [int(m.group(1)) for m in FOLIO.finditer(x)]
    cands = [c for c in cands if abs(c - expected) <= 60]
    return min(cands, key=lambda c: abs(c - expected)) if cands else None


def _read_pdf_page(pdf, n, lang, work):
    """The text of PDF page n: the text layer (English) or tesseract on a 200 dpi rendering (STYLE 1)."""
    if lang == "en":
        r = subprocess.run(["pdftotext", "-layout", "-f", str(n), "-l", str(n), pdf, "-"], capture_output=True)
        return r.stdout.decode("utf-8", "replace")
    stem = os.path.join(work, f"r{n}")
    subprocess.run(["pdftoppm", "-f", str(n), "-l", str(n), "-r", "200", "-gray", "-png", "-singlefile", pdf, stem],
                   check=True, capture_output=True)
    env = dict(os.environ, OMP_THREAD_LIMIT="1")
    r = subprocess.run(["tesseract", stem + ".png", "-", "-l", "chi_sim", "--psm", "6"], capture_output=True, env=env)
    os.remove(stem + ".png")
    return r.stdout.decode("utf-8", "replace")


def ocr(key, pdf, texts, pages, jobs=4, maxpdf=None):
    """Read the printed pages of one volume into texts/KEY/ (STYLE 2): index.json maps a printed page to its PDF page
    and how its folio stood ('ok', 'unread'); each PDF page's text in pdf-N.txt."""
    card_vol = KEYS[key]
    _, offset, lang = VOLUMES[card_vol]
    d = os.path.join(texts, key)
    os.makedirs(d, exist_ok=True)
    ip = os.path.join(d, "index.json")
    index = json.load(open(ip)) if os.path.exists(ip) else {}

    def text_of(n):
        f = os.path.join(d, f"pdf-{n}.txt")
        if n < 1 or (maxpdf and n > maxpdf):
            return ""
        if not os.path.exists(f):
            t = _read_pdf_page(pdf, n, lang, d)
            with open(f, "w", encoding="utf-8") as g:
                g.write(t)
        return open(f, encoding="utf-8").read()

    todo = {p: p + offset for p in pages if str(p) not in index}
    tried = {}
    for _round in range(5):
        if not todo:
            break
        with concurrent.futures.ThreadPoolExecutor(jobs) as ex:
            got = dict(zip(todo, ex.map(text_of, [n for n in todo.values()])))
        nxt = {}
        for p, n in todo.items():
            f = read_folio(got[p], p)
            if f == p:
                index[str(p)] = {"pdf": n, "folio": "ok"}
            elif f is not None and _round < 3 and 0 < n + (p - f) and (maxpdf is None or n + (p - f) <= maxpdf):
                nxt[p] = n + (p - f)
            else:
                index[str(p)] = {"pdf": n, "folio": "unread"}
        for p in [int(q) for q, w in index.items() if w["folio"] == "unread"]:
            n = index[str(p)]["pdf"]           # no folio: try the offset of the nearest pages whose folio was read
            if _round >= 4 or p not in pages:
                continue
            for m in _near_deltas(index, p):
                m += p
                if m != n and m not in tried.setdefault(p, {n}) and 0 < m and (maxpdf is None or m <= maxpdf):
                    tried[p].add(m)
                    nxt[p] = m
                    del index[str(p)]
                    break
        todo = nxt
    with open(ip, "w") as g:
        json.dump(index, g, indent=0, sort_keys=True)
    return index


def _near_deltas(index, p):
    """The offsets (PDF less printed) of the nearest pages below and above p whose folio was read."""
    ok = sorted(int(q) for q, w in index.items() if w["folio"] == "ok")
    i = bisect.bisect_left(ok, p)
    out = []
    for q in ok[max(0, i - 1):i + 1]:
        d = index[str(q)]["pdf"] - q
        if d not in out:
            out.append(d)
    return out


class Texts:
    """The page texts read by `ocr` (STYLE 2): page(key, printed) -> the page's text, or None where its place in the
    copy is not shown."""

    def __init__(self, root):
        self.root = root
        self.index = {}
        for key in KEYS:
            ip = os.path.join(root, key, "index.json") if root else ""
            if root and os.path.exists(ip):
                self.index[key] = {int(k): v for k, v in json.load(open(ip)).items()}
        self._cache = {}

    def page(self, key, p):
        ix = self.index.get(key, {})
        v = ix.get(p)
        if not v:
            return None
        if v["folio"] != "ok" and v["pdf"] - p not in _near_deltas({str(q): w for q, w in ix.items()}, p):
            return None
        k = (key, v["pdf"])
        if k not in self._cache:
            self._cache[k] = open(os.path.join(self.root, key, f"pdf-{v['pdf']}.txt"), encoding="utf-8").read()
        return self._cache[k]

# --------------------------------------------------------------------------------------------------------------------
# STYLE 2-3: a page made into one string, with its headings and units


CJK = "㐀-䶿一-鿿"
NOTE_LINE = re.compile(r"^\s*[\[〔【(（{]\s*\d{1,2}\s*[\]〕】)）}]")
END = "。”！？）)」』\"'：:；;"
ZH_HEAD = re.compile(r"^[\"“”'‘’\s\-—_.,，、*]{0,3}(?:([\dSsOolIZB]{1,2})\s*[月目]\s*)?([\dSsOolIZB]{1,3})\s*[日曰目晶白旦]")
SPAN = -1            # a heading of two dates ("9月29日至10月4日"): its items are not the day's (STYLE 3)
LOOSE_DATE = re.compile(r"(?<=[。”！？])[^\w]{0,2}(\d{1,2})月(\d{1,2})[\u4e00-\u9fff]")   # a date opening a sentence
DIGITISH = str.maketrans("SsOolIZB", "55001128")
ZH_MARK = re.compile(r"^(?:[会人△▲◆◇○●□■◎※][\s，,”\"、:：]|同日|当日|同月|是日|这天|本日)")
NOTE_LINE2 = re.compile(r"^\s*\S{0,3}\s*[，,]?\s*[" + "\u3400-\u4dbf\u4e00-\u9fff" + r"·]{2,8}[，,]\s*(?:时任|当时任|曾任|后任|即|指)")
EN_MONTHS = {m: i + 1 for i, m in enumerate(["january", "february", "march", "april", "may", "june", "july",
                                             "august", "september", "october", "november", "december"])}
WEEKDAY = r"(?:(monday|tuesday|wednesday|thursday|friday|saturday|sunday)[,.]?\s+)?"
EN_HEAD = re.compile(r"^\s*" + WEEKDAY + r"([a-z]+)\.?\s+(\d{1,2})\b", re.I)          # Thursday, January 23; February 6
EN_HEAD_DM = re.compile(r"^\s*" + WEEKDAY + r"(\d{1,2})\s+([a-z]+)\b", re.I)           # 28 March (Macmillan)
EN_MARK = re.compile(r"^\s*(?:[A-Z][A-Z.'\- ]+ AND [A-Z][A-Z.'\- ]+|\d{1,2}:\d\d\s*[AP]\.\s?M\.)\s*$")
Page = collections.namedtuple("Page", "s heads starts lang")   # heads: [(pos, month, day)]; starts: item starts


def strip_page(text, printed):
    """The page's lines without its running head, a folio line and the notes at its foot (STYLE 2)."""
    lines = text.splitlines()
    while lines and not lines[0].strip():
        lines.pop(0)
    if lines:
        first = lines[0]
        compact = re.sub(r"\s", "", first)
        folio = rf"^\s*{printed}(?![\d.年月日周时号期%])|(?<![\d.]){printed}\s*$"
        if (re.search(folio, first) or re.fullmatch(r"\d{0,4}", compact)
                or (len(compact) < 30 and re.search(r"\d{4}年|日记|年谱|大事记|外交|WHITE HOUSE DIARY", first, re.I))):
            lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    if lines and (re.fullmatch(r"\s*\d{1,4}\s*", lines[-1]) or (len(lines[-1].strip()) < 60 and re.search(
            rf"^\s*{printed}\s*/", lines[-1]) and not re.search("[" + CJK + "]", lines[-1]))):
        lines.pop()
    half = len(lines) // 3
    for i in range(half, len(lines)):
        if NOTE_LINE.match(lines[i]) or NOTE_LINE2.match(lines[i]):
            lines = lines[:i]
            break
    return lines


def build(pages_text, lang):
    """One string for the pages' lines in order (STYLE 3): Chinese without spaces; the dated headings that open a line
    after a line that closes a sentence, and the item starts (headings and marks)."""
    s, heads, starts = "", [], []
    for printed, text in pages_text:
        prev_end, blank = True, True
        for raw in strip_page(text, printed):
            line = raw.strip()
            if not line:
                blank = True
                continue
            pos = len(s)
            if lang == "zh":
                m = ZH_HEAD.match(line)
                if m and (prev_end or blank):
                    mo = int(m.group(1).translate(DIGITISH)) if m.group(1) else None
                    span = re.match(r"\s*(?:至|到|—|－|-|～|~)\s*[\d一二三四五六七八九十]", line[m.end():])
                    heads.append((pos, mo, SPAN if span else int(m.group(2).translate(DIGITISH))))
                    starts.append(pos)
                elif prev_end and (blank or ZH_MARK.match(line)):   # a new paragraph, or a mark: a new item
                    starts.append(pos)
                piece = re.sub(r"\s", "", line)
            else:
                hd = en_heading(line)
                if hd:
                    heads.append((pos,) + hd)
                    starts.append(pos)
                elif EN_MARK.match(line):
                    starts.append(pos)
                piece = re.sub(r"\s+", " ", line)
                if piece[-1:] in "-¬" and len(piece) > 1 and piece[-2].isalpha():
                    piece = piece[:-1]
                else:
                    piece += " "
            s += piece
            prev_end, blank = line[-1] in END, False
    return Page(s, heads, starts, lang)


def en_heading(line):
    """(month, day) of an English dated heading (STYLE 3): a weekday and a date, or a date alone on a short line
    ("February 6", "28 March"); None otherwise."""
    short = len(line.strip()) <= 26
    m = EN_HEAD.match(line)
    if m and m.group(2).lower() in EN_MONTHS and (m.group(1) or short):
        return EN_MONTHS[m.group(2).lower()], int(m.group(3))
    m = EN_HEAD_DM.match(line)
    if m and m.group(3).lower() in EN_MONTHS and (m.group(1) or short):
        return EN_MONTHS[m.group(3).lower()], int(m.group(2))
    return None


def _month_ok(read, month):
    """A heading's month as read agrees with the entry's: the same, or the OCR's slip ("1" for 11, "55" for 5)."""
    return read is None or read == month or str(read) in str(month) or (read > 12 and str(month) in str(read))


def fix_heads(heads):
    """The headings' days with the OCR's slips mended where the order of the days shows them (STYLE 3): a day past 31
    ("1月56日" for 1月6日) is the one of its digits that falls between the days before and after it; none fitting, it
    is not known (None)."""
    out = list(heads)
    for i, (pos, mo, d) in enumerate(out):
        if d == SPAN:
            continue
        prev = next((h[2] for h in reversed(out[:i]) if h[2] and 1 <= h[2] <= 31), None)
        nxt = next((h[2] for h in out[i + 1:] if 1 <= h[2] <= 31), None)
        if 1 <= d <= 31 and not (prev is not None and nxt is not None and prev <= nxt and not prev <= d <= nxt):
            continue
        lo, hi = (prev or 0), (nxt or 32)
        fits = {int(x) for x in {str(d)[1:], str(d)[:-1], str(d)[0], str(d)[-1]} if x and lo < int(x) < hi}
        if len(fits) > 1:                        # the diary's next day, or the day before the next
            fits = {x for x in fits if x in ((prev or -9) + 1, (nxt or 99) - 1)}
        if not fits and prev is not None and nxt is not None and nxt - prev == 2:
            fits = {prev + 1}                    # "4月1日" between the 10th and the 12th
        out[i] = (pos, mo, fits.pop() if len(fits) == 1 else None)
    return out


def section(pg, month, day, need_head=False):
    """(from, to) of the day's part of the text (STYLE 3), or None."""
    hs = fix_heads(pg.heads)
    mine = [h for h in hs if h[2] == day and _month_ok(h[1], month)]
    if not mine:                                 # a heading not read, between the day before and the day after
        for i, h in enumerate(hs):
            if h[2] is None and _month_ok(h[1], month):
                prev = next((x[2] for x in reversed(hs[:i]) if x[2] and x[2] > 0), 0)
                nxt = next((x[2] for x in hs[i + 1:] if x[2] and x[2] > 0), 32)
                if prev < day < nxt:
                    mine.append(h)
        mine = mine[:1] if len(mine) == 1 else []
    if mine:
        start = mine[0][0]
        end = next((h[0] for h in hs if h[0] > start and h[2] != day), len(pg.s))
        return start, _loose_end(pg, start, end, month, day)
    if need_head or not hs or hs[0][2] in (None, SPAN):
        return None
    first = hs[0]
    later = first[2] > day if first[1] in (None, month) else first[1] > month
    if first[1] is not None and first[1] < month and month - first[1] > 6:   # December to January
        later = True
    if not later or _loose_end(pg, 0, first[0], month, day) != first[0]:   # a heading the OCR broke: not sure
        return None
    return 0, first[0]


def _loose_end(pg, lo, hi, month, day):
    """Where a date of another day opens a sentence between lo and hi (a heading the OCR did not set on its own line),
    or hi."""
    if pg.lang != "zh":
        return hi
    for m in LOOSE_DATE.finditer(pg.s, lo, hi):
        if int(m.group(1)) == month and int(m.group(2)) != day:
            return m.start()
    return hi


def units(pg, lo, hi, diary):
    """The unit boundaries within (lo, hi) (STYLE 5): item starts; for a diary, sentence ends too."""
    b = {lo}
    b.update(x for x in pg.starts if lo < x < hi)
    if diary:
        ends = "。！？" if pg.lang == "zh" else ".!?"
        for i in range(lo, hi):
            if pg.s[i] in ends:
                b.add(i + 1)
    return sorted(b)

# --------------------------------------------------------------------------------------------------------------------
# STYLE 4: an entry's terms


COUNTRIES = {
    "Albania": "阿尔巴尼亚", "Albanian": "阿尔巴尼亚", "Algeria": "阿尔及利亚", "Algerian": "阿尔及利亚",
    "Afghanistan": "阿富汗", "Afghan": "阿富汗", "Burma": "缅甸", "Burmese": "缅甸", "Cambodia": "柬埔寨",
    "Cambodian": "柬埔寨", "Ceylon": "锡兰", "Cuba": "古巴", "Cuban": "古巴", "Czechoslovakia": "捷克斯洛伐克",
    "Czechoslovak": "捷克斯洛伐克", "Ghana": "加纳", "Ghanaian": "加纳", "Guinea": "几内亚", "Guinean": "几内亚",
    "Hungary": "匈牙利", "Hungarian": "匈牙利", "India": "印度", "Indian": "印度", "Indonesia": "印度尼西亚",
    "Indonesian": "印度尼西亚", "Japan": "日本", "Japanese": "日本", "Korea": "朝鲜", "Korean": "朝鲜",
    "Laos": "老挝", "Lao": "老挝", "Laotian": "老挝", "Mali": "马里", "Malian": "马里", "Mongolia": "蒙古",
    "Mongolian": "蒙古", "Nepal": "尼泊尔", "Nepalese": "尼泊尔", "Pakistan": "巴基斯坦", "Pakistani": "巴基斯坦",
    "Poland": "波兰", "Polish": "波兰", "Romania": "罗马尼亚", "Romanian": "罗马尼亚", "Bulgaria": "保加利亚",
    "Bulgarian": "保加利亚", "Vietnam": "越南", "Vietnamese": "越南", "DRV": "越南", "Soviet": "苏联",
    "USSR": "苏联", "Russia": "苏联", "Britain": "英国", "British": "英国", "France": "法国", "French": "法国",
    "Egypt": "埃及", "Egyptian": "埃及", "UAR": "阿联", "Iraq": "伊拉克", "Iraqi": "伊拉克", "Syria": "叙利亚",
    "Yemen": "也门", "Yemeni": "也门", "Morocco": "摩洛哥", "Moroccan": "摩洛哥", "Tunisia": "突尼斯",
    "Sudan": "苏丹", "Sudanese": "苏丹", "Somalia": "索马里", "Somali": "索马里", "Ethiopia": "埃塞俄比亚",
    "Kenya": "肯尼亚", "Tanzania": "坦桑尼亚", "Tanganyika": "坦噶尼喀", "Zanzibar": "桑给巴尔", "Uganda": "乌干达",
    "Congo": "刚果", "Congolese": "刚果", "Cameroon": "喀麦隆", "Nigeria": "尼日利亚", "Senegal": "塞内加尔",
    "Zambia": "赞比亚", "Mauritania": "毛里塔尼亚", "Chile": "智利", "Chilean": "智利", "Brazil": "巴西",
    "Brazilian": "巴西", "Mexico": "墨西哥", "Mexican": "墨西哥", "Argentina": "阿根廷", "Venezuela": "委内瑞拉",
    "Norway": "挪威", "Norwegian": "挪威", "Sweden": "瑞典", "Swedish": "瑞典", "Denmark": "丹麦", "Danish": "丹麦",
    "Finland": "芬兰", "Finnish": "芬兰", "Switzerland": "瑞士", "Swiss": "瑞士", "Netherlands": "荷兰",
    "Dutch": "荷兰", "Italy": "意大利", "Italian": "意大利", "Austria": "奥地利", "Austrian": "奥地利",
    "Canada": "加拿大", "Canadian": "加拿大", "Australia": "澳大利亚", "Australian": "澳大利亚",
    "New Zealand": "新西兰", "Iceland": "冰岛", "Belgium": "比利时", "Belgian": "比利时", "Germany": "德国",
    "German": "德国", "GDR": "民主德国", "East German": "民主德国", "Yugoslavia": "南斯拉夫", "Yugoslav": "南斯拉夫",
    "Turkey": "土耳其", "Turkish": "土耳其", "Iran": "伊朗", "Iranian": "伊朗", "Thailand": "泰国", "Thai": "泰国",
    "Philippines": "菲律宾", "Malaya": "马来亚", "Malaysia": "马来西亚", "Singapore": "新加坡", "Kuwait": "科威特",
    "Lebanon": "黎巴嫩", "Jordan": "约旦", "Tibet": "西藏", "Tibetan": "西藏", "Hong Kong": "香港", "Macao": "澳门",
    "Taiwan": "台湾", "Sikkim": "锡金", "Bhutan": "不丹", "Zimbabwe": "津巴布韦", "Angola": "安哥拉",
    "Mozambique": "莫桑比克", "Rwanda": "卢旺达", "Burundi": "布隆迪", "Dahomey": "达荷美", "Togo": "多哥",
    "Niger": "尼日尔", "Upper Volta": "上沃尔特", "Ecuador": "厄瓜多尔", "Bolivia": "玻利维亚", "Uruguay": "乌拉圭",
    "Colombia": "哥伦比亚", "Peru": "秘鲁", "Spain": "西班牙", "Portugal": "葡萄牙", "Greece": "希腊",
    "Cyprus": "塞浦路斯", "Nasser": "纳赛尔", "Sihanouk": "西哈努克", "Sukarno": "苏加诺", "Khrushchev": "赫鲁晓夫",
    "Kim Il Sung": "金日成", "Ho Chi Minh": "胡志明", "Nehru": "尼赫鲁", "Ne Win": "奈温", "Nkrumah": "恩克鲁玛",
    "Touré": "杜尔", "Keita": "凯塔", "Ben Bella": "本·贝拉", "Ayub Khan": "阿尤布", "Bandaranaike": "班达拉奈克",
    "Mahendra": "马亨德拉", "Souvanna Phouma": "富马", "Souphanouvong": "苏发努冯", "Enver Hoxha": "霍查",
    "Hoxha": "霍查", "Shehu": "谢胡", "Pham Van Dong": "范文同", "Phạm Văn Đồng": "范文同", "Le Duan": "黎笋",
    "Lê Duẩn": "黎笋", "Võ Nguyên Giáp": "武元甲", "Kosygin": "柯西金", "Brezhnev": "勃列日涅夫",
    "Mikoyan": "米高扬", "Castro": "卡斯特罗", "Guevara": "格瓦拉", "Snow": "斯诺", "Strong": "斯特朗",
    "Montgomery": "蒙哥马利", "Liu Ningyi": "刘宁一",
}
VOCAB = {   # common English words of the lines and the characters a chronology or a diary writes for them (STYLE 4)
    r"football|soccer": ["足球"], r"basketball": ["篮球"], r"table tennis|ping-pong": ["乒乓"], r"swims?|swimming":
    ["游泳"], r"films?|movies?": ["电影"], r"opera": ["京剧", "戏剧"], r"banquet": ["宴会"], r"receptions?":
    ["招待会"], r"telegrams?|cables?": ["电报", "致电"], r"Politburo": ["政治局"], r"Standing Committee": ["常委"],
    r"Secretariat": ["书记处"], r"State Council": ["国务院"], r"Military Affairs Commission": ["军委"],
    r"Supreme State Conference": ["最高国务会议"], r"National People's Congress": ["人大", "人民代表大会"],
    r"Foreign Ministry": ["外交部"], r"ambassador": ["大使"], r"chargé": ["代办"], r"delegation": ["代表团"],
    r"airport": ["机场"], r"train": ["火车", "专列"], r"plane|flies|flew": ["飞机", "飞抵"], r"hospital": ["医院"],
    r"Great Hall": ["人民大会堂"], r"Zhongnanhai": ["中南海"], r"Diaoyutai": ["钓鱼台"], r"Beidaihe": ["北戴河"],
    r"Huairen Hall": ["怀仁堂"], r"Tiananmen": ["天安门"], r"Xinhua": ["新华"], r"People's Daily": ["人民日报"],
    r"Red Flag": ["红旗"], r"Red Guards?": ["红卫兵"], r"communiqué": ["公报"], r"joint statement": ["联合声明"],
    r"treaty": ["条约"], r"agreement": ["协定"], r"boundary|border": ["边界"], r"nuclear|atomic": ["核武器", "核试验", "原子"],
    r"missile": ["导弹"], r"satellite": ["卫星"], r"Mao": ["主席", "毛泽东"], r"Liu Shaoqi": ["少奇"],
    r"Zhou Enlai": ["总理", "恩来"], r"Deng Xiaoping": ["小平"], r"Peng Zhen": ["彭真"], r"Chen Yi": ["陈毅"],
    r"Zhu De": ["朱德", "朱总"], r"Lin Biao": ["林彪"], r"Li Fuchun": ["富春"], r"Li Xiannian": ["先念"],
    r"Kang Sheng": ["康生"], r"Chen Boda": ["伯达"], r"Peng Dehuai": ["彭德怀"], r"Luo Ruiqing": ["罗瑞卿"],
    r"Ye Jianying": ["叶剑英"], r"Chen Yun": ["陈云"], r"Tan Zhenlin": ["谭震林"], r"Bo Yibo": ["薄一波"],
    r"Li Bozhao": ["伯钊"], r"wedding": ["婚礼", "结婚"], r"funeral|memorial": ["追悼", "灵"], r"dies|died": ["逝世", "病故"],
    r"exhibition": ["展览"], r"factory": ["工厂"], r"university": ["大学"], r"commune": ["公社"],
    r"dinner": ["晚饭", "晚餐"], r"lunch": ["午饭", "午餐"], r"documents": ["文件"],
    r"econom(?:y|ic|ics)": ["经济"], r"responsible persons|officials": ["负责人"], r"Planning Commission": ["计委"],
    r"agricultur(?:e|al)|farming": ["农业"], r"industr(?:y|ial)": ["工业"], r"education(?:al)?": ["教育"],
    r"students": ["学生", "学员"], r"foreign affairs": ["外事"], r"Bandung": ["万隆"], r"Geneva": ["日内瓦"],
    r"Afro-Asian": ["亚非"], r"Moscow": ["莫斯科"], r"Hanoi": ["河内"], r"Peking|Beijing": ["北京"],
    r"Shanghai": ["上海"], r"Hangzhou": ["杭州"], r"Guangzhou|Canton": ["广州"], r"Wuhan": ["武汉"],
    r"Chengdu": ["成都"], r"Tianjin": ["天津"], r"Lushan": ["庐山"], r"Zhengzhou": ["郑州"], r"Changsha": ["长沙"],
}
VOCAB_RX = [(re.compile(rf"\b(?:{k})\b", re.I if k[0].islower() else 0), v) for k, v in VOCAB.items()]
PARTS = {"morning": ["上午"], "noon": ["中午"], "afternoon": ["下午"], "evening": ["晚上"], "night": ["晚上"]}
ZH_DIG = "〇一二三四五六七八九"
MONTHS_RX = r"(Jan\.|Feb\.|Mar\.|Apr\.|May|June|July|Aug\.|Sept\.|Oct\.|Nov\.|Dec\.)"
STOP = set("""The A An And But For In On At To Of By With From After Before During Over Under Into As His Her Their Its
He She They It This That These Those There Here Then When While Where Who What Which Mr Mrs Miss Dr Gen Sen Rep Gov
Jan Feb Mar Apr May June July Aug Sept Oct Nov Dec Monday Tuesday Wednesday Thursday Friday Saturday Sunday
President Vice White House Mrs. Mr. I We Our You One Two Three Lady Bird LBJ Johnson Lyndon""".split())


def zh_num(n):
    """Chinese numerals for 1-99: 17 -> 十七, 30 -> 三十."""
    if n < 10:
        return ZH_DIG[n]
    t, u = divmod(n, 10)
    return ("" if t == 1 else ZH_DIG[t]) + "十" + (ZH_DIG[u] if u else "")


_GLOSS = []
GLOSS_RX = re.compile(r"((?:[A-ZĐÂÊÔƠƯ][\w'’\-À-ỹ]*\.?)(?:\s+(?:[A-ZĐÂÊÔƠƯ][\w'’\-À-ỹ]*|de|van|bin|al|y|la|le|du|von)){0,4})"
                      r"(?:'s|’s)?\s+([" + CJK + r"][" + CJK + r"·・]*)")


def glossary(root=ROOT):
    """{romanized: {characters}} from every list's lines and notes (STYLE 4), read once."""
    if _GLOSS:
        return _GLOSS[0]
    out = collections.defaultdict(collections.Counter)
    import glob
    for f in glob.glob(os.path.join(root, "lists", "**", "*.yaml"), recursive=True):
        try:
            text = open(f, encoding="utf-8").read()
        except OSError:
            continue
        if not re.search("[" + CJK + "]", text):
            continue
        for m in GLOSS_RX.finditer(text):
            k = m.group(1).strip()
            if k.split()[0] in STOP and len(k.split()) == 1:
                continue
            out[k][m.group(2)] += 1
    g = {}
    for k, v in out.items():           # a one-word key only where it is written beside the same characters twice
        keep = {z for z, n in v.items() if len(k.split()) > 1 or (n >= 2 and len(v) == 1)}
        if keep and len(keep) <= 3:
            g[k] = keep
    _GLOSS.append(g)
    return g


def _pieces(run):
    out = []
    for p in re.split(r"[，。、；：“”‘’《》〈〉（）()·・\s「」『』！？,.;:!?\"'\[\]—…-]+", run):
        if len(re.findall("[" + CJK + "]", p)) >= 1 and len(p) >= 2:
            out.append(p)
    return out


_PY = {}


def syllables():
    """Every pinyin syllable (without tones) of the characters in common use."""
    if "set" not in _PY:
        from pypinyin import lazy_pinyin
        _PY["set"] = {x for x in lazy_pinyin([chr(c) for c in range(0x4E00, 0x9FA6)]) if x.isalpha()}
    return _PY["set"]


def split_pinyin(word):
    """A romanized word as pinyin syllables ("Xuefeng": ["xue", "feng"]), or None where it is not pinyin."""
    w = re.sub(r"['’\-]", "", word.lower())
    if not w.isascii() or not w.isalpha():
        return None
    syl, best = syllables(), {0: []}
    for i in range(1, len(w) + 1):
        for j in range(max(0, i - 6), i):
            if j in best and w[j:i] in syl and (i not in best or len(best[j]) + 1 < len(best[i])):
                best[i] = best[j] + [w[j:i]]
    return best.get(len(w))


ENGLISH = set("""He She It An A I Long Men Run Pan Tang Ban Hang Fang Gang Chang Ming Wan Man Hong Kong Bin Lai Sun
Sang Song Ding Dong China Chinese Mali Congo Peru Che Laos Jiang Nan Zhong""".split())


def pinyin_terms(text):
    """'py:' terms for the romanized Chinese names of a line (STYLE 4): two or three capitalized words, each pinyin,
    the first of one or two syllables, two to four syllables in all ("Zhou Ke": py:zhou ke)."""
    out = set()
    words = re.findall(r"[A-Za-z'’\-]+", text)
    for n in (3, 2):
        for i in range(len(words) - n + 1):
            ws = words[i:i + n]
            if not all(w[:1].isupper() for w in ws) or any(w in STOP for w in ws):
                continue
            parts = [split_pinyin(w) for w in ws]
            if not all(parts) or len(parts[0]) > 2:
                continue
            flat = [x for q in parts for x in q]
            if 2 <= len(flat) <= 4 and not all(w in ENGLISH for w in ws):
                out.add("py:" + " ".join(flat))
    return out


def page_pinyin(pg):
    """The pinyin of each character of the page's string (None for any other character), computed once a page."""
    k = id(pg)
    if _PY.get("pg") is not pg:
        from pypinyin import lazy_pinyin
        _PY["pg"], _PY["syl"] = pg, [lazy_pinyin(ch)[0] if re.match("[" + CJK + "]", ch) else None for ch in pg.s]
    del k
    return _PY["syl"]


def _clean(x):
    x = re.sub(r"\{\d+\}", "", x or "")
    x = re.sub(r"\[\[[^\]]+\]\]", "", x)
    x = re.sub(r"\]\([^)]*\)", "]", x)
    return x.replace("*", "")


def source_text(e, ct):
    """The words an entry gives for its item (STYLE 4), in two tiers: (the line and the note's "The words:" sentences,
    the cite's parenthetical). A parenthetical may speak of another entry's act ("the Politburo meeting, its own
    entry"), so its words yield to the line's of another entry (distinct)."""
    first = [_clean(e.get("c"))]
    for s in po._nm().sentences(str(e.get("n") or "")):
        if s.startswith("The words"):
            first.append(_clean(s))
    return " ".join(first), _clean(ct.paren if ct else "")


def _tiers(fn, e, ct, date):
    one, two = source_text(e, ct)
    out = {t: 2 for t in fn(two, ct, date)}
    out.update({t: 1 for t in fn(one, ct, date)})
    return out


def terms_zh(e, ct, date):
    """{term: tier} for a Chinese text (STYLE 4)."""
    return _tiers(_terms_zh, e, ct, date)


def terms_en(e, ct, date):
    """{term: tier} for an English text (STYLE 4)."""
    return _tiers(_terms_en, e, ct, date)


def _terms_zh(text, ct, date):
    out = {}
    for run in re.findall(r"[" + CJK + r"0-9·・，。、；：“”‘’《》]+", text):
        for p in _pieces(run):
            out[p] = max(out.get(p, 0), 1)
            if len(p) > 6:
                for i in range(len(p) - 3):
                    q = p[i:i + 4]
                    if re.search("[" + CJK + "]", q):
                        out.setdefault(q, 1)
    g = glossary()
    words = re.findall(r"[A-Za-zÀ-ỹĐđ'’\-]+", text)
    for n in range(5, 0, -1):
        for i in range(len(words) - n + 1):
            k = " ".join(words[i:i + n])
            k2 = re.sub(r"(?:'s|’s)$", "", k)
            for key in (k, k2):
                for zh in set(g.get(key, ())) | ({COUNTRIES[key]} if key in COUNTRIES else set()):
                    for p in _pieces(zh) + ([zh] if "·" not in zh and len(zh) >= 2 else []):
                        out.setdefault(p, 1)
                    if len(zh) == 3 and 2 <= len(key.split()) <= 3 and re.fullmatch("[" + CJK + "]{3}", zh):
                        out.setdefault(zh[1:], 1)
    for m in re.finditer(MONTHS_RX + r" (\d{1,2})\b", text):
        mo, dd = po.MONTH_NO[m.group(1)], int(m.group(2))
        if f"{date[:4]}-{mo:02d}-{dd:02d}" == date:
            continue
        out[f"{mo}月{dd}日"] = 1
        out[f"{zh_num(mo)}月{zh_num(dd)}日"] = 1
    clocks = [(m.group(1), m.group(2)) for m in re.finditer(
        r"\b(\d{1,2})(?::(\d\d))?\s*(?:[ap]\.m\.|o'clock|(?=\s*(?:to|and|or|–|-)\s*\d{1,2}(?::\d\d)?\s*[ap]\.m\.))", text)]
    for h, mi in clocks:
        h = int(h)
        if mi == "30":
            out[f"{h}时半"] = 1
            out[f"{zh_num(h)}时半"] = 1
        elif mi and mi != "00":
            out[f"{h}时{int(mi)}分"] = 1
        else:
            out[f"{h}时"] = 1
            out[f"{zh_num(h)}时"] = 1
    for m in re.finditer(r"(?<![\d:,.])(\d{2,4})(?![\d:])", re.sub(MONTHS_RX + r" \d{1,2}", "", text)):
        if m.group(1) != date[:4] and not (ct and ct.first - 2 <= int(m.group(1)) <= ct.last + 2):
            out.setdefault(m.group(1), 1)
    out.update({t: 1 for t in pinyin_terms(text)})
    for rx, zh in VOCAB_RX:
        if rx.search(text):
            for z in zh:
                out.setdefault(z, 1)
    for w, zh in PARTS.items():
        if re.search(rf"\b{w}\b", text, re.I):
            for z in zh:
                out.setdefault(z, 1)
    return out


def _terms_en(text, ct, date):
    """Names, numbers, quoted words."""
    out = {}
    for q in re.findall(r'"([^"]{8,})"', text):
        ws = re.findall(r"[A-Za-z']+", q)
        for i in range(len(ws) - 2):
            out[" ".join(ws[i:i + 3])] = 2
    for sent in re.split(r"(?<=[.:;!?])\s+", text):
        ws = re.findall(r"[A-Za-z][A-Za-z'’\-]+", sent)
        for i, w in enumerate(ws):
            w = re.sub(r"(?:'s|’s)$", "", w)
            if i == 0 or not w[0].isupper() or w in STOP or len(w) < 4:
                continue
            out.setdefault(w, 1)
    for m in re.finditer(r"(?<![\d:,.])(\d{2,4})(?![\d:])", re.sub(MONTHS_RX + r" \d{1,2}", "", text)):
        if m.group(1) != date[:4] and not (ct and ct.first - 2 <= int(m.group(1)) <= ct.last + 2):
            out.setdefault(m.group(1), 1)
    return out

# --------------------------------------------------------------------------------------------------------------------
# STYLE 5: finding the items


NUMCH = "0-9〇一二三四五六七八九十百千两"


def find_py(pg, t, lo, hi):
    """Where the pinyin term ('py:zhou ke') stands in the page's string between lo and hi: its syllables in a row."""
    syl, want = page_pinyin(pg), t[3:].split()
    n = len(want)
    return [i for i in range(lo, hi - n + 1) if syl[i] == want[0] and syl[i:i + n] == want]


def find_all(s, t, lo, hi):
    """Where term t stands in s[lo:hi], digits and Chinese numerals not run on into others; English by whole word."""
    out, i = [], s.find(t, lo, hi)
    while i != -1 and i + len(t) <= hi:
        before = s[i - 1] if i > 0 else ""
        after = s[i + len(t)] if i + len(t) < len(s) else ""
        ok = True
        if re.match(f"[{NUMCH}]", t[0]) and re.match(f"[{NUMCH}]", before or " "):
            ok = False
        if re.match(f"[{NUMCH}]", t[-1]) and re.match(f"[{NUMCH}]", after or " "):
            ok = False
        if re.match(r"[A-Za-z0-9]", t[0]) and re.match(r"[A-Za-z0-9]", before or " "):
            ok = False
        if re.match(r"[A-Za-z0-9]", t[-1]) and re.match(r"[A-Za-z0-9]", after or " "):
            ok = False
        if ok:
            out.append(i)
        i = s.find(t, i + 1, hi)
    return out


def distinct(terms):
    """Each entry's terms less those another entry of the group shares or holds at the same tier or a better one (a
    line's word over a parenthetical's; STYLE 4)."""
    out = {}
    for i, ts in terms.items():
        others = [(u, k) for j, us in terms.items() if j != i for u, k in us.items()]
        out[i] = {t: w for t, w in ts.items() if not any((t in u or u in t) and k <= w for u, k in others)}
    return out


def locate(pg, lo, hi, terms, diary):
    """{id: sorted unit indexes holding its counted terms} for the ids found (STYLE 5). A term counts where every
    place it stands in the day's part is in one unit (the item is found once); an entry is found by two terms, or by
    one of three or more Chinese characters from its line, or of four or more from anywhere (in English, a quoted
    run of three words)."""
    bounds = units(pg, lo, hi, diary)
    out = {}
    for i, ts in terms.items():
        hit = []
        for t, tier in ts.items():
            occ = find_py(pg, t, lo, hi) if t.startswith("py:") else find_all(pg.s, t, lo, hi)
            us = {bisect.bisect_right(bounds, p) - 1 for p in occ}
            if len(us) == 1:
                hit.append((us.pop(), t, tier))
        names = {t for _, t, _ in hit}
        kinds = {t for t in names if not any(t != u and t in u for u in names)}
        firsts = {}
        for t in kinds:                         # a name and its pinyin at one place count once
            occ = find_py(pg, t, lo, hi) if t.startswith("py:") else find_all(pg.s, t, lo, hi)
            firsts.setdefault(occ[0], t)
        kinds = set(firsts.values())
        strong = any((n >= 4 or (n >= 3 and tier == 1)) for _, t, tier in hit
                     for n in [len(re.findall("[" + CJK + "]", t)) or (t.count(" ") + 1 if t[:3] == "py:" else 0)]) or any(
            pg.lang == "en" and t.count(" ") >= 2 for _, t, _ in hit)
        if len(kinds) >= 2 or strong:
            out[i] = sorted({u for u, _, _ in hit})
    return out


def order_of(found, a, b):
    """True where a's units all come before b's, False where after, None otherwise (STYLE 5)."""
    if a not in found or b not in found:
        return None
    if found[a][-1] < found[b][0]:
        return True
    if found[b][-1] < found[a][0]:
        return False
    return None

# --------------------------------------------------------------------------------------------------------------------
# STYLE 6-7: the hooks for printed_order.day


class Reader:
    """The page's order for printed_order.day (STYLE 5-7). why[(card, frozenset(pair))] records why a pair of one page
    was left (STYLE 8)."""

    def __init__(self, texts):
        self.texts = texts
        self.why = {}
        self.settled = collections.Counter()
        self.want = set()
        self.promoted = set()                      # (card, id): a cite dated by the heading on its page (STYLE 6)

    def _page(self, card, vol, first, last):
        v = VOLUMES.get((card, vol))
        if not v:
            return None, "the copy not read"
        if last - first >= MAXSPAN:
            return None, "no text"
        key, _, lang = v
        got = []
        for p in range(first, last + 1):
            t = self.texts.page(key, p)
            if t is None:
                return None, "no text"
            got.append((p, t))
        return build(got, lang), lang

    def _carried(self, card, vol, first, last, month, day):
        """(page, (from, to)) where the cited pages carry no heading before their first and the last heading on the
        pages before (BACK at most) is the entry's day (STYLE 3: the day carried over); (None, None) otherwise. A page
        before that has not been read is asked for (self.want)."""
        key, _, lang = VOLUMES[(card, vol)]
        prior = []
        for q in range(first - 1, max(0, first - 1 - BACK), -1):
            t = self.texts.page(key, q)
            if t is None:
                self.want.add((key, q))
                return None, None
            prior.insert(0, (q, t))
            if build([(q, t)], lang).heads:
                break
        else:
            return None, None
        cited = [(q, self.texts.page(key, q)) for q in range(first, last + 1)]
        before, pg = build(prior, lang), build(prior + cited, lang)
        hs = fix_heads(pg.heads)
        k = len(before.s)
        last_before = [h for h in hs if h[0] < k]
        if not last_before or last_before[-1][2] != day or not _month_ok(last_before[-1][1], month):
            return None, None
        end = next((h[0] for h in hs if h[0] >= k), len(pg.s))
        return pg, (k, end)

    def text_order(self, card, got, es, date):
        """{(a, b): True} for the pairs of one page the text orders (STYLE 5)."""
        out = {}
        ids = sorted(got)
        pairs = [(a, b) for i, a in enumerate(ids) for b in ids[i + 1:]
                 if po.before(got[a], got[b]) is None and po.before(got[b], got[a]) is None]
        groups = collections.defaultdict(list)
        for a, b in pairs:
            ca, cb = got[a], got[b]
            if ca.vol != cb.vol or ca.vol == "?":
                continue
            groups[(ca.vol, min(ca.first, cb.first), max(ca.last, cb.last))].append((a, b))
        mo, dd = int(date[5:7]), int(date[8:10])
        diary = po.WORKS.get(card) == "diary"
        for (vol, first, last), prs in groups.items():
            pg, lang = self._page(card, vol, first, last)
            if pg is None:
                for a, b in prs:
                    self.why[(card, frozenset((a, b)))] = "one page: " + lang
                continue
            sec = section(pg, mo, dd)
            if sec is None and not pg.heads:
                pg2, sec = self._carried(card, vol, first, last, mo, dd)
                pg = pg2 or pg
            if sec is None:
                for a, b in prs:
                    self.why[(card, frozenset((a, b)))] = "one page: the day's heading not found"
                continue
            group = [i for i in ids if got[i].vol == vol and got[i].first <= last and got[i].last >= first]
            tf = terms_zh if lang == "zh" else terms_en
            terms = distinct({i: tf(es[i], got[i], date) for i in group})
            found = locate(pg, sec[0], sec[1], terms, diary)
            for a, b in prs:
                o = order_of(found, a, b)
                if o is True:
                    out[(a, b)] = True
                elif o is False:
                    out[(b, a)] = True
                else:
                    self.why[(card, frozenset((a, b)))] = (
                        "one page: an item not found" if a not in found or b not in found else
                        "one page: one item" if found[a] == found[b] and len(found[a]) == 1 else
                        "one page: the order unclear")
        return out

    def dated(self, card, e, ct, entries):
        """The page shows the entry's item under its own dated heading (STYLE 6)."""
        if ct.vol == "?":
            return False
        pg, lang = self._page(card, ct.vol, ct.first, ct.last)
        if pg is None:
            return False
        date = str(e["date"])
        sec = section(pg, int(date[5:7]), int(date[8:10]), need_head=True)
        if sec is None:
            pg2, sec = self._carried(card, ct.vol, ct.first, ct.last, int(date[5:7]), int(date[8:10]))
            pg = pg2 or pg
        if sec is None:
            return False
        tf = terms_zh if lang == "zh" else terms_en
        group = {}
        for x in entries:
            c2 = po.cites(x.get("n")).get(card)
            if c2 and c2.vol == ct.vol and c2.first <= ct.last and c2.last >= ct.first:
                group[x["id"]] = tf(x, c2, str(x.get("date")))
        group[e["id"]] = tf(e, ct, date)
        found = locate(pg, sec[0], sec[1], distinct(group), po.WORKS.get(card) == "diary")
        if e["id"] in found:
            self.settled["dated"] += 1
            self.promoted.add((card, e["id"]))
            return True
        return False

# --------------------------------------------------------------------------------------------------------------------
# the sweep


def sweep(texts_root, hand_in=HAND_IN, patch=PATCH, hand_out=HAND_OUT, stats=False):
    from tools.bib import store
    reader = Reader(Texts(texts_root))
    s = store.Series(ROOT)
    lst = s.lists["cal"]
    alias, days = {}, collections.defaultdict(list)
    for _, e in lst.entries():
        for x in e.get("aliases") or []:
            alias[x] = e["id"]
        d = str(e.get("date") or "")
        if "when" in e and len(d) == 10:
            days[d].append(e)
    held = collections.defaultdict(list)
    for later, earlier, c in po.load_held(os.path.join(ROOT, po.HELD)):
        held[later.split(".")[1]].append((later, alias.get(earlier, earlier), c))
    noted = po.noted_days(ROOT)
    links, hand, counts = [], [], collections.Counter()
    for d in sorted(days):
        es = days[d]
        if len(es) < 2:
            continue
        ids = {e["id"] for e in es}
        existing = {e["id"]: {alias.get(f, f) for f in store.as_list(e.get("follows"))} & ids for e in es}
        ls, hs, c = po.day(es, existing, held.get(d, ()), noted, text_order=reader.text_order, dated=reader.dated)
        links += ls
        hand += hs
        counts.update(c)
    hand = [label(h, reader) for h in hand]
    with open(os.path.join(texts_root, "want.txt"), "w") as f:
        f.write("".join(f"{k} {q}\n" for k, q in sorted(reader.want)))
    old = old_pairs(os.path.join(ROOT, hand_in))
    kept = [h for h in hand if (frozenset((h.later, h.earlier)), h.card) in old]
    new_rows = [h for h in hand if (frozenset((h.later, h.earlier)), h.card) not in old]
    all_ops = ops(links, reader.promoted)
    with open(os.path.join(ROOT, patch), "w", encoding="utf-8") as f:
        f.write(render_patch(all_ops))
    with open(os.path.join(ROOT, hand_out), "w", encoding="utf-8") as f:
        f.write(po.render_hand(kept + new_rows))
    if stats:
        print(f"links {len(links)}  ops {len(all_ops)}  hand {len(kept) + len(new_rows)} (new rows {len(new_rows)})")
        print("by work:", collections.Counter(l.card for ls in links for l in ls).most_common())
        print("hand by reason:", collections.Counter(re.sub(r" \(.*", "", h.reason) for h in kept + new_rows).most_common())
        print("new rows:", collections.Counter(re.sub(r" \(.*", "", h.reason) for h in new_rows).most_common())
        print("dated:", dict(reader.settled), "counts:", dict(counts))
    return links, kept + new_rows, all_ops, reader


def basis(links, promoted):
    """The op's basis (STYLE 7): the first script's (printed_order.basis), and where a cite takes part by the heading
    on its page (STYLE 6), its work's pinpoints followed by "under the day's heading"."""
    b = po.basis(links)
    for l in links:
        if (l.card, l.later) in promoted or (l.card, l.earlier) in promoted:
            vol = l.pa.vol + ", " if l.pa.vol else ""
            head = f"[[{l.card}]], {vol}"
            i = b.find(head)
            j = b.find(")", i) if i >= 0 else -1
            semi = b.find(";", i) if i >= 0 else -1
            end = min(x for x in (j, semi) if x >= 0) if j >= 0 or semi >= 0 else -1
            if end >= 0 and "under the day's heading" not in b[i:end]:
                b = b[:end] + ", under the day's heading" + b[end:]
    return b


def ops(links, promoted=()):
    """The patch's ops (printed_order.ops, with basis above)."""
    by = collections.OrderedDict()
    for ls in links:
        by.setdefault((ls[0].later, basis(ls, promoted)), []).append(ls[0].earlier)
    return [{"id": later, "add": earlier, "basis": b} for (later, b), earlier in by.items()]


def label(h, reader):
    """A pair of one page the text left: why (STYLE 8)."""
    if h.reason in ("same page", "pages overlap"):
        w = reader.why.get((h.card, frozenset((h.later, h.earlier))))
        if w:
            return h._replace(reason=w)
        if (h.card, h.pa.vol if h.pa else None) not in VOLUMES:
            return h._replace(reason=h.reason + ": no copy read")
    if h.reason == "the pages give the other order" and h.source == "held":
        return h._replace(reason="the page's text gives the other order")
    return h


def old_pairs(path):
    import csv
    with open(path, encoding="utf-8") as f:
        rows = list(csv.reader(f, delimiter="\t"))[1:]
    return {(frozenset((r[0], r[1])), r[3].split(": ", 1)[0]) for r in rows}


def render_patch(all_ops):
    by = "the script tools/sequence/page_order.py (owner-rulings 93), Nov. 29, 2026; no reader yet"
    lines = ["# The order on the page, by script (owner-rulings 93; queue item 22b, the second script): "
             "tools/sequence/page_order.py, its STYLE; the pairs left, notes/sequence/printed-hand-2-2026-11-29.tsv; "
             "the counts, notes/sequence/page-order-2026-11-29.md.",
             "patch: 2026-11-29-sequence-page-order", f"by: {po._q(by)}", "ops:"]
    month = None
    for o in all_ops:
        m = o["id"].split(".")[1][:7]
        if m != month:
            month = m
            lines.append(f"# {m}")
        lines.append(f"- follows: {{id: {o['id']}, add: [{', '.join(o['add'])}], basis: {po._q(o['basis'])}}}")
    return "\n".join(lines) + "\n"


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    a1 = sub.add_parser("pages")
    a1.add_argument("--hand", default=HAND_IN)
    a2 = sub.add_parser("ocr")
    a2.add_argument("key")
    a2.add_argument("pdf")
    a2.add_argument("--texts", required=True)
    a2.add_argument("--hand", default=HAND_IN)
    a2.add_argument("--jobs", type=int, default=4)
    a3 = sub.add_parser("sweep")
    a3.add_argument("--texts", required=True)
    a3.add_argument("--hand", default=HAND_IN)
    a3.add_argument("--patch", default=PATCH)
    a3.add_argument("--out", default=HAND_OUT)
    a3.add_argument("--stats", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "pages":
        for k, v in needed(os.path.join(ROOT, a.hand)).items():
            print(k, len(v), v[0], v[-1])
    elif a.cmd == "ocr":
        pages = needed(os.path.join(ROOT, a.hand)).get(a.key, [])
        want = os.path.join(a.texts, "want.txt")
        if os.path.exists(want):               # the pages before, asked for by the sweep (STYLE 3)
            pages = sorted(set(pages) | {int(q) for k, q in (x.split() for x in open(want) if x.strip()) if k == a.key})
        r = subprocess.run(["pdfinfo", a.pdf], capture_output=True, text=True)
        m = re.search(r"Pages:\s+(\d+)", r.stdout)
        ix = ocr(a.key, a.pdf, a.texts, pages, a.jobs, int(m.group(1)) if m else None)
        print(a.key, len(pages), collections.Counter(v["folio"] for v in ix.values()))
    else:
        sweep(a.texts, a.hand, a.patch, a.out, a.stats)


if __name__ == "__main__":
    main()
