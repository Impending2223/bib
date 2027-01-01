"""The sources of one book that no sentence of their line is tied to (./bib claims untied), laid out for a reader to tie
cheaply, and the reader's answers made a patch. The owner's and the queue's order, Jan. 1, 2027: the entries of one book in page
order, the page's text given by the script, the reader only saying which sentence each source bears.

    python3 tools/claims/tie_book.py sheet CARD --pages DIR --out DIR [--per 75]
    python3 tools/claims/tie_book.py patch CARD --out DIR --name NAME [--check]

STYLE
 1. sheet: a job for each row `CARD PAGE: ?`, in page order, numbered, `--per` to a file (sheet-1.txt ...): the entry's id and
    when, its line by its units (claims.py, STYLE 1) with their letters, and the text of the page. DIR of the pages holds
    one text a printed page (123.txt), from OCR or the copy's own text layer. Of a chronology (a page whose paragraphs open
    on a month and day, in Chinese) only the entry's day is given, with the one before it where the page opens in its middle;
    the whole page where no paragraph is of that day. A page is given once to a run of entries that ask the same of it.
 2. The reader writes answers-N.tsv: number, units ("A", "A, C", "all"; `place`, `date` or `time` for a fact with no words
    in the line; `none`: the page does not bear the line; `look`: the text given does not settle it), and for `none` and `look`
    a few words why; for any other number a few words only where the page contradicts the line.
 3. patch: a `src` op for each run of units, by the units' words (cuts.py, STYLE 9), or `all`. `none`, `look` and every
    contradiction are listed in left.tsv for the session, which settles each by hand; `none` and `look` stay as they are. --check: counts alone.
"""
import argparse
import os
import re
import sys

import yaml

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bib import claims, store  # noqa: E402

DAY = re.compile(r"^\s*(?:(\d{1,2})\s*月\s*(?:(\d{1,2})\s*日)?|(同日|△|本月|[春夏秋冬]))")


def rows(series, card):
    """[(first page, page as written, entry)] of the book's rows at `?` in entries that tie some of their sources."""
    out = []
    for lst in series.lists.values():
        if lst.kind != "calendar":
            continue
        for _, e in lst.entries():
            if "when" not in e or not claims.untied(e):
                continue
            for r in (e.get("src") or {}).get("rows") or []:
                m = re.match(rf"{re.escape(card)} (.*): \?$", str(r))
                if m:
                    n = re.search(r"(\d+)(?:–\d+)?$", m.group(1))
                    out.append((int(n.group(1)) if n else 0, m.group(1), e))
    return sorted(out, key=lambda x: (x[0], str(x[2].get("date")), x[2]["id"]))


def span(pin):
    m = re.search(r"(\d+)(?:–(\d+))?$", pin)
    a = int(m.group(1))
    return list(range(a, int(str(a)[:-len(m.group(2))] + m.group(2)) + 1)) if m.group(2) else [a]


def paragraphs(text):
    """[((month, day) or None, text)]: a page of a chronology at the lines that open on a date; what has none goes with the one before."""
    out = [(None, [])]
    for line in text.split("\n"):
        line = re.sub(r"(?<=[^\x00-\x7f]) +| +(?=[^\x00-\x7f])", "", line.strip())
        m = DAY.match(line)
        if m:
            at = (int(m.group(1)), int(m.group(2) or 0)) if m.group(1) else out[-1][0]
            out.append((at, []))
        if line:
            out[-1][1].append(line)
    return [(a, "".join(x)) for a, x in out if x]


def given(texts, e):
    """The text for an entry: its day's paragraphs of the pages, or the pages whole."""
    d = [int(x) for x in str(e.get("date") or "").split("-")[1:]]
    last = re.search(r"–(?:[A-Z][a-z]+\.? )?(\d+)$", str(e.get("when")))
    end = int(last.group(1)) if last and len(d) == 2 and int(last.group(1)) > d[1] else (d[1] if len(d) == 2 else 0)
    out, hit = [], False
    for i, t in enumerate(texts):
        for at, p in paragraphs(t):
            if at is None and (i or len(d) < 2):
                out.append(p)
            elif at and len(d) == 2 and at[0] == d[0] and (d[1] <= at[1] <= end):
                out.append(p)
                hit = True
    return "\n".join(out) if hit else "\n".join(p for t in texts for _, p in paragraphs(t))


def units(e):
    return claims.units(str(e["c"]))


def sheets(a):
    got, files = rows(store.Series(), a.card), []
    os.makedirs(a.out, exist_ok=True)
    for k in range(0, len(got), a.per):
        out, before = [], None
        for n, (_, pin, e) in enumerate(got[k:k + a.per], k + 1):
            texts = []
            for p in span(pin):
                f = os.path.join(a.pages, f"{p}.txt")
                texts.append(open(f, encoding="utf-8").read() if os.path.exists(f) else "")
            page = given(texts, e) or "(no text)"
            out.append(f"#{n} {e['id']} | {e['when']} | p. {pin}")
            out += [f"  {x}. {u}" for x, u in zip(claims.letters(len(units(e))), units(e))]
            out.append("  TEXT: as above" if page == before else f"  TEXT: {page}")
            before = page
        f = os.path.join(a.out, f"sheet-{k // a.per + 1}.txt")
        open(f, "w", encoding="utf-8").write("\n".join(out) + "\n")
        files.append((f, len("\n".join(out))))
    for f, n in files:
        print(f, n, "characters")
    print(len(got), "sources")


def patch(a):
    series, ops, left, tally = store.Series(), [], [], {}
    got = rows(series, a.card)
    seen = set()
    for f in sorted(x for x in os.listdir(a.out) if re.fullmatch(r"answers-\d+\.tsv", x)):
        for line in open(os.path.join(a.out, f), encoding="utf-8"):
            if not line.strip() or line.startswith("number"):
                continue
            n, spec, why = (line.rstrip("\n").split("\t") + ["", ""])[:3]
            n, spec = int(n.lstrip("#")), spec.strip()
            _, pin, e = got[n - 1]
            if n in seen:
                sys.exit(f"{f}: #{n} twice")
            seen.add(n)
            if spec in ("none", "look"):
                tally[spec] = tally.get(spec, 0) + 1
                left.append(f"{e['id']}\t{pin}\t{spec}\t{why}")
                continue
            if why.strip():
                left.append(f"{e['id']}\t{pin}\t{spec}\t{why}")
            us, row = units(e), f"{a.card} {pin}"
            if spec in claims.FIELDS:
                ops.append({"src": {"id": e["id"], "row": row, "on": spec}})
            else:
                at = sorted(claims.LETTERS.index(x) if x in claims.LETTERS else len(us) for x in claims.parse_units(spec, len(us)) or ["?"])
                if at[-1] >= len(us):
                    sys.exit(f"{f}: #{n}: {spec!r} names no unit of the line")
                if len(at) == len(us):
                    ops.append({"src": {"id": e["id"], "rows": [f"{row}: all"]}})
                    spec = "all"
                else:
                    runs = [[at[0]]]
                    for x in at[1:]:
                        runs[-1].append(x) if x == runs[-1][-1] + 1 else runs.append([x])
                    ops += [{"src": {"id": e["id"], "row": row, "on": " ".join(us[x] for x in r)}} for r in runs]
            tally["whole line" if spec == "all" else "a field" if spec in claims.FIELDS else "sentences"] = \
                tally.get("whole line" if spec == "all" else "a field" if spec in claims.FIELDS else "sentences", 0) + 1
    print(tally, "unanswered:", len(got) - len(seen))
    open(os.path.join(a.out, "left.tsv"), "w", encoding="utf-8").write("\n".join(left) + "\n")
    if not a.check:
        p = os.path.join(store.ROOT, "inbox", a.name + ".yaml")
        with open(p, "w", encoding="utf-8") as f:
            yaml.safe_dump({"patch": re.sub(r"^\d{4}-\d\d-\d\d-", "", a.name), "by": f"tie_book.py, a reader's answers; {a.card}", "ops": ops}, f, allow_unicode=True, sort_keys=False, width=10 ** 6)
        print(p, len(ops), "ops")


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    s = p.add_subparsers(dest="do", required=True)
    for k in ("sheet", "patch"):
        q = s.add_parser(k)
        q.add_argument("card")
        q.add_argument("--out", required=True)
        if k == "sheet":
            q.add_argument("--pages", required=True)
            q.add_argument("--per", type=int, default=75)
        else:
            q.add_argument("--name", required=True)
            q.add_argument("--check", action="store_true")
    a = p.parse_args()
    (sheets if a.do == "sheet" else patch)(a)


if __name__ == "__main__":
    main()
