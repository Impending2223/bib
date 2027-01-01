"""An entry with a plain loose wording goes where the owner's ruling of Nov. 15, 2026, puts it: "give entry the day
*before* the first portion of that third falls on. 'Early May' after 'May' and before 'May 1.'" (`loose.at_for`; check
[loose-at-differs]; asked again Jan. 1, 2027).

    python3 tools/dates/ruled_at.py                  a dry run: counts, and each change
    python3 tools/dates/ruled_at.py --write          `at` set; the rest in LIST (default: ruled_at.tsv beside the run)
    python3 tools/dates/ruled_at.py apply ANSWERS    a reader's answers on the rest: id, tab, R (the ruling), K and the
                                                     words its `when` takes ("after the 5th"), or "="

STYLE
1. In scope: every entry check names under [loose-at-differs]: `at` is not the place its own `when` gives.
2. Set to the ruling when its own `at` is only the same third, half, season or month said another way (GROUND): the far
   end of the third ("early", before the 11th), the day before the near end ("late", after the 20th), the month a
   season opens in, a month's heading, the two days about an equinox or solstice. Such an `at` is nobody's evidence.
3. Not set, and listed, where it names some other day (a reader's bound: the 4th, for a meeting), or where the change
   would put the entry before a dated entry it `follows`, or after a dated one that follows it.
4. K: the day stays and `when` says so ("Jan., early, after the 5th"); such an entry no longer differs. Only `at` and
   `when` change.
"""
import argparse
import calendar
import collections
import datetime
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)
from tools.bib import loose  # noqa: E402


def given(e):
    """The ruling's `at`, where the entry's own differs (the check's own test)."""
    if not e.get("at") or "ok:loose-at" in (e.get("tags") or []) or loose.finer(e):
        return None
    own = loose.at_for({k: v for k, v in e.items() if k != "at"})
    return own if own and own != str(e["at"]) else None


def _days(at):
    """A place as a day: before the 1st is the last day of the month before, and a month's heading too."""
    side, d = at.split(" ", 1)
    d = datetime.date.fromisoformat(d if len(d) == 10 else d + "-01")
    return d - datetime.timedelta(days=1) if side == "before" else d


def ground(e, want):
    """Whether the entry's `at` is the ruling's own third, half or season said another way (STYLE 2)."""
    at = str(e["at"])
    if len(at.split(" ", 1)[1]) == 7:
        return True
    day = _days(at)                              # the day it comes after
    if len(str(e["date"])) == 7:
        y, m = map(int, str(e["date"]).split("-"))
        last = calendar.monthrange(y, m)[1]
        first = datetime.date(y, m, 1)
        ends = {first - datetime.timedelta(days=1)} | {first.replace(day=x) for x in (10, 20, last)}
        ends |= {t - datetime.timedelta(days=1) for t in loose.thirds(y, m)}
        return day in ends
    w = _days(want)
    if len(want.split(" ", 1)[1]) == 10:         # a season: the days about its opening, and its month's first
        return abs((day - w).days) <= 2 or day == w.replace(day=1) - datetime.timedelta(days=1) or day == w.replace(day=1)
    return day.day == calendar.monthrange(day.year, day.month)[1] or day.day == 1


def as_list(v):
    return [v] if isinstance(v, str) else [x if isinstance(x, str) else x.get("id", "") for x in v or []]


def whole(e):
    d = str(e.get("date") or "")
    return datetime.date.fromisoformat(d) if re.fullmatch(r"\d{4}-\d\d-\d\d", d) else None


def sort(entries):
    """(set: [(e, want)], left: [(e, want, why)])."""
    entries = list(entries)
    by = {e["id"]: e for e in entries}
    after = collections.defaultdict(list)
    for e in entries:
        for f in as_list(e.get("follows")):
            after[f].append(e["id"])
    yes, no = [], []
    for e in entries:
        want = given(e)
        if not want:
            continue
        w = _days(want)
        late = [f for f in as_list(e.get("follows")) if f in by and whole(by[f]) and whole(by[f]) > w]
        early = [f for f in after[e["id"]] if whole(by[f]) and whole(by[f]) <= w and whole(by[f]) > _days(str(e["at"]))]
        why = f"follows {late[0]}" if late else f"{early[0]} follows it" if early else "" if ground(e, want) else "its own day"
        (no.append((e, want, why)) if why else yes.append((e, want)))
    return yes, no


def answer(e, code):
    """Apply a reader's answer; whether anything changed (STYLE 4)."""
    code = code.strip()
    if code == "=":
        return False
    want = given(e)
    if code == "R":
        if want:
            e["at"] = want
        return bool(want)
    m = re.fullmatch(r"K[ ,:]+(.+)", code)
    if not m:
        raise ValueError(f"{e['id']}: {code!r} is not R, K words, or =")
    e["when"] = f"{e['when']}, {m.group(1).strip()}"
    if given(e):
        raise ValueError(f"{e['id']}: when {e['when']!r} still gives {given(e)}, not {e['at']}")
    return True


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--list", default="ruled_at.tsv")
    sub = ap.add_subparsers(dest="do")
    p = sub.add_parser("apply")
    p.add_argument("answers", nargs="+")
    a = ap.parse_args(argv)
    from tools.bib import store
    s = store.Series(ROOT)
    cal = list(s.lists["cal"].entries())
    secs = {}
    if a.do == "apply":
        by = {e["id"]: (sec, e) for sec, e in cal}
        bad = 0
        for f in a.answers:
            for line in open(f, encoding="utf-8"):
                if line.strip():
                    i, code = line.rstrip("\n").split("\t")[:2]
                    sec, e = by[i]
                    try:
                        if answer(e, code):
                            secs[sec.id] = sec
                    except ValueError as x:
                        bad += 1
                        print(x)
        for sec in secs.values():
            s.save_section(sec)
        return 1 if bad else 0
    yes, no = sort(e for _, e in cal)
    where = {e["id"]: sec for sec, e in cal}
    for e, want in yes:
        print(f"{e['id']}\t{e['when']}\t{e['at']} -> {want}\t{(e.get('c') or '')[:160]}")
    print(f"{len(yes)} set to the ruling, {len(no)} left: {dict(collections.Counter(re.sub('cal[^ ]+', '…', w) for _, _, w in no))}")
    if a.write:
        for e, want in yes:
            e["at"] = want
            secs[where[e["id"]].id] = where[e["id"]]
        for sec in secs.values():
            s.save_section(sec)
        with open(a.list, "w", encoding="utf-8") as f:
            f.write("entry\twhen\tat\tthe ruling's at\twhy it was left\tline\tnote\n")
            for e, want, why in no:
                f.write("\t".join(re.sub(r"\s+", " ", str(x)) for x in (e["id"], e["when"], e["at"], want, why, e.get("c") or "", e.get("n") or "")) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
