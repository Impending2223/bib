"""python3 -I tools/witnesses/gellman_forms.py [--write] [--show N] [--left FILE]

The witness rows cited by Gellman, Campaign of the Century, put into plain words (Dec. 30, 2026; the owner: "Did we not
fix 'as the note gives it'?"). His short forms are opened from his own list (pp. 325-26); the file a note names goes from
`what` to `where`, the archive first, then series, box or reel, and folder (notes/guide/documents.md, "The row"); a
`where` that says only "as the note gives it" or "as cited by w...; not read" goes (`read:` says that already). A
newspaper keeps all of it in `what`, with its name in full. No id, date or edge changes. Safe to run again.
Any other row's `where` loses the phrase and keeps what followed it ("(Hammarskjold papers, not located)"). A row whose
file part holds a second document is given its forms opened but is not divided: --left lists it for a reader."""
import collections
import glob
import os
import re
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CARD = "gellman-campaign-of-the-century"
LOAD = getattr(yaml, "CSafeLoader", yaml.SafeLoader)
PRESS = {"AC": "Atlanta Constitution", "ADW": "Atlanta Daily Worker", "AS": "Austin Statesman",
         "BAA": "Baltimore Afro-American", "BG": "Boston Globe", "CCP": "Cleveland Call and Post", "CD": "Chicago Defender",
         "CDN": "Chicago Daily News", "CST": "Chicago Sun-Times", "CT": "Chicago Tribune", "DMN": "Dallas Morning News",
         "DTH": "Dallas Times Herald", "HC": "Houston Chronicle", "HP": "Houston Post", "JG": "Journal and Guide",
         "LAS": "Los Angeles Sentinel", "LAT": "Los Angeles Times", "NYAN": "New York Amsterdam News",
         "NYHT": "New York Herald Tribune", "NYP": "New York Post", "NYT": "New York Times", "PC": "Pittsburgh Courier",
         "SAST": "San Angelo Standard-Times", "TO": "Texas Observer", "USNWR": "U.S. News and World Report",
         "WP": "Washington Post"}
BOOKS = {"DDEP": "Papers of Dwight David Eisenhower", "PAES": "Papers of Adlai E. Stevenson",
         "PPA": "Public Papers of the Presidents: Dwight D. Eisenhower",
         "JFKI": "Speeches of Senator John F. Kennedy", "RNI": "Speeches of Vice President Richard M. Nixon",
         "JFKRN": "Joint Appearances of Senator John F. Kennedy and Vice President Richard M. Nixon"}
MEN = {"RN": "Nixon", "PN": "Pat Nixon", "DDE": "Eisenhower", "JFK": "Kennedy", "ER": "Eleanor Roosevelt"}
PLAIN = {"OH": "oral history", "FG": "Frank Gannon interviews", "SHO": "Senate Historical Office",
         "RNC": "Republican National Committee", "DNC": "Democratic National Committee", "ERP": "Eleanor Roosevelt Papers",
         "HL": "Henry Cabot Lodge, Jr., Papers"}
ARCH = {"RNL": "Richard Nixon Library", "DDEL": "Dwight D. Eisenhower Library", "JFKL": "John F. Kennedy Library",
        "LBJL": "Lyndon Baines Johnson Library", "HSTL": "Harry S. Truman Library", "HHPL": "Herbert Hoover Library",
        "COHP": "Columbia Oral History Project", "CSF": "California State University, Fullerton"}
OLD = {"Nixon Library": "RNL", "Eisenhower Library": "DDEL", "John F. Kennedy Library": "JFKL", "Kennedy Library": "JFKL",
       "Johnson Library": "LBJL", "Truman Library": "HSTL", "Hoover Library": "HHPL"}
EMPTY = re.compile(r"^(as the note gives it|as cited by w\.[\w-]+(; ?not read)?|repository not given in the note|published|"
                   r"press|book)$")
CON = {"B": "Box", "R": "Reel", "F": "Folder", "P": "Part"}
MON = r"(?:Jan|Feb|Mar|Apr|May|June?|July?|Aug|Sept?|Oct|Nov|Dec)[a-z]*\.?"
FILE = re.compile(r", (?=(?:(?:B|R|F|P) \d|Box \d|Reel \d|Folder \d|Series \w|PPS ?\d|Notebooks? \d|Collection \d|"
                  r"(?:Diary,? )?(?:" + "|".join(ARCH) + r")\b|[A-Z][\w.’']*(?: [A-Z][\w.’']*){0,2} (?:mss\b|[Pp]apers\b)))")


def word(k):
    return r"(?<![\w.*/-])" + k + r"(?![\w*])"


def opened(s, kind=""):
    if kind in ("study", "memoir"):              # a title keeps its own words; only the author's initials are opened
        return titled(re.sub(r"^RN(?=,)", "Nixon", s))
    s = re.sub(r"(?<!\*)\bNY (?=Post|Times|Herald)", "New York ", s)
    if kind == "press" and "*" not in s:         # "Newsweek, June 20, 1960": the paper's name in italics
        s = re.sub(r"^([A-Z][\w.'& -]*[a-z.])(?=, (?:" + MON + r" \d|\d))", r"*\1*", s)
    for k, v in PRESS.items():
        s = re.sub(r"\*" + k + r"\*", f"*{v}*", s)
        s = re.sub(word(k), f"*{v}*", s)
    for k, v in BOOKS.items():
        s = re.sub(word(k) + r",? ?", f"*{v}*, ", s)
    for d in (MEN, PLAIN):
        for k, v in d.items():
            s = re.sub(word(k), v, s)
    s = re.sub(r"(?<![\w.*])(B|R|F) (?=\d)", lambda m: CON[m[1]] + " ", s) if kind != "press" else s
    for k, v in ARCH.items():
        s = re.sub(word(k), v, s)
    s = re.sub(r"oral history,? oral history", "oral history", s)
    return re.sub(r"\bmss\b\.?", "papers", re.sub(r", (?=$|[,.;])", "", s)).strip()


def titled(s):
    """"Walsh, Gift of Insecurity, 161–181": the book's title in italics; an article's, in quotation marks, as it is."""
    if re.search(r"[*\"“”;:]|\bOH\b|\bVol\b|\d{4}[,)]|" + MON + r" \d", s):
        return s
    m = re.match(r"((?:[^,]+, ){1,3}and [^,]+|[^,]+(?:, (?:Jr|Sr)\.)?), (.+?)((?:, (?:pp?\. ?)?(?:\d[\d–\-n]*|passim|[ivxl]+)[^a-zA-Z]*)*)$", s)
    return f"{m[1]}, *{m[2]}*{m[3]}" if m and not re.search(r"\d", m[2].split(",")[-1][:2]) else s


def commas(s):
    out, depth, cur = [], 0, ""
    for ch in s:
        depth += (ch in "([{") - (ch in ")]}")
        if ch == "," and depth <= 0:
            out.append(cur.strip())
            cur = ""
        else:
            cur += ch
    return [x for x in out + [cur.strip()] if x]


def filed(s, old):
    """The file part of a note as `where`: archive, series, box or reel, the rest in the note's order."""
    arch = None
    for k in ARCH:
        m = re.search(r",? ?" + word(k) + r"\.?", s)
        if m:
            arch, s = ARCH[k], (s[:m.start()] + s[m.end():]).strip(" ,")
            break
    for k in sorted(OLD, key=len, reverse=True):         # a reader's "Series 320, Nixon Library"
        if not arch and re.search(r"(^|, )(Richard )?" + k + "$", s):
            arch, s = ARCH[OLD[k]], re.sub(r"(^|, )(Richard )?" + k + "$", "", s)
    if not arch and old in OLD:
        arch = ARCH[OLD[old]]
    bits = [re.sub(r"^(B|R|F|P) (?=\d)", lambda m: CON[m[1]] + " ", b) for b in commas(s.replace(";", ","))]
    rank = lambda b: -1 if re.search(r"(mss\b\.?|[Pp]apers)$", b) else 0 if re.match(r"(Series|Collection|Diary)\b", b) else 1 if re.match(r"(Box|Reel|Notebooks?|PPS)\b", b) else 2
    return ", ".join(dict.fromkeys(([arch] if arch else []) + [opened(b) for b in sorted(bits, key=rank)]))


def place(keep, kind):
    """A `where` that stood already: the archive's name in full; a newspaper has none but a file's."""
    if keep in OLD:
        return ARCH[OLD[keep]]
    if kind == "press" and not re.search(r"\d|[Pp]apers|mss|Library", keep):
        return ""
    return filed(keep, "") if re.search(r"(?<![\w])(?:[BRF] \d|mss\b|" + "|".join(ARCH) + r"\b)", keep) else keep


def change(r):
    """(what, where, left) for a row."""
    what, old = " ".join(str(r["what"]).split()), str(r.get("where") or "").strip()
    tail = re.match(r"as the note gives it:? ?\(?(.+?)\)?$", old)
    keep = "" if EMPTY.match(old) else tail[1] if tail else old
    if r.get("kind") in ("press", "study", "memoir"):
        m = None if r["kind"] != "press" else FILE.search(what)
    else:
        m = FILE.search(what)
    if not m or what[:m.start()].count("(") > what[:m.start()].count(")"):
        return opened(what, r.get("kind")), place(keep, r.get("kind")), ""
    head, loc = what[:m.start()], what[m.end():]
    if re.search(MON + r" \d{1,2}, \d{4}.* to |\bto [A-Z][\w.]+, " + MON + r" \d| and [^,]*, " + MON + r" \d|;", loc) or \
            len({k for k in ARCH if re.search(word(k), loc)}) > 1:
        return opened(what, r.get("kind")), place(keep, r.get("kind")), "a second document in the file part"
    got = filed(loc, keep)
    if keep and keep not in OLD and "Columbia" not in keep and re.sub(r"\W", "", keep).lower() not in re.sub(r"\W", "", got).lower() and \
            not re.match(r"(Nixon|Eisenhower|Kennedy|Johnson) Library|Series|B \d|.*papers", keep):
        got += "; " + keep
    return opened(head, r.get("kind")), got, ""


def quoted(s):
    return "'" + s.replace("'", "''") + "'" if re.search(r": | #|^[*\['\"&!%@`{>|-]|^\d|:$", s) else s


def unphrased(txt):
    """Every row's `where` without the phrase, by lines; what it adds is kept."""
    q = lambda s: "  where: " + quoted(s)
    txt = re.sub(r"(?m)^(  where: ')as the note gives it: ", r"\1", txt)
    txt = re.sub(r"(?m)^  where: as the note gives it \((.*)\)$", lambda m: q(m[1]), txt)
    return re.sub(r"(?m)^  where: as the note gives it\n", "", txt)


def main():
    a = sys.argv[1:]
    es = yaml.load(open(os.path.join(ROOT, "sources/witnesses/by-work", CARD + ".yaml")), LOAD)
    want = {e["of"] for e in (es if isinstance(es, list) else es["edges"]) if str(e.get("of", "")).startswith("x.")}
    n, left, shown = collections.Counter(), [], []
    for f in sorted(glob.glob(os.path.join(ROOT, "sources/witnesses/*.yaml"))):
        txt = open(f).read()
        parts = re.split(r"(?m)^(?=- id: )", txt)
        for i, b in enumerate(parts):
            wid = b[6:].split("\n", 1)[0].strip() if b.startswith("- id: ") else None
            if wid not in want:
                continue
            r = yaml.load(b, LOAD)[0]
            what, where, why = change(r)
            if why:
                left.append((wid, why, r["what"]))
            if what == " ".join(str(r["what"]).split()) and where == str(r.get("where") or ""):
                n["same"] += 1
                continue
            nb = re.sub(r"(?ms)^  where:.*?(?=^  \w+:|\Z|^#)", "", b)
            nb = re.sub(r"(?ms)^  what:.*?(?=^  \w+:)", lambda m: "  what: " + quoted(what) + "\n", nb)
            if where:
                nb = re.sub(r"(?ms)(^  (?:date|kind):[^\n]*\n)(?!.*^  (?:date|kind):)", lambda m: m[1] + "  where: " + quoted(where) + "\n", nb, count=1)
            t = yaml.load(nb, LOAD)[0]
            assert t["what"] == what and str(t.get("where") or "") == where, (wid, t.get("what"), what, t.get("where"), where)
            assert {k: v for k, v in t.items() if k not in ("what", "where")} == {k: v for k, v in r.items() if k not in ("what", "where")}, wid
            parts[i] = nb
            n["changed"] += 1
            shown.append((r["kind"], r["what"], r.get("where"), what, where))
        new = unphrased("".join(parts))
        n["phrase"] += new != "".join(parts)
        if "--write" in a and new != txt:
            open(f, "w").write(new)
    print(dict(n), "left", len(left))
    if "--left" in a:
        open(a[a.index("--left") + 1], "w").write("".join(f"{x}\t{y}\t{z}\n" for x, y, z in left))
    if "--show" in a:
        import random
        random.seed(7)
        for k, w, o, x, y in random.sample(shown, min(int(a[a.index("--show") + 1]), len(shown))):
            print(f"{k}: {w}  [{o}]\n    -> {x}  [{y}]")


if __name__ == "__main__":
    main()
