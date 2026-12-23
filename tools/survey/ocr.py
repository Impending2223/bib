"""The text of a copy on the Drive, page by page: its own text layer where that is sound, else OCR of every page.

The assignment of Dec. 16, 2026 (the survey of the Drive's copies): fetch a copy, make its text, save the text to
the Drive beside the copy as `<copy's name>.ocr.txt`, record the file in the work's book-check file, and count the
years 1960 to 1970 page by page.

    python3 tools/survey/ocr.py run DRIVE_ID --name "COPY NAME.pdf" --lang chi_sim --dir SCRATCH
    python3 tools/survey/ocr.py years SCRATCH                    # the years 1960-1970 by page, as TSV
    python3 tools/survey/ocr.py record BOOKCHECK.md --dir SCRATCH --text-id ID [--heading "## Vol. 37"]

`run` is resumable: a page already done (SCRATCH/pages/NNNN.txt) is not done again, so a run cut off is started
again with the same line. Start it in the background and let it run to the end; it logs to SCRATCH/run.log. The
upload is not done here: this machine holds no Drive credentials of its own. `run` ends by printing the file
reference the Drive connector's create_file takes (`sha256:HEX:PATH`); after the upload, `record` writes the new
file's Drive id into the book-check file. Where the book-check file already gives an OCR text's Drive id for the
copy, the text is uploaded over that file (the connector's update_file), never as a second file: the owner must
approve each trash on the Drive, file by file, so no step may leave a file to be trashed (reading-a-copy.md, s. 8).

STYLE (keep it):
 1. Fetch with curl from Drive's download address (notes/guide/reading-a-copy.md, section 3), into SCRATCH only,
    never the repository. An HTML answer (a sign-in page, "Quota exceeded") stops the run with that said.
 2. The text layer is used when it is sound: at least 80 per cent of pages carry 100 or more characters, and of
    those characters at least 90 per cent are letters, digits, punctuation or (for a Chinese copy) CJK, with no
    U+FFFD. A scan from Duxiu/SuperStar has none; it is OCRed.
 3. OCR: each page rendered by pdftoppm in grey at the scan's own resolution (pdfimages -list's x-ppi of the page's
    one image; 300 dpi where a page has none or several), then tesseract in the copy's language, --psm 3,
    preserve_interword_spaces; one tesseract a core (OMP_THREAD_LIMIT=1). The scan's own resolution read better
    than 300 or 400 dpi on the test page of vol. 37 (fewer 自 read as 目). Each page image is deleted when read.
 4. The printed page is read from the page's first line (a running head ending or starting with a number, or a
    number alone). A number read that disagrees with the pages on both sides, when they agree with each other, is
    a misreading: the page takes the number their offset gives, marked "inferred". A page with no number read
    takes the offset of its nearest pages on both sides when they agree, also "inferred". Else "printed p. ?":
    where the numbering changes (front matter to text), and the pages at either end (a cover, the scanner's page).
 5. The text file: a head (copy, Drive id, method, language, date), then each page under its marker line
        ==== PDF p. 50 | printed p. 35 ====
        ==== PDF p. 51 | printed p. 36 (inferred) ====
    and the page's text as OCR gave it, unedited. UTF-8, Unix newlines.
 6. Years: 1960 to 1970 counted in each page's text, the running head left out (it carries the volume's month on
    every page). Both Arabic (1961) and Chinese numerals (一九六一, whitespace inside ignored), the zero as any
    of 〇 ○ 零 and the letters O o D Q and 0 that OCR puts for it, and one stray mark (@ © ® · •)
    passed over before the last numeral (vol. 37: "一九六@〇" twice in five pages). A range's end counts too
    (一九六〇——六一年度: 1960 and 1961; OCR reads the dash as 一 or 一一, or loses it), and a short year standing alone
    (六〇年, the year 1960; 五八年 is out of the span). Where OCR loses "一——" in "一九六一——六二" the count reads
    1966 (vol. 37, PDF 167): read the page before trusting a year outside the volume's span.
 7. record: one paragraph, "**The OCR text.**", under the heading given (appended at the end if the heading is not
    there); a second record of the same Drive id changes nothing.
"""
import argparse
import collections
import concurrent.futures
import datetime
import hashlib
import json
import os
import re
import resource
import subprocess
import sys
import time

DOWNLOAD = "https://drive.usercontent.google.com/download?id={id}&export=download&confirm=t"

# ---------------------------------------------------------------------------------------------- pure parts


CJK = re.compile(r"[　-〿㐀-䶿一-鿿＀-￯]")


def layer_sound(pages, cjk=False, min_chars=100, share_pages=0.8, share_good=0.9):
    """Is a text layer (a list of each page's text) sound enough to stand for the copy (STYLE 2)?"""
    if not pages:
        return False
    full = 0
    for t in pages:
        chars = [c for c in t if not c.isspace()]
        if len(chars) < min_chars or "�" in t:
            continue
        good = sum(1 for c in chars if c.isalnum() and (c.isascii() or not cjk or CJK.match(c))
                   or (cjk and CJK.match(c)) or c in ".,;:!?'\"()[]-–—/%&*$§")
        if good / len(chars) >= share_good:
            full += 1
    return full / len(pages) >= share_pages


FOLIO = [re.compile(r"^\s*(\d{1,4})\s*$"),                       # a number alone
         re.compile(r"^\s*(\d{1,4})(?:\s{2,}\S|\s\S.{6,})"),       # a number, then the running head
         re.compile(r"\S\s{2,}(\d{1,4})\s*$")]                    # the running head, then a number


def read_folio(text):
    """The printed page number on a page's first non-empty line, or None."""
    for line in text.splitlines():
        if line.strip():
            for rx in FOLIO:
                m = rx.search(line)
                if m:
                    return int(m.group(1))
            return None
    return None


def _mode(vals):
    return collections.Counter(vals).most_common(1)[0][0] if vals else None


def assign_folios(read, near=4, reach=6):
    """read: {pdf page: number read or None}. Returns {pdf page: (printed or None, inferred?)} (STYLE 4).

    A number read stands when a page within `near` on either side has the same offset (PDF page less printed), or
    when the two sides do not agree with each other (a change of numbering: front matter to text). It is replaced
    only when both sides agree on another offset (a misreading). A page with no number read takes its nearest
    accepted pages' offset, within `reach` on each side, when the two agree; else it is "?" (a boundary, an end)."""
    offs = {p: p - n for p, n in read.items() if n is not None}
    acc, out = {}, {}
    for p in sorted(offs):
        left = [offs[q] for q in range(p - 1, p - near - 1, -1) if q in offs]      # nearest first: a tie goes
        right = [offs[q] for q in range(p + 1, p + near + 1) if q in offs]         # to the nearer page
        if offs[p] in left or offs[p] in right:
            acc[p] = offs[p]
        elif left and right and _mode(left) == _mode(right) and p - _mode(left) >= 1:
            out[p] = (p - _mode(left), True)
        else:
            acc[p] = offs[p]
    for p in sorted(read):
        if p in acc:
            out[p] = (p - acc[p], False)
        elif p not in out:
            before = next((acc[q] for q in range(p - 1, p - reach - 1, -1) if q in acc), None)
            after = next((acc[q] for q in range(p + 1, p + reach + 1) if q in acc), None)
            if before is not None and before == after and p - before >= 1:
                out[p] = (p - before, True)
            else:
                out[p] = (None, False)
    return out


def marker(pdf_page, printed, inferred):
    p = "?" if printed is None else str(printed) + (" (inferred)" if inferred else "")
    return f"==== PDF p. {pdf_page} | printed p. {p} ===="


MARKER = re.compile(r"^==== PDF p\. (\d+) \| printed p\. (\S+)(?: \(inferred\))? ====$", re.M)

ZERO = "〇○零OoDQ0"
CN = {"一": "1", "二": "2", "三": "3", "四": "4", "五": "5", "六": "6", "七": "7", "八": "8", "九": "9"}
CN.update({z: "0" for z in ZERO})
DIG = "[" + ZERO + "一二三四五六七八九]"
# a full year (one stray mark before its last numeral: OCR's 一九六@〇; a doubled zero: 一九六O〇), then perhaps a
# range's end: the dash (——, read by OCR as 一, 一一, or lost) and the short year (一九六〇——六一年度)
YEAR_CN = re.compile(r"一九([六七])[@©®·•]?(" + DIG + r")[" + ZERO + r"]?(?:[一—\-–~～]{0,3}([六七])(" + DIG + r")(?=年))?")
YEAR_SHORT = re.compile(r"(?<![一二三四五六七八九十百千万" + ZERO + r"])([六七])(" + DIG + r")年")     # 六〇年, 五八年 not
YEAR_AR = re.compile(r"(?<!\d)19(6\d|70)(?!\d)")


def years(text):
    """Counter of the years 1960-1970 in a text, Arabic and Chinese numerals (STYLE 6)."""
    flat = re.sub(r"\s+", "", text)
    c = collections.Counter()

    def add(a, b):
        y = 1900 + int(CN[a] + CN[b])
        if 1960 <= y <= 1970:
            c[y] += 1
    for m in YEAR_CN.finditer(flat):
        add(m.group(1), m.group(2))
        if m.group(3):
            add(m.group(3), m.group(4))
    for m in YEAR_SHORT.finditer(YEAR_CN.sub(lambda m: "#" * len(m.group(0)), flat)):
        add(m.group(1), m.group(2))
    for m in YEAR_AR.finditer(text):                 # Arabic on the text as is: flattening would join numbers
        c[1900 + int(m.group(1))] += 1
    return c


def body(text):
    """A page's text without its running head (the first non-empty line, when it carries the folio)."""
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if line.strip():
            return "\n".join(lines[i + 1:]) if read_folio(line) is not None else text
    return text


def split_pages(doc):
    """The text file back into [(pdf page, printed as written, text)]."""
    marks = list(MARKER.finditer(doc))
    out = []
    for i, m in enumerate(marks):
        end = marks[i + 1].start() if i + 1 < len(marks) else len(doc)
        out.append((int(m.group(1)), m.group(2), doc[m.end():end].strip("\n")))
    return out


def record_text(md, heading, line):
    """md with `line` set under `heading` (STYLE 7). Unchanged if the line's Drive id is already there."""
    m = re.search(r"Drive id `([^`]+)`", line)
    if m and m.group(1) in md:
        return md
    para = line.rstrip() + "\n"
    if heading and heading in md:
        i = md.index(heading)
        nxt = re.compile(r"^#{1,%d} " % heading.split()[0].count("#"), re.M).search(md, i + len(heading))
        j = nxt.start() if nxt else len(md)
        before = md[:j].rstrip("\n") + "\n\n"
        return before + para + ("\n" + md[j:] if nxt else "")
    tail = ("\n" + heading + "\n") if heading else ""
    return md.rstrip("\n") + "\n" + tail + "\n" + para


# ---------------------------------------------------------------------------------------------- the run


def log(d, msg):
    with open(os.path.join(d, "run.log"), "a", encoding="utf-8") as f:
        f.write(datetime.datetime.now().strftime("%H:%M:%S ") + msg + "\n")


def fetch(drive_id, d):
    pdf = os.path.join(d, "copy.pdf")
    if not os.path.exists(pdf):
        subprocess.run(["curl", "-sSL", "-o", pdf, DOWNLOAD.format(id=drive_id)], check=True)
    kind = subprocess.run(["file", "-b", pdf], capture_output=True, text=True).stdout
    if "PDF" not in kind:
        os.rename(pdf, pdf + ".bad")
        sys.exit(f"not a PDF ({kind.strip()}): a sign-in page or the Drive's quota; see reading-a-copy.md section 3")
    return pdf


def page_count(pdf):
    info = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True, check=True).stdout
    return int(re.search(r"^Pages:\s+(\d+)", info, re.M).group(1))


def native_ppi(pdf, n):
    out = subprocess.run(["pdfimages", "-list", pdf], capture_output=True, text=True).stdout
    per = collections.defaultdict(list)
    for line in out.splitlines()[2:]:
        f = line.split()
        if len(f) > 12 and f[0].isdigit():
            per[int(f[0])].append(int(f[12]))
    return {p: (per[p][0] if len(per[p]) == 1 else 300) for p in range(1, n + 1)}


def ocr_page(pdf, p, ppi, lang, d):
    dst = os.path.join(d, "pages", f"{p:04d}.txt")
    if os.path.exists(dst):
        return p
    stem = os.path.join(d, "img", f"p{p:04d}")
    subprocess.run(["pdftoppm", "-f", str(p), "-l", str(p), "-r", str(ppi), "-gray", "-png", "-singlefile", pdf, stem],
                   check=True)
    env = dict(os.environ, OMP_THREAD_LIMIT="1")
    subprocess.run(["tesseract", stem + ".png", stem, "-l", lang, "--psm", "3", "-c", "preserve_interword_spaces=1"],
                   check=True, env=env, capture_output=True)
    os.replace(stem + ".txt", dst)
    os.remove(stem + ".png")
    return p


def text_layer(pdf, n):
    # One pass, its pages parted by form feeds: a call a page opens a large copy anew each time (an hour for 340 pages).
    out = subprocess.run(["pdftotext", "-layout", "-f", "1", "-l", str(n), pdf, "-"],
                         capture_output=True, text=True).stdout
    pages = out.split("\f")[:n]
    return pages + [""] * (n - len(pages))


def run(a):
    d = os.path.abspath(a.dir)
    for sub in ("pages", "img"):
        os.makedirs(os.path.join(d, sub), exist_ok=True)
    t0 = time.time()
    log(d, f"start {a.drive_id} lang={a.lang}")
    pdf = fetch(a.drive_id, d)
    n = page_count(pdf)
    layer = text_layer(pdf, n)
    method = "text layer"
    if layer_sound(layer, cjk=a.lang.startswith("chi")) and not a.force_ocr:
        for p, t in enumerate(layer, 1):
            with open(os.path.join(d, "pages", f"{p:04d}.txt"), "w", encoding="utf-8") as f:
                f.write(t)
    else:
        method = f"OCR (tesseract {a.lang}, pdftoppm at the scan's own resolution)"
        ppi = native_ppi(pdf, n)
        jobs = a.jobs or os.cpu_count() or 1
        log(d, f"{n} pages, no sound text layer: OCR on {jobs} cores")
        with concurrent.futures.ThreadPoolExecutor(jobs) as ex:
            futs = [ex.submit(ocr_page, pdf, p, ppi[p], a.lang, d) for p in range(1, n + 1)]
            for i, fu in enumerate(concurrent.futures.as_completed(futs), 1):
                fu.result()
                if i % 25 == 0 or i == n:
                    log(d, f"{i}/{n} pages")
    texts = {}
    for p in range(1, n + 1):
        with open(os.path.join(d, "pages", f"{p:04d}.txt"), encoding="utf-8") as f:
            texts[p] = f.read().replace("\f", "").rstrip()
    folios = assign_folios({p: read_folio(t) for p, t in texts.items()})
    base = re.sub(r"\.pdf$", "", a.name, flags=re.I)
    out = os.path.join(d, base + ".ocr.txt")
    head = [f"Text of the copy {a.name}", f"Drive id of the copy: {a.drive_id}", f"Pages: {n}",
            f"Made: {datetime.date.today().isoformat()}, by tools/survey/ocr.py in the 1968 series' repository",
            f"Method: {method}",
            "Each page under a line '==== PDF p. N | printed p. M ===='; '(inferred)' where the printed number was "
            "not read on the page but taken from the pages around it. The text is as the machine read it, uncorrected."]
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(head) + "\n\n")
        for p in range(1, n + 1):
            f.write(marker(p, *folios[p]) + "\n" + texts[p] + "\n\n")
    ru = resource.getrusage(resource.RUSAGE_CHILDREN)
    meta = {"copy": a.name, "drive_id": a.drive_id, "pages": n, "method": method, "lang": a.lang,
            "wall_seconds": round(time.time() - t0), "cpu_seconds": round(ru.ru_utime + ru.ru_stime),
            "folios_read": sum(1 for v in folios.values() if v[0] is not None and not v[1]),
            "folios_inferred": sum(1 for v in folios.values() if v[1]),
            "folios_none": sum(1 for v in folios.values() if v[0] is None), "text": out}
    with open(os.path.join(d, "meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=1)
    sha = hashlib.sha256(open(out, "rb").read()).hexdigest()
    log(d, f"done in {meta['wall_seconds']} s; {out}")
    print(json.dumps(meta, ensure_ascii=False, indent=1))
    print(f"upload reference: sha256:{sha}:{out}")


def years_table(a):
    d = os.path.abspath(a.dir)
    meta = json.load(open(os.path.join(d, "meta.json"), encoding="utf-8"))
    doc = open(meta["text"], encoding="utf-8").read()
    cols = list(range(1960, 1971))
    print("pdf_page\tprinted\t" + "\t".join(map(str, cols)))
    for p, printed, t in split_pages(doc):
        c = years(body(t))
        print(f"{p}\t{printed}\t" + "\t".join(str(c[y]) for y in cols))


def record(a):
    d = os.path.abspath(a.dir)
    meta = json.load(open(os.path.join(d, "meta.json"), encoding="utf-8"))
    name = os.path.basename(meta["text"])
    line = (f"**The OCR text.** `{name}`, Drive id `{a.text_id}`, in the folder beside the copy (Drive id "
            f"`{meta['drive_id']}`, {meta['pages']} PDF pages): {meta['method']}, made "
            f"{datetime.date.today().strftime('%b. %-d, %Y')} by `tools/survey/ocr.py`. Each page under a line "
            f"\"==== PDF p. N | printed p. M ====\"; {meta['folios_read']} printed numbers read on the page, "
            f"{meta['folios_inferred']} inferred from the pages around, {meta['folios_none']} none. Use it to find a "
            f"passage; read the page image for the words (reading-a-copy.md, section 6).")
    md = open(a.bookcheck, encoding="utf-8").read() if os.path.exists(a.bookcheck) else ""
    new = record_text(md, a.heading, line)
    if new != md:
        with open(a.bookcheck, "w", encoding="utf-8") as f:
            f.write(new)
        print(f"recorded in {a.bookcheck}")
    else:
        print("already recorded")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sp = ap.add_subparsers(dest="cmd", required=True)
    r = sp.add_parser("run")
    r.add_argument("drive_id")
    r.add_argument("--name", required=True, help="the copy's file name on the Drive")
    r.add_argument("--lang", required=True, help="tesseract language: chi_sim, chi_tra, eng, ...")
    r.add_argument("--dir", required=True, help="a directory of the run's own, in the scratchpad")
    r.add_argument("--jobs", type=int, default=0)
    r.add_argument("--force-ocr", action="store_true")
    y = sp.add_parser("years")
    y.add_argument("dir")
    c = sp.add_parser("record")
    c.add_argument("bookcheck")
    c.add_argument("--dir", required=True)
    c.add_argument("--text-id", required=True, help="the Drive id of the uploaded text")
    c.add_argument("--heading", default="")
    a = ap.parse_args(argv)
    {"run": run, "years": years_table, "record": record}[a.cmd](a)


if __name__ == "__main__":
    main()
