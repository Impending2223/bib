"""STYLE: which pages a reader opened again before handing in, counted from the run's own log (S11; patch-check, STYLE 28).

    lines(root, path, ops)    the warnings `./bib patch-check` prints for a reader's patch, a list

1. The run is found by its sheet (tools/bib/assign.py): sheets/NAME.md, NAME out of the patch's file name. Its log is every
   agent's log on this machine (~/.claude/projects, or $BIB_AGENT_LOGS) whose opening names that sheet. Only the machine the
   run was made on has it; where there is none, the line says so.
2. The copy is the sheet's, or, where the sheet gives a link or a Drive id, what the reader put in work/NAME. Its units: the
   documents of a FRUS list's text; the items of a newspaper's; the pages of a text with "==== PDF p. N ====" heads, or of a
   PDF, or of a text pdftotext made.
3. A unit is opened by a command whose output has either of two passages of it, at 35 and 60 parts in a hundred, or by
   looking at its page image (a number in the image's name is the PDF's page) or its page of the PDF. A unit too short to
   test is left out.
4. Listed: the units opened by one command only. Where the printed page is known (from the heads, or "printed pages 22 less"
   on the sheet), only those the patch cites; FRUS documents and newspaper items are not held to their cites.
   Where the copy is a scan (an image the size of the page), also the pages whose image was never looked at (C2): those the
   patch cites, or, the printed page not known, those whose text was opened.
5. It shows that a page was opened twice, not that it was compared, nor that the second time was after the line was written.
   So it is a warning, never an error. Reads only; prints no text of a log.
"""
import collections
import glob
import html
import json
import os
import re
import subprocess

SHORT, LONG = 300, 45
HEAD = re.compile(r"(?m)^==== PDF p\. (\d+)(?: *(?:=|\|) *printed p\. ([^\s=(]+))?[^=\n]*====[ \t]*$")
Unit = collections.namedtuple("Unit", "label printed text")


def plain(x):
    """Letters, digits and nothing else, so that line breaks, line numbers and markup do not matter."""
    return re.sub(r"\W+", "", re.sub(r"(?m)^\s*\d+\t", "", html.unescape(re.sub(r"<[^>\n]+>", "", x))))


def passages(text, short=SHORT, long=LONG):
    t = plain(text)
    return [] if len(t) < short else [t[int(len(t) * q):int(len(t) * q) + long] for q in (.35, .6)]


# ------------------------------------------------------------------ the copy, cut into its units (STYLE 2)

def items(copy):
    """{"p. N HEADLINE": text} of a newspaper's copy."""
    out, page = {}, "?"
    for part in re.split(r"(?m)^(?=##### |=== )", copy):
        head, _, body = part.partition("\n")
        if head.startswith("##### "):
            page = (re.search(r"p\. \d+", head) or ["?"])[0]
        elif head.startswith("=== "):
            out[f"{page} {head[4:]}"] = body
    return out


def units(path):
    """(kind, {key: Unit}) of a copy: "doc", "item" or "page"; ("", {}) where it cannot be cut."""
    if path.lower().endswith(".pdf"):
        r = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True, errors="replace")
        text = r.stdout
    else:
        with open(path, encoding="utf-8", errors="replace") as f:
            text = f.read()
    if re.search(r"(?m)^={100}\nfrus", text):
        out = {}
        for part in re.split(r"(?m)^={100}\n", text)[1:]:
            head = part.partition("\n")[0].split(" | ")
            out[head[0]] = Unit((head + [head[0]])[1], None, part.partition("\n\n")[2])
        return "doc", out
    if re.search(r"(?m)^##### .*p\. \d", text):
        return "item", {k: Unit(k, None, v) for k, v in items(text).items()}
    heads = list(HEAD.finditer(text))
    if heads:
        ends = [m.start() for m in heads[1:]] + [len(text)]
        return "page", {int(m[1]): Unit(f"PDF {m[1]}", m[2], text[m.end():e]) for m, e in zip(heads, ends)}
    if "\f" in text:
        return "page", {i: Unit(f"PDF {i}", None, t) for i, t in enumerate(text.split("\f"), 1)}
    return "", {}


def scan(pdf):
    """Whether the pages of a PDF are images: of three from its middle, each has one nearly as wide as the page."""
    info = subprocess.run(["pdfinfo", pdf], capture_output=True, text=True, errors="replace").stdout
    n = re.search(r"(?m)^Pages:\s+(\d+)", info)
    if not n:
        return False
    first = max(1, int(n[1]) // 2 - 1)
    last = min(int(n[1]), first + 2)
    span = ["-f", str(first), "-l", str(last), pdf]
    sizes = subprocess.run(["pdfinfo"] + span, capture_output=True, text=True, errors="replace").stdout
    wide = {int(p): float(w) for p, w in re.findall(r"(?m)^Page\s+(\d+) size:\s+([\d.]+) x", sizes)}
    full = set()
    for r in subprocess.run(["pdfimages", "-list"] + span, capture_output=True, text=True, errors="replace").stdout.splitlines()[2:]:
        c = r.split()
        if len(c) > 13 and c[12].isdigit() and int(c[12]) and int(c[3]) / int(c[12]) * 72 >= .8 * wide.get(int(c[0]), 1e9):
            full.add(int(c[0]))
    return bool(wide) and full == set(wide)


# ------------------------------------------------------------------ the log (STYLE 1, 3)

def logs(name):
    """The lines of every log whose opening names the run's sheet."""
    where = os.environ.get("BIB_AGENT_LOGS") or os.path.expanduser("~/.claude/projects")
    out = []
    for path in sorted(glob.glob(os.path.join(where, "**", "*.jsonl"), recursive=True)):
        with open(path, encoding="utf-8", errors="replace") as f:
            if re.search(rf"sheets/{re.escape(name)}\.md", f.read(4000)):
                f.seek(0)
                out += f.readlines()
    return out


def _pages(spec):
    out = set()
    for a, b in re.findall(r"(\d+)(?:\s*[-–]\s*(\d+))?", str(spec or "")):
        out |= set(range(int(a), min(int(b or a), int(a) + 40) + 1))
    return out


def results(lines):
    """[(the text a command printed, the PDF pages it showed as images)], in order."""
    asked = {}
    for line in lines:
        try:
            content = (json.loads(line).get("message") or {}).get("content")
        except (ValueError, AttributeError):
            continue
        for b in content if isinstance(content, list) else []:
            if not isinstance(b, dict):
                continue
            if b.get("type") == "tool_use" and isinstance(b.get("input"), dict):
                p = str(b["input"].get("file_path") or "")
                image = re.search(r"\.(?:png|jpe?g|webp)$", p, re.I)
                if image:
                    asked[b.get("id")] = {int(x) for x in re.findall(r"\d+", os.path.basename(p))}
                elif p.lower().endswith(".pdf"):
                    asked[b.get("id")] = _pages(b["input"].get("pages"))
            elif b.get("type") == "tool_result":
                c = b.get("content")
                text = "\n".join(str(x.get("text") or "") for x in c if isinstance(x, dict)) if isinstance(c, list) else str(c)
                yield text, set() if b.get("is_error") else asked.get(b.get("tool_use_id"), set())


def openings(lines, docs, short=SHORT, long=LONG):
    """docs: {key: text}. -> {key: opened by how many commands}, for those long enough to test"""
    looked = {k: p for k, p in ((k, passages(t, short, long)) for k, t in docs.items()) if p}
    hits = dict.fromkeys(looked, 0)
    for out, shown in results(lines):
        t = plain(out)
        for k, ps in looked.items():
            hits[k] += k in shown or any(p in t for p in ps)
    return hits


# ------------------------------------------------------------------ the patch and its sheet (STYLE 1, 4)

def cited(ops, card):
    """The page numbers, as strings, in the notes of the ops that name the card."""
    out = set()

    def walk(x):
        if isinstance(x, dict):
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
        elif isinstance(x, (str, int)):
            s = re.sub(r"\bnos?\. ?\d+|\bdocs?\. ?\d+|\bnn\. ?\d+(?:[-–, ]+\d+)*|\bn\. ?\d+", " ", str(x))
            for a, b in re.findall(r"(?<!\d)(\d{1,4})(?:[-–](\d{1,4}))?(?!\d)", s):
                b = a[:max(0, len(a) - len(b))] + b if b else a
                out.update(str(n) for n in range(int(a), min(int(b), int(a) + 40) + 1))
    for op in ops:
        if isinstance(op, dict) and card in json.dumps(op, ensure_ascii=False, default=str):
            for body in op.values():
                e = (body.get("entry") or body) if isinstance(body, dict) else body
                walk({k: v for k, v in e.items() if k not in ("id", "c", "date", "when", "base", "time", "tags")}
                     if isinstance(e, dict) else e)
    return out


def sources(sheet):
    """[(card, [copies], pages)] of a sheet."""
    m = re.search(r"(?m)^- Sources: (.+)$", sheet)
    out = []
    for part in re.split(r" / (?=`)", m[1]) if m else []:
        bits = part.split("; ", 2)
        if len(bits) == 3:
            out.append((bits[0].strip("`"), re.findall(r"`([^`]+)`", bits[1]), bits[2]))
    return out


def copies(given, work):
    """The files to cut: the sheet's own, else what the reader put in its scratch folder. A text with page heads first."""
    files = []
    for c in given:
        files += [c] if os.path.isfile(c) else sorted(glob.glob(os.path.join(c, "*"))) if os.path.isdir(c) else []
    files = files or sorted(glob.glob(os.path.join(work, "**", "*"), recursive=True))
    return sorted((f for f in files if re.search(r"\.(txt|pdf)$", f, re.I)), key=lambda f: f.lower().endswith(".pdf"))


def ranges(pages):
    out = []
    for n in sorted(pages):
        if out and n == out[-1][1] + 1:
            out[-1][1] = n
        else:
            out.append([n, n])
    return ", ".join(f"{a}–{b}" if b > a else str(a) for a, b in out)


def _name(keys, printed):
    """The pages in the book's own numbers where every one is known, else in the PDF's."""
    if all(str(printed[k]).isdigit() for k in keys):
        return "p. " + ranges({int(printed[k]) for k in keys})
    return "PDF p. " + ranges(set(keys)) + ("" if all(printed[k] for k in keys) else ", cited or not")


def lines(root, path, ops):
    from . import readers
    name = re.sub(r"^\d{4}-\d\d-\d\d-|(?:-sonnet)?\.yaml$", "", os.path.basename(path))
    d = next((d for d in (readers.readers_dir(), os.path.dirname(os.path.abspath(root)))
              if os.path.isfile(os.path.join(d, "sheets", name + ".md"))), None)
    if d is None:
        return []
    with open(os.path.join(d, "sheets", name + ".md"), encoding="utf-8") as f:
        srcs = sources(f.read())
    log = logs(name)
    if not log:
        return [f"no log of the run {name} on this machine: whether its pages were opened again cannot be seen [not-reopened]"]
    said, unseen = [], []
    images = {p for _, shown in results(log) for p in shown}
    for card, given, pages in srcs:
        kind, us, files = "", {}, copies(given, os.path.join(d, "work", name))
        for f in files:
            kind, us = units(f)
            if us:
                break
        if not us:
            said.append(f"{card}: no copy here that can be cut into pages; look in the run's note")
            continue
        less = re.search(r"printed pages? (\d+) (less|more)", pages)
        shift = (-1 if less[2] == "less" else 1) * int(less[1]) if less else None
        printed = {k: u.printed or (str(k + shift) if shift is not None else None) for k, u in us.items()} if kind == "page" else {}
        want = cited(ops, card)
        hits = openings(log, {k: u.text for k, u in us.items()}, *((40, 20) if kind == "item" else ()))
        once = [k for k, n in hits.items() if n == 1 and (kind != "page" or printed[k] is None or printed[k] in want)]
        if once:
            said.append(f"{card}: " + (_name(once, printed) if kind == "page" else "; ".join(us[k].label for k in once)))
        pdf = next((f for f in files if f.lower().endswith(".pdf")), None)
        if kind == "page" and pdf and scan(pdf):
            blind = [k for k in us if k not in images and (hits.get(k) if printed[k] is None else printed[k] in want)]
            if blind:
                unseen.append(f"{card}: {_name(blind, printed)}")
    return [head + "\n" + "\n".join("           " + s for s in rows) for head, rows in (
        ("by the run's log, opened once and not again (S11: the reader checks these before the patch is merged) [not-reopened]", said),
        ("a scan, and by the run's log the image of these pages was never looked at (C2: the reader checks its dates, figures, "
         "names and quotations there before the patch is merged) [image-not-seen]", unseen)) if rows]
