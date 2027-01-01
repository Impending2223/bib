"""A document cited by the template, written from its row (notes/guide/documents.md; C21; the owner, Dec. 29, 2026: "our
backend should be set up and tooled to seamlessly write whatever's in our register in our prescribed form, as we do with
our works cards").

    ./bib document KEY...        a document's row, its first citation and its later one

STYLE
 1. The rows of what the volumes print stand in sources/printed-docs/rows.tsv (a script's, tools/docreads/doc_rows.py), a
    corrected one in rows-fixed.tsv, which stands in its place. The key is the document's address: "frus1961-63v14/d82",
    "aapd-1962/2", "ddf-1960/I/4". The file it came from, and whether the volume prints it whole: files.tsv.
 2. full() and short() write the two forms of the guide's table; nothing else in the build writes a document's citation. A
    part the row lacks is left out.
 3. cited(): a note as the page shows it. A cite that opens a citation (it stands first, or after a semicolon, a full stop
    or a label) becomes the document's: in full at its first on the page (firsts.py), short after. The stored note
    is not changed: the link or the volume and number are what finds the row. A citation a reader typed before the
    link ("Memorandum of Conversation, [FRUS ...]") gives way to the row's. Any other cite, one inside a sentence or
    after "cited by", is the volume's, as written. A paper that hangs on the document (an attachment, a message sent in a
    telegram) is typed before it, "... (Apr. 24, 1967), attached to [FRUS ...]": the words stay, and the document follows.
 4. The editors' own words are no document: a cite of a note ("doc. 163](...) n.4", "no. 154, 742 n.30") or of a source
    note stays the volume alone, and an editorial note says that it is one.
 5. "[doc. 442](...)", "[64](...)": a second document of the volume just cited is a citation of its own, the volume named.
 6. The file, three ways (the guide, "The file"): "(from ...)" at the first citation on a page where the volume prints
    the whole; "To check: the original, ... (words withheld in ...)" at every citation where it does not (originals()).
 7. An archive is written in full at its first on a page, with its abbreviation, and by that after: the renderers leave a
    mark (ARCH), and named() turns the marks to words as the entry is printed, in its order on the page.
 8. dated(): the day a document sorts by (citeform.py, STYLE 4).
 9. A record of the register that nobody here has read ("To check:", footnotes.py) takes the same form, from the row's own
    fields (FIELDS; by, to and parties by `name:` tags, or an office's or a person's words) or from what a script read in
    its `what` (tools/witnesses/parts.py); without either, the `what` is printed as it stands. Its archive is by STYLE 7.
10. A document FRUS's source note says was printed at the time gives that at its first citation, then "*reprinted in*".
"""
import csv
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
DIR = os.path.join(ROOT, "sources", "printed-docs")
ARCHIVES = os.path.join(ROOT, "sources", "archives.yaml")
MON = "Jan. Feb. Mar. Apr. May June July Aug. Sept. Oct. Nov. Dec.".split()
A0, A1 = "\ue020", "\ue021"                 # an archive's mark (STYLE 7); footnotes.py has \ue010 to \ue012
ARCH = re.compile(A0 + "([^" + A1 + "]*)" + A1)
EDN = "\ue022"
SEP = "\n\ue010\n"                                # footnotes.SEP: between an entry's footnotes

FRUS = (r"\[(?P<lab>[^\[\]]*)\]\((?P<url>https?://history\.state\.gov/historicaldocuments/(?P<vol>frus[\w-]+)/(?P<doc>\w[\w-]*))"
        r"(?:#[^)\s]*)?\)")
CARD = r"\[\[(?P<card>w\.[a-z0-9-]+)(?:\|[^\]]*)?\]\](?:, (?P<tome>I{1,3}))?, no\. (?P<no>\d+[A-Z]?)"
PIN = r"(?P<pin>(?:,? (?:at |pp?\. |paras?\. )?\d+(?:[–-]\d+)?(?![\w:/–-]|\.\w|, \d{4})(?: n?n\.\d+(?:[–-]\d+)?)?| ¶¶?\d+\w?(?:[–-]\d+\w?)?)*)"
CITE = re.compile(f"(?:{FRUS}|{CARD}){PIN}")
EDITORS = re.compile(r"^,? ?\(?(?:at )?(?:nn?\. ?\d|source note|note \d|editors' note|the editors)")      # what follows a cite of the notes (STYLE 4)
# a citation typed before the link: a kind's word, and no verb that makes it another record than the volume's
TYPED = re.compile(r"(?:^|(?<=[.;:] )|(?<=" + SEP + r"))(?P<head>(?:(?:Circular |Information |Action |Draft |Summary |Intelligence |Briefing )?(?:[Mm]emorand|[Tt]elegram|[Ll]etter|[Mm]essage|"
                   r"[Aa]irgram|[Dd]espatch|[Mm]inutes|[Rr]ecord|[Nn]otes|[Pp]aper|[Tt]elephone|National Security Action|Special National|National Intelligence)|NSAM|S?NIE|"
                   r"[A-Z][\w'’-]+ to (?:the )?[A-Z][\w'’-]+(?=, ))[^;\[\]" + SEP + r"]{0,240}?,? (?:in )?)$")
OTHER = re.compile(r"\b(?:cited|quoted|summari[sz]ed|described|mentioned|named|see|as|printed in)\b")
OPENS = re.compile(r"(?:^|[;.:?!)\"”] |" + SEP + r"|\*Id\*\. |\bSee |\bsee |\battached to |\btransmitted in )$")
CONT = re.compile(r"(?:,|;| and|,? and| to|–|-)? ?(?:docs?\. )?$")
SERIES = re.compile(r"^w\.(aapd|ddf)-(\d{4})$")

_KEPT = {}


def _read(name):
    p = os.path.join(DIR, name)
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE))


def rows():
    """{key: its row} (STYLE 1), the file's row under "file"."""
    if "rows" not in _KEPT:
        out = {r["key"]: r for f in ("rows.tsv", "rows-fixed.tsv") for r in _read(f)}
        for x in _read("files.tsv"):
            v = x["volume"]
            if v.startswith("AAPD"):
                k = f"aapd-{v[-4:]}/{x['number']}"
            elif v.startswith("DDF"):
                m = re.match(r"DDF (\d{4}), ?(\w+)", v)
                k = f"ddf-{m.group(1)}/{m.group(2)}/{x['number']}" if m else ""
            else:
                k = f"{v}/d{x['number']}"
                k = k if k in out else f"{v}/{x['number']}"
            if k in out:
                out[k]["file"] = x
        _KEPT["rows"] = out
    return _KEPT["rows"]


def row(key):
    return rows().get(key)


def prior(key):
    """Where a document was printed before FRUS printed it (daybook/printed.yaml, the rows of the document's own text): the
    citation, or "" (STYLE 10)."""
    from . import printed
    rs = [r for r in printed.load().get(f"frus:{key}") or [] if r.get("self") and not r.get("check")]
    if not rs:
        return ""
    r = min(rs, key=lambda r: (str(r.get("date") or ""), r["work"]) if r["work"] == "dsb" else (f"{int(r['year']) + 1}-12", ""))
    a, _, b = r["pages"].partition("–")
    if b and int(re.sub(r"\D", "", b) or 0) < int(re.sub(r"\D", "", a) or 0):      # "1310–1212": FRUS's slip
        return ""
    pp = re.sub(r"\b(\d*)(\d\d)–\1(\d\d)\b", r"\1\2–\3", r["pages"])
    if r["work"] == "dsb":
        return f"*Department of State Bulletin*, {day(str(r['date']))}, " + (f"[{pp}]({r['url']})" if r.get("url") else pp)
    return f"*American Foreign Policy: Current Documents, {r['year']}*, at {pp}"


def _key(series, m):
    """The key of the document a match of CITE cites, whether or not it has a row."""
    if m.group("vol"):
        v, d = m.group("vol"), m.group("doc")
        k = f"{v}/{d}"
        return k if k in rows() else f"{v}/{d[1:]}" if d[:1] == "d" and f"{v}/{d[1:]}" in rows() else k
    cid = m.group("card")
    cid = series.works.alias.get(cid, cid)
    s = SERIES.match(cid)
    if not s:
        return None
    return f"{s.group(1)}-{s.group(2)}/" + (f"{m.group('tome')}/" if m.group("tome") else "") + m.group("no")


# ---------------------------------------------------------------- the two forms (STYLE 2)

def day(iso):
    if "/" in (iso or ""):                    # a number that prints the talks of several days: "Mar. 23–Apr. 2, 1960"
        a, b = (day(x) for x in iso.split("/"))
        (ma, ya), (mb, yb) = (x.split(", ") for x in (a, b))
        return f"{a}–{b}" if ya != yb else f"{ma}–{mb.split()[1] if ma.split()[0] == mb.split()[0] else mb}, {yb}"
    m = re.match(r"^(\d{4})(?:-(\d\d))?(?:-(\d\d))?$", iso or "")
    if not m:
        return ""
    y, mo, d = m.groups()
    return y if not mo else f"{MON[int(mo) - 1]} {int(d)}, {y}" if d else f"{MON[int(mo) - 1]} {y}"


def _toks(v):
    """[(full, short, key)] of a field."""
    return [tuple(t.split("|")) for t in (v or "").split("; ") if t.count("|") == 2]


def _and(xs):
    return xs[0] if len(xs) == 1 else f"{xs[0]} and {xs[1]}" if len(xs) == 2 else ", ".join(xs[:-1]) + ", and " + xs[-1]


def _names(v, i=0):
    ts = _toks(v)
    xs = [t[i] for t in ts if t[2] != "+"]
    return (", ".join(xs) + ", and others" if any(t[2] == "+" for t in ts) else _and(xs)) if xs else ""


PLURAL = {"Telegram": "Telegrams", "Circular telegram": "Circular telegrams"}
SENT = re.compile(r"telegram|airgram|letter|message|dispatch|despatch|instruction", re.I)      # what goes "from" a writer; the rest is "by" him
ABBR = {"National Security Action Memorandum": "NSAM", "National Security Study Memorandum": "NSSM", "National Intelligence Estimate": "NIE",
        "Special National Intelligence Estimate": "SNIE"}
TEL = {"Telegram": "tel.", "Circular telegram": "circ. tel."}
NSC = re.compile(r"\bNational Security Council\b")


def _group(body):
    """(how the meeting is said, whose it is) of a body: ("442d meeting of the ", "National Security Council")."""
    m = re.match(r"^((?:\d+(?:st|n?d|rd|th) )?(?:special )?meeting) of (?:the )?(.+)$", body, re.I)
    if m:
        return m.group(1), m.group(2)
    m = re.match(r"^((?:\d+(?:st|n?d|rd|th) )?)(.+?) meeting$", body)
    if m and re.search(r"(?:Council|Committee|Group|Board|Cabinet|Force|Principals|Commission|Team|Chiefs of Staff)$", m.group(2)):
        return (m.group(1) + "meeting").strip(), re.sub(r"^the ", "", m.group(2))
    return None, body


def undated(r):
    d = day(r.get("date"))
    if not r.get("undated"):
        return d
    return f"undated; {d} by the editors" if d else "undated"


def head(r):
    """The first citation as far as the date in parentheses."""
    k, no, by, to = r["kind"], r["no"], _names(r["by"]), _names(r["to"])
    d = undated(r)
    end = f" ({d})" if d else ""
    if no.startswith("nos.") and k in PLURAL:
        k = PLURAL[k]
    if no:
        k += f" {no}" if re.match(r"nos?\. |No\. |[A-Za-z]", no) else f" {'No.' if k in ABBR else 'no.'} {no}"
    if r["parties"]:
        return f"{k}, {_names(r['parties'])}{end}"
    if r["body"]:
        how, who = _group(r["body"])
        base = re.sub(r" of (?:meeting|conference)$", "", k)
        if how is None:
            m = re.match(r"^((?:meeting|conference|briefing|discussion|session) (?:with|between|on|at|among|in|[Nn]o\.) .+)$", who)
            return (f"{base} of {m.group(1)}" if m else f"{k}, {who}") + end
        if how.lower() == "meeting" and "–" not in who:
            return f"{k}, {who}{end}"
        if "–" in who:                       # "Department of State–Joint Chiefs of Staff meeting"
            return f"{base}, {who} {how}{end}"
        return f"{base}, {how} of the {who}{end}"
    if r["title"]:
        return r["title"] + (f" ({r['translation']})" if r.get("translation") else "") + end
    if by:
        k += f" {'from' if to or SENT.search(k) else 'by'} {by}"
        if r["post"]:
            k += f", {r['post']}" + ("," if to else "")
    if to:
        k += ("," if re.search(r"(?:, (?:Jr|Sr)\.|, I{2,3})$", k) else "") + f" to {to}"
    return k + end


def _apart(r):
    """The row with two people of one surname by their full names: "Robert F. Kennedy to John F. Kennedy"."""
    full = {}
    for c in ("by", "to", "parties"):
        for t in _toks(r[c]):
            if t[2] not in ("@", "+"):
                full.setdefault(t[1], set()).add(t[0])
    two = {k for k, v in full.items() if len(v) > 1}
    if not two:
        return r
    return dict(r, **{c: "; ".join("|".join((t[0], t[0] if t[1] in two and t[2] not in ("@", "+") else t[1], t[2])) for t in _toks(r[c])) for c in ("by", "to", "parties")})


def tail(r):
    """The later citation as far as the volume."""
    r = _apart(r)
    k, no, by, to = r["kind"], r["no"], _names(r["by"], 1), _names(r["to"], 1)
    d = undated(r)
    end = f", {d}" if d else ""
    if k in ABBR and no:
        return f"{ABBR[k]} {re.sub('^No. ', '', no)}"
    if r["parties"]:
        ts = [t[1] for t in _toks(r["parties"]) if t[2] != "+"]
        return "–".join(ts) + (" telephone" if "telephone" in k else "") + f" conversation{'s' if k.startswith('Records') else ''}{end}"
    if r["body"]:
        how, who = _group(r["body"])
        w = NSC.sub("NSC", re.sub(r"^the ", "", who))
        w = "NSC Executive Committee" if re.match(r"Executive Committee of the NSC", w) else w
        m = re.match(r"^((?:\S+ )+?\S+?) (?:on|for|of) ", w)
        m = None if m and "," in m.group(1) else m          # "Secretary of State Rusk, Secretary of Defense ..."
        if "–" in w:
            m, w = None, w.replace("Department of State–", "State–")
        w = m.group(1) if how and m and len(m.group(1).split()) > 1 and m.group(1)[0].isupper() else w
        if how is None:
            return re.sub(r" of (?:meeting|conference)$", "", k) + f" of {w}{end}" if re.match("meeting|conference", w) else f"{k}, {w}{end}"
        return f"{w} {k[0].lower() + k[1:]}{end}"
    if r["title"]:
        return r["title"] + end
    if by and to:
        post = f", {TEL.get(k, k.lower())} {re.sub('^nos?[.] ', '', no)}" if no and (r["by"].endswith("|@") or r["to"].endswith("|@")) and re.search("gram|instruction", k) else ""
        return f"{by} to {to}{post}{end}"
    if by:
        return f"{by} {k[0].lower() + k[1:]}{end}"
    if no and re.search("gram", k):
        k = (PLURAL.get(k, k) if no.startswith("nos.") else k) + f" {'no. ' if no[:1].isdigit() else ''}{no}"
    return k + (f" to {to}" if to else "") + end


# ---------------------------------------------------------------- the archives (STYLE 7)

def archives():
    if "arch" not in _KEPT:
        import yaml
        with open(ARCHIVES, encoding="utf-8") as f:
            d = yaml.safe_load(f)
        forms = []
        for k, a in d["archives"].items():
            for x in [a["name"], *(a.get("forms") or []), *([a["abbr"]] if a.get("abbr") else [])]:
                forms.append((x, k))
        _KEPT["arch"] = (d["archives"], d.get("collections") or {}, sorted(forms, key=lambda x: -len(x[0])))
    return _KEPT["arch"]


def filed(text, house=None):
    """A file with its archive, and its collection or record group, as marks (STYLE 7). house: the archive of a series that
    names it once for all its documents."""
    arch, coll, forms = archives()
    t = re.sub(r"\s+", " ", (text or "").replace("ʼ", "’").strip(" .,;"))
    if not t:
        return ""
    who = None
    for x, k in forms:
        if t.startswith(x) and not re.match(r"\w", t[len(x):len(x) + 1]) and not (arch[k].get("not") and re.search(arch[k]["not"], t)):
            who, t = k, A0 + k + A1 + t[len(x):]
            break
        if t.endswith(", " + x) and not (arch[k].get("not") and re.search(arch[k]["not"], t)):      # "box 7, LBJ Library"
            who, t = k, f"{A0}{k}{A1}, {t[:-len(x) - 2]}"
            break
    if who is None and house:
        who, t = house, f"{A0}{house}{A1}, {t}"
    for k, c in coll.items():
        of = c.get("of")
        if of and who not in (of if isinstance(of, list) else [of]):
            continue
        if c.get("pattern"):
            t = re.sub(r"\b(?:" + c["pattern"] + "|" + re.escape(c["abbr"]) + r" (\d+))\b", lambda m: f"{A0}{k}:{next(g for g in m.groups() if g)}{A1}", t)
        else:
            t = re.sub(r"(?<=, )(?:" + re.escape(c["name"]) + "|" + re.escape(c["abbr"]) + r")\b(?!s)", A0 + k + A1, t, count=1)
    return t


def named(series, e, text, done):
    """The text with its marks turned to words: in full where the archive is first on the page here (STYLE 7). done: the
    archives the entry has printed already."""
    if A0 not in (text or ""):
        return text
    from . import firsts
    arch, coll, _ = archives()
    first = firsts.table(series, "_first_archives")

    def sub(m):
        k, _, n = m.group(1).partition(":")
        a = arch.get(k) or coll.get(k)
        n = f" {n}" if n else ""
        new = (e["id"], m.group(1)) in first and m.group(1) not in done
        done.add(m.group(1))
        ab, en = a.get("abbr"), a.get("en")
        if not new:
            return (ab or a["name"]) + n
        return a["name"] + n + (f" [{ab}{n}]" if ab else "") + (f" [{en}]" if en else "")
    return ARCH.sub(sub, text)


def one_stop(h):
    """"See Aug.." and "Names: ..., Jr..": one full stop, where an abbreviation (in a link or a tooltip, perhaps) ends the
    sentence."""
    return re.sub(r"(?<=[A-Za-z])\.((?:</\w+>)*)\.(?![.\w])", r".\1", h)


def plain(text):
    """The text with its marks as abbreviations, for a caller that prints no page."""
    arch, coll, _ = archives()
    return ARCH.sub(lambda m: (lambda k, n: ((arch.get(k) or coll.get(k)).get("abbr") or (arch.get(k) or coll.get(k))["name"]) + (f" {n}" if n else ""))(
        *m.group(1).partition(":")[::2]), text or "")


GAP = {"extract": "an extract in", "summary": "a summary in", "heading": "the text withheld in"}


def source(r):
    """(the file with its marks, "" where the volume prints the whole or what is wanting: "words withheld in")."""
    f = r.get("file")
    if not f or not f["file"]:
        return "", ""
    text = filed(f["file"], "paaa" if r["key"].startswith("aapd") else None)
    if f["printed"] in ("whole", "printed"):
        return text, ""
    gap = GAP.get(f["printed"]) or (re.sub(r";", ",", f["gap"].replace("no text printed", "the text withheld")) or "words withheld") + " in"
    return text, gap


# ---------------------------------------------------------------- the citations of a note (STYLE 3 to 6)

def _head(text, start):
    """What a citation at `start` replaces before it, or None where it opens no citation (STYLE 3)."""
    before = text[:start]
    if OPENS.search(before) or not before:
        return ""
    m, tail = None, before[-300:]
    at = TYPED.search(tail)
    while at:                       # the nearest head: "(n.1: memorandum in Lot 66 D 149). Memorandum from A to B, " has two
        m, at = at, TYPED.search(tail, at.start() + 1)
    h = m.group("head") if m else ")"
    return h if h.count(")") <= h.count("(") and not OTHER.search(h) else None      # "... not printed) and": the end of a parenthesis


def found(series, text):
    """The documents a note cites as documents: [(match, key, the typed head it replaces, the volume's label)]."""
    out, vols, last = [], {}, None
    for m in CITE.finditer(text or ""):
        key = _key(series, m)
        lab = m.group("lab")
        if m.group("vol"):
            full = re.match(r"^(?P<v>.*\bFRUS .*?,(?: [^,]*,)*? )docs?\. ", lab or "")
            if full:
                vols[m.group("vol")] = full.group("v")
            own = full is not None
        else:
            own = True
        after = text[m.end():]
        if not key or key not in rows() or re.search(r"\bnn?\.\s?\d|note", lab or "") or rows()[key]["kind"] == "Editorial note" or EDITORS.match(after) and not re.match(r"^ and ", after) or re.search(r"\bn\.", m.group("pin") or ""):
            last = m if own else None
            continue
        if own:
            h = _head(text, m.start())
            if h is None:
                last = None
                continue
            out.append((m, key, h, None))
            last = m
        elif last is not None and m.group("vol") in vols:               # STYLE 5
            gap = text[last.end():m.start()]
            gap = re.sub(r"^\s*\((?:[^()]|\([^()]*\))*\)", "", gap)
            n = re.sub(r"^docs?\. ", "", lab)
            if CONT.fullmatch(gap) and re.fullmatch(r"[\w–-]+", n) and gap.strip(" ") not in ("–", "-", "to"):
                out.append((m, key, "", vols[m.group("vol")] + "doc. " + n))
                last = m
    return out


def cited(series, e, text, done):
    """The note as the page shows it (STYLE 3). done: the documents the entry has cited already, added to."""
    if not text or "[" not in text:
        return text
    from . import firsts
    first = firsts.table(series, "_first_docs")
    out, pos = [], 0
    for m, key, typed, lab in found(series, text):
        r = row(key)
        new = (e["id"], key) in first and key not in done
        done.add(key)
        words = head(r) if new else tail(r)
        between = text[pos:m.start() - len(typed)]
        if lab is not None:                      # STYLE 5: a citation of its own
            between = re.sub(r"(?:,|;| and|,? and) ?(?:docs?\. )?$", "; ", between)
            vol = f"[{lab}]({m.group('url')}){m.group('pin') or ''}"
        else:
            vol = re.sub(r"(?<=, )docs\. (?=\S+\]\()", "doc. ", m.group(0))
        first_in = prior(key) if new else ""
        out += [between, words, ", ", f"{first_in}, *reprinted in* " if first_in else "", vol]
        if new:
            f, gap = source(r)
            if f and not gap:
                out.append(f" (from {f})")
        pos = m.end()
    return _said("".join(out) + text[pos:])


def _said(text):
    """An editorial note says that it is one (STYLE 4)."""
    def sub(m):
        k = f"{m.group('vol')}/{m.group('doc')}" if m.group("vol") else None
        after = text[m.end():]
        if not k or (rows().get(k) or {}).get("kind") != "Editorial note" or re.search(r"\bn\.", m.group("pin") or "") or EDITORS.match(after):
            return m.group(0)
        p = re.match(r" \((?:[^()]|\([^()]*\))*\)", after)
        if p and re.search(r"editorial note|editors", p.group(0), re.I) or re.match(r",? (?:and|the|has|gives|says|,|editorial|an ed)", after) or not OPENS.search(text[:m.start()]) and m.start():
            return m.group(0)
        return m.group(0) + (EDN if p else " (editorial note)")
    t = CITE.sub(sub, text)
    return t.replace(EDN + " (", " (editorial note; ")


def originals(series, e):
    """The "To check:" items of the entry's documents printed in part (STYLE 6): [text], once each."""
    n = e.get("n") or ""
    out, seen = [], set()
    for m, key, _, lab in found(series, n):
        if key in seen:
            continue
        seen.add(key)
        f, gap = source(row(key))
        if gap and not _held(n, row(key)["file"]["file"]):
            vol = lab or (re.sub(r", docs\. ", ", doc. ", m.group("lab")) if m.group("vol") else re.sub(r"\|[^\]]*", "", m.group(0)))
            if m.group("vol"):
                vol = f"[{vol}]({m.group('url')})"
            out.append(f"the original, {f} ({gap} {vol})")
    return out


def _held(note, file):
    """Whether the note's own "To check:" names the file already."""
    last = file.split(", ")[-1]
    i = note.find("To check:")
    return i >= 0 and len(last) > 5 and last in note[i:]


def held(series, e):
    """The documents an entry cites (firsts.py, STYLE 1)."""
    return [k for _, k, _, _ in found(series, e.get("n") or "")]


def held_archives(series, e):
    out = []
    for k in held(series, e):
        out += ARCH.findall(source(row(k))[0])
    from . import footnotes
    if "src" in e:
        for _, t in footnotes.unread(series, e)[0]:
            out += ARCH.findall(t)
    return out


# ---------------------------------------------------------------- the order, and id. (STYLE 8)

def dated(series, item):
    """(the day a cited document sorts by, its series, its place in it), or None: the item is no document's citation."""
    f = found(series, item)
    if not f or f[0][0].start() - len(f[0][2]):
        return None
    r = row(f[0][1])
    if not r["date"]:
        return None
    k = f[0][1]
    return r["date"], re.match(r"[a-z]+", k).group(0), tuple(int(x) for x in re.findall(r"\d+", k))


# ---------------------------------------------------------------- a record nobody here has read (STYLE 9)

FIELDS = ("doc", "no", "by", "to", "parties", "body", "title", "translation", "undated", "post")


def person(series, tag):
    """"name:rusk-dean" as "Dean Rusk|Rusk|rusk-dean"; other words, an office's or a name's, as they are."""
    if not str(tag).startswith("name:"):
        t = str(tag)
        return f"{t}|{re.sub('^the ', '', t)}|@" if re.match(r"the ", t) else f"{t}|{t.split()[-1]}|"
    from . import lives, nametip
    k = tag[5:]
    if "people" not in _KEPT:
        _KEPT["people"] = {lives.key_of(p["name"]): p for p in lives.everyone(series)}
    p = _KEPT["people"].get(k)
    full = nametip.full(series, k) or (lives.natural(p["name"]) if p else k)
    return f"{full}|{p['name'].split(',')[0] if p else full.split()[-1]}|{k}"


def witness(series, w):
    """The row of a register's record: its own fields, else what the script read in its words (sources/witnesses/parts.tsv);
    None: it is not in fields, and its `what` is printed."""
    if any(w.get(k) for k in FIELDS):
        from .store import as_list
        r = {k: str(w.get(k) or "") for k in ("no", "body", "title", "translation", "post")}
        for k in ("by", "to", "parties"):
            r[k] = "; ".join(person(series, x) for x in as_list(w.get(k) or []))
        k = w.get("doc") or str(w.get("kind") or "")
        return dict(r, kind=k[:1].upper() + k[1:], undated="1" if w.get("undated") else "", date=str(w.get("date") or ""), file="")
    if "parts" not in _KEPT:
        p = os.path.join(ROOT, "sources", "witnesses", "parts.tsv")
        with open(p, encoding="utf-8", newline="") as f:
            _KEPT["parts"] = {r["id"]: r for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)}
    r = _KEPT["parts"].get(w.get("id"))
    return r if r and r["date"][:4] == str(w.get("date") or r["date"])[:4] else None


def unread(series, w, where):
    """(the record's citation, its file), in the template's form where the row is in fields; the words as given: None."""
    r = witness(series, w)
    if r is None:
        return None, filed(where)
    if r["file"] and r["file"].lower()[:12] not in (where or "").lower():
        where = r["file"] if not where or len(where) < len(r["file"]) else where
    return head(r), filed(where)


def apart(cid, pin, before):
    """Whether two cites of one card are of two documents of a series, which "id." would run together."""
    if not SERIES.match(str(cid or "")):
        return False
    a, b = (re.match(r"^(?:(I{1,3}), )?(no\. \d+)?", p or "").groups() for p in (pin, before))
    return a != b


def lacks(r):
    """What the template needs that the row has not: "a kind", "a writer or body", "a date"."""
    out = [] if r["kind"] or r["title"] else ["a kind"]
    if not any(r[c] for c in ("by", "parties", "body", "title")) and r["kind"] not in ABBR and not r["kind"].startswith("Memorandum for the "):
        out.append("a writer or body")
    return out + ([] if r["date"] or r["undated"] else ["a date"])


def lacking(series, e):
    """[(key, what its row lacks)] of the documents an entry cites (check.py)."""
    return [(k, x) for k in dict.fromkeys(held(series, e)) if (x := lacks(row(k)))]


def main(argv):
    if not argv:
        print("./bib document KEY...   (frus1961-63v14/d82, aapd-1962/2, ddf-1960/I/4)")
        return 1
    for k in argv:
        r = row(k)
        if not r:
            print(f"{k}: no row (an editorial note, or a heading the script could not read)")
            continue
        f, gap = source(r)
        print("\n".join(f"  {c}: {r[c]}" for c in r if c != "file" and r[c]))
        print("First:  " + head(r) + ", " + (f"{prior(k)}, *reprinted in* " if prior(k) else "") + "..." + (f" (from {plain(f)})" if f and not gap else ""))
        print("Later:  " + tail(r) + ", ..." + (f"\nTo check: the original, {plain(f)} ({gap} ...)" if gap else ""))
    return 0
