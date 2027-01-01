"""The threads of domestic intelligence (the owner, Jan. 1, 2027, rules/owner-words/2026-12.md): sheets for readers, and
their answers put into the entries' threads.

    python3 -I tools/threads/domestic_sheets.py make DIR [--size 250]     DIR/sheet-NN.tsv, and DIR/left.tsv (not picked)
    python3 -I tools/threads/domestic_sheets.py apply ANSWERS...  [--write]     the answers put in; a count by kind

STYLE
 1. What goes on a sheet (picked): an entry of the threads OLD (Intelligence, Antisubversion, Las Vegas wiretap) whose
    line has a word of the watch on Americans (STRONG), or that cites a book on it (BOOKS), or that has a thread of a
    matter at home (HOME) and none of a matter abroad; and an entry of none of them that has a word of METHOD in its
    line, and the Bureau or another agency with it. The rest stay as they are (left.tsv).
 2. A sheet's row: id, day, threads as they stand, a hint, the line. The hint is the code of the Church Committee's
    chapter the note cites (Book III's pages: CHAPTERS); it says where the matter was told, not what it is.
 3. An answer's row: id, codes (CODES, commas between, most fitting first; "-" for none). One or two codes of the new
    family; I to keep `intelligence`; A to keep `antisubversion`; "=" to leave the entry as it is.
 4. What an answer does: `intelligence`, `antisubversion` go unless kept; the codes' threads come in their place: first,
    where the first thread was one of the two and is not kept (or is named after them), else in `also`, after the target's threads. Where no
    code is given and the first thread would go with nothing else left, the entry stands and is listed. A target's
    thread (King, Black nationalism, Opposition to the war) is never moved.
"""
import argparse
import collections
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..")))

TOP = "domestic-intelligence"
CODES = {"D": TOP, "C": TOP + "-counterintelligence", "W": TOP + "-wiretaps", "F": TOP + "-informants",
         "M": TOP + "-mail", "T": TOP + "-taxes", "Y": TOP + "-army", "B": TOP + "-break-ins", "H": TOP + "-cia",
         "N": TOP + "-nsa", "I": "intelligence", "A": "antisubversion"}
OLD = ("intelligence", "antisubversion")
PICK = set(OLD) | {"crime-and-hijacking-maheu"}
CHURCH3 = "w.sen-church-final-report-book-iii"
BOOKS = ("sen-church-final-report-book-iii", "sen-church-final-report-book-ii]", "garrow-fbi-and-martin-luther",
         "churchill-cointelpro-papers", "fbi-liuzzo-file", "rowe-my-undercover-years", "theoharis-", "powers-secrecy-and-power",
         "donner-")
CHAPTERS = ((1, "C"), (79, "King"), (185, "C"), (225, "F"), (271, "W"), (353, "B"), (373, "D"), (559, "M"), (679, "H"),
            (733, "N"), (785, "Y"), (835, "T"), (921, "D"))
METHOD = re.compile(r"COINTELPRO|[Cc]ounterintelligence [Pp]rogram|wire-?tap|\btaps?\b|\btapped|\btapping|\bbug(?:s|ged|ging)\b|"
                    r"microphone|electronic surveillance|eavesdrop|informants?\b|informers?\b|black bag|[Mm]ail cover|"
                    r"opens? (?:the |their |his )?(?:mail|letters)|name checks?\b|under surveillance")
AGENCY = re.compile(r"\bFBI\b|Bureau|Hoover|\bCIA\b|\bNSA\b|\bIRS\b|Internal Revenue|Army|agents?\b|DeLoach|Sullivan|police")
STRONG = re.compile(METHOD.pattern + r"|\bFBI\b|Hoover\b|DeLoach|HT-?L(?:INGUAL|ingual)|[Mm]ail (?:opening|program|intercept)|CHAOS|MERRIMAC|RESISTANCE|Merrimac|\bIRS\b|Internal Revenue|"
                    r"Army [Ii]ntelligence|CONUS|[Mm]ilitary [Ii]ntelligence [Gg]roup|surreptitious|burglar|SHAMROCK|Shamrock|"
                    r"MINARET|Minaret|watch ?list|Huston|Security Index|Reserve Index|Rabble|Key Activist|Socialist Workers|"
                    r"Panther|\bKlan|New Left|CPUSA|Levison|\bSDS\b|antiwar|Ober\b|Interdivisional|Red Squad")
HOME = {"king", "king-poor-peoples", "king-memphis", "black-nationalism", "war-opposition", "students", "civil-rights-organizations",
        "civil-disorders", "civil-disorders-kerner", "puerto-rico", "mississippi", "alabama", "alabama-birmingham", "georgia",
        "georgia-albany", "march-on-washington", "right-and-the-military", "conservative-movement", "freedom-rides", "labor",
        "federal-taxes", "obscenity-and-censorship", "elections-1968-chicago", "elections-1968", "elections-1964", "elections-1960",
        "press", "sugar", "sit-ins", "school-aid", "crime-and-hijacking", "democratic-party", "white-house"}
ABROAD = re.compile(r"^(?:cuba|congo|laos|vietnam|soviet|china|missile-crisis|middle-east|israel|egypt|latin-america|africa|britain|france|"
                    r"west-germany|east-germany|berlin|iran|india|indonesia|thailand|taiwan|angola|testing|space|defense|japan|korea|"
                    r"europe|united-nations|cambodia|syria|jordan|greece|italy|pakistan|philippines|ghana|ethiopia|somalia|portugal)")


def chapter(note):
    """The code of the chapter of Book III the note's first cite of it lies in, or '' (STYLE 2)."""
    m = re.search(re.escape(CHURCH3) + r"\]\](?:[^\[;.]{0,40}?), (\d+)", note or "")
    if not m:
        return ""
    p, out = int(m.group(1)), ""
    for start, code in CHAPTERS:
        if p >= start:
            out = code
    return out


def picked(threads, line, note):
    """True where the entry goes on a sheet (STYLE 1)."""
    t = set(threads)
    if t & PICK:
        return bool(STRONG.search(line) or any(b in note for b in BOOKS)
                    or (t & HOME and not any(ABROAD.match(x) for x in t)))
    return bool(METHOD.search(line) and AGENCY.search(line) and (t & HOME or any(b in note for b in BOOKS)))


def rethread(threads, codes):
    """The threads after an answer (STYLE 4), or None where nothing would be left."""
    new = [CODES[c] for c in codes if c not in "IA"]
    keep = {CODES[c] for c in codes if c in "IA"}
    first, rest = threads[0], list(threads[1:])
    gone = {x for x in OLD if x not in keep}
    if first in OLD and (first in gone or (codes and codes[0] not in "IA")):
        out = (new or [CODES[c] for c in codes if c in "IA"]) + rest
    else:
        out = [first] + rest + new
    out += [CODES[c] for c in codes if c in "IA"]
    seen = []
    for x in out:
        if x not in gone and x not in seen:
            seen.append(x)
    return seen or None


def threads_of(e):
    return [x for x in [e.get("thread")] + list(e.get("also") or []) if x]


def squash(x):
    return re.sub(r"\s+", " ", str(x or "")).strip()


def make(args):
    from tools.bib import store
    s = store.Series()
    rows, left = [], []
    for _, e in s.lists["cal"].entries():
        t = threads_of(e)
        if not t:
            continue
        line, note = squash(f"{e.get('title') or ''} {e.get('c') or ''}"), squash(e.get("n"))
        if picked(t, line, note):
            rows.append((e["id"], str(e.get("date") or ""), "/".join(t), chapter(note), line[:900]))
        elif set(t) & PICK:
            left.append((e["id"], str(e.get("date") or ""), "/".join(t), "", line[:200]))
    os.makedirs(args.dir, exist_ok=True)
    for k in range(0, len(rows), args.size):
        write(os.path.join(args.dir, f"sheet-{k // args.size + 1:02d}.tsv"), rows[k:k + args.size])
    write(os.path.join(args.dir, "left.tsv"), left)
    print(f"{len(rows)} on {(len(rows) + args.size - 1) // args.size} sheets; {len(left)} left as they are")


def write(path, rows):
    with open(path, "w", newline="") as f:
        csv.writer(f, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, quotechar=None, escapechar="\\").writerows(rows)


def answers(paths):
    out = {}
    for p in paths:
        for n, ln in enumerate(open(p), 1):
            f = ln.rstrip("\n").split("\t")
            if len(f) < 2 or f[0] in ("id", ""):
                continue
            codes = [c.strip() for c in f[1].split(",") if c.strip()]
            if codes in (["="],):
                out[f[0]] = None
                continue
            codes = [] if codes == ["-"] else codes
            bad = [c for c in codes if c not in CODES]
            if bad:
                raise SystemExit(f"{p}:{n}: no such code {bad}")
            out[f[0]] = codes
    return out


def apply(args):
    from tools.bib import store
    s = store.Series()
    got, secs, count, stood = answers(args.answers), {}, collections.Counter(), []
    for i, codes in got.items():
        hit = s.get(i)
        if not hit:
            raise SystemExit(f"no entry {i}")
        _, sec, e = hit
        if codes is None:
            count["left"] += 1
            continue
        was = threads_of(e)
        new = rethread(was, codes)
        if new is None:
            stood.append(i)
            continue
        if new == was:
            count["the same"] += 1
            continue
        e["thread"] = new[0]
        if new[1:]:
            e["also"] = new[1:]
        else:
            e.pop("also", None)
        secs[sec.id] = sec
        count["changed"] += 1
        for x in new:
            if x not in was:
                count["+ " + x] += 1
        for x in was:
            if x not in new:
                count["- " + x] += 1
    for k, v in sorted(count.items()):
        print(f"{v:6} {k}")
    if stood:
        print("no thread would be left, so it stands:", " ".join(stood))
    if args.write:
        for sec in secs.values():
            s.save_section(sec)


def main(argv=None):
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="do", required=True)
    m = sub.add_parser("make")
    m.add_argument("dir")
    m.add_argument("--size", type=int, default=250)
    a = sub.add_parser("apply")
    a.add_argument("answers", nargs="+")
    a.add_argument("--write", action="store_true")
    args = ap.parse_args(argv)
    (make if args.do == "make" else apply)(args)


if __name__ == "__main__":
    main()
