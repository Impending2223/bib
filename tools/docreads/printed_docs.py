"""The documents the documentary series print, one row each: number, day, sender, recipient, kind, place, page (the
owner's request of Dec. 29, 2026, through the rules session: "For the documents the volumes print, build the data only").
Data alone: no page prints from it and no citation is changed by it until the owner settles the form.

    python3 -I tools/docreads/printed_docs.py [--show N]      writes sources/printed-docs/{aapd,ddf,frus}.tsv

The columns: volume, number, date, page (printed), kind, from, to, place, message (its number), heading (the series' own
words, as far as they were told from the abstract), sure ("" or what the script could not read: "from", "to", "place").

STYLE
1. AAPD and DDF from their lists of documents (notes/aapd-reading/YEAR.tsv, notes/ddf-reading/YEAR-PART.tsv), made from
   the volumes' text layers: a letter misread there is misread here. FRUS from the daybook's titles (daybook/).
2. AAPD: a heading runs on into its abstract with no stop. It ends where the sender's or author's surname is said again
   ("Aufzeichnung des Ministerialdirektors Jansen | Jansen befaßt sich"), after "an das Auswärtige Amt", or, for a
   talk, before the first word that opens a sentence after the last name. Headings set in spaced letters are closed up.
3. DDF: "M. DEJEAN, AMBASSADEUR DE FRANCE À MOSCOU, À M. COUVE DE MURVILLE, ... T. nos 12 à 21. ... Moscou, 2 janvier
   1960": the parties before the letters of the kind (T., D., L., N., A.M., C.R., P.V.), the place before the day.
4. FRUS: "Telegram From the Embassy in X to the Department of State", the place from the post named. A memorandum of
   conversation has no sender or recipient; its drafter is `from` where the daybook gives one.
5. Run it again when a list or the daybook grows; it writes the files whole. Nothing there is typed by hand.
"""
import collections
import csv
import difflib
import glob
import io
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, ROOT)
from tools.bib import daybook, store, witnesses  # noqa: E402

COLS = ["volume", "number", "date", "page", "kind", "from", "to", "place", "message", "heading", "sure"]
UP = "A-ZÀ-ÖØ-ÞŒ"
DE_KINDS = [("Aufzeichnung", "memorandum"), ("Vermerk", "memorandum"), ("Gespräch", "talk"), ("Telefongespräch", "talk"),
            ("Deutsch-", "talk"), ("Drahterlaß", "telegram"), ("Runderlaß", "circular"), ("Drahtbericht", "telegram"), ("Hauserlaß", "circular"),
            ("Kabinettvorlage", "memorandum"),
            ("Ministerbesprechung", "meeting"), ("Regierungsgespräch", "talk"), ("Konferenz", "meeting"),
            ("Sitzung", "meeting"), ("Besprechung", "meeting")]
FR_KINDS = {"T": "telegram", "D": "dispatch", "L": "letter", "N": "note", "A.M": "aide-mémoire", "C.R": "record",
            "P.V": "minutes"}
MOIS = "janvier|février|mars|avril|mai|juin|juillet|août|septembre|octobre|novembre|décembre"
# "Botschafter Grewe, Washington,": a post after the sender's name, "z. Z." ("at present at") dropped
POST = re.compile(r"^(?P<who>.+?), (?:[zζ]\. ?Z\. )?(?P<place>[" + UP + r"][^,]*?)(?: \(.*\))?$")


# the words that open an abstract's first sentence, after a surname or a place
OPENER = re.compile(r"(?<=[a-zäöüß)]) (?:Im|In|Die|Der|Das|Den|Dem|Es|Er|Beide|Themen|Gegenstand|Erörtert|Dargelegt|Zur|Zum|Zu|Nach|"
                    r"Bei|Auf|Thema|An|Am|Neben|Behandelt|Vor|Für|Ein|Eine|Einen|Mit|Unter|Angesichts|Aus|Als|Da|Durch|Gegenüber|"
                    r"Hinsichtlich|Infolge|Über|Ausgehend|Anläßlich|Wegen|Um|Hintergrund|Während|Von|Laut|Trotz|Seit)(?= |$)")


def close_up(t):
    """"A u f z e i c h n u n g des A u s w ä r t i g e n" -> "Aufzeichnung des Auswärtigen"."""
    def run(m):
        s = re.sub(r"(?<=[a-zäöüß.])(?=[A-ZÄÖÜ])", " ", m[0].replace(" ", ""))
        s = re.sub(r"\bI\. ?Klasse", " I. Klasse", s)
        return re.sub(r"\b(an|mit)(den|dem|das|die)(?=[a-zäöü]|\b)", r"\1 \2 ", s).replace("  ", " ").strip()
    t = re.sub(r"(?<!\S)(?:[^\W\d_][.,]? ){2,}[^\W\d_](?!\w)", run, t)
    t = re.sub(r"(?<=[a-zäöüß]) ?- (?=[a-zäöüß])", "", t)                 # "Bundes - minister", a line's break
    t = re.sub(r"\ba n (?=das |die |den |[A-Z])", "an ", t)                # one word of the heading set in spaced letters
    t = re.sub(r"(?<=[a-zäöüß])- (?=[A-Z][a-zäöüß]+\b(?! und))", "-", t)
    t = re.sub(r"mit ?(dem|der) ?(?=[a-zäöü]+(?:en|em) )", r"mit \1 ", t)
    t = re.sub(r"(?<=[a-zäöüß]{3})mit(?= (?:Präsident|Minister|dem|der|den|Staats|General))", " mit", t)
    t = re.sub(r"\s+(?=,)", "", t)
    t = re.sub(r"\b(Aufzeichnung|Gespräch|Vermerk|Drahterlaß|Runderlaß)(des|der|von)\b", r"\1 \2", t)
    t = re.sub(r"(?<=[a-zäöüß])an (die Botschaft|das Auswärtige|Botschafter|Bundes|Staatssekr|Ministerial)", r" an \1", t)
    t = re.sub(r"(?<=[a-zäöüß])(mit)(dem|der|den)\b", r" \1 \2", t)
    return re.sub(r"\s+", " ", t).strip()


def aapd(h):
    """(heading, kind, from, to, place, sure)"""
    t = close_up(h)
    words = t.split(" ")
    end, seen = None, []
    for i, w in enumerate(words[:60]):
        b = w.strip(",.()")
        nxt = words[i + 1] if i + 1 < len(words) else ""
        if i and w == b and (b in seen or len(b) > 5 and seen and difflib.SequenceMatcher(None, b, seen[-1]).ratio() >= .8) and re.match(r"[a-zäöü]", nxt) and nxt not in ("und", "an", "in", "mit"):
            end = i
            break
        if len(b) > 2 and re.match(rf"[{UP}][^\W\d_]", b):
            seen.append(b)
    m = re.search(r"\ban das Auswärtige Amt\b", t)
    if m and (end is None or m.end() < len(" ".join(words[:end]))):
        head = t[:m.end()]
    elif end:
        head = " ".join(words[:end])
    else:
        head = t[:110]
    m = OPENER.search(head, 20)             # the abstract opens with another word than the surname
    head = (head[:m.start()] if m else head).rstrip(" ,.")
    kind = next((k for w, k in DE_KINDS if head.startswith(w)), None)
    kind = kind or ("talk" if re.match(r"Deutsch\w+ (?:Regierungs|Konsult|Botschafter)", head) else
                    "memorandum" if head.startswith("Memorandum") else None)
    frm = to = place = ""
    m = re.match(r"(.+?),? an (?:das |die |den |Se\. |Seine )?(.+)$", head)
    if kind in (None, "telegram", "circular") and m:
        frm, to = m[1], m[2]
        kind = kind or "message"
    elif kind in ("memorandum", "telegram", "circular"):
        frm = re.sub(r"^\w+ (?:des|der|von|vom) ", "", head)
        frm = "" if frm == head else frm
    elif kind == "talk":
        m = re.match(r"\S+(?:gespräch|Gespräch)?\s*(?:des|der|von|zwischen) (.+?) mit (?:dem |der |den )?(.+)$", head)
        if m:
            frm, to = m[1], m[2]
            p = re.search(rf" in (?:der )?([{UP}][\w -]+)$", to)
            if p:
                place, to = p[1], to[:p.start()]
    m = POST.match(frm.strip(", "))
    if m and kind != "talk" and not m["place"].startswith("Bundes"):
        frm, place = m["who"], m["place"]
    frm = re.sub(r"^(?:Drahterlaß|Runderlaß|Drahtbericht|Hauserlaß) (?:des|der|von) ", "", frm)
    sure = [n for n, v in (("kind", kind), ("from", frm or kind == "meeting" or head.startswith("Deutsch")),
                           ("heading", len(head) < (170 if kind == "talk" else 105)),            # run on into the abstract
                           ("to", to or kind in ("memorandum", "meeting", "circular", "telegram") or
                            head.startswith("Deutsch"))) if not v]
    return head, kind or "", frm.strip(" ,"), to.strip(" ,"), place, " ".join(sure)


def title_case(s):
    """The DDF's capitals in the ordinary way: "M. COUVE DE MURVILLE" -> "M. Couve de Murville"."""
    low = {"de", "du", "des", "la", "le", "les", "à", "au", "aux", "en", "et", "l", "d", "pour", "auprès", "sur"}
    out = []
    for w in s.split(" "):
        w = w.strip()
        k = w.lower()
        if k in low:
            out.append(k)
            continue
        out.append(re.sub(r"[^\W\d_]+", lambda m: m[0] if len(m[0]) == 1 and not re.match(r"[LD]’", w) else
                          m[0].capitalize(), w) if w.isupper() or len(w) > 3 and w[1:].isupper() else w)
    return re.sub(r"\b([LD])’", lambda m: m[1].lower() + "’", " ".join(out)).strip()


def message(t):
    """The messages' numbers alone; a note's mark run into the last ("nos 97 à 1001" of "100(1)") taken off."""
    m = re.match(r"n[o°]s? ?\d[\d ]*(?:/[\w.-]+)?(?:(?: ?(?:à|-|,|;|et) ?)\d[\d ]*)*", t)
    t = re.sub(r"^(n[o°]s?) ?", r"\1 ", m[0].strip()) if m else ""

    def end(x):
        a, b = int(x[1].replace(" ", "")), int(x[2].replace(" ", ""))
        return f"{x[1]} à {x[2].strip()[:-1]}" if b - a > 60 and 0 <= b // 10 - a < 60 else x[0]
    return re.sub(r"(\d[\d ]*?) à (\d[\d ]*)", end, t).strip()


def ddf(h):
    t = re.sub(r"\s+", " ", re.sub(r"^\d+ (?=\D)", "", h)).strip()
    t = re.sub(r"\s*\( ?[\dl] ?\)|[®^]", "", t)
    t = re.sub(r"\bT\.? n(?:os|[ÜüU]S|OS) ?(?=\d)", "T. nos ", t)
    # not the T of "O.T.A.N." or "G.A.T.T."
    k = re.search(r"(?:(?<=[.)’\s])(?<![A-Z]\.)|^)(A\. ?M|C\. ?R|P\. ?V|[TDLN])\. ?(?![A-Z]\.)(?=n[o°]|\(|[" + UP + r"]|chiffr|en clair|circ)", t[8:])
    k = k if k and k.start() < 420 else None
    head = t[:8 + k.start()].strip(" .") if k else t[:160]
    kind = FR_KINDS.get(k[1].replace(" ", ""), "") if k else ""
    if not kind:
        kind = "note" if head.startswith("NOTE") else "record" if head.startswith(("COMPTE", "ENTRETIEN", "RÉUNION", "PROCÈS")) else ""
    after = t[8 + k.end():] if k else t
    msg = re.match(rf"\s*(n[o°]s? ?\d(?:(?![;,.] ?[{UP}][a-zé]| [{UP}][a-zé]+, \d)[^.])" + "{0,120})", after)
    d = re.search(rf"(?:^|[.;)] |(?<=[a-z]) |(?<=[A-Z]{{2}}) )([{UP}][\w’' -]{{2,40}}?),? (?:le )?(\d{{1,2}}(?:er)?) ?({MOIS}) (\d{{4}})", after)
    place = d[1] if d else ""
    if re.search(r"[A-ZÀ-Þ]{3}|  ", place):     # a heading's capitals run into the place: its last words in small letters
        x = re.search(rf"((?:[{UP}][a-zà-ÿ’-]+ ?)+)$", place)
        place = x[1] if x else ""
    frm = to = ""
    if not place:                           # the day's line unread: the post of the sender's title, Paris for the minister
        x = None if re.match(r"(?:M\. COUVE|LE MINIST)", head) else re.search(rf"(?:FRANCE|G[ÉE]N[ÉE]RAL) À ([{UP}’' -]+?)(?=,|$| \()", re.split(r", (?:À|à) M", head)[0])
        place = title_case(x[1]) if x else "Paris" if re.match(r"(?:M\. COUVE|LE MINIST|NOTE)", head) else ""
    m = re.match(r"(.+?),? (?:À|A|à|a|AU|AUX|À LA|à la) (?=(?:MM?\.|MINIST|REPR|G[ÉE]N|PR[ÉE]S|AMBASS|S\.|SA |CHARG|L’|LORD|SIR|D[ÉE]L))(.+)$", head)
    # "AMBASSADEUR DE FRANCE À MOSCOU, À M. COUVE": the recipient follows the last such À after a comma, where one is
    n = re.match(r"(.+), (?:À|A|à|a|AU|AUX|À LA|à la) ((?:MM?\.|REPR|MINIST|G[ÉE]N|PR[ÉE]S|AMBASS|S\.|CHARG|SECR|D[ÉE]L).+)$", head)
    m = None if kind in ("record", "note", "minutes") else n or m
    if m:
        frm, to = m[1], m[2]
    elif re.match(r"NOTE (?:DE|DU|DES|D’|POUR)", head):
        x = re.match(r"NOTE DE (M\. [\w’-]+(?: [A-ZÀ-Þ]{2,})*)", head) or re.match(r"NOTE (?:DE LA|DE L’|DU|DES|DE|D’)\s?([" + UP + r"’' ,-]+)", head)
        frm = re.sub(r"[ ,-]+[A-ZÀ-ÖØ-Þ]$|[ ,-]+$", "", x[1].strip()) if x else ""      # "ORIENTALE P" of "Présentation"
        y = re.match(r"NOTE POUR (?:LE |LA |L’)?([" + UP + r"’' ,-]+)", head)
        to = y[1] if y else ""
    sure = [a for a, v in (("kind", kind), ("from", frm or kind in ("record", "minutes")),
                           ("to", to or kind in ("note", "record", "minutes", "aide-mémoire")), ("place", place or kind in ("record", "minutes"))) if not v]
    return title_case(head), kind, title_case(frm), title_case(to), place.strip(), message(msg[1]) if msg else "", " ".join(sure)


FRUS = re.compile(r"^(?P<kind>.+?) (?:From|from) (?P<frm>.+?)(?: (?:to|To) (?P<to>.+))?$")


def frus(title, author):
    t = re.sub(r"\s+", " ", title or "").strip()
    m = FRUS.match(t)
    if m and m["to"] and re.search(r"(?:Mission|Representative|Delegation|Delegate|Adviser|Assistant|Liaison)$", m["frm"]) and \
            " to " in m["to"]:              # "the Mission to the United Nations to the Department of State"
        x, y = m["to"].split(" to ", 1)
        m = {"frm": f"{m['frm']} to {x}", "to": y}
    low = t.lower()
    kind = "telegram" if low.startswith(("telegram", "circular tel", "airgram")) else \
        "talk" if "conversation" in low else "letter" if low.startswith("letter") else \
        "note" if low.startswith(("editorial note", "editor")) else "minutes" if re.match(r"minutes|notes|summary|memorandum "
                                                                                     r"of (?:discussion|meeting)", low) else \
        "memorandum" if "memorandum" in low or low.startswith("paper") else ""
    kind = "editorial note" if low.startswith("editorial note") else kind
    frm, to = (m["frm"] or "", m["to"] or "") if m and kind != "talk" else ("", "")
    p = re.search(r"\b(?:Embassy|Legation|Consulate(?: General)?|Mission|Interests Section)\b.*? (?:in|at|to) (?:the )?(.+)$", frm)
    if not frm and author:
        frm = author
    sure = [n for n, v in (("kind", kind), ("from", frm or kind in ("editorial note", "minutes", "talk")),
                           ("to", to or kind not in ("telegram", "letter"))) if not v]
    return t, kind, frm, to, (p[1] if p else ""), " ".join(sure)


def write(name, rows):
    f = io.StringIO()
    w = csv.writer(f, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, quotechar=None, escapechar="\\")
    w.writerow(COLS)
    w.writerows([[re.sub(r"[\t\n]", " ", str(x or "")) for x in r] for r in rows])
    os.makedirs(os.path.join(ROOT, "sources", "printed-docs"), exist_ok=True)
    store.atomic_write(os.path.join(ROOT, "sources", "printed-docs", name + ".tsv"), f.getvalue())
    bad = collections.Counter(x for r in rows for x in r[-1].split())
    print(f"{name}: {len(rows)} documents; not read: {dict(bad)}")


def lists(folder, pattern):
    for p in sorted(glob.glob(os.path.join(ROOT, "notes", folder, "*.tsv"))):
        m = re.fullmatch(pattern, os.path.basename(p)[:-4])
        if m:
            L = open(p, encoding="utf-8").read().rstrip("\n").split("\n")
            for ln in L[1:]:
                r = ln.split("\t") + [""] * 9
                yield m, r


def main():
    a, out = sys.argv[1:], {}
    rows = []
    for m, r in lists("aapd-reading", r"\d{4}"):
        head, kind, frm, to, place, sure = aapd(r[8] or r[7])
        rows.append(["AAPD " + m[0], r[0], r[1], r[2], kind, frm, to, place, "", head, sure])
    out["aapd"] = rows
    rows = []
    for m, r in lists("ddf-reading", r"(\d{4})-([12])"):
        head, kind, frm, to, place, msg, sure = ddf(r[7] or r[8])
        rows.append([f"DDF {m[1]}, {'I' * int(m[2])}", r[0], r[1], r[2], kind, frm, to, place, msg, head, sure])
    out["ddf"] = rows
    rows = []
    for d in daybook.load()[0]:
        k = witnesses.frus_key_of_url(d.get("url") or "") if d.get("src") == "frus" else None
        if k:
            head, kind, frm, to, place, sure = frus(d.get("title"), d.get("author"))
            vol = re.search(r"frus([^/]+)/", d["url"])
            rows.append([vol[1] if vol else "", k[3], d.get("date"), "", kind, frm, to, place, "", head, sure])
    out["frus"] = sorted(rows, key=lambda r: (r[0], int(r[1]) if r[1].isdigit() else 0))
    for n, rs in out.items():
        write(n, rs)
        if "--show" in a:
            k = int(a[a.index("--show") + 1])
            for r in rs[:: max(1, len(rs) // k)]:
                print("  ", " | ".join(str(x)[:90] for x in r))


if __name__ == "__main__":
    main()
