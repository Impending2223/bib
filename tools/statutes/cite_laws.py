"""Find the public laws the lists name by number, and give each its Statutes at Large page and its Code sections, linked.
# Usage: python3 tools/statutes/cite_laws.py [--write] [--list KEY] [--report FILE]
#   Without --write it changes nothing and prints what it would do. The data: sources/public-laws.json (make_laws.py).
#
# 1. In a calendar entry the line names the law and no more: "P.L. 86-502". The entry's `us_laws` field takes the law and the
#    line's words for it ("86-502: P.L. 86-502"), and the build writes the cite from it, in a sentence of its own at the
#    end of the nearest footnote (tools/bib/publaw.py, STYLE 7). A Statutes link standing in a line is taken out of it, with
#    its commas or parentheses, and becomes a row: its words are the number, the bill or the act's name before it. Where
#    none is there the link is left and reported. A row whose words have left the line takes the law's number or bill,
#    where the line has one; else ./bib check says so.
# 2. In a note, the Statutes and the Code are written after the number: "Public Law 87-70, [75 Stat. 149](…), [12 U.S.C. §
#    1715l](…) (1958 Supp. III)"; nothing where the entry's line names the same law, whose cite standing in the note is
#    taken out of it: the item whole, or the page after the number ("(Public Law 86-472)").
# 3. In the reference lists (not the calendar) the Code follows the law's cite: "[Pub. L. No. 91-596, 84 Stat.
#    1590](…) (1970) (codified at …)".
# 4. "78 Stat. 241" standing after the number unlinked is linked. A law named with its section is pinned to it.
# 5. Left alone and reported: a number in a quotation, in "To check:" (a source not read), or in a run of laws in a note
#    ("P.L. 88-138 to 88-147"); a number that is no law of 1935-74; an act rewritten since, whose Code sections must be looked up; a
#    work's card; a section the edition of the day has no chapter for.
# 6. A calendar entry that tells a signing by the bill's number alone ("Eisenhower signs: S. 1358") has the law it became
#    (the owner, Dec. 23, 2026). The bill is looked up in its own Congress, and the law must be of the entry's month.
#    Where the entry tells one day and the Statutes another, it is reported too.
# 7. A law called by its number alone ("PL 480") is one of publaw.BARE.
# 8. A line's list or run of laws (the owner, Jan. 1, 2027: "the whole run should probably be named and linked in the
#    notes"): each number after the first is a law of the same Congress, by its own words ("P.L. 86-430 on the tax …,
#    86-431 on motor vehicle sales"; "P.L. 815 and 874"); a list of bills signed, the same ("H.R. 276, 9785 and 9788").
#    "P.L. 88-138 to 88-147" is every law between, those its bills do not name under the run's own words. Where the line
#    tells each law's matter, a row written by hand says so ("88-138: uses of Alcatraz Island"), and it stays.
# Running it twice changes nothing the second time.
"""
import collections, os, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from bib import claims, cuts, notemerge, publaw, store  # noqa: E402


PL = re.compile(r'(?:Pub\. ?L\.(?: No\.)?|P\. ?L\.|Public Laws?|\bPL) (\d{2})[-–](\d{1,3})\b')
BARE = re.compile(rf"\b(?:Pub\. ?L\.|P\. ?L\.|Public Laws?|PL) ({'|'.join(publaw.BARE)})\b(?![-–])")
RUN = re.compile(r'\s*(?:(?:to|through|and|,)\s+(?:\d{2}[-–])?\d{2,3}\b(?! Stat)|[-–]\d)')
AFTER = re.compile(r'(?:, (§ ?\d+[^,\]]{0,12}))?, (?:[A-Z][a-z]+\.? \d{1,2}, \d{4}, )?(\d{2}) Stat\. (\d+)([-–]\d+)?(?:, (\d+))?')
LAWLINK = re.compile(r'\[(?:Pub\. L\.(?: No\.)? (\d+-\d+), )?(?:(§ ?\d+[^,\]]{0,12}), )?(\d{2}) Stat\. (\d+)[^\]]*\]\((https://www\.govinfo\.gov/content/pkg/STATUTE[^)]*)\)')
SIGN = re.compile(r'\b(?:signs?|signed|signing|approves|becomes law|become law|enacted)\b')
BILL = re.compile(r'(?<![\w.])(H\.R\.|S\.|H\.J\. Res\.|S\.J\. Res\.) (\d{1,5})\b')
# The words before a link in a line that name the law: its number or its bill; else an act by its name, signed or amended.
NUMBER = re.compile(r'(?:(?:Pub\. ?L\.(?: No\.)?|P\. ?L\.|Public Laws?|PL) )?\b\d{2}[-–]\d{1,3}$'
                    r'|\b(?:P\. ?L\.|Public Law|PL) 480$|(?<![\w.])(?:H\.R\.|S\.|H\.J\. Res\.|S\.J\. Res\.) \d{1,5}$')
_W = r"(?:[A-Z][\w'’&–-]*|of|and|the|for|to|in|on|a)"
ACT = re.compile(rf"(?:[A-Z][\w'’&–-]*(?:,? {_W})*? )?(?:Act|Amendments|Statute)(?: of \d{{4}}|, \d{{4}})?(?: (?:[Aa]mendments|amended|extended)\b)?(?! of (?:the )?[A-Z])")
SAID = re.compile(r'(?:,? (?:signed|approved)\b[^.;:]{0,80})?')
CLOSES = re.compile(r', (?:signed|(?:approved|enacted)(?=:)|that|let|lets|is|had|on|of|to|extends|establishes|makes|gives|grants|'
                    r'leaves|continues|provides|rules|becomes)\b')      # what follows a name with no comma between


def quoted(t, i):
    return t[:i].count('"') % 2 == 1 and '"' in t[i:]


def tocheck(n):
    """The spans of a note's "To check:" sentences."""
    out, at = [], 0
    for s in notemerge.sentences(n):
        i = n.find(s, at)
        if i < 0:
            continue
        at = i + len(s)
        if s.startswith('To check:'):
            out.append((i, at))
    return out


def edits(t, field, others, say, cited=()):
    """[(from, to, new words)] for one text. `cited`: the laws the entry's line cites (rule 2)."""
    out, behind = [], tocheck(t) if field == 'n' else []
    links = [(m.start(), m.end()) for m in re.finditer(r'\[[^\]]*\]\([^)]*\)', t)]
    for m in PL.finditer(t) if field == 'n' or others else ():
        pl, i, j = f'{m[1]}-{int(m[2])}', m.start(), m.end()
        if any(a <= i < b for a, b in links):
            continue
        if quoted(t, i):
            say('in a quotation', pl)
        elif any(a <= i < b for a, b in behind):
            say('behind "To check:"', pl)
        elif pl not in publaw.data()['laws']:
            say('no law of 1935-74', pl)
        elif re.match(r', \[', t[j:]) and 'Stat.' in t[j:j + 16]:
            pass
        elif publaw.stat(pl).split('](')[1].rstrip(')') in t:
            pass
        elif RUN.match(t[j:]):
            say('in a run of laws', t[i:j + 14])
        elif pl not in cited:
            back = re.search(r'(?:§|\b[Ss]ec(?:tion|\.)) ?(\d+[A-Z]?)(?:\([^)]*\))* of $', t[:i])
            sec = back[1] if back else None
            a, end = AFTER.match(t[j:]), j
            if a:
                law = publaw.data()['laws'][pl]
                if int(a[2]) != law[1] or not law[2] <= int(a[3]) <= law[3]:
                    say('the text gives another page', f'{pl}: {a[0][2:]}, the Statutes {publaw.stat(pl).split("]")[0][1:]}')
                    continue
                end = j + a.end()
            new = ', ' + publaw.stat(pl, sec)
            if field == 'n':
                code = publaw.code(pl, sec)
                new += f', {code}' if code else ''
                left(pl, sec, say)
            if re.match(r' [a-z]', t[end:]):
                new += ','
            out.append((j, end, new))
    for m in BARE.finditer(t) if field == 'n' or others else ():          # rule 7: a law called by its number alone, at its first mention, in parentheses
        pl = publaw.BARE[m[1]]
        if any(a <= m.start() < b for a, b in links) or quoted(t, m.start()) or any(a <= m.start() < b for a, b in behind):
            continue
        if publaw.stat(pl).split('](')[1].rstrip(')') not in t and not (field == 'n' and pl in cited):
            code = publaw.code(pl) if field == 'n' else None
            out.append((m.end(), m.end(), f" ({publaw.stat(pl)}{', ' + code if code else ''})"))
        break
    if field == 'c' and others:
        for m in LAWLINK.finditer(t):
            pl = m[1] or publaw.at(m[3], m[4], m[5])
            if not pl or ' (codified ' in t[m.end():m.end() + 20]:
                continue
            sec = re.match(r'§ ?(\d+)', m[2])[1] if m[2] else None
            code = publaw.code(pl, sec)
            left(pl, sec, say)
            if code:
                y = re.match(r' \(\d{4}\)', t[m.end():])
                k = m.end() + (y.end() if y else 0)
                out.append((k, k, f" (codified {'in' if code.startswith('scattered') else 'at'} {code})"))
    return out


def left(pl, sec, say):
    if publaw.rewritten(pl):
        say('rewritten since: look up its sections', pl)
        return
    if not sec and publaw.hand(pl):
        return
    for x in publaw.rows(pl, sec)[1]:
        say('no such chapter in the edition of the day', f'{pl}: {x}')


def put(t, es):
    for a, b, w in sorted(es, reverse=True):
        t = t[:a] + w + t[b:]
    return t


def bills():
    out = {}
    for pl, a in publaw.data()['laws'].items():
        for b in a[6].split(','):
            out.setdefault((pl.split('-')[0], re.sub(r'\W', '', b).upper()), pl)
    return out


def signings(e, c, byb, rows, say):
    """Rule 6: {law: the bill's number} for the bills an entry's line tells signed, by their numbers alone."""
    out, day = {}, str(e['date'])
    if not SIGN.search(c):
        return out
    links = [(m.start(), m.end()) for m in re.finditer(r'\[[^\]]*\]\([^)]*\)', c)]
    for m in BILL.finditer(c):
        pl = byb.get((congress(day), re.sub(r'\W', '', m[0]).upper()))
        if not pl or pl in out or any(a <= m.start() < b for a, b in links):
            continue
        law = publaw.data()['laws'][pl]
        if law[0][:7] != day[:7]:
            continue
        if quoted(c, m.start()):
            say('a signed bill in a quotation', f'{m[0]}: {pl}')
            continue
        if pl not in rows:
            if len(day) == 10 and law[0] != day:
                say('the Statutes give another day', f'{m[0]} is Pub. L. {pl}, approved {law[0]}; the entry {e.get("when")}')
            out[pl] = m[0]
        i = m.end()
        while n := re.match(r'(?:, and |, | and )(\d{2,5})\b(?![-–,]\d)', c[i:]):      # "H.R. 276, 9785 and 9788" (rule 8)
            pl = byb.get((congress(day), re.sub(r'\W', '', m[1]).upper() + n[1]))
            if not pl or publaw.data()['laws'][pl][0][:7] != day[:7]:
                break
            if pl not in rows:
                out.setdefault(pl, n[1])
            i += n.end()
        for n in re.finditer(r'(?:(?<=\), )|(?<=; )|(?<=and ))(\d{3,5})(?= \([A-Z])', c[i:]):           # "…(Teague), 641 (Saylor)"
            pl = byb.get((congress(day), re.sub(r'\W', '', m[1]).upper() + n[1]))
            if pl and pl not in rows and publaw.data()['laws'][pl][0] == day:
                out.setdefault(pl, n[1])
    return out


TO = re.compile(r' (?:to|through) (?:\d{2}[-–])?\d{1,3}\b')
NEXT = re.compile(r'(, and |, | and | to | through )(\d{2,3})\b(?![-–,]\d| ?(?:Stat|percent)\b)')
VOTE = re.compile(r"(?:\b(?:by|pass(?:es|ed)|vote[sd]?|House|Senate|Democrats|Republicans|conference|or)) $")


def runs(e, c, say):
    """Rule 8: [(law, the line's words)] for the numbers after the first in a line's lists and runs of laws."""
    out, laws, day = [], publaw.data()['laws'], str(e['date'])
    links = [(m.start(), m.end()) for m in re.finditer(r'\[[^\]]*\]\([^)]*\)', c)]
    free = lambda i: not quoted(c, i) and not any(a <= i < b for a, b in links)
    told = [(m, int(m[1]), int(m[2])) for m in PL.finditer(c) if free(m.start())]
    for cong in {k for _, k, _ in told}:          # the same Congress's laws named later in the line, in full
        for m in re.finditer(rf'(?<![\d–$-]){cong}[-–](\d{{1,3}})\b(?![-–,]\d)', c):
            pl = f'{cong}-{int(m[1])}'
            if m.start() < min(x.start() for x, k, _ in told if k == cong) or not free(m.start()) or any(x.start() <= m.start() < x.end() for x, *_ in told):
                continue
            if pl in laws and laws[pl][0][:7] <= day[:7] and not VOTE.search(c[:m.start()]):
                told.append((m, cong, int(m[1])))
    for m in BARE.finditer(c):                    # "P.L. 815 and 874"
        n = NEXT.match(c, m.end())
        if n and n[2] in publaw.BARE and free(m.start()):
            out.append((publaw.BARE[n[2]], n[2]))
    told.sort(key=lambda x: x[0].start())
    for m, cong, no in told:
        out.append((f'{cong}-{no}', m[0]))
        i, last = m.end(), no
        while n := NEXT.match(c, i):              # "88-165 to 172", "86-431, 432 and 433"
            if not last < int(n[2]) or f'{cong}-{int(n[2])}' not in laws:
                break
            if n[1].strip() in ('to', 'through'):
                out += between(cong, last, int(n[2]), c[m.start():n.end()])
            else:
                out.append((f'{cong}-{int(n[2])}', n[2]))
            i, last = n.end(), int(n[2])
        n = re.match(rf' (?:to|through) {cong}[-–](\d{{1,3}})\b', c[m.end():])
        if n and no < int(n[1]):
            out += between(cong, no, int(n[1]), c[m.start():m.end() + n.end()])
    own, run = {}, {}
    for pl, said in out:                          # a law at an end of a run takes the run's words
        (run if TO.search(said) else own).setdefault(pl, said)
    for pl in run:
        if pl in laws and SIGN.search(c) and len(day) == 10 and laws[pl][0] != day:
            say('the Statutes give another day', f'Pub. L. {pl}, in "{run[pl]}", approved {laws[pl][0]}; the entry {e.get("when")}')
    return [(pl, w) for pl, w in {**own, **run}.items() if pl in laws]


def between(cong, a, b, said):
    return [(f'{cong}-{i}', said) for i in range(a, b + 1)] if b - a < 60 else []


def words(c, k):
    """The line's own words for the law whose link stands at k (rule 1), or None."""
    pre = re.sub(r',? \(?$', '', c[:k])
    if not NUMBER.search(pre):
        pre = re.sub(r',? \((?:[^()]|\([^()]*\))*\)$', '', pre)
    m = NUMBER.search(pre)
    if m:
        return m[0]
    plain = claims.LINK.sub(lambda m: '\0' * len(m[0]), pre)
    ms = list(ACT.finditer(plain))
    if ms and SAID.fullmatch(plain[ms[-1].end():]):
        return re.sub(r'^(?:The|Eisenhower|Kennedy|Johnson|Nixon|Ford) ', '', ms[-1][0])
    return None


def without(c, a, b, said):
    """(from, to, new words): the link at a-b taken out of the line with the commas or parentheses that held it."""
    if c[:a].endswith(' (') and c[b:b + 1] == ')':
        return a - 2, b + 1, ''
    if c[:a].endswith('(') and c[b:b + 2] == ', ':
        return a, b + 2, ''
    if c[:a].endswith(', '):
        k = c.rfind(said, 0, a)
        named = k > 0 and c[:k].endswith(', ') and not c[b:].startswith((', signed', ', that '))    # "the law, P.L. 86-607, leaves"
        return a - 2, b + (1 if CLOSES.match(c[b:]) and not named else 0), ''
    return None


def line(e, c, byb, say, hand=None):
    """Rules 1, 6 and 7 for a calendar line: ([(from, to, new words)], the entry's `us_laws`). hand: {(id, Stat. page): words}."""
    out, rows = [], dict(e.get('us_laws') or {})
    for m in LAWLINK.finditer(c):
        pl = m[1] or publaw.at(m[3], m[4], m[5])
        said = (hand or {}).get((e['id'], m[4])) or words(c, m.start())
        cut = without(c, m.start(), m.end(), said) if pl in publaw.data()['laws'] and said else None
        if not cut:
            say('a link left in the line: no law of 1935-74, or no words for it', c[max(0, m.start() - 50):m.end()][:120])
            continue
        out.append(cut)
        rows.setdefault(pl, said)
    for m in PL.finditer(c):                  # a page standing unlinked after the number
        a, law = AFTER.match(c[m.end():]), publaw.data()['laws'].get(f'{m[1]}-{int(m[2])}')
        if a and law and not quoted(c, m.start()):
            if int(a[2]) == law[1] and law[2] <= int(a[3]) <= law[3]:
                out.append((m.end(), m.end() + a.end(), ''))
            else:
                say('the text gives another page', f'{m[0]}{a[0]}')
    new = put(c, out)
    links = [(m.start(), m.end()) for m in re.finditer(r'\[[^\]]*\]\([^)]*\)', new)]
    for m in sorted([*PL.finditer(new), *BARE.finditer(new)], key=lambda m: m.start()):
        pl = publaw.BARE[m[1]] if m.re is BARE else f'{m[1]}-{int(m[2])}'
        if any(a <= m.start() < b for a, b in links) or pl in rows:
            continue
        if quoted(new, m.start()):
            say('in a quotation', pl)
        elif pl not in publaw.data()['laws']:
            say('no law of 1935-74', pl)
        elif not (m.re is PL and TO.match(new[m.end():])):
            rows[pl] = m[0]
    rows.update(signings(e, new, byb, rows, say))
    for pl, said in runs(e, new, say):
        rows.setdefault(pl, said)
    for pl, said in rows.items():
        if publaw.stands(said, new):
            continue
        bills_ = [b.strip() for b in publaw.data()['laws'].get(pl, [''] * 7)[6].split(',')]
        m = next((m for m in PL.finditer(new) if f'{m[1]}-{int(m[2])}' == pl), None)
        now = m[0] if m else next((b for b in bills_ if b and publaw.stands(b, new)), None)
        if now:
            rows[pl] = now
        else:
            say('its words are not in the line', f'{pl}: {said}')
    for pl in rows:
        left(pl, None, say)
    at = {pl: k for pl, _, k, _ in publaw.named({'c': new, 'us_laws': rows})}
    return out, dict(sorted(rows.items(), key=lambda x: (at[x[0]], [int(i) for i in x[0].split('-')])))


def congress(day):
    y = int(day[:4])
    return str((y - 1787) // 2 if day[5:] >= '01-03' else (y - 1788) // 2)


_N = r'(?:Pub\. ?L\.(?: No\.)?|P\. ?L\.|Public Law) \d{2}[-–]\d{1,3}'
_P = rf'(?:{_N}|[A-Z][a-z]+\.? \d{{1,2}}, \d{{4}}|\d{{4}}|(?:H\.R\.|S\.) \d+|approved(?: [A-Z][a-z]+\.? \d{{1,2}}(?:, \d{{4}})?)?)'


def doubled(n, pl, say):
    """Rule 2: the note without its own cite of a law the line names."""
    link = rf"\[(?:Pub\. L\. [\d-]+, )?\d\d Stat\. \d+\]\({re.escape(publaw.url(pl).split('#')[0])}[^)]*\)"
    if not re.search(link, n):
        return n
    whole = rf'(?:{_N}, )?{link}(?: \({_P}(?:[,;] {_P})*\))?'
    n = re.sub(rf'(^|(?<=[.)\]"] )|(?<=; )){whole}(?:; |\. |\.?$)(?![a-z])', lambda m: '\0' if m[0].rstrip().endswith('.') else '', n)
    n = re.sub(r'; \0(?=(.?))', lambda m: '. ' if m[1] else '.', n).replace('\0', '')
    n = re.sub(rf'({_N}), {link}', r'\1', n)
    n = re.sub(rf' \({link}\)', '', n).strip()
    if re.search(link, n):
        say("the note cites a law its line names: take the cite out", pl)
    return n


def remap(e, c, new):
    """The claim map of a line whose links were taken out: its hash the new line's, a law's row by the law's one address."""
    src = e.get('src')
    if not isinstance(src, dict) or src.get('c') != claims.chash(c):
        return
    src['c'] = claims.chash(new)
    rows = []
    for r in src.get('rows') or []:
        m = re.match(r'(https://www\.govinfo\.gov/content/pkg/STATUTE-(\d+)/pdf/STATUTE-\d+-Pg(\d+)[^ ]*?)(: .*)$', r)
        pl = m and next((pl for pl in e['us_laws'] if publaw.url(pl).split('#')[0] == m[1].split('#')[0]), None)
        r = publaw.url(pl) + m[4] if pl else r
        if r not in rows:
            rows.append(r)
    src['rows'] = rows


def main(hand=None):
    write, only = '--write' in sys.argv, sys.argv[sys.argv.index('--list') + 1] if '--list' in sys.argv else None
    series = store.Series()
    byb, report, shown, n = bills(), collections.defaultdict(list), [], collections.Counter()
    for lst in series.lists.values():
        if only and lst.key != only:
            continue
        cal, changed = lst.kind == 'calendar', {}
        for sec, e in lst.entries():
            say = lambda why, what, e=e: report[why].append(f"{e['id']}: {what}")
            c, note = str(e.get('c') or ''), str(e.get('n') or '')
            told = cal and SIGN.search(c) and BILL.search(c)
            if 'Stat.' not in c + note and not PL.search(c + note) and not BARE.search(c + note) and not told and not e.get('us_laws'):
                continue
            if e.get('work'):
                if any(edits(x, 'n', True, lambda *a: None) for x in (c, note)):
                    say("in a work's card", e['work'])
                continue
            ec, laws = line(e, c, byb, say, hand) if cal else (edits(c, 'c', True, say), {})
            newc = put(c, ec)
            cited = set(laws) | {m[1] or publaw.at(m[3], m[4], m[5]) for m in LAWLINK.finditer(newc)}
            bare = note
            for pl in laws:
                bare = doubled(bare, pl, say)
            en = edits(bare, 'n', not cal, say, cited)
            if not ec and not en and bare == note and laws == (e.get('us_laws') or {}):
                continue
            n['entries'] += 1
            n['in lines'] += len(ec)
            n['laws'] += len([pl for pl in laws if laws[pl] != (e.get('us_laws') or {}).get(pl)])
            n['in notes'] += len(en)
            if bare != note:
                n['notes'] += 1
                shown.append(f"{e['id']}  the note, its own cite out: {bare}")
            for t, es in ((c, ec), (bare, en)):
                for a, b, w in es:
                    shown.append(f"{e['id']}  …{t[max(0, a - 60):a]}⟦{w}⟧{t[b:b + 25]}…")
            shown += [f"{e['id']}  {pl}: {w}" for pl, w in laws.items() if w != (e.get('us_laws') or {}).get(pl)]
            if len(claims.units(newc)) != len(claims.units(c)):
                say('the line has another number of units now: see its claim map', 'src' if e.get('src') else 'no map')
            if write:
                if laws:
                    e['us_laws'] = laws
                if ec:
                    moved = [[p + sum(len(w) - (b - a) for a, b, w in ec if b <= p), k] for p, k in e.get('cuts') or []]
                    cuts.set_line(e, newc, moved)
                    remap(e, c, newc)
                if en or bare != note:
                    e['n'] = put(bare, en)
                changed[id(sec)] = sec
        for sec in changed.values():
            series.save_section(sec)
    text = [f"{'Changed' if write else 'Would change'} {n['entries']} entries: {n['laws']} laws named, {n['in lines']} links out of lines, {n['in notes']} places in notes, {n['notes']} notes' own cites out.", '']
    text += shown
    for why, xs in sorted(report.items()):
        text += ['', f'{why} ({len(xs)}):'] + ['  ' + x for x in xs]
    if '--report' in sys.argv:
        open(sys.argv[sys.argv.index('--report') + 1], 'w', encoding='utf-8').write('\n'.join(text) + '\n')
        print(text[0], '; '.join(f'{w}: {len(x)}' for w, x in sorted(report.items())))
    else:
        print('\n'.join(text))


if __name__ == '__main__':
    main()
