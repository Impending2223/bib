"""What goes after what, asked of a reader by sheets a few days long, and the answers made a patch (the trial on January
1960; the owner, Jan. 1, 2027: "I'm more concerned about the sorting and dating ... and the "follows:" flow of the
calendar as written than naming and itemizing documents.").

    python3 tools/sequence/follow_sheets.py sheet FROM UNTIL OUT [LEADING [KEEP]]   days '1960-01-01' '1960-01-03': the sheet;
        LEADING a file of the month's leading events' ids; KEEP a pattern of the short ids, where a day is divided
    python3 tools/sequence/follow_sheets.py days MONTH [N]                the month's days in sheets of about N entries (300)
    python3 tools/sequence/follow_sheets.py leading MONTH [PATTERN]...    candidates for LEADING: earlier months' entries with
        eight followers or more; with patterns, the month's own entries whose first 200 letters hold them, five each
    python3 tools/sequence/follow_sheets.py pairs ANSWERS [WIDTH]         the pairs with both lines, for the session to read
    python3 tools/sequence/follow_sheets.py lines MONTH ID...             whole lines of entries (an id ending in * takes a run)
    python3 tools/sequence/follow_sheets.py strike ANSWERS LOG [-LATER[:EARLIER]] [LATER:OLD=NEW] [+LATER:EARLIER:WORDS]...
        ANSWERS less the pairs struck, with those given another leader and those added, to ANSWERS's name in .ok.tsv;
        what was struck or changed is added to LOG
    python3 tools/sequence/follow_sheets.py apply NAME BY ANSWERS...      inbox/NAME.yaml, and the pairs refused

An answers file is named for its days, `1960-02-01-03.tsv`: the month is read from the name. How a month is done, from
the sheets to the merge: notes/sequence/2027/README.md.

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

Look above all for these, which are often left unlinked: an entry that only goes on with the one before it (its line names no new occasion, or begins "He adds", "Asked", "The same", "Also", "On Berlin, Dulles:", or takes for granted a name or thing the other has just told); and every entry that depends on the Forand bill (H.R. 4700, health insurance for the aged through Social Security), which follows `cal.1960-01-01.medicare-2`, the bill's first appearance, or a nearer entry that tells the stage it speaks of.

Where several entries tell of one event, the earlier of your pair is the entry that tells the event itself, not another reaction to it or report of it. A report that lists things already done follows each of them; they do not follow it. So with the pieces of one letter, petition or talk, each its own entry ("by X's account"): a thing already done, only told there, does not follow the talk. A bill called "the like of" another follows the entry that has the first bill.

Never because two entries are on the same subject, or because one is likely to be first. If the lines give no logical order, write nothing. A list beside another list (the chairmen; the ranking members) has no order, nor have a news service's separate forecasts on separate subjects. Two articles in one day's newspaper have no order unless one speaks of the other. Do not repeat a pair already given by "<-", nor one a chain already gives. The later entry cannot be dated before the earlier. Where no "earlier:" line names the thing an entry clearly answers or reports, you may look for it once with `./bib find WORDS` (add `-l cal --until MONTH`); do not look for more than about ten in all, and read no source.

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
        f.write(HEAD.replace("MONTH", b[:7]))
        for i in (open(leading, encoding="utf-8").read().split() if leading else []):
            e = idx.get(pre + i) or idx[i]
            if str(e["date"]) < a:
                f.write(f"  {short(e['id'])} | {line(e)[:160]}\n")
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


NAMED = re.compile(r"(\d{4}-\d\d)-\d\d-\d\d")


def month_of(fn):
    m = NAMED.match(os.path.basename(fn))
    if not m:
        sys.exit(f"{fn}: an answers file is named for its days, 1960-02-01-03.tsv")
    return m[1]


def finder(ents):
    idx = {e["id"]: e for e in ents}
    alias = {a: e["id"] for e in ents for a in store.as_list(e.get("aliases"))}

    def full(x, month):
        x = x.strip()
        for i in (x, f"cal.{x}", f"cal.{month}-{x}"):
            if i in idx or i in alias:
                return alias.get(i, i)
        return None
    return idx, full


def days(ents, month, n=300):
    c = collections.Counter(str(e["date"]) for e in ents if DAY.match(str(e.get("date"))) and str(e["date"])[:7] == month)
    run, had = [], 0
    for d in sorted(c) + [None]:
        if run and (d is None or had + c[d] > int(n) * 1.15):
            print(run[0], run[-1], f"{run[0]}-{run[-1][8:]}", had)
            run, had = [], 0
        if d:
            run.append(d)
            had += c[d]


def leading(ents, month, *patterns):
    """The entries of earlier months with eight followers or more; with patterns, the month's entries whose lines hold them."""
    idx = {e["id"]: e for e in ents}
    if patterns:
        for p in patterns:
            hits = [e for e in ents if DAY.match(str(e.get("date"))) and str(e["date"])[:7] == month and not e.get("part_of") and re.search(p, line(e)[:200])]
            print("==", p, len(hits))
            for e in sorted(hits, key=lambda e: (str(e["date"]), natural(e["id"])))[:5]:
                print(f"{e['id'][5 + len(month):]} | {line(e)[:130]}")
        return
    fol = collections.Counter(f for e in ents if str(e.get("date"))[:7] < month for f in map(str, store.as_list(e.get("follows"))))
    for i, n in fol.most_common():
        if n >= 8 and i in idx and DAY.match(str(idx[i].get("date"))) and str(idx[i]["date"])[:7] < month:
            print(f"{i} | {n} | {line(idx[i])[:120]}")


def pairs(ents, fn, width=95):
    """Each later entry once, its leaders under it; a leader's line is printed the first time only."""
    idx, full = finder(ents)
    w, month, seen, last = int(width), month_of(fn), set(), None
    for ln in open(fn, encoding="utf-8"):
        p = ln.rstrip("\n").split("\t")
        if len(p) < 3:
            print("??", ln.rstrip())
            continue
        a, b = full(p[0], month), full(p[1], month)
        if p[0] != last:
            print(f"{p[0]}: {line(idx[a])[:w] if a else '???'}")
        last = p[0]
        print(f"  <- {p[1]}{'' if b in seen else ': ' + (line(idx[b])[:w - 15] if b else '???')}  ({p[2][:80]})")
        seen.add(b)


def lines(ents, month, *ids):
    """Whole lines, with what each follows; an id ending in * takes every entry so begun."""
    idx, full = finder(ents)
    for x in ids:
        for i in [full(x, month)] if x[-1] != "*" else sorted((i for i in idx if i.startswith((x[:-1], f"cal.{month}-{x[:-1]}"))), key=natural):
            e = idx.get(i)
            print(f"{i} <- {', '.join(store.as_list(e.get('follows')))} | {line(e)[:400]}" if e else f"{x} none")


def strike(fn, log, *args):
    out, used, done = [], set(), []
    st = [a[1:] for a in args if a[0] == "-"]
    mv = dict(a.split("=", 1) for a in args if a[0] not in "-+")
    for ln in open(fn, encoding="utf-8"):
        p = ln.rstrip("\n").split("\t")
        if len(p) < 3:
            continue
        k = p[0] + ":" + p[1]
        h = next((x for x in st if x in (p[0], k)), None)
        if h:
            used.add(h)
            done.append(p[:3] + ["struck"])
            continue
        if k in mv:
            used.add(k)
            done.append(p[:3] + ["re-pointed to " + mv[k]])
            p[1] = mv[k]
        out.append(p[:3])
    for a in args:
        if a[0] == "+":
            out.append(a[1:].split(":", 2))
            done.append(out[-1] + ["added by the session"])
    with open(fn[:-4] + ".ok.tsv", "w", encoding="utf-8") as f:
        f.write("".join("\t".join(p) + "\n" for p in out))
    with open(log, "a", encoding="utf-8") as f:
        f.write("".join("\t".join(p) + "\n" for p in done))
    print(len(out), "kept;", len(done), "struck, changed or added; not found:", sorted((set(st) | set(mv)) - used) or "none")


def apply(ents, name, by, files):
    idx, full = finder(ents)
    lead = {i: set(map(str, store.as_list(e.get("follows")))) for i, e in idx.items()}

    def up(i, skip=None):
        seen, todo = set(), [x for x in lead.get(i, ()) if (i, x) != skip]
        while todo:
            x = todo.pop()
            if x not in seen:
                seen.add(x)
                todo += lead.get(x, ())
        return seen

    new, no = {}, []
    for fn in files:
        for ln in open(fn, encoding="utf-8"):
            p = ln.rstrip("\n").split("\t")
            if len(p) < 3 or p[0].startswith("#"):
                continue
            a, b = full(p[0], month_of(fn)), full(p[1], month_of(fn))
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
    what, rest = sys.argv[1], sys.argv[2:]
    if what == "strike":
        strike(*rest)
    else:
        E = [e for _, e in store.Series(ROOT).lists["cal"].entries()]
        {"sheet": sheet, "days": days, "leading": leading, "pairs": pairs, "lines": lines, "apply": lambda E, n, by, *f: apply(E, n, by, f)}[what](E, *rest)
