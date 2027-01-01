"""The register's own words taken out of a witness's `where` and `what` (the owner, Dec. 30, 2026: "Yes, I approve the
cleanup in that order"; "I'm a bit skeptical of these "well just don't print it" solutions to something that shouldn't be
there on the backend either").

    python3 tools/witnesses/own_words.py [--out DIR] [--write]

Readers wrote "published", "repository not given in the note", "as Garrow cites them" where the repository and file go; the
build hid the words when it printed the row (footnotes.py). The rows now hold none of them, and the build hides nothing.

STYLE
 1. `where` is the repository and file, or for a print the publication, where `what` does not name it. "Published",
    "printed", "the newspaper", "as cited", "year not given", "original not seen" and "printed in the work cited" say
    neither, and go: `kind`, `form`, `date` and `read` say it. A row with no `form` takes one: study or account for a book
    (by its kind), else print.
 2. No place named: `where: not given`, where nothing else stands there, the record is unpublished (not a press piece, study,
    memoir, collection or hearing) and `what` names no library, file or publication itself. The build prints nothing for it.
 3. "Not deposited" (an interviewer's own) says why the trail ends: `open`.
 4. Who cites, names, quotes or describes the record, as a clause, a tail (", as Shesol cites it") or a parenthesis, in either field: goes
    where an edge of that work reaches the row. Of another work ("quoted in Branch, Pillar of Fire, 36", the row
    being Caro's) it stays, and prints. "As the note cites it" and the like: any edge. "Printed in
    Prezidium TsK KPSS, III, 374" is where the record can be read, and stays whatever the edges.
 5. "(page not given)", "(full cite at 102 n.62)": what the citation lacks shows; they go. A publisher's place and year stay.
 6. Rerunnable: nothing more to take out, nothing changed.
"""
import argparse
import collections
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import where_words as W  # noqa: E402
from tools.bib import store, witnesses  # noqa: E402

FORM, NONE, ANY = witnesses.OWN_FORM, witnesses.OWN_NONE, witnesses.OWN_CITED
VERB = r"(?:cit|quot|nam|describ|list|report|mention|giv|not)(?:es|s|ed|en|e)"
SAID = re.compile(rf"(?:as )?{VERB}(?:,? (?:or|and) {VERB})? (?:by|in|at) (?P<by>.+)$", re.I)
ASIS = re.compile(r"as (?P<by>.+?) (?:cites?|quotes?|gives?|reports?)(?: (?:it|them))?(?:, (?:\d+ n\.\w+|p\. \d+))?$")
LACK = re.compile(r"\s*\((?:full cite at [^()]*|(?:the )?(?:day and page|page|issue|day|file|date) not given(?: [^()]*)?|as cited|"
                  r"repository not given[^()]*)\)")
BOOKS = {"study": "study", "memoir": "account"}
PUBLIC = {"press", "study", "memoir", "collection", "hearing"}
PLACED = re.compile(r"\b(?:Library|Papers|Archiv\w*|Files?|NARA|NA|RG|Record Group|Box|FHOC|FLP|FRC|JMF|CMH|WNRC|NSF|POF|NSAM|"
                    r"Bulletin|Congressional Record|Cong\. Rec|Report|News|Times|Post|FBI|FK|MemCon File|POL|DEF|fond|f\.|op\.|"
                    r"\d{3}[A-Z]?\.\d\d\S*/\S+)\b|\*")


def reached(by, near, series):
    """Whether the work named is one whose edge reaches the row."""
    by = by.strip("[] ")
    if not near:
        return False
    if re.match(r"(?:the )?(?:text|authors?|editors?(?:' notes?)?|collection|hearings?|work cited|note|volume)\b(?!.*FRUS)", by) \
            or re.match(r"(?:[IVXL]+, )?\d+(?:[–-]\d+)?\b", by):
        return True
    k = W.key(by)
    if k or by.startswith("FRUS"):
        v, d = (k or "/").split("/")
        return any(c == v and re.match(rf"{d}\b", at) for c, at in near)
    cards, _ = W.split_cards(by, series, [c for c, _ in near])
    return bool(cards) and any(c in cards for c, _ in near)


def said(s, near, series):
    """None: no clause on who cites it. Else whether it goes."""
    s = s.strip()
    if ANY.match(s):
        return bool(near)
    if re.match(r"listed in Garrow's bibliography", s):
        return any(c.startswith("garrow-") for c, _ in near)
    if s == "as the House Select Committee on Assassinations cites it":
        return any(c == "hsca-final-report" for c, _ in near)
    m = SAID.match(s) or ASIS.match(s)
    return reached(m["by"], near, series) if m else None


def strip(seg, near, series):
    """A clause without its tail and parentheses on who cites the record (STYLE 4, 5)."""
    seg = LACK.sub("", seg)
    m = re.search(r", (?=as [^,;()]+$|cited by [^;()]+(?:\([^()]*\)[^;()]*)*$)", seg)
    if m and said(seg[m.end():], near, series):
        seg = seg[:m.start()]

    def paren(m):
        x = re.sub(r"^\w+, (?=as )", "", m[1])
        p = re.match(r"([A-Z][\w'’-]+), (?!(?:1[89]|20)\d\d$)\d+(?: n\.\w+(?:, the quote)?|: .*)?$", x)    # "(Navasky, 460 n.17)"
        return "" if said(x, near, series) or p and reached(p[1], near, series) else m[0]

    seg = re.sub(r", (as [A-Z][\w'’-]+ (?:cites|quotes|gives) it)(?=[:;,]| \(|$)",
                 lambda m: "" if said(m[1], near, series) else m[0], seg)
    return re.sub(r"\s*\(([^()]*(?:\([^()]*\)[^()]*)*)\)", paren, seg).strip()


def one(w, near, series):
    """{field: its new value, None to take it out} of a row."""
    new, segs, none = {}, [], False
    for seg in witnesses._split_top(str(w.get("where") or "")):
        seg = strip(seg, near, series)
        if not seg or FORM.match(seg) or said(seg, near, series):
            continue
        if NONE.match(seg):
            none = True
        elif seg == "not deposited":
            new["open"] = seg
        else:
            segs.append(seg)
    what = strip(str(w.get("what") or ""), near, series)
    if what and what != w.get("what"):
        new["what"] = what
    if none and not segs and w.get("kind") not in PUBLIC and not PLACED.search(what):
        segs = ["not given"]
    wh = "; ".join(segs)
    if wh != str(w.get("where") or ""):
        new["where"] = wh or None
        if not w.get("form") and any(FORM.match(x) for x in witnesses._split_top(str(w["where"]))):
            new["form"] = BOOKS.get(w.get("kind"), "print")
    return new


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    series = store.Series()
    rows, edges, _ = witnesses.load()
    near = collections.defaultdict(list)
    for c, es in edges.items():
        for e in es:
            near[e["of"]].append((c[2:], e["at"]))
    done = {i: n for i, w in rows.items() if (n := one(w, near[i], series))}
    print(f"{len(done)} rows:", dict(collections.Counter(k for n in done.values() for k in n)),
          f"not given: {sum(n.get('where') == 'not given' for n in done.values())}")
    if a.out:
        with open(os.path.join(a.out, "own-words.tsv"), "w") as f:
            for i, n in done.items():
                for k, v in n.items():
                    f.write("\t".join(" ".join(x.split()) for x in [i, str(rows[i].get("kind")), k, str(rows[i].get(k)), str(v), rows[i]["what"],
                                       "; ".join(f"{c} {at}" for c, at in near[i])]) + "\n")
    if a.write:
        for path in witnesses.files() + witnesses.pending_files():
            rs, hit = store.load_yaml(path), False
            for r in rs:
                for k, v in done.get(r.get("id"), {}).items():
                    hit = True
                    if v is None:
                        r.pop(k, None)
                    else:
                        r[k] = v
            if hit:
                store.dump_yaml(rs, path, header=W.head(path))


if __name__ == "__main__":
    main()
