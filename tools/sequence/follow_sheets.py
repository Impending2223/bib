"""What goes after what, asked of a reader by sheets a few days long, and the answers made a patch (the trial on January
1960; the owner, Jan. 1, 2027: "I'm more concerned about the sorting and dating ... and the "follows:" flow of the
calendar as written than naming and itemizing documents.").

    python3 tools/sequence/follow_sheets.py sheet FROM UNTIL OUT [LEADING [KEEP]]   days '1960-01-01' '1960-01-03': the sheet;
        LEADING a file of the month's leading events' ids; KEEP a pattern of the short ids, where a day is divided
    python3 tools/sequence/follow_sheets.py apply NAME BY ANSWERS...      inbox/NAME.yaml, and the pairs refused

STYLE
1. The sheet: the entries dated to a day, each by its id less "cal.1960-01-" ("04.laos-9"), its time if it has one (in
   its place's clock), its present `follows:` ("<- "), and its whole line. A day's entries stand by thread, then number,
   so that entries written as a unit stand together. The loose entries are not in it. A subentry
   (part_of) is marked "(part of X)": the build already sets it under X.
2. Under an entry, "earlier:" gives up to two entries of earlier days not on the sheet that share its rarest words
   (each word's weight is log(all/having it); at least two words shared, and SCORE), for a reader to look at; likeness
   is no order.
3. An answer is a line: later id, earlier id, the words that show it, tab-separated. apply refuses: an id not in the
   calendar; a pair already linked, straight or through others; a leader dated after its follower; one whose recorded
   times contradict it; one that closes a circle; two entries tied by `perhaps:`. A chain's needless link (A after C, where A is after B and B after C)
   is dropped. A subentry follows only its siblings (the calendar's rule): a pair that ties it to its parent is needless,
   one that ties it to an outside entry is refused, and a pair whose leader is a subentry is given the parent. Every pair refused is printed with why. Nothing is written but the patch.
"""
import collections
import math
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)

from tools.bib import dayorder, store  # noqa: E402

SCORE = 20
HEAD = """# What goes after what

Each line below is a calendar entry: its id (short), its hour if it has one, "<-" and the entries it already follows, and its text. "earlier:" under an entry names entries of earlier days that share its rare words; they are only for you to look at. Read every line.

Write the pairs where the later entry must come after the earlier one, by what the lines say:
1. Entries written as a unit: a second entry that goes on from the first ("They ask too ...", "He adds ...", "The same report ..."), or gives further points of the same speech, letter, talk, meeting, report or article. Follow the order the text shows; a continuation follows the entry that names the occasion. A chain is best: each after the one before it, where the words show that; else each after the first.
   Numbered things (communiqué no. 8 after no. 7) and the steps of one act are a unit too.
2. A reply, denial or comment after what it answers; a letter, order or call after the letter, order or news it takes up.
3. A report of a thing, a reaction to it, a use of it, or its effect, after the thing, or after the first entry that tells of it. An entry of an earlier day counts.
4. Support of a bill, or a vote on it, after its introduction or first appearance; an act after the decision or meeting that ordered it; a signing after its talks; an arrival after the departure.

An entry marked "(part of X)" already stands under X: never pair it with X, nor as the later entry with anything outside X; only with another part of X. Where an entry answers or reports a part of X, give X as the earlier.

Never because two entries are on the same subject, or because one is likely to be first. If the lines give no logical order, write nothing. A list beside another list (the chairmen; the ranking members) has no order, nor have a news service's separate forecasts on separate subjects. Two articles in one day's newspaper have no order unless one speaks of the other. Do not repeat a pair already given by "<-", nor one a chain already gives. The later entry cannot be dated before the earlier. Where no "earlier:" line names the thing an entry clearly answers or reports, you may look for it once with `./bib find WORDS` (add `-l cal --until 1960-01`); do not look for more than about ten in all, and read no source.

Your answer file has one line a pair, three fields with a tab between: the later id, the earlier id (both short, as here; an id of another month whole), and the few words of the later entry that show it. Nothing else. Go through the sheet in order, writing pairs as you go. Ask of every entry, one by one: does it go on from the entry above it or another of its thread? does it speak of a thing ("the coup", "the speech", "the note", "the visit") that another entry here, or a leading event below, tells first? An entry may follow two or more. Then go through once more for those you passed over, strike any of your pairs that is only likely or only on the same subject, and stop.

Leading events of the month, earlier than these days (an entry that reports on, answers or uses one of them follows it, or follows a nearer entry that does):
"""
WORD = re.compile(r"[^\W_][\w'’-]{2,}")
DAY = re.compile(r"\d{4}-\d{2}-\d{2}$")


def clock(e):
    from zoneinfo import ZoneInfo
    z = ZoneInfo(e.get("time_zone") or "America/New_York")
    f = lambda v: dayorder._instant(v).replace(tzinfo=ZoneInfo("UTC")).astimezone(z).strftime("%H:%M")  # noqa: E731
    if e.get("time"):
        return " [" + f(e["time"]) + "]"
    if e.get("time_range") and e.get("range_basis") != "kind":
        return " [" + "-".join(f(v) for v in e["time_range"]) + "]"
    return ""


def line(e):
    c = e.get("c") or ""
    return " ".join((" ".join(map(str, c)) if isinstance(c, list) else str(c)).split())


def natural(i):
    m = re.match(r"(.*?)(?:-(\d+))?$", i)
    return m[1], int(m[2] or 1)


def sheet(ents, a, b, out, leading=None, keep=None):
    pre = f"cal.{a[:7]}-"
    short = lambda i: i[len(pre):] if i.startswith(pre) else i  # noqa: E731
    days = [e for e in ents if DAY.match(str(e.get("date"))) and a <= str(e["date"]) <= b]
    old = [e for e in ents if DAY.match(str(e.get("date"))) and str(e["date"]) < a]
    words = {e["id"]: set(w.lower() for w in WORD.findall(line(e))) for e in days + old}
    df = collections.Counter(w for s in words.values() for w in s)
    n, where = len(words), collections.defaultdict(list)
    for e in old:
        for w in words[e["id"]]:
            where[w].append(e["id"])
    idx = {e["id"]: e for e in ents}
    if keep:
        days = [e for e in days if re.match(keep, short(e["id"]))]
    days.sort(key=lambda e: (str(e["date"]), natural(e["id"])))
    with open(out, "w", encoding="utf-8") as f:
        f.write(HEAD)
        for i in (open(leading, encoding="utf-8").read().split() if leading else []):
            e = idx.get(pre + i) or idx[i]
            if str(e["date"]) < a:
                f.write(f"  {i} | {line(e)[:160]}\n")
        last = None
        for e in days:
            d = str(e["date"])
            if d != last:
                f.write(f"\n== {d}\n")
                last = d
            fo = [short(x) for x in store.as_list(e.get("follows"))]
            part = f" (part of {short(e['part_of'])})" if e.get("part_of") else ""
            f.write(f"{short(e['id'])}{part}{clock(e)}{' <- ' + ', '.join(fo) if fo else ''} | {line(e)}\n")
            sc, sh = collections.Counter(), collections.Counter()
            for w in words[e["id"]]:
                if df[w] <= n * .01 + 2:
                    for i in where[w]:
                        sc[i] += math.log(n / df[w])
                        sh[i] += 1
            top = [i for i, v in sc.most_common(6) if v >= SCORE and sh[i] > 1 and i not in store.as_list(e.get("follows"))][:2]
            for i in top:
                f.write(f"    earlier: {short(i)} | {line(idx[i])[:130]}\n")
    print(out, len(days), "entries", os.path.getsize(out), "bytes")


def apply(ents, name, by, files):
    idx = {e["id"]: e for e in ents}
    alias = {a: e["id"] for e in ents for a in store.as_list(e.get("aliases"))}
    lead = {i: set(map(str, store.as_list(e.get("follows")))) for i, e in idx.items()}

    def up(i, skip=None):
        seen, todo = set(), [x for x in lead.get(i, ()) if (i, x) != skip]
        while todo:
            x = todo.pop()
            if x not in seen:
                seen.add(x)
                todo += lead.get(x, ())
        return seen

    def full(x, month):
        x = x.strip()
        for i in (x, f"cal.{x}", f"cal.{month}-{x}"):
            if i in idx or i in alias:
                return alias.get(i, i)
        return None

    new, no = {}, []
    for fn in files:
        for ln in open(fn, encoding="utf-8"):
            p = ln.rstrip("\n").split("\t")
            if len(p) < 3 or p[0].startswith("#"):
                continue
            a, b = full(p[0], "1960-01"), full(p[1], "1960-01")
            if not a or not b or a == b:
                no.append((p, "no such entry"))
                continue
            pa, pb = idx[a].get("part_of"), idx[b].get("part_of")
            if pa == b or pb == a:
                no.append((p, "a parent and its part"))
                continue
            if pa and pa != pb:
                no.append((p, "a subentry follows only its siblings"))
                continue
            if pb and pa != pb:
                b = pb
            A, B = idx[a], idx[b]
            da, db = str(A.get("date")), str(B.get("date"))
            why = None
            if not DAY.match(da):
                why = "the follower is loose: not in this trial"
            elif b in map(str, store.as_list(A.get("perhaps"))) or a in map(str, store.as_list(B.get("perhaps"))):
                why = "perhaps the same thing: not settled"
            elif b in up(a):
                why = "already after it"
            elif a in up(b):
                why = "a circle"
            elif db[:len(da)] > da[:len(db)]:
                why = "the leader is dated after"
            elif da == db and A.get("range_basis") != "kind" and B.get("range_basis") != "kind":
                f = lambda e: [dayorder._instant(v) for v in ([e["time"]] * 2 if e.get("time") else e.get("time_range") or [])]  # noqa: E731
                ta, tb = f(A), f(B)
                if ta and tb and ta[1] < tb[0]:
                    why = "the times contradict it"
            if why:
                no.append((p, why))
                continue
            lead[a].add(b)
            new[(a, b)] = p[2]
    for a, b in list(new):
        if b in up(a, (a, b)):
            lead[a].discard(b)
            no.append(([a, b, new.pop((a, b))], "needless: a chain has it"))
    by_id = collections.defaultdict(list)
    for a, b in new:
        by_id[a].append(b)
    ops = [{"follows": {"id": a, "add": bs}} for a, bs in by_id.items()]
    with open(os.path.join(ROOT, "inbox", name + ".yaml"), "w", encoding="utf-8") as f:
        f.write(store._emit({"patch": name, "by": by, "ops": ops}, 0) + "\n")
    print(len(new), "links on", len(ops), "entries;", len(no), "refused")
    for p, why in no:
        print("  ", why, "|", " | ".join(p))


if __name__ == "__main__":
    E = [e for _, e in store.Series(ROOT).lists["cal"].entries()]
    if sys.argv[1] == "sheet":
        sheet(E, *sys.argv[2:7])
    else:
        apply(E, sys.argv[2], sys.argv[3], sys.argv[4:])
