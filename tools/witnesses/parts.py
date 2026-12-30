"""The parts of the register's records that nobody here has read, for the template (notes/guide/documents.md, "Named only in a
note"; "The row").

    python3 -I tools/witnesses/parts.py [--show N] [--report]     writes sources/witnesses/parts.tsv

One row a witness whose `what` says plainly who wrote to whom, or which telegram it is, and when: id, the columns of
sources/printed-docs/rows.tsv (tools/docreads/doc_rows.py), and file, what the words say of the file. tools/bib/footnotes.py prints its "To check:" item from it. A
reader who writes a new witness gives the parts in its own row instead (tools/bib/witnesses.py, PARTS), which stand before the
script's.

STYLE
1. Only a `what` that is wholly understood: "A to B, May 1, 1964", "Saigon telegram 1374, Jan. 23, 1964", "Telegram 164 from
   Kabul, Sept. 9, 1961", "Memorandum of conversation, A and B, Nov. 30, 1960", with a kind's word before or after, and after
   the date nothing but the file (which `where` gives) or its subject ("on the Africa talks"), which the template does not print. A
   remark, a quotation, a second document: no row, and the `what` is printed as it stands. Nothing is guessed.
2. The date in the words must be the row's.
3. A person: the row's `agent`, where the surname is his; else, by the entries whose claims rest on the record, the one tagged
   person of the surname; else the name as written. Presidents' initials are theirs. A bare "Johnson" or "Kennedy" of a file in
   his library, while he was President, is he; a bare surname that the volumes' documents give, sixty times or more, to one man
   alone (rows.tsv: "Rusk", "McNamara"), and "Nixon", is that man's.
4. A telegram's post is the city the words give ("from Kabul"), with no embassy added: which country's it was is not said.
"""
import argparse
import collections
import csv
import os
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "tools"))
sys.path.insert(0, os.path.join(ROOT, "tools", "docreads"))
import doc_rows  # noqa: E402

from bib import documents  # noqa: E402

OUT = os.path.join(ROOT, "sources", "witnesses", "parts.tsv")
KNOWN = {x for x, _ in documents.archives()[2]}
COLS = ("id", "kind", "no", "by", "to", "parties", "body", "title", "date", "undated", "post", "file")
M = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}
MON = r"(?:Jan(?:uary|\.)?|Feb(?:ruary|\.)?|Mar(?:ch|\.)?|Apr(?:il|\.)?|May|June?|July?|Aug(?:ust|\.)?|Sept?(?:ember|\.)?|Oct(?:ober|\.)?|Nov(?:ember|\.)?|Dec(?:ember|\.)?)"
DATE = rf"(?P<date>{MON} \d{{1,2}}, ?\d{{4}}|\d{{1,2}} {MON},? (?:\d{{4}}|\d\d)|\d{{1,2}}/\d{{1,2}}/(?:19)?\d\d|{MON} \d{{4}})"
W = r"(?:[A-ZÀ-ÞĐ][\w’'.-]*|de|van|von|der|la|du|bin|al-\w+)"
N = rf"(?:(?:(?:President|Secretary|Senator|Governor|General|Gen\.|Ambassador|Dr\.|Mr\.|Mrs\.|Sen\.|Col\.|Adm\.|Judge|Rep\.) )?{W}(?: {W}){{0,3}}(?:,? (?:Jr|Sr)\.)?)"
K = (r"(?:[Mm]emorandum|[Mm]emo|[Ll]etter|[Tt]elegram|[Cc]able|[Aa]ction memorandum|[Ii]nformation memorandum|[Mm]essage|[Hh]andwritten note|[Nn]ote|[Aa]irgram|[Dd]ispatch|[Dd]espatch)")
G = r"(?P<k>[Tt]elegram|[Tt]el\.|[Cc]able|[Cc]able no\.|[Aa]irgram|[Dd]ispatch|[Dd]espatch|[Cc]irc(?:ular|\.) (?:telegram|tel\.)|[Mm]sg|[Dd]eptel|[Ee]mbtel)"
NO = r"(?P<no>(?:[A-Z][A-Za-z]{2,7} )?(?:[A-Z]{1,3}-)?\d{1,6}(?:/[A-Z\d]{1,5})?)"
C = r"(?:[A-ZÀ-Þ][\w’'.-]+(?: (?:[A-ZÀ-Þ][\w’'-]+|de|la|es|au)){0,3})"
END = r"(?:,? (?:\d{1,2}(?:[:.]\d\d)? ?[ap]\.?m\.?|Secret|Confidential|Top Secret))?(?:[,;] (?P<file>(?:box|folder|fldr|vol\.|NSF|WHCF|CF|RG|Lot|[A-Z]{2,}|[\w.’' ]*(?:Papers|Files?|Library|Archives?|Collection|Records|Box|File)\b).*))?\.?$"
SUBJ = r"(?:,? (?:on|about|reporting|proposing|asking|concerning|re) [^;\"“]{4,160})?(?: \((?:not reproduced|not printed|handwritten)\))?"
END = SUBJ + END
DE = r"(?:Drahtbericht|Drahterlass|Drahterlaß|Schriftbericht|telegram|Telegram|Fernschreiben)"
FORMS = [re.compile(p) for p in (
    rf"^(?:(?P<k>{K})(?:,| from)? )?(?P<by>{N}) to (?:the )?(?P<to>{N})(?:, (?P<k2>{K}))?(?:, {DATE}|,? \({DATE.replace('date', 'date2')}\)){END}",
    rf"^(?:(?P<by>Department of State|State|DOS|Dept\. of State) )?{G} (?:no\. |No\. )?{NO} (?P<way>from|to) (?:the )?(?:[Ee]mbassy (?:in|at) )?(?P<c>{C}), {DATE}{END}",
    rf"^{G}, (?P<c1>{C}) to (?P<c2>{C}), {DATE}{END}",
    rf"^(?P<c>{C}) {G} (?:no\. |No\. )?{NO}(?: to (?:the )?(?P<c2>{C}))?, {DATE}{END}",
    rf"^{G}, (?P<c>{C}) (?:no\. )?{NO} to (?P<c2>{C}), {DATE}{END}",
    rf"^(?P<by>{N}),? (?P<k>{DE}) (?:Nr\. |no\. |No\. )?{NO}(?:(?:,| from) (?P<post>{C})(?:, z\. ?Z\.)?)?, {DATE}{END}",
    rf"^(?P<by>{N}),? (?P<k>{DE}) (?:Nr\. |no\. |No\. )?{NO} to (?P<c2>{C}), {DATE}{END}",
    rf"^(?P<by>{N}),? (?P<k>Aufzeichnung|Vermerk|memorandum)(?: of|,) {DATE}{END}",
    rf"^(?P<k>[Mm]emorandum|[Rr]ecord|[Mm]emo|[Tt]ranscript|[Nn]otes) of (?P<tel>telephone |phone )?(?:conversation|call),? (?:between |with )?(?P<a>{N})(?: and |[-–])(?P<b>{N}), {DATE}{END}",
)]
KIND = {"memo": "Memorandum", "cable": "Telegram", "tel.": "Telegram", "cable no.": "Telegram", "msg": "Telegram", "deptel": "Telegram", "embtel": "Telegram", "circ. tel.": "Circular telegram",
        "circular tel.": "Circular telegram", "circ. telegram": "Circular telegram"}
INITIALS = {"LBJ": "johnson-lyndon-b", "JFK": "kennedy-john-f", "RFK": "kennedy-robert-f", "RN": "nixon-richard-m", "DDE": "eisenhower-dwight-d", "HHH": "humphrey-hubert-h", "MLK": "king-martin-luther-jr"}
OFFICES = {"State Dept.": "the Department of State|State|@", "State Dept": "the Department of State|State|@", "State": "the Department of State|State|@", "Department of State": "the Department of State|State|@", "DOS": "the Department of State|State|@", "Dept. of State": "the Department of State|State|@",
           "the Department": "the Department of State|State|@", "SecDef": "", "CIA": "the Central Intelligence Agency|CIA|@", "USUN": "the Mission to the United Nations|Mission to the UN|@"}
NOT_A_NAME = re.compile(r"\b(?:Department|Embassy|Office|Committee|Council|Staff|Bureau|Agency|Board|Ministry|Chiefs|SecDef|Congress|Division|Commission|Mission|Files?|Group|House|Government|Party|Union|Secretariat|Memo|Letter|"
                        r"Cable|Conference|Command|JCSM?|MACV|CINCPAC|COMUSMACV|FBI|SAC|Director|Record|Attorney|Report|Members|President|Secretary|National|University|Press|Consul|Politburo|Bundes\w+|Staats\w+|Botschaft\w*|USIA|NSC|Task|Force|Republicans|Democrats|All|Governors|Senators|Delegates|Friends)\b|^[A-Z]{2,}$|\d")


def iso(d):
    d = d.strip()
    m = re.match(rf"({MON}) (\d{{1,2}}), ?(\d{{4}})$", d) or None
    if m:
        return f"{m.group(3)}-{M[m.group(1)[:3].lower()]:02d}-{int(m.group(2)):02d}"
    m = re.match(rf"(\d{{1,2}}) ({MON}),? (\d{{2,4}})$", d)
    if m:
        return f"{int(m.group(3)) % 100 + 1900}-{M[m.group(2)[:3].lower()]:02d}-{int(m.group(1)):02d}"
    m = re.match(r"(\d{1,2})/(\d{1,2})/(?:19)?(\d\d)$", d)
    if m:
        return f"19{m.group(3)}-{int(m.group(1)):02d}-{int(m.group(2)):02d}"
    m = re.match(rf"({MON}) (\d{{4}})$", d)
    return f"{m.group(2)}-{M[m.group(1)[:3].lower()]:02d}" if m else ""


class Names:
    def __init__(self):
        self.p = doc_rows.People()
        n = collections.defaultdict(collections.Counter)
        for r in csv.DictReader(open(doc_rows.OUT, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE):
            for t in "; ".join((r["by"], r["to"], r["parties"])).split("; "):
                if t.count("|") == 2 and t.split("|")[2] not in ("@", "+"):
                    n[t.split("|")[1]][t] += 1
        self.sole = {x: next(iter(c)) for x, c in n.items() if len(c) == 1 and (sum(c.values()) >= 60 or x == "Nixon") and x not in ("Chase", "Cleveland")}
        self.tags = collections.defaultdict(set)
        from bib import claims, footnotes
        reg = footnotes._register(self.p.series)
        for _, e in self.p.series.lists["cal"].entries():
            src = e.get("src") if isinstance(e.get("src"), dict) else {}
            ks = None
            for r in src.get("rows") or []:
                q = claims.parse_row(r)
                x = q[1] if q and q[0] == "witness" else (reg.get((q[1], str(q[2]), str(q[3]))) or {}).get("id") if q and q[0] == "via" else None
                if x:
                    ks = ks if ks is not None else {t[5:] for t in e.get("tags") or [] if t.startswith("name:")}
                    self.tags[x] |= ks

    def token(self, words, w):
        """A name's token, or None: an office, a body, or nothing the script knows (STYLE 3)."""
        n = re.sub(r"^(?:President|Secretary|Senator|Governor|General|Gen\.|Ambassador|Dr\.|Mr\.|Mrs\.|Sen\.|Col\.|Adm\.|Judge|Rep\.) ", "", words.strip(" ,"))
        if words.strip().startswith("President ") and n in ("Johnson", "Kennedy", "Eisenhower", "Nixon"):
            n = {"Johnson": "LBJ", "Kennedy": "JFK", "Eisenhower": "DDE", "Nixon": "RN"}[n]
        if n in INITIALS:
            return self.p.show(INITIALS[n], "")
        if n in OFFICES:
            return OFFICES[n] or None
        if NOT_A_NAME.search(n):
            return None
        given, sur = doc_rows._split(n)
        ag = w.get("agent")
        ag = [a[5:] for a in (ag if isinstance(ag, list) else [ag]) if isinstance(a, str) and a.startswith("name:")]
        for pool in (set(ag), self.tags[w["id"]]):
            c = {k for k in pool if self.p.named_as(k, sur) or self.p.named_as(k, n)}
            if given:
                c = {k for k in c if self.p._given(k, self.p.fold(given).split())} or set()
            if len(c) == 1:
                k = next(iter(c))
                return self.p.show(k, sur)
        if given:
            k = self.p.find(sur, "", "", False, given)
            if k:
                return self.p.show(k, sur)
            return f"{n}|{sur}|"
        for s_, a, b, lib in (("Johnson", "1963-11-22", "1969-01-20", r"Johnson Library|\bLBJ"), ("Kennedy", "1961-01-20", "1963-11-22", r"National Security File|\bNSF\b|President[’']s Office File|\bPOF\b")):
            if sur == s_ and a <= str(w.get("date") or "") < b and re.search(lib, f"{w.get('where') or ''} {w.get('what')}"):
                return self.p.show({"Johnson": "johnson-lyndon-b", "Kennedy": "kennedy-john-f"}[s_], "")
        return self.sole.get(sur) or f"{sur}|{sur}|"


def row(names, w):
    what = re.sub(r"\s+", " ", re.sub(r",? not read$", "", str(w.get("what") or "").strip()))
    what = re.sub(r" \((?:cited by|FRUS|named by|as cited)[^()]*(?:\([^()]*\)[^()]*)*\)$", "", what)
    for i, rx in enumerate(FORMS):
        m = rx.match(what)
        if not m:
            continue
        g = m.groupdict()
        d = iso(g.get("date") or g.get("date2") or "")
        if not d or w.get("date") and str(w["date"])[:len(d)] != d[:len(str(w["date"]))]:
            return None
        r = dict.fromkeys(COLS, "")
        r["id"], r["date"] = w["id"], d
        f = (g.get("file") or "").strip(" .,;")
        if re.search(rf" to [A-Z]|{DATE.replace('?P<date>', '?:')}", f) and re.search(r";| and | to ", f):
            return None                      # a second document
        known = f in KNOWN or f"{f} Library" in KNOWN                    # "RNL"; "PL1/ST24, Box 81, LBJ"
        r["file"] = "" if re.fullmatch(r"[A-Z]{2,6}|FRUS.*", f) and not known else f"{f} Library" if known and f not in KNOWN else f
        k = (g.get("k") or g.get("k2") or "").lower()
        if i == 0:
            k = k or {"memorandum": "memorandum", "letter": "letter", "telegram": "telegram"}.get(w.get("kind"), "")
            if not k:
                return None
            a, b = names.token(g["by"], w), names.token(g["to"], w)
            if not a or not b or a.endswith("|@") != b.endswith("|@") and k not in ("telegram", "cable") or a == b:
                return None
            r["by"], r["to"] = a, b
        elif 5 <= i <= 7:
            a = names.token(g["by"], w)
            if not a or a.endswith("|@"):
                return None
            r["by"], r["no"] = a, g.get("no") or ""
            r["kind"] = "Memorandum" if i == 7 else "Dispatch" if k == "schriftbericht" else "Telegram"
            for f, c in (("post", "post"), ("c2", "to")):
                if g.get(f):
                    v = doc_rows.FIX.get(doc_rows.city(g[f]), doc_rows.city(g[f]))
                    if v not in names.cities:
                        return None
                    r[c] = v if c == "post" else f"{v}|{v}|@"
            return r
        elif i == 8:
            a, b = names.token(g["a"], w), names.token(g["b"], w)
            if not a or not b or a == b:
                return None
            r["kind"] = "Record of telephone conversation" if g.get("tel") or "call" in what[:40] else "Record of conversation"
            r["parties"] = f"{a}; {b}"
            return r
        else:
            def place(c):
                if not c:
                    return ""
                c = re.sub(r"^(?:US|U\.S\.|American) [Ee]mbassy ", "", c)
                c = re.sub(r"^[Ee]mbassy ", "", c)
                if c in OFFICES:
                    return OFFICES[c]
                c = doc_rows.FIX.get(doc_rows.city(c), doc_rows.city(c))
                return f"{c}|{c}|@" if c in names.cities else None
            r["no"] = g.get("no") or ""
            if i == 1:
                a = OFFICES["State"] if g.get("by") else ""
                c = place(g["c"])
                r["by"], r["to"] = (c, "") if g["way"] == "from" else (a, c)
                if g["way"] == "from" and a:
                    return None
            elif i == 2:
                r["by"], r["to"] = place(g["c1"]), place(g["c2"])
            else:
                r["by"], r["to"] = place(g["c"]), place(g.get("c2"))
            if None in (r["by"], r["to"]) or not (r["by"] or r["to"]):
                return None
        r["kind"] = KIND.get(k, k[:1].upper() + k[1:])
        return r
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--show", type=int, default=0)
    ap.add_argument("--report", action="store_true")
    a = ap.parse_args()
    from bib import witnesses
    ws = witnesses.load()
    ws = ws[0] if isinstance(ws, tuple) else ws
    names = Names()
    ds = doc_rows.docs()
    doc_rows.CITIES.update(doc_rows.cities(ds))
    names.cities = set(doc_rows.CITIES.values()) | set(doc_rows.CITY.values()) | {"Bonn", "Geneva", "Berlin", "New York", "Paris", "Washington", "Hong Kong", "Saigon", "Munich", "Strasbourg", "Usumbura"}
    out, n, left = [], collections.Counter(), []
    for i, w in ws.items():
        if w.get("read"):
            continue
        r = row(names, dict(w, id=i))
        n["filled" if r else "left"] += 1
        if r:
            out.append(r)
        elif w.get("kind") in ("memorandum", "telegram", "letter"):
            left.append((i, w.get("what")))
    out.sort(key=lambda r: r["id"])
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        c = csv.writer(f, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, quotechar=None, escapechar="\\")
        c.writerow(COLS)
        for r in out:
            c.writerow([r[k] for k in COLS])
    print(dict(n))
    import random
    random.seed(a.show)
    if a.show:
        from bib import documents
        for r in random.sample(out, a.show):
            print(ws[r["id"]].get("what"), "  =>  ", documents.head(r))
        print("\nLEFT")
        for x in random.sample(left, a.show):
            print(x[1])


if __name__ == "__main__":
    main()
