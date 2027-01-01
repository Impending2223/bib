"""The head a reader typed before a document's link ("Memorandum from Bundy to Johnson, [FRUS ...](...)"), tested against the
document's row and then taken out of the stored note: the citation is written from the row (notes/guide/documents.md; the
owner, Dec. 31, 2026: "Yes, I approve the cleanup in that order").

    python3 tools/docreads/typed_heads.py [--out DIR] [--seen FILE] [--write]

--out writes heads.tsv, a line for each head: the entry, the document, the finding, the ground, the head, the row's form.
--write takes out the heads found `same`, and no other. Run again it finds only those that stay.
--seen is a reader's list, a document and a head on each line with a tab between: the heads he found to say no more than the
row, which count as `same`.

STYLE
 1. A head is what documents.found() gives as one: what the build already leaves out of the page for the row's words.
 2. It stays where it says another thing than the row, and a reader looks:
      date     a day, or a year, that is not the document's
      number   a telegram's, memorandum's or estimate's number that is not the row's
      kind     a word for the document of another family (a letter, and the row has a memorandum)
      person   a writer or a recipient, where the row names a person in that place, with no surname in common
 3. It stays, a part, where it names a piece of the document: an attachment, an enclosure, an appendix, a tab, a paragraph,
    one document inside another. Where the fact stands in that paper, the head is written anew to end in "attached to" or
    "transmitted in" (documents.md), and is then no head of the document at all.
 4. It stays, a gain, where the row lacks what it gives: a number; the writer, the recipient or the parties of a document
    whose row has none. The row is mended in rows-fixed.tsv, and the next run finds the head `same`.
 5. Anything else is `same`. What goes with it is what the template leaves out (documents.md): offices beside names,
    countries for posts, who signed for an office, the drafter and the clearance, and the hour.
 6. The hour: a head's hour with the entry's own time empty is listed (hours.tsv) for the entry whose day is the document's
    day; whether it is the act's hour is not a script's to say.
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

MON = "jan feb mar apr may jun jul aug sep oct nov dec".split()
DATE = re.compile(r"\b(Jan|Feb|Mar|Apr|May|June?|July?|Aug|Sept?|Oct|Nov|Dec)(?:\.|[a-z]+)? (\d{1,2})\b(?![:\d])(?:[–-]\d{1,2})?(?:, (19\d\d)\b)?")
MADE = re.compile(r"\b(?:drafted|approved|prepared|cleared|signed|initialed|uncleared|repeated)\b.*")      # who drafted or cleared it, and when
HOUR = re.compile(r"\b\d{1,2}(?::\d\d)?(?: ?[–-] ?\d{1,2}(?::\d\d)?)? ?(?:[ap]\.m\.)|\b(?:noon|midnight)\b|\b\d{4}(?:\d\d)?Z\b")
PART = re.compile(r"\b(?:attached|attachments?$|enclosed|enclosure|appendix|annex|tab [A-Z]\b|paragraph|quoting|printed in|transmitting|transmitted|report's attachments)|\b(?:in|and)$", re.I)
WITH = re.compile(r",? (?:with|and) (?:its|the|an|his) (?:attachments?|enclosures?)\b.*|,? with attachments\b.*| and attachment\b.*")      # a document with what hangs on it is the document
FAMILY = {w: f for f, ws in {
    "sent": "telegram circular cable airgram tosec secto todis disto nusup tocah hakto message despatch letter personal", "memo": "memorandum memoranda record records minutes notes note summary report paper study "
    "discussion meeting conversation estimate nie snie assessment briefing diary talking statement plan", "order": "nsam directive action"}.items() for w in ws.split()}
NUM = re.compile(r"(?:\b(?:[Tt]elegrams?|[Aa]irgrams?|[Dd]espatch|[Mm]emorandum|NSAM|S?NIE|[Ee]stimate|[Ll]etter)(?: (?:[Nn]os?\. ?|Tagg |CAP |CAS |Tosec |Secto |Todis |Disto )?| ?\((?:Nusup |Tosec |Secto ))|\b(?=JCSM|I[–-]\d))"
                 r"((?:JCSM|I|A|CAP|CAS|PMO)?[ –-]?\d[\d.,/–-]*(?:[–-]?[A-Z]{3}/\d+)?)")
OFFICE = re.compile(r"\b(?:Embassy|Department|Mission|Consulate|Secretary|Director|Chief|Station|Agency|Council|Board|Staff|Committee|Group|Office|State|Delegation|President|Ambassador|Chairman|Commander|Bureau|White House|Legation|"
                    r"Government|Command|Force|Consul|posts|Under|Assistant|Deputy|Representative|Administrator|Adviser|Counsel|Officer|High Commissioner|Premier|Prime Minister|Attorney General)\b")


def fold(s):
    s = (s or "").replace("đ", "d").replace("Đ", "D").replace("’", "'").replace("–", "-")
    return "".join(c for c in unicodedata.normalize("NFD", s) if not unicodedata.combining(c))


def digits(s):
    return re.sub(r"[^\d]", "", s or "")


def dates(h, r):
    """A day or year in the head that is not the document's."""
    ds = [x for x in re.split("/", r["date"] or "") if x]
    for m in DATE.finditer(MADE.sub(" ", HOUR.sub(" ", h))):
        md = f"{MON.index(m.group(1)[:3].lower()) + 1:02d}-{int(m.group(2)):02d}"
        if not ds:
            return f"{m.group(0)}; the row has no date"
        if len(ds) == 2:
            ok = ds[0][5:] <= md <= ds[1][5:]
        else:
            ok = md == ds[0][5:] or len(ds[0]) < 10 and ds[0][5:7] in ("", md[:2])
        if not ok or m.group(3) and m.group(3) not in {d[:4] for d in ds}:
            return m.group(0)
    return ""


def number(h, r):
    """("number" or "gain", the head's number) where the row's is another or wanting."""
    m = NUM.search(DATE.sub(" ", HOUR.sub(" ", h)))
    if not m:
        return None
    n = m.group(1).strip(" ,.–-")
    if digits(n) == digits(r["no"]) or digits(n) in re.findall(r"\d+", r["no"]) or n in r["title"] + r["body"]:
        return None
    return ("number" if r["no"] else "gain"), n


def kind(h, r):
    m = re.match(r"(?:(?:Circular|Information|Action|Draft|Summary|Intelligence|Briefing|Special|National) )*(?:Security |Intelligence )?([A-Za-z]+)", h)
    a = FAMILY.get(m.group(1).lower()) if m else None
    if r["kind"] == "" or a is None:
        return ""
    fams = {FAMILY.get(w.lower()) for w in re.findall(r"\w+", r["kind"])} - {None}
    if re.search("Action|Directive", r["kind"]) and a == "memo":
        return ""
    letter = {"letter", "memorandum", "telegram", "message"}
    w, kw = m.group(1).lower(), {x.lower() for x in re.findall(r"\w+", r["kind"])}
    if w == "letter" and not kw & {"letter", "message", "note"}:
        return m.group(1)
    return m.group(1) if fams and a not in fams and w in letter | {"airgram", "minutes", "record", "notes"} else ""


def sides(h):
    """(the writer's words, the recipient's) of "… from A to B", "A to B", with the offices and dates out."""
    x = re.sub(r"[\"“][^\"”]*[\"”]", " ", HOUR.sub(" ", h))
    x = re.sub(r",? letter of\b.*", "", DATE.sub("", MADE.sub("", x))).strip(" ,")
    x = re.sub(r"(?<=\w) (?:at|in|of) (?:New )?[A-Z]\w+(?= to |[ ,]*(?:\(|,|$))|\b(?:Ambassador|Representative(?:-Designate)?|Consultant) to (?:the )?[^()]*(?=\()", " ", x)
    x = re.sub(r"\((?=[^()]*(?:\d{4}|a\.m|p\.m|[Dd]rafted|\d))[^()]*\)", " ", x)
    m = re.match(r"^(?:.*?\bfrom |(?!.*\bfrom\b)(?:[Cc]ircular |[Ii]nformation |[Aa]ction |[Dd]raft )?(?:[Tt]elegram|[Mm]emorandum|[Mm]essage|[Ll]etter)\b[^A-Za-z]*(?:by )?)?(?:the )?(.*?),? to (?:the )?(.+?)(?:, (?=drafted|signed|approved|attached|cop|with|through|at |"
                 r"Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec|in the)|$)", x)
    return (m.group(1), m.group(2)) if m else None


def surnames(words):
    """The surnames in a side: a name in parentheses after an office, else the words if no office is among them."""
    if " and " not in words:
        words = re.sub(r"(?<=\w\w|r\.), [A-Z]\w+$", "", words.strip(" ,"))           # "Dean Rusk, Geneva": the post
    p = re.findall(r"\(((?:[A-Z][\w.'’-]*,? ?)+)\)", words)
    if p:
        return [fold(x).split()[-1].lower() for x in p if x.strip()]
    if OFFICE.search(words) or not re.match(r"^[A-Z]", words):
        return []
    return [fold(w[-1]).lower() for part in re.split(r",? and |, ", words) for w in [[t for t in re.findall(r"[^\W\d_][\w'’-]+", part) if t not in ("Jr", "Sr")]] if w and w[-1][0].isupper()]


def person(h, r):
    s = sides(h)
    if not s or r["parties"] or r["body"]:
        return ""
    for words, f in zip(s, ("by", "to")):
        names = surnames(words)
        row = [t for t in documents._toks(r[f]) if t[2] != "@"]
        if names and row and not any(n in fold(t[0]).lower() for n in names for t in row):
            return f"{f}: {words}"
    return ""


def missing(h, r):
    """One of several writers or recipients whom the row leaves out, where it names another."""
    s = sides(h)
    for words, f in zip(s or (), ("by", "to")):
        row = [t for t in documents._toks(r[f]) if t[2] != "@"]
        lost = [n for n in surnames(words) if not any(n in fold(t[0]).lower() for t in row)]
        if row and lost and not (r["parties"] or r["body"]):
            return f"{f}: {words}"
    return ""


def gain(h, r):
    """What the head gives of persons where the row has nobody in that place."""
    s = sides(h)
    if s and not r["parties"] and not r["body"]:
        for words, f in zip(s, ("by", "to")):
            if not r[f] and surnames(words):
                return f"{f}: {words}"
    if not (r["by"] or r["parties"] or r["body"] or r["title"]):
        m = re.search(r"(?:\b(?:by|with) |onversation,? (?:between |of )?|discussion, |\()((?:[A-Z][\w.'’-]+,? (?:and )?)+)", DATE.sub(" ", h) + " ")
        if m and not OFFICE.search(m.group(1)) and not re.match(r"Nusup|Action", m.group(1)) and r["kind"] not in documents.ABBR:
            return "by or parties: " + m.group(1).strip(" ,(")
    return ""


def test(h, r):
    """(the finding, its ground) of a head (STYLE 2 to 5)."""
    h = WITH.sub("", h.strip(" ,"))
    if PART.search(h):
        return "part", PART.search(h).group(0).strip()
    for name, f in (("date", dates), ("kind", kind), ("person", person)):
        x = f(h, r)
        if x:
            return name, x
    x = number(h, r)
    if x:
        return x
    x = missing(h, r) or gain(h, r)
    return ("gain", x) if x else ("same", "")


def heads(s):
    """[(entry, match, key, head)] of the calendar's notes."""
    for _, e in s.lists["cal"].entries():
        n = e.get("n")
        if isinstance(n, str) and "[" in n:
            for m, key, h, _ in documents.found(s, n):
                if h:
                    yield e, m, key, h


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--out")
    ap.add_argument("--seen")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    seen = {tuple(x.rstrip("\n").split("\t")[:2]) for x in open(a.seen, encoding="utf-8")} if a.seen else set()
    s = store.Series()
    got, cuts, hours = [], collections.defaultdict(list), []
    for e, m, key, h in heads(s):
        r = documents.row(key)
        f, why = ("same", "seen") if (key, h.strip()) in seen else test(h, r)
        got.append((e["id"], key, f, why, h.strip(), documents.head(r)))
        t = HOUR.search(h)
        if t and not any(e.get(k) for k in ("time", "time_range", "time_band")) and str(e.get("date")) == r["date"]:
            hours.append((e["id"], key, t.group(0), h.strip(), e.get("c") or ""))
        if f == "same":
            cuts[e["id"]].append((m.start() - len(h), m.start()))
    c = collections.Counter(x[2] for x in got)
    print(f"{len(got)} typed heads: " + ", ".join(f"{n} {k}" for k, n in c.most_common()) + f"; {len(hours)} hours for an entry with none")
    if a.out:
        os.makedirs(a.out, exist_ok=True)
        for name, rows in (("heads.tsv", got), ("hours.tsv", hours)):
            with open(os.path.join(a.out, name), "w", encoding="utf-8", newline="") as f:
                csv.writer(f, delimiter="\t", quoting=csv.QUOTE_NONE, escapechar="\\", lineterminator="\n").writerows(rows)
    if a.write:
        secs = {}
        for i, spans in cuts.items():
            _, sec, e = s.get(i)
            n = e["n"]
            for x, y in sorted(spans, reverse=True):
                n = n[:x] + n[y:]
            e["n"] = n
            secs[id(sec)] = sec
        for sec in secs.values():
            s.save_section(sec)
        print(f"{sum(map(len, cuts.values()))} taken out of {len(cuts)} entries")


if __name__ == "__main__":
    main()
