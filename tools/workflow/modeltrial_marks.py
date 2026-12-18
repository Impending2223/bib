"""STYLE: the six scripts of work/proposals/model-trials.md, section 6: after a reader, each marks passages of the
FRUS documents for the audit to read. They judge nothing; they show where a reader's coverage may have a gap.

    python3 tools/workflow/modeltrial_marks.py RUNDIR [RUNDIR...]    marks of each saved reader run
                                                                     (notes/model-trial/<R>/<LIST>/reader)
    python3 tools/workflow/modeltrial_marks.py --all                 every saved reader run; writes
                                                                     notes/model-trial/ref/marks.tsv

1. A passage is a paragraph of the document's text (sources/frus-text/: each <p> of the body and of the footnotes,
   numbered from 0 in order; the heading is passage 0). A mark is (document, passage, script, detail); passage -1
   marks the whole document.
2. The scripts:
   1 uncited: a document of the list that no op of the patch cites, and that the book-check file does not name with
     a reason (its number, "doc. N" or "d N", on a line of "## Passed over");
   2 thin: a document of LONG words or more, or an editorial note, or a report (its heading), that only one entry
     of the patch cites (an `add` citing it, or the entry another op touches);
   3 dates: a date in the document's text or notes (a month's name and a day, or a day and a month's name; the year
     taken from the text where it follows, else the document's year), within the span, with no entry of the patch on
     that day citing the document; the passage that holds it is marked;
   4 names: a passage of the body whose proper names (words of two letters or more opening with a capital, not at a
     sentence's start, not a month, a day or a common title) stand in no entry of the patch citing the document,
     where it has at least NAMES of them;
   5 cites: a citation of a document that is not in sources/frus-text/, or a quotation of four words or more that
     stands in no cited document (tools/workflow/modeltrial_ref.py's quote check);
   6 tree: an entry of the tree the list's survey column names for the document ("entries of its days that may
     record it") that shares a name tag with the document's persons in the patch, and that the patch neither cites
     nor touches.
3. The measure of each script, against the reference (later): the share of faults that fall in marked passages,
   and the share of the list's words in marked passages (marked-words / words). Both are printed by the report
   script; this one only marks, and prints each run's marked share of words by script.
"""
import csv
import glob
import os
import re
import sys

import yaml

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modeltrial_ref as ref  # noqa: E402

LONG = 1500
NAMES = 2
MONTH_RE = "|".join(ref.MONTHS)
DATE1 = re.compile(r"\b(%s)\s+(\d{1,2})(?:,\s*(\d{4}))?" % MONTH_RE)
DATE2 = re.compile(r"\b(\d{1,2})\s+(%s)(?:,?\s*(\d{4}))?" % MONTH_RE)
SPAN = ("1960-01-01", "1970-01-19")
CAP = re.compile(r"(?<![.!?:]\s)(?<!^)\b([A-Z][a-zA-Z\u00C0-\u017F'’-]+)")
NOT_NAMES = set(ref.MONTHS) | {"Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday",
                               "Mr", "Mrs", "Secretary", "President", "Ambassador", "Minister", "Department",
                               "State", "Government", "Embassy", "Source", "Central", "Files", "Secret",
                               "Confidential", "Telegram", "Memorandum", "The", "This", "That", "He", "She", "It",
                               "We", "They", "In", "On", "At", "For", "As", "If", "But", "And", "Prime", "General",
                               "United", "States", "American", "Soviet", "Union", "Washington", "Moscow", "Department’s"}


def passages(key):
    raw = ref._TEXT.get(key) if ref._TEXT else None
    if raw is None:
        ref.doc_text(key)
        raw = ref._TEXT.get(key)
    if raw is None:
        return []
    parts = re.split(r"</(?:p|h3)>", raw)
    out = []
    for p in parts:
        t = ref.html.unescape(re.sub(r"<[^>]+>", " ", p))
        t = re.sub(r"\s+", " ", t).strip()
        if t:
            out.append(t)
    return out


def patch_of(rundir):
    ps = [p for p in glob.glob(os.path.join(rundir, "*.yaml"))
          if re.search(r"\d{4}-\d\d-\d\d-frus-1961-09-\d+-[a-z]\.yaml$", p)]
    return ps[0] if ps else None


def run_facts(rundir):
    """The patch's entries by the documents they cite: {doc: [(id, date, c+n plain, names)]}, ids touched by doc."""
    lst = rundir.rstrip("/").split(os.sep)[-2]
    by_doc, touched, quotes_bad = {}, {}, []
    p = patch_of(rundir)
    for k, body in (ref.ops(p) if p else []):
        if k == "add":
            e = body.get("entry") or body
            text = ref.plain(str(e.get("c") or "")) + " " + ref.plain(str(e.get("n") or ""))
            docs = ref.docs_in(e.get("n")) + ref.docs_in(e.get("c"))
            row = (str(e.get("id")), str(e.get("date") or ""), text,
                   {str(t) for t in e.get("tags") or [] if str(t).startswith("name:")})
            for d in set(docs):
                by_doc.setdefault(d, []).append(row)
                if ref.doc_text(d) is None:
                    quotes_bad.append((d, -1, 5, "not in sources/frus-text"))
            r = {"list": lst, "docs": " ".join(sorted(set(docs))), "date": str(e.get("date") or ""), "_entry": e}
            f = ref.flags(r)
            m = re.search(r"quote:(\d+)", f)
            if m:
                for d in sorted(set(docs)):
                    quotes_bad.append((d, -1, 5, "%s quotations not found (%s)" % (m.group(1), e.get("id"))))
        else:
            for d in ref.docs_in(yaml.safe_dump(body, allow_unicode=True)):
                touched.setdefault(d, set()).add(str(body.get("id") or ""))
    return lst, by_doc, touched, quotes_bad


def passed_over_docs(rundir):
    out = set()
    for p in glob.glob(os.path.join(rundir, "*.md")):
        if os.path.basename(p).startswith(("audit-", "report-")):
            continue
        with open(p) as f:
            t = f.read()
        i = t.find("## Passed over")
        if i < 0:
            continue
        sec = t[i:]
        j = sec.find("\n## ", 3)
        sec = sec[:j] if j > 0 else sec
        for m in re.finditer(r"\b(?:doc\.?|d)\s*(\d+)\b", sec):
            out.add(m.group(1))
    return out


def list_rows(lst):
    with open(os.path.join(ref.ROOT, "notes", "frus-reading", "1961-09-%s.tsv" % lst), newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def iso(day, month, year):
    try:
        return "%04d-%02d-%02d" % (int(year), ref.MONTHS.index(month) + 1, int(day))
    except ValueError:
        return None


def marks(rundir):
    lst, by_doc, touched, quotes_bad = run_facts(rundir)
    rows = list_rows(lst)
    passed = passed_over_docs(rundir)
    out = list(quotes_bad)
    for r in rows:
        k, head = r["key"], r["heading"]
        ps = passages(k)
        words = sum(len(p.split()) for p in ps)
        entries = by_doc.get(k, [])
        n_entries = len({e[0] for e in entries} | touched.get(k, set()))
        if n_entries == 0 and k not in touched and r["number"] not in passed:
            out.append((k, -1, 1, "no op cites it"))
        if n_entries == 1 and (words >= LONG or "Editorial Note" in head or "Report" in head):
            out.append((k, -1, 2, "%d words, one entry" % words))
        days = {e[1] for e in entries}
        year = r["date"][:4]
        for i, p in enumerate(ps):
            for m in list(DATE1.finditer(p)) + list(DATE2.finditer(p)):
                g = m.groups()
                d = iso(g[1], g[0], g[2] or year) if m.re is DATE1 else iso(g[0], g[1], g[2] or year)
                if d and SPAN[0] <= d <= SPAN[1] and d not in days:
                    out.append((k, i, 3, d))
        text = " ".join(e[2] for e in entries).lower()
        for i, p in enumerate(ps[1:], 1):
            if p.startswith("Source:") or re.match(r"^\d+ Source:", p):
                continue
            nm = {w for w in CAP.findall(p) if w not in NOT_NAMES and len(w) > 1}
            if len(nm) >= NAMES and not any(w.lower() in text for w in nm):
                out.append((k, i, 4, " ".join(sorted(nm))[:120]))
        names = set().union(*[e[3] for e in entries]) if entries else set()
        cited_ids = {e[0] for e in entries} | touched.get(k, set())
        for m in re.finditer(r"(cal\.\S+) \[([^\]]*)\]", r.get("entries of its days that may record it") or ""):
            eid, keys = m.group(1), {"name:" + x.strip() for x in m.group(2).split(",")}
            if eid not in cited_ids and keys & names:
                out.append((k, -1, 6, eid))
    # one mark a (document, passage, script)
    seen, uniq = set(), []
    for m in out:
        key = m[:3]
        if key not in seen:
            seen.add(key)
            uniq.append(m)
    return lst, rows, uniq


def share(rows, ms):
    """Marked words over all words of the list, by script."""
    total, marked = 0, {}
    for r in rows:
        ps = passages(r["key"])
        total += sum(len(p.split()) for p in ps)
    for s in range(1, 7):
        w = 0
        for r in rows:
            ps = passages(r["key"])
            mine = [m for m in ms if m[0] == r["key"] and m[2] == s]
            if any(m[1] == -1 for m in mine):
                w += sum(len(p.split()) for p in ps)
            else:
                w += sum(len(ps[i].split()) for i in {m[1] for m in mine} if 0 <= i < len(ps))
        marked[s] = w
    return total, marked


def main(argv):
    if argv == ["--all"]:
        dirs = sorted(d for d in glob.glob(os.path.join(ref.OUT, "*", "*", "reader"))
                      if d.split(os.sep)[-2] in ("2", "5", "8"))  # not the search (ref/search/reader)
    else:
        dirs = argv
    out = []
    for d in dirs:
        lst, rows, ms = marks(d)
        total, marked = share(rows, ms)
        print("%s\tmarks %d\t%s" % (d, len(ms), "\t".join("s%d %.0f%%" % (s, 100 * marked[s] / max(total, 1))
                                                          for s in range(1, 7))))
        for m in ms:
            out.append({"run": os.path.relpath(d, ref.OUT), "doc": m[0], "passage": m[1], "script": m[2],
                        "detail": m[3]})
    if argv == ["--all"]:
        print(ref.write("marks.tsv", out, ["run", "doc", "passage", "script", "detail"]))


if __name__ == "__main__":
    main(sys.argv[1:])
