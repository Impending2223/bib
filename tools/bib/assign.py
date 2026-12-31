"""The one writer of agents' assignments (rules/running.md, S12; the owner, Dec. 30, 2026: "Adopt all six as drafted.").

    ./bib assign reader NAME --source CARD COPY PAGES [--source ...] [--others RUN,RUN] [--owner FILE] [--tree DIR]
    ./bib assign auditor NAME --patch PATCH --note FILE --source CARD COPY PAGES --tree DIR [--others ...] [--owner FILE]
    ./bib assign merger NAME --patch PATCH [--patch PATCH ...] [--others ...] [--owner FILE]
    ./bib assign job NAME --job TEXT --inputs TEXT --output TEXT [--others ...] [--owner FILE]

    NAME      the run (`farrell-1`): it names the tree, the patch and the sheet
    CARD      a work's card (w.farrell-richard-nixon), or FRUS
    COPY      a path (a file or a folder), a link, or a Drive file's id; its text may follow, after a comma
    PAGES     the pages or span ("whole", "1–150", "PDF 24–105, printed pages 22 less", "issue of July 8, 1960, PDF 2–25",
              "docs 1–47"), or the path of a list file
    --others  the other runs on the same days or entries, by name, commas between
    --owner   a file with the owner's words on this run, whole paragraphs as rules/owner-words/ has them
    --dir     where trees, scratch folders and sheets go (default $BIB_READERS_DIR, or readers/ beside the repository)
    --tree    a tree already made (another reader of the source is in it); without it, `reader` makes one

STYLE
1. A sheet is the role brief, whole, as it stands on `origin/main` (where there is none, in this tree), its form filled in.
   It goes to DIR/sheets/NAME.md, and the agent is told to read it and nothing else: the command prints that line.
2. The form has the brief's fields and no others. A field is held to its kind, so that no instruction goes in one: a card
   that is in the catalogue; copies that are paths, links or ids; pages in figures and the few words of PAGE_WORDS; other
   runs by name. A job's three fields are free text, for a job is never a reading.
3. The owner's words are taken only where each paragraph given is, whole, a paragraph the owner wrote in rules/owner-words/
   (white space and the quotation's marks apart): append them there first (S5).
4. `reader` cuts the tree (readers.setup, one reader), and refuses where the tree's rules or briefs are not those of
   `origin/main` (S16: take main in first). The scratch folder is work/NAME beside the tree.
5. A sheet has a number, eight figures of the checksum of its own text with the number left out. The reader's `by:` line
   carries it. The tree's `inbox/.sheets` (git ignores it) has a line a patch: its file name, the number, the sheet's path.
   patch-check (STYLE 25) refuses a reader's patch with no number, or, in such a tree, with another number or a sheet
   changed since. The patches of runs begun before SHEETS_FROM have none.
6. The patch is also put in the tree's `inbox/.require-dupes` (dupes.py, STYLE 8).
"""
import datetime
import glob
import hashlib
import os
import re
import subprocess
import sys
import zoneinfo

from . import store

ROLES = ("reader", "auditor", "merger", "job")
FORM = re.compile(r"(?m)^## Assignment \(.*$")
SHEETS = os.path.join("inbox", ".sheets")
SHEETS_FROM = "2027-01-01"          # a reader's patch dated from this day has a sheet's number (STYLE 5)
BLANK = "sheet ________"
NAME = re.compile(r"^[a-z0-9][a-z0-9.-]*$")
RUN = re.compile(r"^[A-Za-z0-9][\w.-]*$")
COPY = re.compile(r"^(?:https?://\S+|[^\s`,]*/[^\s`,]*|[\w-]{20,})$")
PAGE_WORDS = frozenset("""a and after before beside by doc docs document documents ed edition for from in index introduction
    issue issues less more no nos note notes of offset on p page pages pdf poor pp preface printed supplement text than the
    then through to until vol vols volume volumes whole with chapter chapters appendix i ii iii iv v vi vii viii ix x xi xii
    xiii xiv xv xvi xvii xviii xix xx jan feb mar apr may jun june jul july aug sep sept oct nov dec january february march
    april august september october november december""".split())
RULES = ["rules/content.md", "rules/languages.md", "rules/newspapers.md", "rules/territory.md", "rules/briefs"]


def _git(root, *args):
    r = subprocess.run(["git", "-C", root] + list(args), capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def brief(root, role):
    """The role brief whole, as origin/main has it, else as the tree does."""
    rel = f"rules/briefs/{role}.md"
    text = _git(root, "show", f"origin/main:{rel}")
    if text is None:
        with open(os.path.join(root, rel), encoding="utf-8") as f:
            text = f.read()
    return text


def behind(root, commit="HEAD"):
    """The rule files in which a commit differs from origin/main (none where there is no origin/main)."""
    out = _git(root, "diff", "--name-only", commit, "origin/main", "--", *RULES)
    return out.split() if out else []


def number(text):
    """The number of a sheet, whether it bears it yet or not (STYLE 5)."""
    return hashlib.sha1(re.sub(r"\bsheet (?:[0-9a-f]{8}|_{8})", BLANK, text).encode("utf-8")).hexdigest()[:8]


def today():
    """The owner's day, Pacific time, whatever the machine's clock keeps."""
    return datetime.datetime.now(zoneinfo.ZoneInfo("America/Los_Angeles")).date()


def short_day(d):
    return f"{ {5: 'May', 6: 'June', 7: 'July', 9: 'Sept.'}.get(d.month, d.strftime('%b') + '.')} {d.day}, {d.year}"


# ------------------------------------------------------------------ the fields, each held to its kind (STYLE 2)

def card_problem(root, card):
    if card == "FRUS":
        return None
    if not re.match(r"^w\.[\w-]+$", card):
        return f"{card!r}: a source is a work's card, w.…, or FRUS"
    pat = re.compile(rf"(?m)^\s*- id: {re.escape(card)}\s*$")
    for p in glob.glob(os.path.join(root, "works", "*.yaml")):
        with open(p, encoding="utf-8") as f:
            if pat.search(f.read()):
                return None
    return f"{card}: no such card (./bib works new makes one)"


def pages_problem(pages, root):
    if os.path.isfile(os.path.join(root, pages)):
        return None
    bad = [w for w in re.findall(r"[^\W\d_]+", pages) if w.lower() not in PAGE_WORDS]
    if bad:
        return f"{pages!r}: pages only, in figures and a few words; not {', '.join(bad[:4])}. An assignment gives no instruction (S12)"
    return None if re.search(r"\d|whole", pages) else f"{pages!r}: names no page"


def source_line(root, source):
    card, copy, pages = source
    copies = [c.strip() for c in copy.split(",")]
    errs = [x for x in (card_problem(root, card), None if all(COPY.match(c) for c in copies) else
                        f"{copy!r}: a copy is a path, a link or a Drive id (its text beside it, after a comma)",
                        pages_problem(pages, root)) if x]
    if errs:
        raise ValueError("; ".join(errs))
    where = f"the documents of the list `{pages}`" if os.path.isfile(os.path.join(root, pages)) else pages
    return f"`{card}`; copy {', '.join(f'`{c}`' for c in copies)}; {where}"


def runs_line(others):
    names = [x.strip() for x in (others or "").split(",") if x.strip()]
    bad = [n for n in names if not RUN.match(n)]
    if bad:
        raise ValueError(f"{bad[0]!r}: the others at work are named by their runs or patches, commas between, and nothing more")
    return ", ".join(f"`{n}`" for n in names) or "none"


def _paragraphs(text):
    out = []
    for p in re.split(r"\n\s*\n", re.sub(r"(?m)^>[ \t]?", "", text)):
        p = " ".join(p.split())
        if p:
            out.append(p)
    return out


def owner_words(root, text):
    """The paragraphs given, each found whole among the owner's (STYLE 3)."""
    have = set()
    for p in glob.glob(os.path.join(root, "rules", "owner-words", "*.md")):
        with open(p, encoding="utf-8") as f:
            quoted = re.sub(r"(?m)^(?!>).*$", "", f.read())
        have |= set(_paragraphs(quoted))
    out = _paragraphs(text)
    if not out:
        raise ValueError("the owner's words: none given")
    for p in out:
        if p not in have:
            raise ValueError(f"not the owner's words, or not a whole paragraph of them, in rules/owner-words/: {p[:90]!r}")
    return out


# ------------------------------------------------------------------ the sheet

def sheet(root, role, name, fields, words=None):
    """(text, number) of a sheet: the brief, its form filled with fields, [(label, text)]."""
    text = brief(root, role)
    m = FORM.search(text)
    if not m:
        raise ValueError(f"rules/briefs/{role}.md has no form")
    form = re.findall(r"(?m)^- ([^:\n]+?)(?:, if any, quoted whole\.|:|\.)", text[m.end():])
    given = [k for k, _ in fields] + (["The owner's words on this run"] if words else [])
    if any(k not in form for k in given) or any(k not in given for k in form if k != "The owner's words on this run"):
        raise ValueError(f"the form of rules/briefs/{role}.md has the fields {form}; this command fills {given}")
    lines = [f"- {k}: {v}" for k, v in fields]
    lines.append("- The owner's words on this run: " + (" / ".join(f'"{w}"' for w in words) if words else "none."))
    out = text[:m.start()] + f"## Assignment: {name}, {BLANK} (written by `./bib assign`; these fields only)\n\n" + "\n".join(lines) + "\n"
    n = number(out)
    return out.replace(BLANK, "sheet " + n), n


def save(d, name, text):
    p = os.path.join(d, "sheets", name + ".md")
    if os.path.exists(p):
        raise ValueError(f"there is a sheet already: {p}")
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)
    return p


def _mark(tree, rel, line):
    p = os.path.join(tree, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "a", encoding="utf-8") as f:
        f.write(line + "\n")


def reader(root, d, name, sources, others="", words=None, tree=None, day=None, commit="HEAD"):
    """The sheet's path, for one Sonnet reader (S11); makes the tree, its scratch folder and its marks."""
    from . import readers
    if not NAME.match(name):
        raise ValueError(f"{name!r}: a run's name is lower-case letters, digits, dots and hyphens")
    late = behind(tree or root, "HEAD" if tree else commit)
    if late:
        raise ValueError(f"{', '.join(late)}: not as on origin/main; take main in first (S16)")
    day = day or today()
    lines = [source_line(root, s) for s in sources]
    if not lines:
        raise ValueError("a reader has a source: --source CARD COPY PAGES")
    patch = f"{day.isoformat()}-{name}-sonnet.yaml"
    where = os.path.abspath(tree) if tree else readers.tree_of(d, name, "sonnet")
    by = f"{name} (Sonnet reader), {short_day(day)}, {BLANK}; " + ", ".join(dict.fromkeys(s[0] for s in sources))
    fields = [("Tree", f"`{where}`"), ("Sources", " / ".join(lines)), ("Patch", f"`inbox/{patch}`, `by: {by}`"),
              ("Others at work", runs_line(others))]
    text, n = sheet(root, "reader", name, fields, words)       # nothing is made until every field has passed
    if tree and not os.path.isdir(where):
        raise ValueError(f"no tree: {where}")
    if os.path.exists(os.path.join(d, "sheets", name + ".md")):
        raise ValueError(f"there is a sheet already: {os.path.join(d, 'sheets', name + '.md')}")
    if not tree:
        readers.setup(root, d, name, commit, one=True)
    os.makedirs(os.path.join(os.path.dirname(where), "work", name), exist_ok=True)
    p = save(d, name, text)
    _mark(where, os.path.join("inbox", ".require-dupes"), patch)
    _mark(where, SHEETS, f"{patch}\t{n}\t{p}")
    return p


def other(root, d, role, name, fields, words=None):
    if not NAME.match(name):
        raise ValueError(f"{name!r}: a run's name is lower-case letters, digits, dots and hyphens")
    return save(d, name, sheet(root, role, name, fields, words)[0])


# ------------------------------------------------------------------ patch-check's side (its STYLE 25)

def patch_problem(root, path, by):
    """Why a reader's patch is refused for its sheet, or None."""
    base = os.path.basename(path)
    if not re.search(r"\breader\b", str(by or "")):
        return None
    m = re.search(r"\bsheet ([0-9a-f]{8})\b", str(by))
    row = None
    mark = os.path.join(root, SHEETS)
    if os.path.exists(mark):
        with open(mark, encoding="utf-8") as f:
            row = next((r for r in (l.rstrip("\n").split("\t") for l in f) if r[0] == base), None)
    if not m:
        if row or base[:10] >= SHEETS_FROM and re.match(r"\d{4}-\d\d-\d\d", base):
            return "its by: line has no sheet's number: a reader's assignment is written by ./bib assign, and by: is copied from it (S12) [sheet]"
        return None
    if row:
        if m[1] != row[1]:
            return f"its by: line has sheet {m[1]}, and ./bib assign wrote sheet {row[1]} for it (S12) [sheet]"
        if os.path.exists(row[2]):
            with open(row[2], encoding="utf-8") as f:
                if number(f.read()) != row[1]:
                    return f"its sheet, {row[2]}, was changed after ./bib assign wrote it (S12) [sheet]"
    return None


# ------------------------------------------------------------------ the command

def main(a):
    from . import readers
    root, d = store.ROOT, readers.readers_dir(a.dir)
    try:
        words = None
        if a.owner:
            with open(a.owner, encoding="utf-8") as f:
                words = owner_words(root, f.read())
        need = {"reader": ["source"], "auditor": ["patch", "note", "source", "tree"], "merger": ["patch"],
                "job": ["job", "inputs", "output"]}[a.role]
        lack = [x for x in need if not getattr(a, x)]
        extra = [x for x in ("source", "patch", "note", "job", "inputs", "output") if getattr(a, x) and x not in need]
        if lack or extra:
            raise ValueError("; ".join([f"{a.role}: needs --{x}" for x in lack] + [f"{a.role}: takes no --{x}" for x in extra]))
        tree = os.path.abspath(a.tree or root)
        for p in list(a.patch or []) + ([a.note] if a.note else []):
            if not os.path.isfile(os.path.join(tree, p)):
                raise ValueError(f"no such file in the tree: {p}")
        if a.role == "reader":
            day = datetime.date.fromisoformat(a.day) if a.day else None
            p = reader(root, d, a.name, a.source, a.others, words, a.tree, day, a.commit)
        else:
            fields = [("Tree", f"`{tree}`")]
            if a.role == "auditor":
                fields += [("Patch", f"`{a.patch[0]}`; the reader's book-check file `{a.note}`"),
                           ("Sources", " / ".join(source_line(root, s) for s in a.source))]
            elif a.role == "merger":
                who = []
                for x in a.patch:
                    with open(os.path.join(tree, x), encoding="utf-8") as f:
                        m = re.search(r"(?m)^by: *(.+)$", f.read())
                    who.append(f"`{os.path.basename(x)}`: " + (m[1].strip("'\"") if m else "not signed"))
                fields += [("Patches", ", ".join(f"`{x}`" for x in a.patch)), ("Readers", "; ".join(who))]
            else:
                fields += [("The job", a.job), ("Inputs", a.inputs), ("Output", a.output)]
            fields.append(("Others at work", runs_line(a.others)))
            p = other(root, d, a.role, a.name, fields, words)
    except (ValueError, OSError) as x:
        sys.exit(f"assign: {x}")
    print(p)
    print(f"the agent's prompt, whole: Read {p} whole, and do what it says.")
    return 0
