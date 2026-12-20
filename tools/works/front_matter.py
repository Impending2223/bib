"""The publication lines of a book's copy, as text, for carding it: its title page and copyright page (版权页) read
by OCR where the copy has no text layer, and the lines that name a year, an edition, an ISBN or a press kept. Made
for the Cultural Revolution book list (the owner, Dec. 19, 2026: "card what we don't have";
notes/proposals/cultural-revolution-booklist.md), whose copies are in the public repository PirateBook1/history.

    python3 -I tools/works/front_matter.py REPO OUT.tsv FILE [FILE...]
        REPO   a clone of the repository (a blobless clone is enough: each file is fetched as it is read)
        FILE   a path in the repository, as notes/proposals/cultural-revolution-booklist-files.txt gives it
    python3 -I tools/works/front_matter.py REPO OUT.tsv --from LIST    the paths one a line
    python3 -I tools/works/front_matter.py --digest OUT.tsv DIGEST.md   each file's publication lines, in short

Writes OUT.tsv (appends; a file already in it is skipped): file, page, how it was read (text, ocr, epub), the line.
Every copy is fetched into a scratch directory and deleted when read; nothing is written into this repository but
OUT.tsv.

STYLE
1. A PDF: its first 8 pages and its last 3. The text layer where it has one; else each page rendered 1,200 pixels on its long side, in gray, and
   read by tesseract as one block of text (--psm 6, one thread: a page in about a second), chi_sim, then chi_tra, then eng for a page the first gives nothing for.
2. An EPUB: the text of its first 4 and last 2 documents in spine order (by name where there is no spine).
3. A 7z archive (py7zr; its parts, .7z.001 and on, joined first): the PDF or EPUB inside, as above.
4. A line is kept (`keep`) where it holds a year of 1949-2029, or 版, 印, 出版, ISBN, CIP, 书号, ©, Copyright,
   Published, Press, Printed; with the first 3 non-blank lines of every page read (the title page's title and author).
   The lines are evidence for a reader to card from; nothing here decides a card.
5. The digest (`digest`): for each file, its pages' first lines from pages 1-4, and every line that holds a year of
   1949-2029 with 版, 印, 出版 or 年, or ISBN, CIP, 书号, ©, Copyright; each line once, at most 30 a file.
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

KEEP = re.compile(r"(19[4-9]\d|20[0-2]\d)|版|印|出版|ISBN|CIP|书号|書號|©|Copyright|Published|Press|Printed", re.I)


def keep(lines):
    """The lines worth carding from: the first 3 non-blank, and every line KEEP finds."""
    out, seen = [], 0
    for ln in lines:
        s = " ".join(ln.split())
        if not s:
            continue
        seen += 1
        if seen <= 3 or KEEP.search(s):
            out.append(s)
    return out


PUB = re.compile(r"ISBN|CIP|书号|書號|©|Copyright|((19[4-9]\d|20[0-2]\d).*(版|印|出版|年))|((版|印|出版).*(19[4-9]\d|20[0-2]\d))", re.I)


def digest(rows):
    """{file: [lines]}: from (file, page, how, line) rows, the title lines and the publication lines (STYLE 5)."""
    out, first = {}, {}
    for f, page, how, ln in rows:
        keep_it = PUB.search(ln)
        if not keep_it and page.isdigit() and int(page) <= 4:
            first[(f, page)] = first.get((f, page), 0) + 1
            keep_it = first[(f, page)] <= 2
        lines = out.setdefault(f, [])
        if keep_it and ln not in lines and len(lines) < 30:
            lines.append(ln)
    return out


def _run(cmd):
    env = dict(os.environ, OMP_THREAD_LIMIT="1")
    return subprocess.run(cmd, capture_output=True, text=True, env=env).stdout


def _pages(n):
    first = list(range(1, min(8, n) + 1))
    return first + [p for p in range(max(1, n - 2), n + 1) if p not in first]


def read_pdf(path, tmp):
    info = _run(["pdfinfo", path])
    m = re.search(r"Pages:\s+(\d+)", info)
    n = int(m.group(1)) if m else 0
    for p in _pages(n):
        text = _run(["pdftotext", "-f", str(p), "-l", str(p), "-layout", path, "-"])
        how = "text"
        if not text.strip():
            how = "ocr"
            base = os.path.join(tmp, "p%d" % p)
            subprocess.run(["pdftoppm", "-f", str(p), "-l", str(p), "-scale-to", "1200", "-gray", "-png", "-singlefile", path, base],
                           capture_output=True)
            text = ""
            for lang in ("chi_sim", "chi_tra", "eng"):
                text = _run(["tesseract", base + ".png", "-", "-l", lang, "--psm", "6"])
                if text.strip():
                    break
        for ln in keep(text.split("\n")):
            yield p, how, ln


def read_epub(path):
    with zipfile.ZipFile(path) as z:
        names = [n for n in z.namelist() if n.lower().endswith((".xhtml", ".html", ".htm"))]
        opf = [n for n in z.namelist() if n.lower().endswith(".opf")]
        if opf:
            o = z.read(opf[0]).decode("utf-8", "replace")
            ids = dict(re.findall(r'<item[^>]*id="([^"]+)"[^>]*href="([^"]+)"', o))
            ids.update({a: b for b, a in re.findall(r'<item[^>]*href="([^"]+)"[^>]*id="([^"]+)"', o)})
            spine = [ids.get(i) for i in re.findall(r'<itemref[^>]*idref="([^"]+)"', o)]
            base = os.path.dirname(opf[0])
            order = [os.path.normpath(os.path.join(base, h)).replace("\\", "/") for h in spine if h]
            order = [n for n in order if n in names] or sorted(names)
        else:
            order = sorted(names)
        docs = order[:4] + [n for n in order[-2:] if n not in order[:4]]
        for i, name in enumerate(docs, 1):
            html = z.read(name).decode("utf-8", "replace")
            text = re.sub(r"<[^>]+>", "\n", html)
            for ln in keep(text.split("\n")):
                yield i, "epub", ln


def read_any(path, tmp):
    low = path.lower()
    if low.endswith(".pdf"):
        yield from read_pdf(path, tmp)
    elif low.endswith(".epub"):
        yield from read_epub(path)


def fetch(repo, name, tmp):
    """The file's bytes into tmp, a 7z's parts joined and the archive opened: the paths to read."""
    parts = [name]
    if re.search(r"\.7z\.\d{3}$", name):
        stem = name[:-4]
        listed = _run(["git", "-C", repo, "-c", "core.quotepath=off", "ls-tree", "--name-only", "HEAD"]).split("\n")
        parts = sorted(n for n in listed if n.startswith(stem + ".") and re.search(r"\.\d{3}$", n))
    out = os.path.join(tmp, "copy" + os.path.splitext(name[:-4] if parts != [name] else name)[1])
    with open(out, "wb") as f:
        for part in parts:
            f.write(subprocess.run(["git", "-C", repo, "cat-file", "-p", "HEAD:" + part],
                                   capture_output=True).stdout)
    if out.lower().endswith(".7z"):
        import py7zr
        dest = os.path.join(tmp, "x")
        with py7zr.SevenZipFile(out) as z:
            z.extractall(dest)
        os.remove(out)
        found = []
        for d, _, fs in os.walk(dest):
            found += [os.path.join(d, f) for f in fs if f.lower().endswith((".pdf", ".epub"))]
        return sorted(found)
    return [out]


def main(argv):
    if argv[0] == "--digest":
        rows = [ln.rstrip("\n").split("\t") for ln in open(argv[1], encoding="utf-8")][1:]
        d = digest([r for r in rows if len(r) == 4])
        with open(argv[2], "w", encoding="utf-8") as w:
            w.write("# The copies' publication lines (tools/works/front_matter.py --digest). Generated: do not edit.\n")
            for f in sorted(d):
                w.write("\n## %s\n\n" % f)
                for ln in d[f]:
                    w.write("- %s\n" % ln)
        return
    repo, out = argv[0], argv[1]
    names = argv[2:]
    if names[:1] == ["--from"]:
        names = [ln.strip() for ln in open(names[1], encoding="utf-8") if ln.strip()]
    done = set()
    if os.path.exists(out):
        done = {ln.split("\t")[0] for ln in open(out, encoding="utf-8")}
    with open(out, "a", encoding="utf-8") as w:
        if not done:
            w.write("file\tpage\thow\tline\n")
        for name in names:
            if name in done or re.search(r"\.7z\.(?!001$)\d{3}$", name):
                continue
            tmp = tempfile.mkdtemp(prefix="front-")
            try:
                for path in fetch(repo, name, tmp):
                    for p, how, ln in read_any(path, tmp):
                        w.write("%s\t%s\t%s\t%s\n" % (name, p, how, ln.replace("\t", " ")))
            except Exception as e:  # a copy that cannot be read is said so, and the run goes on
                w.write("%s\t\terror\t%s\n" % (name, str(e)[:200]))
            finally:
                shutil.rmtree(tmp, ignore_errors=True)
            w.flush()
            print(name, file=sys.stderr)


if __name__ == "__main__":
    main(sys.argv[1:])
