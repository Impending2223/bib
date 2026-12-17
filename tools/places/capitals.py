"""A government's paper with no place takes its capital, by script (C14 [7eb5]: "a paper of a government or a ministry
that gives no place takes its government's capital, with 'Check: the place'"; notes/guide/places.md, P4; the owner,
Dec. 15, 2026: "A Chinese ministry's report with no place? Peking, with a Check. Take the same default for other state
and ministry papers"; queue item "Made public in communist states"). Nothing is read from a source.

    python3 -I tools/places/capitals.py            a dry run: the counts, and each change (--quiet: the counts)
    python3 -I tools/places/capitals.py --write    the files rewritten in place
    --root DIR                                     another checkout, or a copy

STYLE
1. Which entries. A calendar entry with no `place:` whose line opens with a body of a government (BODIES): the
   Chinese Center, Central Committee and its offices, the State Council, the Military Commission, a ministry, a
   commission, a department of the Center or the army's general departments, "the Chinese government"; the Soviet
   government, its Foreign Ministry, the CPSU Central Committee; the DRV's government and Foreign Ministry; the
   American Joint Chiefs, the State Department, the CIA, the Defense Department and the Bureau of the Budget; and
   whose first sentence tells a paper (PAPER: a directive, a notice, a report, a note, a letter, a telegram, a
   statement, a memorandum; or the acts that make one: issues, sends out, forwards, circulates, approves, instructs,
   decides, orders, replies, protests). The American bodies only with a paper named (PAPER_US: a memorandum, an
   estimate, a report, a study, a cable, a letter, a recommendation, "to McNamara"), and never where the line names a
   station, a case officer, the field or an embassy (the act may be abroad). A body named with no nation ("the Foreign Ministry", "the Center") is the
   government of the entry's thread (the China threads: the PRC; the Soviet threads: the USSR; vietnam-hanoi: the
   DRV); in any other thread it is left alone.
2. Not a paper: a sitting, a meeting, a talk or a reception (MEETING: "meets", "session", "conference", "receives",
   "talks with" ...), and the bodies that act only by sitting (the Secretariat, the Politburo, the Standing
   Committee, the Presidium: P4 gives them no seat). A line that names a place of its own, or tags one (`city:`,
   `place:`, `province:`, `state:`), is left alone: the place may be the record's, for a reader to set.
3. The change: `place:` the capital's gazetteer key (CAPITALS: peking, moscow, hanoi, washington), after `date:` (and
   `at:`), and "Check: the place." at the note's end, the Check last (C19 [97c4]). A second run changes nothing: the
   entry has its place.
"""
import argparse
import collections
import os
import re
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
sys.path.insert(0, os.path.join(HERE, "..", "works"))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))

CAPITALS = {"prc": "peking", "ussr": "moscow", "drv": "hanoi", "us": "washington"}
THREAD_GOV = {"china": "prc", "soviet-union": "ussr", "vietnam-hanoi": "drv"}
_ART = r"^(?:The |the )?"
# (pattern on the line's head, the government: a code, or None for the thread's)
BODIES = [
    (r"(?:Chinese|PRC) government|Chinese Foreign Ministry|Chinese Defense Ministry", "prc"),
    (r"Soviet government|Soviet Foreign Ministry|Soviet Defense Ministry|Soviet Ministry of [A-Z]\w+|"
     r"CPSU Central Committee|Central Committee of the CPSU|Soviet Council of Ministers", "ussr"),
    (r"DRV government|DRV Foreign Ministry|DRV's Foreign Ministry|DRV Ministry of [A-Z]\w+|North Vietnamese government|"
     r"North Vietnamese Foreign Ministry|Hanoi government", "drv"),
    (r"Joint Chiefs(?: of Staff)?|State Department|Department of State|CIA|Central Intelligence Agency|"
     r"Defense Department|Department of Defense|Bureau of the Budget|Budget Bureau", "us"),
    (r"Center(?: and the State Council| and the Military Commission| and the Cultural Revolution Group)?"
     r"(?: 中共中央)?|(?:CCP )?Central Committee(?:'s General Office)?|State Council|"
     r"(?:Central )?Military Commission|Foreign Ministry(?: spokesman)?|Ministry of [A-Z][\w ]{2,40}?|"
     r"[A-Z][a-z]+(?: [A-Z][a-z]+)? Ministry|State Planning Commission|State Economic Commission|"
     r"State Capital Construction Commission|Central Control Commission|General Political Department|"
     r"General Staff|General Logistics Department|(?:Central )?Propaganda Department|"
     r"(?:Central )?Organization Department|Central Committee's (?:General Office|Propaganda Department)", None),
]
BODY_RX = [(re.compile(_ART + f"({p})(?:'s)?(?=[\\s,:.]|$)"), g) for p, g in BODIES]
NOT_BODY = re.compile(r"^(?:The |the )?(?:Secretariat|Politburo|Standing Committee|Presidium|Central Committee "
                      r"(?:plenum|meets|sits)|Center's (?:work|meeting|conference))")
PAPER = re.compile(r"\b(?:directives?|directs|instructs|instructions?|notices?|notifies|circulars?|circulates|"
                   r"reports?|forwards|sends (?:out|down|on|round|around)|sends (?:the|a|an|its|two|three) [^.]{0,60}?"
                   r"(?:reports?|letters?|telegrams?|notes?|cables?|memorand\w+|directives?|notices?)|issues|approves|"
                   r"endorses|telegrams?|telegraphs|wires|cables?|notes?|letters?|memorand(?:um|a)|memo|statements?|"
                   r"regulations|decisions?|decides|orders|replies|answers|recommends|estimates?|protests?|bulletin|"
                   r"puts out|prints|transmits|writes|tells|informs|asks|proposes|urges|warns|draft)\b")
MEETING = re.compile(r"\b(?:meets?|meeting|session|sits|sitting|convenes|conference|talks? with|receives|hearings?|"
                     r"testif\w+|briefs?|briefing|dinner|banquet|reception|visits?|calls on|presides|attends|"
                     r"discuss(?:es|ion)|gathering)\b", re.I)
PAPER_US = re.compile(r"\b(?:memorand(?:um|a)|memo|estimates?|reports?|study|papers?|drafts?|cables?|telegrams?|"
                      r"instructions|letters?|recommend\w*|warns?|approves?)\b|^(?:'s [^,:;]{0,40}?)?,? to (?:the )?[A-Z]")
PLACE_TAGS = ("city:", "place:", "province:", "state:")


def _bib():
    from bib import store
    return store


def first_sentence(c):
    m = re.search(r"(?<![A-Z])\.\s+(?=[A-Z\[*\"'])", c)
    return c[:m.start() + 1] if m else c


def body_of(c, gov_thread):
    """(the body's words, its government) at the line's head, or None (STYLE 1-2)."""
    if NOT_BODY.match(c):
        return None
    for rx, g in BODY_RX:
        m = rx.match(c)
        if m:
            gov = g or gov_thread
            return (m.group(1), gov) if gov else None
    return None


def decide(lst, e):
    """None, or {"place": key, "body": words, "gov": code}."""
    store = _bib()
    c = e.get("c")
    if e.get("place") or not isinstance(c, str) or not isinstance(e.get("n"), str):
        return None
    tags = [str(t) for t in e.get("tags") or []]
    if any(t.startswith(PLACE_TAGS) for t in tags):
        return None
    line = lst.thread_line(e.get("thread")) if lst is not None else [e.get("thread")]
    gov_thread = None
    for s in [e.get("thread")] + list(reversed(line or [])):
        if s in THREAD_GOV:
            gov_thread = THREAD_GOV[s]
            break
    b = body_of(c, gov_thread)
    if not b:
        return None
    s1 = first_sentence(c)
    rest = s1[s1.find(b[0]) + len(b[0]):]
    if MEETING.search(s1) or not (PAPER_US if b[1] == "us" else PAPER).search(rest.lstrip() if b[1] != "us" else rest):
        return None
    if b[1] == "us" and re.search(r"\b(?:station|case officer|field|embassy)\b", s1, re.I):
        return None
    return {"place": CAPITALS[b[1]], "body": b[0], "gov": b[1]}


def add_check(n):
    n = n.rstrip()
    if not n.endswith((".", ".)", '."', ".'")):
        n += "."
    return n + " Check: the place."


def run(root, write=False, quiet=False):
    os.environ["BIB_ROOT"] = root
    store = _bib()
    from newspaper_cites import emit
    series = store.Series()
    lst = series.lists["cal"]
    counts = collections.Counter()
    for sec in lst.walk():
        if not sec.file or not sec.entries:
            continue
        path = os.path.join(lst.dir, sec.file)
        lines = open(path, encoding="utf-8").read().split("\n")
        idx, cur = {}, None
        for i, ln in enumerate(lines):
            m = re.match(r"^  - id: (\S+)", ln)
            if m:
                cur = m.group(1)
                idx[cur] = {"id": i}
            elif cur and re.match(r"^    (date|at|n): ", ln):
                idx[cur][ln.split(":")[0].strip()] = i
        edits = []
        for e in sec.entries:
            if e["id"].startswith("cal.thread."):
                continue
            d = decide(lst, e)
            if not d:
                continue
            w = idx.get(e["id"]) or {}
            if "n" not in w or "date" not in w:
                counts["no date or n line"] += 1
                continue
            old_raw = lines[w["n"]][len("    n: "):]
            if yaml.safe_load(old_raw) != e["n"]:
                counts["n line not the entry's note"] += 1
                continue
            new = add_check(e["n"])
            line = emit("    n: ", old_raw, new)
            edits.append((w["n"], line, None))
            edits.append((w.get("at", w["date"]), None, f"    place: {d['place']}"))
            counts[(d["place"], d["gov"])] += 1
            if not quiet:
                print(f"{e['id']}: place {d['place']} ({d['body']}) | {e['c'][:110]}")
        if edits and write:
            for i, line, ins in sorted(edits, key=lambda x: -x[0]):
                if line is not None:
                    lines[i] = line
                else:
                    lines.insert(i + 1, ins)
            store.atomic_write(path, "\n".join(lines))
    for k, v in sorted(counts.items(), key=str):
        print(f"{v:6d}  {k}")
    return counts


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--root", default=REPO)
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    run(os.path.abspath(a.root), a.write, a.quiet)


if __name__ == "__main__":
    main()
