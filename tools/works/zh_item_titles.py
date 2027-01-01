"""Items' titles put before the citations of the *Renmin ribao* that name a page alone (L7 [775c]; the owner,
Dec. 22 and 30, 2026: one kind of reader for the titles, from the pages the owner saved).

    python3 tools/works/zh_item_titles.py CITES.tsv... --titles TITLES.tsv... [--write] [--root DIR]

CITES: page (1964-05-17-1), entry, item number(s) on the page or 0, sure|unsure, reason. TITLES: page, item number,
author in pinyin, author in characters, title in characters, in pinyin, in English. Readers write both.

STYLE
1. '[[w.renmin-ribao]], [Oct. 5, 1963, 6](url)' becomes '"Pinyin" 字 ("English"), [[w.renmin-ribao]], [Oct. 5, 1963,
   6](url)', the author, if the item has one, before the title. A cite of the page that already has a title is not
   touched, so a second run changes nothing.
2. An entry that cites one page more than once takes the readers' rows in their order, one to a cite.
3. Several items for one cite: the first goes before it, and each other follows as a cite of its own, after '; '.
4. A row with 0, and one whose entry no longer cites the page without a title, is left and counted.
5. A second cite of the same page and item, standing alone as a sentence of the note, goes: the first says it. A row
   of the claim map that names the page by the paper's card ('w.renmin-ribao [Oct. 5, 1963, 6]: 2') is joined to the
   row of the page's address, its parts to that row's (a '?' gives way to parts). A change that would leave a row of the claim map naming nothing (claims.resolve) is not made, and is printed.
6. --write also takes the settled rows out of notes/cjk/zh-cites-for-reader.tsv.
"""
import argparse
import collections
import glob
import os
import re
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import zh_cites as Z                                                                    # noqa: E402
from bib import zhcite                                                                  # noqa: E402

CARD = "[[w.renmin-ribao]], "
AT = re.compile(re.escape(CARD) + r"\[[^\]]+\]\(https://cn\.govopendata\.com/renminribao/(\d{4})/(\d\d)/(\d\d)/(\d+)/?\)")
LIST = os.path.join("notes", "cjk", "zh-cites-for-reader.tsv")
WANT = "the item's title (the paper is cited without it)"


def rows(paths, n):
    out = []
    for p in paths:
        for ln in open(p, encoding="utf-8"):
            r = ln.rstrip("\n").split("\t")
            if len(r) > 1:
                out.append([x.strip() for x in r + [""] * (n - len(r))])
    return out


def item(t):
    """The item to the paper, by its row of TITLES (STYLE 1)."""
    _, _, au, au_zh, zh, py, en = t[:7]
    if au_zh in Z.BYLINES:
        author = f"{Z.pinyin(au_zh)} {au_zh} [{Z.BYLINES[au_zh]}], "
    else:
        author = f"{au} {au_zh}, " if au else ""
    nest = lambda s: Z._nest(s.replace("“", '"').replace("”", '"').strip().rstrip(","))
    return f'{author}"{nest(py)}" {" ".join(zh.split())} ("{nest(en)}"), '


def titled(v, at):
    """Whether the cite at `at` has its item before it."""
    return any(m.end() == at for m in zhcite.ITEM.finditer(v[:at + len(CARD)]))


def fill(v, eid, todo, titles, done):
    """A text with its cites filled; `todo[(page, entry)]` is used up in order (STYLE 2, 3)."""
    out, k = [], 0
    for m in AT.finditer(v):
        page = f"{m[1]}-{m[2]}-{m[3]}-{m[4]}"
        if not todo.get((page, eid)):
            continue
        if titled(v, m.start()):
            todo[page, eid].pop(0)
            continue
        nums = todo[page, eid].pop(0)
        if not nums:
            continue
        its = [item(titles[page, n]) for n in nums]
        out += [v[k:m.start()], "; ".join(i + m.group(0) for i in its)]
        k = m.end()
        done.append((page, eid))
    return "".join(out) + v[k:]


def once(v):
    """A note without the second of two like cites, each a sentence of its own (STYLE 5)."""
    seen, out, k = set(), [], 0
    for m in AT.finditer(v):
        it = next((i for i in zhcite.ITEM.finditer(v[:m.start() + len(CARD)]) if i.end() == m.start()), None)
        if it is None:
            continue
        cite = v[it.start():m.end()]
        alone = v[:it.start()].endswith(". ") and v[m.end():m.end() + 1] == "."
        if cite in seen and alone and it.start() >= k:
            out.append(v[k:it.start() - 1])
            k = m.end() + 1
        seen.add(cite)
    return "".join(out) + v[k:]


def both(a, b):
    """Two rows' parts as one; None where letters and numbers would mix."""
    if a == "?" or b == "?":
        return b if a == "?" else a
    if "all" in (a, b):
        return "all"
    x = list(dict.fromkeys(a.split(", ") + b.split(", ")))
    if len({t[-1].isdigit() for t in x}) > 1:
        return None
    return ", ".join(sorted(x, key=lambda t: (int(re.sub(r"\D", "", t) or 0), t)))


def joined(rows_, v):
    """The claim map's rows with each paper-by-card row joined to its page's address (STYLE 5); None: cannot."""
    out = list(rows_)
    for m in AT.finditer(v):
        label = re.match(r"\[([^\]]+)\]\(([^)]+)\)", m.group(0)[len(CARD):])
        card, url = f"w.renmin-ribao [{label[1]}]: ", f"{label[2]}: "
        c, u = next((r for r in out if r.startswith(card)), None), next((r for r in out if r.startswith(url)), None)
        if c is None:
            continue
        spec = both(u[len(url):], c[len(card):]) if u else c[len(card):]
        if spec is None:
            return None
        out[out.index(u or c)] = url + spec
        if u:
            out.remove(c)
    return out


def set_rows(f, eid, old, new):
    """The entry's `src` rows written in place."""
    a, b = f.span(eid)
    at = [j for j in range(a, b) if re.match(r" +- ", f.lines[j]) and yaml.safe_load(f.lines[j].strip()[2:]) in old]
    at = at[-len(old):]
    assert [yaml.safe_load(f.lines[j].strip()[2:]) for j in at] == old, eid
    pre = re.match(r" +- ", f.lines[at[0]])[0]
    for k, j in enumerate(at):
        f.lines[j] = pre + "'" + new[k].replace("'", "''") + "'" if k < len(new) else None
    f.changed = True


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("cites", nargs="+")
    ap.add_argument("--titles", nargs="+", required=True)
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--root", default=os.path.dirname(os.path.dirname(HERE)))
    a = ap.parse_args(argv)
    titles = {(r[0], r[1]): r for r in rows(a.titles, 7)}
    todo, none = collections.defaultdict(list), 0
    for r in rows(a.cites, 5):
        nums = [n.strip() for n in r[2].split(",") if n.strip() not in ("", "0")]
        none += not nums
        todo[r[0], r[1]].append(nums)
    want = {e for _, e in todo}
    done, files, n = [], 0, 0
    for path in sorted(glob.glob(os.path.join(a.root, "lists", "cal", "*.yaml"))):
        f = Z.File(path)
        for i, pre, raw, eid, fld in list(Z.values(f.lines)):
            if eid not in want or "renmin-ribao" not in raw:
                continue
            v = yaml.safe_load(raw)
            if not isinstance(v, str):
                continue
            keep, had = {k: list(x) for k, x in todo.items() if k[1] == eid}, len(done)
            new = fill(v, eid, todo, titles, done)
            if new == v:
                continue
            e = f.ents.get(eid) if fld == "n" else None
            new = once(new) if fld == "n" else new
            if e is not None and e.get("src"):
                was = e["src"]["rows"]
                now = joined(was, new)
                bad = {r for r in was} - Z._resolves(dict(e, n=v))
                if now is None or {r for r in now} - bad - Z._resolves(dict(e, n=new, src=dict(e["src"], rows=now))):
                    print("the claim map would break:", eid)
                    todo.update(keep)
                    del done[had:]
                    continue
                if now != was:
                    set_rows(f, eid, was, now)
            f.set(i, pre, raw, new)
            n += 1
        if f.changed:
            files += 1
            if a.write:
                f.lines = [ln for ln in f.lines if ln is not None]
                f.write()
    left = [(k, len(x)) for k, x in todo.items() if any(x)]
    for k, x in left:
        print("not found in the entry:", *k, x)
    if a.write and done:
        gone, p = set(done), os.path.join(a.root, LIST)
        lines = open(p, encoding="utf-8").read().split("\n")

        def settled(ln):
            c = ln.split("\t")
            m = AT.search(c[3]) if len(c) > 3 and c[2] == WANT else None
            return bool(m) and (f"{m[1]}-{m[2]}-{m[3]}-{m[4]}", c[0]) in gone
        open(p, "w", encoding="utf-8").write("\n".join(ln for ln in lines if not settled(ln)))
    print(f"{len(done)} cites in {n} texts of {files} files; {none} rows with no item; {len(left)} not found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
