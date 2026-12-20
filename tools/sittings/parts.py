"""Speeches as parts: the old sitting entries whose line runs past about 100 words, listed, and split by script where
the line's own words mark a speech (C7 [4eab] as the owner amended it on Dec. 16, 2026: "Where that line would run
past about 100 words (C8), each item the record shows discussed, and each speech or statement of substance, becomes a
part of the sitting (`part_of`); the sitting's line keeps the rest and names the parts"; queue item "Speeches as
parts"). Nothing is read from a source: the script works from the lines as they stand.

    python3 -I tools/sittings/parts.py             a dry run: the counts, and each split shown
    python3 -I tools/sittings/parts.py --write     the parts written into lists/cal, and the list for readers
    --root DIR                                     another checkout, or a copy

STYLE
1. Which entries. A calendar entry, not itself a part, whose line runs past LIMIT words and whose head (its first
   sentence, or its first two where the first is only a place or an hour: "Peking 北京.") names a sitting (SITTING:
   the NSC, a Cabinet, a Politburo, a Standing Committee, a Secretariat, a plenum, a council, an assembly, a
   committee, a conference, a congress, a session, a meeting, a forum, a hearing, a debate) and no paper (PAPER: a
   memorandum, a letter, a telegram, a report sent, a directive, "X to Y:" ...). Old parts of a short sitting are
   not touched.
2. The marks. A sentence that opens with a speaker and a colon ("Dillon: ...", "Pakistan's Hasan: ...", "Zhang
   Chunqiao to Gu Mu: ...", "Lin's summing-up: ...") opens a speech, where the speaker is a person the entry names
   (a word of its 'Names:' line or of a `name:` tag's key) or a delegate written "<country>'s <Name>". A label is no
   speaker (LABELS: "Present:", "Conclusions:", "Decided:" ...). The speech runs on through the sentences after it
   until the next speech, or a sentence that opens with a person the entry names, a pronoun, a time or a step of the
   sitting (ENDS: "He", "Then", "Dec. 6", "The Council ..."), which stays in the sitting's line. A topic head
   ("Cuba: ...", "On the press: ...") is no mark: inside a speech it is the speaker's, and outside one the line does
   not say who spoke.
3. Of substance: a speech of at least MIN_WORDS words after its colon. A shorter one stays in the sitting's line.
4. When to split: two speeches of substance or more, and a line left to the sitting of at least MIN_LEFT words.
   Not split, and listed for readers with the reason: one speech or none marked; a line with a claim map (`src`) or
   cut marks (`cuts`), whose maps a reader redoes (the reason says how many speeches the line marks); a line or note
   the file writes on more than one line.
5. The part: a new entry after the sitting's block, `part_of:` the sitting; its `when`, `date`, `at`, `place`,
   `thread` and `also` copied from the sitting's lines; `follows:` the part before it, in the line's order (the
   order the line gives the speeches); `c` the speech's sentences word for word; `n` the first cite of the sitting's
   note (the record of the sitting, which was cited for the whole line), the sitting's "Made public:" sentence,
   "See [[<the sitting>]].", and a 'Names:' line of the sitting's names that the speech's words name; `tags` the
   `name:` tags those names resolve to, and the sitting's `polity:` and `vis:` tags. An id from the date and thread,
   as `./bib new-id` gives it.
6. The sitting's line keeps every sentence that is not a part, in its order; each run of parts is replaced by one
   sentence naming the speakers in order: "Stevenson, Pakistan's Hasan and Nigeria's Wachuku speak (below)." Its
   'Names:' line drops a name its words no longer give, and its tags the `name:` tag that name resolved to.
7. The list for readers (LIST): every entry of STYLE 1, a row each: id, file and line, the line's words, and what was
   done (split, with the parts' count) or why it was left. A second run splits nothing already split: the line is
   then short, or its speeches are gone (the row then says how many parts the sitting has already).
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
LIST = os.path.join("notes", "sittings", "long-sittings-for-reader.tsv")

LIMIT = 100          # C7, C8: "about 100 words"
MIN_WORDS = 12       # STYLE 3
MIN_LEFT = 8         # STYLE 4

SITTING = re.compile(
    r"\b(?:NSC|National Security Council|Cabinet|Politburo|Political Bureau|Standing Committee|Secretariat|Presidium|"
    r"[Pp]lenum|[Pp]lenary|Security Council|General Assembly|North Atlantic Council|Council|Assembly|[Cc]ommittee|"
    r"Special Group|ExComm|Supreme Soviet|Bundestag|Diet|Senate|(?<!White )House|[Cc]onference|[Cc]ongress|[Ss]ession|"
    r"[Ss]itting|[Mm]eeting|[Ff]orum|[Ss]ymposium|[Hh]earings?|[Dd]ebate|presides|presiding)\b")
HEAD_WORDS = 10      # STYLE 1: the sitting named within the head's first ten words
PAPER = re.compile(
    r"\b(?:memorand(?:um|a)|memo|papers?|letters?|telegrams?|cables?|airgram|directive|notice|circular|sends|sent|"
    r"submits|forwards|issues|transmits|prepared for|briefing paper|reports? (?:to|on)|draft|instructions|"
    r"guidance|message|tells|told|hears of|calls? in|briefs? \w+ on)\b|\b(?:after|before|since|for|ahead of|during) (?:the|\w+'s)\b|\bmeeting with\b|"
    r"^[^:,]{2,60}? to (?:the )?[A-Z][^:]{0,60}:", re.I)
STUB = re.compile(r"^[^\s.]+(?: [^\s.]+){0,3}(?: [\u3400-\u9fff]+)?(?:, [a-z][\w .:-]{0,25})?\.$")
ABBR = re.compile(r"(?:^|[\s(\"“])(?:Mr|Mrs|Ms|Dr|Gen|Lt|Col|Maj|Capt|Adm|Sen|Rep|Gov|Amb|St|Jan|Feb|Mar|Apr|Aug|"
                  r"Sept|Sep|Oct|Nov|Dec|No|Nos|vol|vols|Vol|doc|docs|p|pp|n|nn|para|paras|ed|eds|bk|ch|art|sec|"
                  r"Jr|Sr|Ft|Mt|Cmdr|Cdr|ca|cf|Ltd|Co|Inc|vs|U\.S|U\.N|[A-Z])$")
NAME_WORD = r"(?:[A-Z][\w'’\-]*|de|van|von|da|al-\w+|bin|ibn)"
SPEAKER = re.compile(r"^((?:" + NAME_WORD + r")(?: " + NAME_WORD + r"){0,4})(?: [\u3400-\u9fff·]+)?"
                     r"(?:'s (?:summing-up|reply|report|answer|conclusion|view|views|proposal|speech|remarks))?"
                     r"(?: to (?:" + NAME_WORD + r")(?: " + NAME_WORD + r"){0,3}(?: [\u3400-\u9fff·]+)?)?: (?=\S)")
LABELS = {"Present", "Absent", "Attending", "Conclusions", "Conclusion", "Decided", "Decisions", "Decision", "Agreed",
          "Resolved", "Taken", "Refused", "Causes", "Measures", "Covered", "Aims", "Points", "Among", "Item", "Items",
          "Also", "On", "In", "The", "It", "Result", "Results", "Vote", "Votes", "Agenda", "Note", "Text", "Topics",
          "Subjects", "Attendance", "Summary", "Recommendations", "Actions", "Action", "Its", "Their", "His", "Her",
          "Both", "All", "Others", "Questions", "Answers", "Then", "Later", "Afterward", "Agreement", "To", "For",
          "Against", "Abstaining", "Adopted", "Approved", "Rejected", "Noted"}
ENDS = re.compile(
    r"^(?:They|It|Its|Their|Both|All|Others|Then|Afterward|Afterwards|Later|Next|Also|Finally|At|After|"
    r"Before|When|While|In the (?:afternoon|evening|morning)|By|Jan\.|Feb\.|Mar\.|Apr\.|May \d|June \d|July \d|Aug\.|"
    r"Sept\.|Oct\.|Nov\.|Dec\.|\d|The (?:meeting|sitting|session|Council|Committee|NSC|Cabinet|Politburo|"
    r"Secretariat|Standing Committee|conference|Conference|Assembly|Chairman|President|Presidium|plenum|Plenum|vote|"
    r"two|three|others|group|members|delegates|heads|Chair|draft|resolution|motion)\b|"
    r"(?:Agreed|Decided|Resolved|Adopted|Approved|Noted|Action|NSC Action|For|Against|Abstaining)\b)")
ACTS = re.compile(r"\b(?:is|are|was|were) (?:adopted|approved|rejected|carried|noted|passed|referred|deferred|decided|"
                  r"suspended|adjourned)\b|\bit is so decided\b|\bAction (?:No\. )?\d")
INNER = re.compile(r"[;,] ([A-Z][\w'’\-]+(?: [A-Z][\w'’\-]+){0,2}): ")
DELEGATE = re.compile(r"^(?:The )?[A-Z][\w.\-]*(?: [A-Z][\w.\-]*)*(?:'s|’s|s'|s’) [A-Z]")
MADE = re.compile(r"\bspeaks?(?: twice| \w+ times)? \(below\)\.")
SPEAK_DONE = re.compile(r"\bspeaks?(?: twice| \w+ times)? \(below\)\.$")


def _bib():
    from bib import store
    return store


# ---------------------------------------------------------------- the line's sentences (STYLE 2)

def sentences(c):
    """The line's sentences, each with its closing stop, in order; an abbreviation's stop ends none, nor a stop inside
    brackets or a quotation (a quotation's closing mark after the stop ends it with the sentence)."""
    out, start, depth, quote, i = [], 0, 0, False, 0
    while i < len(c):
        ch = c[i]
        if ch == '"':
            quote = not quote
        elif ch == "“":
            quote = True
        elif ch == "”":
            quote = False
        elif ch in "([":
            depth += 1
        elif ch in ")]" and depth:
            depth -= 1
        elif ch in ".!?" and depth == 0:
            j, q = i + 1, quote
            while j < len(c) and c[j] in "\"”’')":
                if c[j] in "\"”" and q:
                    q = False
                j += 1
            if not q and j < len(c) and c[j] == " " and j + 1 < len(c) and \
                    re.match(r"[A-Z\"“‘\[*\u3400-\u9fff]", c[j + 1]) and not ABBR.search(c[start:i]):
                out.append(c[start:j].strip())
                start, quote, i = j + 1, False, j
        i += 1
    if c[start:].strip():
        out.append(c[start:].strip())
    return out


def head(ss):
    """The head of the line: its first sentence, or its first two where the first is a place or an hour alone."""
    if len(ss) > 1 and STUB.match(ss[0]):
        return ss[0] + " " + ss[1]
    return ss[0] if ss else ""


def is_sitting(c):
    h = head(sentences(c))
    first = " ".join(h.split()[:HEAD_WORDS + (len(h.split()) - len(sentences(c)[0].split()) if h != sentences(c)[0]
                                               else 0)])
    return bool(SITTING.search(first)) and not PAPER.search(h)


# ---------------------------------------------------------------- who the entry names

def name_words(e, tokens):
    """The words that name a person of the entry: each 'Names:' token's words and each `name:` tag key's words, as
    capitalized words of three letters or more (two for a Chinese surname: 'Wu')."""
    out = set()
    for t in tokens:
        for w in re.findall(r"[A-Z][\w'’\-]+", t):
            out.add(w)
    for g in e.get("tags") or []:
        g = str(g)
        if g.startswith("name:"):
            for w in g[5:].split("-"):
                if len(w) >= 2 and w not in ("jr", "sr", "ii", "iii"):
                    out.add(w.capitalize())
    return out


def speaker_of(s, words):
    """The speaker that opens the sentence (STYLE 2), or None."""
    m = SPEAKER.match(s)
    if not m:
        return None
    who = m.group(1)
    first = who.split()[0]
    if first in LABELS or re.sub(r"'s$", "", first) in LABELS:
        return None
    ws = [re.sub(r"(?:'s|’s)$", "", w) for w in who.split()]
    if any(w in words for w in ws):
        return who
    if re.match(r"^[A-Z][\w\-]+(?:'s|’s) [A-Z]", who):          # a delegate: "Pakistan's Hasan"
        return who
    return None


def opens_with_person(s, words):
    """The sentence opens with a person the entry names, or a delegate ("Sudan's Adeel")."""
    w = re.match(r"^([A-Z][\w'’\-]+)", s)
    return bool(w) and re.sub(r"(?:'s|’s)$", "", w.group(1)) in words or bool(DELEGATE.match(s))


def segments(ss, words):
    """[(kind, speaker, [sentence indexes])]: 'speech' runs and 'line' sentences, in order (STYLE 2)."""
    out, cur = [], None
    for i, s in enumerate(ss):
        who = speaker_of(s, words) if i else None
        if who:
            if cur and cur[1] == who:                 # the same speaker again at once: one speech
                cur[2].append(i)
                continue
            cur = ["speech", who, [i]]
            out.append(cur)
            continue
        if cur and not ENDS.match(s) and not ACTS.search(s) and not opens_with_person(s, words) and \
                not any(w in words for m in INNER.finditer(s) for w in m.group(1).split()):
            cur[2].append(i)
            continue
        cur = None
        out.append(["line", None, [i]])
    return out


def substance(ss, seg):
    text = " ".join(ss[i] for i in seg[2])
    after = text.split(": ", 1)[1] if ": " in text else text
    return len(after.split()) >= MIN_WORDS


TIMES = {2: "twice", 3: "three times", 4: "four times"}


def speak(run):
    """One sentence naming a run of speeches in order: "Dulles (twice), Gates and Dillon speak (below)."."""
    seen = collections.Counter(run)
    xs = []
    for w in run:
        if w not in [x for x, _ in xs]:
            xs.append((w, seen[w]))
    names = [w + (f" ({TIMES.get(k, f'{k} times')})" if k > 1 and len(xs) > 1 else "") for w, k in xs]
    if len(names) == 1:
        k = xs[0][1]
        return f"{names[0]} speaks{' ' + TIMES.get(k, f'{k} times') if k > 1 else ''} (below)."
    return ", ".join(names[:-1]) + " and " + names[-1] + " speak (below)."


def plan(e, tokens):
    """None, or (the sitting's new line, [(speaker, the part's line)]) for an entry (STYLE 2-4, 6), or a reason."""
    c = e["c"]
    ss = sentences(c)
    words = name_words(e, tokens)
    segs = segments(ss, words)
    parts = [s for s in segs if s[0] == "speech" and substance(ss, s)]
    if len(parts) < 2:
        return "one speech or none marked" if parts or any(s[0] == "speech" for s in segs) else "no speech marked"
    keep, run = [], []
    taken = []
    for s in segs:
        if s in parts:
            run.append(s[1])
            taken.append((s[1], " ".join(ss[i] for i in s[2])))
            continue
        if run:
            keep.append(speak(run))
            run = []
        keep.append(" ".join(ss[i] for i in s[2]))
    if run:
        keep.append(speak(run))
    left = " ".join(k for k in keep if not SPEAK_DONE.search(k))
    if len(left.split()) < MIN_LEFT:
        return "too little left to the sitting"
    return " ".join(keep), taken


# ---------------------------------------------------------------- the note

def top_split(n):
    """The note's top-level items: (text, the stop after it: ';' or '.'), brackets and parentheses kept whole."""
    out, start, depth, i = [], 0, 0, 0
    while i < len(n):
        ch = n[i]
        if ch in "([":
            depth += 1
        elif ch in ")]" and depth:
            depth -= 1
        elif depth == 0 and ch == ";":
            out.append((n[start:i].strip(), ";"))
            start = i + 1
        elif depth == 0 and ch == "." and (i + 1 == len(n) or n[i + 1] == " ") and not ABBR.search(n[start:i]):
            out.append((n[start:i].strip(), "."))
            start = i + 1
        i += 1
    if n[start:].strip():
        out.append((n[start:].strip(), ""))
    return out


OTHER = re.compile(r"^(?:Made public|Printed for|To check|See |Names|Check|Characters|The |By |Also)")


def first_cite(n):
    """The note's first cite: its first item, where it is a cite (a link or a card), not a sentence of another kind."""
    items = top_split(n)
    if not items:
        return None
    t = items[0][0]
    if OTHER.match(t) or not ("](http" in t or "[[w." in t or "[[x." in t):
        return None
    return t


def made_public(n):
    m = re.search(r"(?:^|(?<=\. ))(Made public: .*?\.)(?= (?:Printed for|To check|See |Names:|Check:|Characters)|$)",
                  n)
    return m.group(1) if m else None


def names_in(text, tokens):
    """The tokens of a 'Names:' line that the text names: the whole token, or its last word where no other token
    ends in it."""
    last = collections.Counter(t.split()[-1] for t in tokens if t.split())
    out = []
    for t in tokens:
        if re.search(r"(?<![\w-])" + re.escape(t) + r"(?![\w-])", text):
            out.append(t)
            continue
        w = t.split()[-1] if t.split() else ""
        if w and last[w] == 1 and len(w) >= 3 and re.search(r"(?<![\w-])" + re.escape(w) + r"(?![\w-])", text):
            out.append(t)
    return out


def speaker_pin(n, who):
    """The note's own pinpoint for the speaker, where it gives one as an item: "Hasan, 4–5, paras. 9–16"."""
    last = re.sub(r"(?:'s|’s)$", "", who.split()[-1])
    for t, _ in top_split(n)[1:]:
        if re.match(r"^(?:[A-Z][\w.'’\-]* )*" + re.escape(last) + r", (?:\d|[IVXL]+, \d)", t):
            return t
    return None


def part_note(n, parent, names, who=None):
    bits = []
    fc = first_cite(n)
    if fc:
        bits.append(fc.rstrip(".") + ".")
        pin = speaker_pin(n, who) if who else None
        if pin:
            bits.append(pin.rstrip(".") + ".")
    mp = made_public(n)
    if mp:
        bits.append(mp)
    bits.append(f"See [[{parent}]].")
    if names:
        bits.append("Names: " + ", ".join(names) + ".")
    return " ".join(bits)


def parent_note(n, tokens, keep):
    """The sitting's note with its 'Names:' line cut to the names its line still gives."""
    from bib.build import names_line
    nl = names_line(n)
    if not nl:
        return n
    at, body, tail = nl
    if not keep:
        head_ = n[:at - len("Names: ")].rstrip()
        return (head_ + " " + tail.lstrip(". ").lstrip()).strip() if tail.strip(". ") else head_
    return n[:at] + ", ".join(keep) + tail


# ---------------------------------------------------------------- the file

def blocks(lines):
    """{id: (first line, line after the block)} for the entries of a section file."""
    out, cur, start = {}, None, None
    for i, ln in enumerate(lines + ["__END__"]):
        m = re.match(r"^  - id: (\S+)", ln)
        if m or (cur and not ln.startswith("    ") and ln.strip()):
            if cur:
                out[cur] = (start, i)
            cur, start = (m.group(1), i) if m else (None, None)
    return out


def field_lines(lines, a, b, key):
    """The lines of one field of a block (its continuation lines too), or []."""
    for i in range(a + 1, b):
        if lines[i].startswith(f"    {key}:"):
            j = i + 1
            while j < b and lines[j].startswith("      "):
                j += 1
            return lines[i:j]
    return []


def new_id(series, claimed, date, thread):
    store = _bib()
    base = "cal." + ".".join(store.slug(x, 6) for x in (str(date), str(thread)))
    eid, k = base, 2
    while series.get(eid) or eid in claimed:
        eid, k = f"{base}-{k}", k + 1
    claimed.add(eid)
    return eid


def run(root, write=False, quiet=False):
    os.environ["BIB_ROOT"] = root
    sys.path.insert(0, os.path.join(root, "tools"))
    store = _bib()
    from bib.build import Linker, names_line, names_tokens
    from bib import ledger, subentries
    from newspaper_cites import emit
    series = store.Series()
    lst = series.lists["cal"]
    linker = Linker(series)
    try:
        claimed = {r["id"] for r in ledger.rows()}
    except Exception:
        claimed = set()
    counts = collections.Counter()
    rows = []
    for sec in lst.walk():
        if not sec.file or not sec.entries:
            continue
        path = os.path.join(lst.dir, sec.file)
        lines = open(path, encoding="utf-8").read().split("\n")
        where = blocks(lines)
        inserts, edits = [], []
        for e in sec.entries:
            eid = e["id"]
            c, n = e.get("c"), e.get("n")
            if eid.startswith("cal.thread.") or e.get("part_of") or not isinstance(c, str):
                continue
            a, b = where.get(eid, (None, None))
            ln = (a or 0) + 1
            row = [eid, f"lists/cal/{sec.file}:{ln}", str(len(c.split()))]
            had = len(subentries.children(lst).get(eid, []))
            if had and MADE.search(c):                  # split by an earlier run (STYLE 7)
                counts["split before"] += 1
                rows.append(row + [f"split: {had} parts"])
                continue
            if len(c.split()) <= LIMIT or not is_sitting(c):
                continue
            n = n if isinstance(n, str) else ""
            nl = names_line(n)
            tokens = [t for t, _ in names_tokens(nl[1])] if nl else []
            p = plan(e, tokens)
            if e.get("src") or e.get("cuts"):
                why = "a claim map or cut marks, " + (p if isinstance(p, str) else f"{len(p[1])} speeches marked") + \
                    ": a reader splits it and redoes the map"
                counts[why] += 1
                rows.append(row + [why])
                continue
            if isinstance(p, str):
                why = p + (f"; {had} parts already" if had else "")
                counts[why] += 1
                rows.append(row + [why])
                continue
            cl = field_lines(lines, a, b, "c")
            nlines = field_lines(lines, a, b, "n")
            tl = field_lines(lines, a, b, "tags")
            if len(cl) != 1 or (n and len(nlines) != 1) or yaml.safe_load(cl[0][len("    c: "):]) != c or \
                    (n and yaml.safe_load(nlines[0][len("    n: "):]) != n) or len(tl) > 1:
                why = "the line or note written on more than one line in the file"
                counts[why] += 1
                rows.append(row + [why])
                continue
            newc, taken = p
            ntags = [str(t)[5:] for t in e.get("tags") or [] if str(t).startswith("name:")]
            keys = linker.names_resolved(tokens, ntags) if tokens else []
            key_of = {t: (h[1].rsplit("#", 1)[-1] if h else None) for t, h in zip(tokens, keys)}
            gone = set(names_in(c, tokens)) - set(names_in(newc, tokens))      # named only in the parts now
            keep_tokens = [t for t in tokens if t not in gone]
            # the sitting: its line, its Names line, its tags
            edits.append((a, b, "c", emit("    c: ", cl[0][len("    c: "):], newc)))
            if n and set(keep_tokens) != set(tokens):
                edits.append((a, b, "n", emit("    n: ", nlines[0][len("    n: "):],
                                              parent_note(n, tokens, keep_tokens))))
                drop = {key_of[t] for t in tokens if t not in keep_tokens and key_of.get(t)}
                drop -= {key_of[t] for t in keep_tokens if key_of.get(t)}
                if drop and tl:
                    tags = [str(t) for t in e.get("tags") or [] if not (str(t).startswith("name:") and
                                                                         str(t)[5:] in drop)]
                    edits.append((a, b, "tags", "    tags: [" + ", ".join(tags) + "]"))
            # the parts
            copied = []
            for key in ("when", "date", "at", "place", "thread", "also"):
                copied += field_lines(lines, a, b, key)
            carry = [str(t) for t in e.get("tags") or [] if str(t).startswith(("polity:", "vis:"))]
            prev, block = None, []
            for who, text in taken:
                pid = new_id(series, claimed, e["date"], e["thread"])
                names = names_in(text, tokens)
                tags = []
                for t in names:
                    k = key_of.get(t)
                    if k and f"name:{k}" not in tags:
                        tags.append(f"name:{k}")
                tags += carry
                block.append(f"  - id: {pid}")
                block += copied
                block.append(f"    part_of: {eid}")
                if prev:
                    block += ["    follows:", f"      - {prev}"]
                block.append(emit("    c: ", "", text))
                block.append(emit("    n: ", "", part_note(n, eid, names, who)))
                if tags:
                    block.append("    tags: [" + ", ".join(tags) + "]")
                prev = pid
            inserts.append((b, block))
            counts["split"] += 1
            counts["parts"] += len(taken)
            rows.append(row + [f"split: {len(taken)} parts"])
            if not quiet:
                print(f"\n== {eid} ({len(c.split())} words -> {len(newc.split())})\n   {newc}")
                for who, text in taken:
                    print(f"   + [{who}] {text}")
        if write and (edits or inserts):
            for a, b, key, new in edits:
                for i in range(a + 1, b):
                    if lines[i].startswith(f"    {key}:"):
                        lines[i] = new
                        break
            for b, block in sorted(inserts, key=lambda x: -x[0]):
                lines[b:b] = block
            store.atomic_write(path, "\n".join(lines))
    if write:
        out = os.path.join(root, LIST)
        os.makedirs(os.path.dirname(out), exist_ok=True)
        with open(out, "w", encoding="utf-8") as f:
            f.write("id\tat\twords\tdone or why left\n")
            for r in rows:
                f.write("\t".join(r) + "\n")
    for k, v in sorted(counts.items(), key=str):
        print(f"{v:6d}  {k}")
    return counts, rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--root", default=REPO)
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    run(os.path.abspath(a.root), a.write, a.quiet)


if __name__ == "__main__":
    main()
