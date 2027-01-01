"""The records lost when a cite moved to another entry, or an entry was folded, and the row that leads to the record
("via w.card 88 n.3") stayed behind (the queue session, Jan. 1, 2027, after five were lost so in one night).

    python3 tools/claims/lost_via.py SINCE [--tsv FILE]           every one since the commit SINCE, counted by class
    python3 tools/claims/lost_via.py SINCE --write                the certain ones given back to the entry that has the cite
    ... --judged C,C   the commits that took out ties a reader had found wrong: counted apart, never written
    ... --log FILE     the history read from a file made with LOG below (it is slow: 15 minutes a month)

STYLE
1. A row is gone when a commit takes it out of lists/cal and no entry has the same work's note today. One whose note the
   register no longer knows by that number (a letter given to it since: n.3, now n.3a and n.3b) leads to no record: counted.
2. It is a loss only if the note leads to a record in the register that nobody has read and that no entry prints or
   names today: footnotes.unread, added and left alike, over the whole calendar; or a typed "(cited by [[w.card]],
   88 n.3)" (typed()), the book's chapter or page before the number.
3. "moved": the entry that had the row no longer cites the work at that page, or is itself gone, and one entry of the
   same day, or that took its id as an alias, does. The row goes to that entry, on the parts of its own row for the
   page (--write), where the record then prints in "To check:". "several": more than one entry has the cite.
4. "nowhere": no entry of the day cites the page: the cite itself was taken out. "kept": the entry still has the cite
   and only the row was taken out, which a hand may have meant. Both are listed and never written.
5. "judged": taken out by a commit that --judged names, a reader's going over of a script's ties. No loss.
"""
import argparse
import collections
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from tools.bib import claims, footnotes, store  # noqa: E402

LOG = ["git", "log", "-p", "-U0", "--no-merges", "--format=@@C %h %ad %s", "--date=short"]
HEAD = ("class", "commit", "day", "entry", "row", "record", "to", "what")


def gone(lines):
    """[(commit, day, file, row)] of a log's lines: the `via w.` rows each commit takes out and does not put back."""
    out, commit, day, path, minus, plus = [], None, None, None, [], set()

    def close():
        out.extend((commit, day, p, r) for p, r in minus if _src(r) not in plus)
        minus.clear()
        plus.clear()
    for ln in lines:
        if ln.startswith("@@C "):
            close()
            commit, day = ln.split(" ", 3)[1:3]
        elif ln.startswith("+++ b/"):
            path = ln[6:].strip()
        elif ln[:1] in "+-" and (m := re.match(r"^[+-]\s*- '?(via w\..*?)'?\s*$", ln)):
            if ln[0] == "-":
                minus.append((path, m[1].replace("''", "'")))
            else:
                plus.add(_src(m[1].replace("''", "'")))
    close()
    return out


def _src(row):
    p = claims.parse_row(row)
    return p[:4] if p else row


def had(text, row):
    """The id of the entry whose map holds the row, in a section file's text."""
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        if ln.strip().strip("-").strip().strip("'").replace("''", "'") != row:
            continue
        deep = len(ln) - len(ln.lstrip())
        for j in range(i, -1, -1):
            m = re.match(r"^(\s*)- id: (\S+)", lines[j])
            if m and len(m[1]) < deep:
                return m[2]
    return None


def typed(n, canon):
    """{(card, the last number before the note's, the note's number)} of a note's "(cited by [[w.card]], ch. 7 n.3)"."""
    out = set()
    for m in re.finditer(r"cited by (?:the )?\[\[(w\.[^\]|]+)(?:\|[^\]]*)?\]\]([^()\[]*)", n):
        last = None
        for num, page in re.findall(r"\bnn?\. ?(\d+)|(\d+)(?:[–-]\d+)?", m[2]):
            if num:
                out.add((canon(m[1]), last, num))
            else:
                last = page
    return out


def _short(card, page, note):
    """typed()'s key of a row."""
    pages, num = re.findall(r"\d+", page), re.match(r"\d+", note)
    return (card, pages[-1] if pages else None, num[0] if num else note)


def at_page(e, card, page, canon):
    """The units of an entry's own row for the work at the page ("7", "3, 5"), "" where only its note cites it, or None."""
    vol, pages = footnotes._vol(page)
    want, best = set(claims._pages(pages) or ()), None
    src = e.get("src") if isinstance(e.get("src"), dict) else {}
    for r in src.get("rows") or []:
        p = claims.parse_row(r)
        if p and p[0] == "card" and p[2] and canon(p[1]) == card:
            v, pg = footnotes._vol(p[2])
            if (v or "") == (vol or "") and want & set(claims._pages(pg) or ()):
                return p[4]
    for it in claims.note_parts(str(e.get("n") or ""))[0]:
        k = claims.item_key(it)
        if k[0] == "card" and k[2] and canon(k[1]) == card:
            v, pg = footnotes._vol(k[2])
            if (v or "") == (vol or "") and want & set(claims._pages(pg) or ()):
                best = ""
    return best


def lost(series, rows, blob, judged=()):
    """[HEAD's fields] for the rows gone and not met again (STYLE 1-4). blob(commit, path): the file before the commit."""
    canon = lambda c: series.works.alias.get(c, c)  # noqa: E731
    reg, reco = footnotes._register(series), footnotes._load(series)[0]
    now, entries = set(), list(claims.calendar(series))
    for _, e in entries:
        src = e.get("src") if isinstance(e.get("src"), dict) else {}
        for r in src.get("rows") or []:
            p = claims.parse_row(r) if r.startswith("via ") else None
            if p and p[0] == "via":
                now.add((canon(p[1]), str(p[2]), str(p[3])))
    cand, n = {}, collections.Counter()
    for commit, day, path, row in rows:
        p = claims.parse_row(row)
        if not p or p[0] != "via":
            n["not a row"] += 1
            continue
        key = (canon(p[1]), str(p[2]), str(p[3]))
        if key in now:
            n["in an entry today"] += 1
            continue
        rec = reg.get((canon(p[1]), str(p[2]), str(p[3]))) or reg.get((p[1], str(p[2]), str(p[3])))
        w = reco.get((rec or {}).get("id"))
        if not w:
            n["leads to no record"] += 1
        elif w.get("read"):
            n["record read"] += 1
        else:
            cand.setdefault((p[1], str(p[2]), str(p[3])), (commit, day, path, row, rec["id"]))   # the newest (log's order)
    print(f"{len(rows)} rows gone; {dict(n)}; {len(cand)} notes to look at", flush=True)
    met = set()
    if cand:
        for _, e in entries:
            a, b = footnotes._unread(series, e)
            met.update(x for x, _ in a + b)
            met |= typed(str(e.get("n") or ""), canon)
    by_day = collections.defaultdict(list)
    for _, e in entries:
        by_day[str(e.get("date") or "")].append(e)
    out = []
    for commit, day, path, row, x in cand.values():
        p = claims.parse_row(row)
        if x in met or _short(canon(p[1]), str(p[2]), str(p[3])) in met:
            n["record printed or named"] += 1
            continue
        eid = had(blob(commit, path), row)
        old = eid and series.get(eid)
        cur = old[2] if old else None
        m = re.match(r"^cal\.(\d{4}(?:-\d\d){0,2})\.", eid or "")
        kin = by_day.get(str(cur.get("date")) if cur else m[1] if m else "", [])
        card = canon(p[1])
        if cur is not None and cur["id"] == eid and at_page(cur, card, p[2], canon) is not None:
            kind, to = "kept", [cur]
        else:
            to = [e for e in kin + ([cur] if cur and cur not in kin else []) if at_page(e, card, p[2], canon) is not None]
            kind = "moved" if len(to) == 1 else "several" if to else "nowhere"
        if any(commit.startswith(j) or j.startswith(commit) for j in judged):
            kind = "judged"                 # STYLE 5
        out.append((kind, commit, day, eid or "?", row, x, ", ".join(e["id"] for e in to),
                    str(reco[x].get("what") or "")[:160]))
    print({k: v for k, v in n.items() if k.startswith("record p")}, dict(collections.Counter(r[0] for r in out)))
    return out


def give_back(series, found):
    """The "moved" rows written to the entry that has the cite, where the record then prints; how many, and the rest."""
    canon, done, left, secs = (lambda c: series.works.alias.get(c, c)), 0, [], {}
    for r in found:
        if r[0] != "moved":
            continue
        _, sec, e = series.get(r[6])
        p = claims.parse_row(r[4])
        units = at_page(e, canon(p[1]), p[2], canon)
        src = e.get("src") if isinstance(e.get("src"), dict) else None
        if not units or units == "?" or src is None:
            left.append(r)
            continue
        new = f"via {p[1]} {p[2]} n.{p[3]}: {units}"
        src["rows"].append(new)
        if r[5] not in [x for x, _ in footnotes._unread(series, e)[0]]:
            src["rows"].remove(new)
            left.append(r)
            continue
        done += 1
        secs[id(sec)] = sec
    for sec in secs.values():
        series.save_section(sec)
    return done, left


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("since")
    ap.add_argument("--log")
    ap.add_argument("--tsv")
    ap.add_argument("--judged", default="")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    if a.log:
        rows = gone(open(a.log, encoding="utf-8", errors="replace"))
    else:
        rng = [] if a.since == "all" else [f"{a.since}..HEAD"]
        with subprocess.Popen(LOG + rng + ["--", "lists/cal"], cwd=ROOT, stdout=subprocess.PIPE, text=True, errors="replace") as pr:
            rows = gone(pr.stdout)
    texts = {}

    def blob(commit, path):
        if (commit, path) not in texts:
            texts[commit, path] = subprocess.run(["git", "show", f"{commit}^:{path}"], cwd=ROOT, capture_output=True, text=True).stdout
        return texts[commit, path]
    series = store.Series(ROOT)
    found = sorted(lost(series, rows, blob, [j for j in a.judged.split(",") if j]), key=lambda r: (r[0], r[3]))
    if a.write:
        done, left = give_back(series, found)
        print(f"{done} given back; {len(left)} moved rows not certain")
        for r in left:
            print("  ", *r, sep="\t")
    if a.tsv:
        with open(a.tsv, "w", encoding="utf-8") as f:
            f.writelines("\t".join(r) + "\n" for r in [HEAD] + found)


if __name__ == "__main__":
    main()
