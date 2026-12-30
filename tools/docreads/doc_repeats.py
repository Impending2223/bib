"""The parentheses after a document's cite that say over what the citation now says (notes/guide/documents.md): counted, and
listed for a ruling. Nothing is changed.

    python3 -I tools/docreads/doc_repeats.py [--out FILE] [--show N]

A parenthesis is cut at its semicolons and commas, and each piece is
  said      in the citation: the kind, the number, the writer or recipient, the date, the file
  apart     what the template leaves out: classification, precedence, drafter, clearance, signature, copies, the hour
  other     anything else: what the document says or shows, a finding of the reader's
A parenthesis of `said` alone could go; one of `said` and `apart` would lose what the template leaves out on purpose; one that
mixes them with `other` would keep the `other`.
"""
import argparse
import collections
import csv
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from bib import documents, store  # noqa: E402

PAREN = re.compile(r"^,? ?\(((?:[^()]|\([^()]*\))*)\)")
APART = re.compile(r"^(?:(?:the |its )?(?:Top Secret|Secret|Confidential|Limited Official Use|Official Use Only|Unclassified|Eyes Only|Exdis|Limdis|Nodis|Noforn|Priority|Immediate|Flash|Niact|Emergency|Routine|"
                   r"Personal|Private|Restricted|Sensitive|Literally Eyes Only)(?: |$|/)|(?:also )?(?:drafted|cleared|approved|initial(?:l)?ed|signed|repeated|sent|copies|copy|passed|received|transmitted|uncleared|no (?:drafting|classification|time)|"
                   r"also (?:to|sent)|for the (?:President|Secretary))\b|\d{1,2}(?::\d\d)? ?(?:[ap]\.m\.|noon|midnight)|noon$|midnight$|\d{4}Z|(?:un)?dated |from the text)", re.I)
KIND = re.compile(r"^(?:the |a |its |his )?(?:(?:circular|action|information|briefing|handwritten|informal|long|short|typed|draft|summary|embassy|Embtel|Deptel|joint|State(?: Department)?|Department|Department's|Secretary's|White House)[ -])*(?:telegrams?|tels?\.|cables?|"
                  r"memorand(?:um|a)(?: (?:of|for)(?: (?:the|a|telephone))* (?:conversation|record|files?|meeting|discussion|President))?|memo|letter|message|note|airgram|despatch|dispatch|record|report|paper|minutes|notes)$", re.I)


def said(piece, r):
    """Whether the citation says it already."""
    p = piece.strip(" .")
    q = re.sub(r"^(?:the |a |an |its |his )", "", p)
    if KIND.match(p):
        return True
    no = re.sub(r"^nos?\. ", "", r["no"], flags=re.I)
    q = re.sub(r"\b(?:telegrams?|tels?\.|memorandum|airgram|despatch|letter|message|cable|circular|no\.|to|from|of|and|the|Department|State|Embassy|Mission|in|at|for|by)\b", " ", q, flags=re.I)
    if no:
        q = q.replace(no, " ")
    for n in [r[c] for c in ("by", "to", "parties", "post", "body")]:
        for w in re.findall(r"[\w’'-]+", n.replace("|", " ")):
            q = re.sub(rf"\b{re.escape(w)}(?:['’]s)?\b", " ", q)
    d = documents.day(r["date"])
    for x in (d, re.sub(r", \d{4}$", "", d)):
        q = q.replace(x, " ") if x else q
    q = re.sub(r"\b(?:Ambassador|Secretary|President|Mr|Under|Assistant|General|Deputy|Special)\b\.?", " ", q)
    if not re.search(r"\w", q):
        return True
    f = (r.get("file") or {}).get("file") or ""
    if f:
        n = lambda x: re.sub(r"\W+", "", x.replace("&", "and")).lower()  # noqa: E731
        return len(n(p)) > 5 and n(re.sub(r"\b(?:Department of State|National Archives|Kennedy Library|Johnson Library|Eisenhower Library)\b", "", p)) in n(f) or bool(
            re.match(r"(?:Department of State|(?:National Archives|Kennedy|Johnson|Eisenhower|LBJ|JFK) ?(?:Library)?|Central Files?\b|RG \d|Lot \d)", p))
    return False


def pieces(t):
    out, depth, cur = [], 0, ""
    for ch in t:
        depth += (ch in "([“\"" and ch != '"') - (ch in ")]”")
        if depth <= 0 and ch in ";,:":
            out.append(cur)
            cur = ""
        else:
            cur += ch
    return [x.strip() for x in out + [cur] if x.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out")
    ap.add_argument("--show", type=int, default=0)
    a = ap.parse_args()
    s = store.Series()
    rows, n = [], collections.Counter()
    for _, e in s.lists["cal"].entries():
        t = e.get("n") or ""
        for m, key, typed, _ in documents.found(s, t):
            n["cites"] += 1
            if typed:
                n["typed heads the build leaves out"] += 1
            p = PAREN.match(t[m.end():])
            if not p:
                continue
            n["with a parenthesis"] += 1
            r = documents.row(key)
            ks = ["said" if said(x, r) else "apart" if APART.match(x) else "other" for x in pieces(p.group(1))]
            c = "said alone" if set(ks) == {"said"} else "apart alone" if set(ks) == {"apart"} else "said and apart" if "other" not in ks else \
                "other alone" if set(ks) == {"other"} else "other, mixed"
            n[c] += 1
            rows.append((e["id"], key, c, p.group(1)))
    for k, v in n.most_common():
        print(f"{v:7,}  {k}")
    if a.out:
        with open(a.out, "w", encoding="utf-8", newline="") as f:
            csv.writer(f, delimiter="\t", lineterminator="\n").writerows([("id", "document", "class", "words"), *rows])
    if a.show:
        import random
        random.seed(a.show)
        for c in ("said alone", "said and apart", "apart alone", "other, mixed", "other alone"):
            print("\n" + c)
            xs = [r for r in rows if r[2] == c]
            for r in random.sample(xs, min(a.show, len(xs))):
                print("  ", r[1], "|", r[3][:220])


if __name__ == "__main__":
    main()
