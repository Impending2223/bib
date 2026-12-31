"""The parentheses after a document's cite that say over what the citation now says (notes/guide/documents.md): counted,
listed, and, with --write, taken out (the owner, Dec. 30, 2026: "Yes to deleting the repeated parentheses").

    python3 -I tools/docreads/doc_repeats.py [--out FILE] [--show N] [--changes FILE] [--write]

--changes lists each change (entry, document, the parenthesis before and after); --write makes them.

A parenthesis is cut at its semicolons and commas, and each piece is
  said      in the citation, word for word, but for the words for the kind of document; what may limit the cite is not (C25)
  file      the archive and file, which the first form of the citation prints and the later one does not
  apart     what the template leaves out: classification, precedence, drafter, clearance, signature, copies, the hour
  other     anything else: what the document says or shows, a finding of the reader's
A parenthesis of `said` alone goes. One of `said` with a particular or the file keeps those: "(telegram 1066, 11 a.m.)"
becomes "(11 a.m.)". One with anything of `other` in it stays whole. Run again it finds nothing to do.
"""
import argparse
import collections
import csv
import os
import re
import sys
import unicodedata

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from bib import documents, store  # noqa: E402

PAREN = re.compile(r"^,? ?\(((?:[^()]|\([^()]*\))*)\)")
APART = re.compile(r"^(?:(?:the |its )?(?:Top Secret|Secret|Confidential|Limited Official Use|Official Use Only|Unclassified|Eyes Only|Exdis|Limdis|Nodis|Noforn|Priority|Immediate|Flash|Niact|Emergency|Routine|"
                   r"Personal|Private|Restricted|Sensitive|Literally Eyes Only)(?: |$|/)|(?:also )?(?:drafted|cleared|approved|initial(?:l)?ed|signed|repeated|sent|copies|copy|passed|received|transmitted|uncleared|no (?:drafting|classification|time)|"
                   r"also (?:to|sent)|for the (?:President|Secretary))\b|\d{1,2}(?::\d\d)? ?(?:[ap]\.m\.|noon|midnight)|noon$|midnight$|\d{4}Z|(?:un)?dated |from the text)", re.I)
# The words for a document's kind, by family: a kind the citation does not give ("letter" beside a telegram) says something.
FAMILY = {w: f for f, ws in {
    "telegram": "telegram telegrams tel tels cable cables embtel deptel circular circ",
    "memorandum": "memorandum memoranda memo memcon record records report",
    "letter": "letter message", "note": "note notes minutes summary record", "airgram": "airgram", "despatch": "despatch dispatch",
    "paper": "paper", "estimate": "estimate nie snie", "talk": "conversation discussion telephone meeting"}.items() for w in ws.split()}
MONTH = set("jan feb mar apr may june july aug sept oct nov dec".split())
SMALL = set("a an at by for from in of on the to and with no nos doc".split())
LIMITS = re.compile(r"^(?:the|its|his|her|their|this|both|only) |\b(?:text|body|enclosure|attachment|tab|annex|n\.|para|part|first|second|last|draft|only)\b", re.I)


def _words(s):
    s = "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c)).replace("đ", "d").replace("Đ", "D").lower()
    s = re.sub(r"['’]s?\b", "", s)
    return re.findall(r"[a-z0-9]+(?:[./–-][a-z0-9]+)*", s)


def said(piece, r):
    """Whether the citation says it already, in its later form, the shorter: every word of the piece stands there, a President's
    name included and the names in the same order, but for the words for the kind of document and the small ones. A piece that
    may limit what the cite stands for stays (C25), and so does a name beside a talk: it says who spoke."""
    p = piece.strip(" .")
    if LIMITS.search(p):
        return False
    cite, ws = _words(documents.tail(r)), _words(p)
    if (r["parties"] or r["body"]) and any(w in cite and not w[0].isdigit() and w not in FAMILY and w not in MONTH for w in ws):
        return False
    fam = {FAMILY[w] for w in _words(r["kind"]) if w in FAMILY} | ({"talk", "memorandum", "note"} if r["parties"] or r["body"] else set())
    at = -1
    for w in ws:
        if w in SMALL or FAMILY.get(w) in fam:
            continue
        if w not in cite:
            return False
        if not w[0].isdigit() and w not in MONTH:
            i = next((i for i, x in enumerate(cite) if x == w and i > at), None)
            if i is None:
                return False
            at = i
    return bool(ws)


def filed(piece, r):
    """Whether the piece is the file, which the row holds and the first form prints."""
    f = (r.get("file") or {}).get("file") or ""
    n = lambda x: re.sub(r"\W+", "", x.replace("&", "and")).lower()  # noqa: E731
    p = re.sub(r"\b(?:Department of State|National Archives|Kennedy Library|Johnson Library|Eisenhower Library)\b", "", piece.strip(" ."))
    return bool(f) and re.search(r"\b(?:Files?|Lot \d|RG \d|Job \d|Papers|Records)\b", piece) is not None and len(n(p)) > 5 and n(p) in n(f)


def pieces(t):
    return [x.strip() for _, x in cut(t)]


def cut(t):
    """[(the mark before the piece, the piece with its spaces)], cut at the semicolons, commas and colons outside brackets and quotation marks."""
    out, depth, cur, sep = [], 0, "", ""
    for ch in t:
        depth += (ch in "([“\"" and ch != '"') - (ch in ")]”")
        if depth <= 0 and ch in ";,:" and not (ch == ":" and cur[-1:].isdigit()):
            out.append((sep, cur))
            cur, sep = "", ch
        else:
            cur += ch
    return [(sep, x) for sep, x in out + [(sep, cur)] if x.strip()]


def without(t, r):
    """The parenthesis's words less the pieces the citation says, two kept pieces with the strongest mark that stood between
    them, one kept piece told twice told once; "" where none is left; the words as they are where a piece of them is `other`
    (nothing to take out: t itself)."""
    ps = cut(t)
    if any(not said(x, r) and not filed(x, r) and not APART.match(x.strip()) for _, x in ps) or not any(said(x, r) for _, x in ps):
        return t
    out, mark, told = "", "", set()
    for sep, x in ps:
        mark = max(mark, sep, key=lambda c: bool(c) and ",:;".find(c) + 1)
        if said(x, r) or x.strip() in told:
            continue
        told.add(x.strip())
        out += (mark + x if out else x.strip())
        mark = ""
    return out.rstrip()


def strip(series, note):
    """(the note less the repeats, [(document, the parenthesis before, after)])."""
    out, pos, changes = [], 0, []
    for m, key, typed, _ in documents.found(series, note):
        p = PAREN.match(note[m.end():])
        if not p:
            continue
        new = without(p.group(1), documents.row(key))
        if new == p.group(1):
            continue
        out.append(note[pos:m.end()] + (f" ({new})" if new else ""))
        pos = m.end() + p.end()
        changes.append((key, p.group(1), new))
    return "".join(out) + note[pos:], changes


def _keep(secs, s):
    global SECS, SERIES
    SECS, SERIES = secs, s


def _save(i):
    SERIES.save_section(SECS[i])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--show", type=int, default=0)
    ap.add_argument("--changes")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    s = store.Series()
    rows, n, changes, secs = [], collections.Counter(), [], {}
    for sec, e in s.lists["cal"].entries():
        t = e.get("n") or ""
        if a.changes or a.write:
            new, cs = strip(s, t)
            changes += [(e["id"], *c) for c in cs]
            if cs:
                secs.setdefault(id(sec), (sec, []))[1].append((e, new))
        for m, key, typed, _ in documents.found(s, t):
            n["cites"] += 1
            if typed:
                n["typed heads the build leaves out"] += 1
            p = PAREN.match(t[m.end():])
            if not p:
                continue
            n["with a parenthesis"] += 1
            r = documents.row(key)
            ks = {"said" if said(x, r) else "file" if filed(x, r) else "apart" if APART.match(x) else "other" for x in pieces(p.group(1))}
            c = "other alone" if ks == {"other"} else "other, mixed" if "other" in ks else "said alone" if ks == {"said"} else "file alone" if ks == {"file"} else \
                "said, with a particular" if "said" in ks and "file" not in ks else "said, with the file" if "said" in ks else "a particular alone" if "file" not in ks else "a particular, with the file"
            n[c] += 1
            rows.append((e["id"], key, c, p.group(1)))
    for k, v in n.most_common():
        print(f"{v:7,}  {k}")
    if a.out:
        with open(a.out, "w", encoding="utf-8", newline="") as f:
            csv.writer(f, delimiter="\t", lineterminator="\n").writerows([("id", "document", "class", "words"), *rows])
    if a.changes:
        with open(a.changes, "w", encoding="utf-8", newline="") as f:
            csv.writer(f, delimiter="\t", lineterminator="\n").writerows([("id", "document", "before", "after"), *changes])
    if a.changes or a.write:
        print(f"{len(changes):,} parentheses in {sum(len(es) for _, es in secs.values()):,} entries: "
              f"{sum(not c[3] for c in changes):,} taken out whole, {sum(bool(c[3]) for c in changes):,} in part")
    if a.write:
        for sec, es in secs.values():
            for e, new in es:
                e["n"] = new
        import multiprocessing                    # a file each, so the files are written side by side
        with multiprocessing.get_context("fork").Pool(4, _keep, ([sec for sec, _ in secs.values()], s)) as pool:
            pool.map(_save, range(len(secs)), chunksize=1)
        print("written")
    if a.show:
        import random
        random.seed(a.show)
        for c in ("said alone", "said, with a particular", "said, with the file", "a particular alone", "other, mixed", "other alone"):
            print("\n" + c)
            xs = [r for r in rows if r[2] == c]
            for r in random.sample(xs, min(a.show, len(xs))):
                print("  ", r[1], "|", r[3][:220])


if __name__ == "__main__":
    main()
