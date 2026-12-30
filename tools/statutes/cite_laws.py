"""Find the public laws the lists name by number, and give each its Statutes at Large page and its Code sections, linked.
# Usage: python3 tools/statutes/cite_laws.py [--write] [--list KEY] [--report FILE]
#   Without --write it changes nothing and prints what it would do. The data: sources/public-laws.json (make_laws.py).
#
# 1. In an entry's line, "P.L. 86-502" becomes "P.L. 86-502, [74 Stat. 196](…)". The Code goes in the footnote, which the
#    build writes from the line's Statutes link (tools/bib/footnotes.py, STYLE 9), so nothing about it is stored.
# 2. In a note, both are written after the number: "Public Law 87-70, [75 Stat. 149](…), [12 U.S.C. § 1715l](…) (1958
#    Supp. III)"; the Statutes alone where the entry's line cites the same law.
# 3. In the reference lists (not the calendar) the Code follows the law's cite: "[Pub. L. No. 91-596, 84 Stat.
#    1590](…) (1970) (codified at …)".
# 4. "78 Stat. 241" standing after the number unlinked is linked. A law named with its section is pinned to it.
# 5. Left alone and reported: a number in a quotation, in "To check:" (a source not read), or in a run of laws ("P.L. 88-138
#    to 88-147"); a number that is no law of 1958-74; an act rewritten since, whose Code sections must be looked up; a
#    work's card; a section the edition of the day has no chapter for.
# 6. A calendar entry that tells a signing by the bill's number alone gets the page of the law it became: "S. 1358, [74
#    Stat. 219](…), a headquarters site" (the owner, Dec. 23, 2026). The bill is looked up in its own Congress, and the
#    law must be of the entry's month. Where the entry tells one day and the Statutes another, it is reported too.
# 7. A law called by its number alone ("PL 480") is one of publaw.BARE: its page, linked, in parentheses at its first mention.
# Running it twice changes nothing the second time.
"""
import collections, os, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from bib import claims, cuts, notemerge, publaw, store  # noqa: E402

PL = re.compile(r'(?:Pub\. ?L\.(?: No\.)?|P\. ?L\.|Public Laws?|\bPL) (\d{2})[-–](\d{1,3})\b')
BARE = re.compile(rf"\b(?:P\. ?L\.|Public Law|PL) ({'|'.join(publaw.BARE)})\b(?![-–])")
RUN = re.compile(r'\s*(?:(?:to|through|and|,)\s+(?:\d{2}[-–])?\d{2,3}\b(?! Stat)|[-–]\d)')
AFTER = re.compile(r'(?:, (§ ?\d+[^,\]]{0,12}))?, (?:[A-Z][a-z]+\.? \d{1,2}, \d{4}, )?(\d{2}) Stat\. (\d+)([-–]\d+)?(?:, (\d+))?')
LAWLINK = re.compile(r'\[(?:Pub\. L\.(?: No\.)? (\d+-\d+), )?(?:(§ ?\d+[^,\]]{0,12}), )?(\d{2}) Stat\. (\d+)[^\]]*\]\((https://www\.govinfo\.gov/content/pkg/STATUTE[^)]*)\)')
SIGN = re.compile(r'\b(?:signs?|signed|signing|approves|becomes law|become law|enacted)\b')
BILL = re.compile(r'(?<![\w.])(H\.R\.|S\.|H\.J\. Res\.|S\.J\. Res\.) (\d{1,5})\b')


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
    for m in PL.finditer(t):
        pl, i, j = f'{m[1]}-{int(m[2])}', m.start(), m.end()
        if any(a <= i < b for a, b in links):
            continue
        if quoted(t, i):
            say('in a quotation', pl)
        elif any(a <= i < b for a, b in behind):
            say('behind "To check:"', pl)
        elif pl not in publaw.data()['laws']:
            say('no law of 1958-74', pl)
        elif re.match(r', \[', t[j:]) and 'Stat.' in t[j:j + 16]:
            pass
        elif publaw.stat(pl).split('](')[1].rstrip(')') in t:
            pass
        elif RUN.match(t[j:]):
            say('in a run of laws', t[i:j + 14])
        else:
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
            if field == 'n' and pl not in cited:
                code = publaw.code(pl, sec)
                new += f', {code}' if code else ''
                left(pl, sec, say)
            if re.match(r' [a-z]', t[end:]):
                new += ','
            out.append((j, end, new))
    for m in BARE.finditer(t):          # rule 7: a law called by its number alone, at its first mention, in parentheses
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


def signings(e, c, byb, cited, say):
    """Rule 6: [(from, to, new words)] for the bills an entry's line tells signed, by their numbers alone."""
    out, day = [], str(e['date'])
    if not SIGN.search(c):
        return out
    links = [(m.start(), m.end()) for m in re.finditer(r'\[[^\]]*\]\([^)]*\)', c)]
    for m in BILL.finditer(c):
        pl = byb.get((congress(day), re.sub(r'\W', '', m[0]).upper()))
        if not pl or pl in cited or any(a <= m.start() < b for a, b in links):
            continue
        law = publaw.data()['laws'][pl]
        if law[0][:7] != day[:7]:
            continue
        if quoted(c, m.start()):
            say('a signed bill in a quotation', f'{m[0]}: {pl}')
            continue
        if len(day) == 10 and law[0] != day:
            say('the Statutes give another day', f'{m[0]} is Pub. L. {pl}, approved {law[0]}; the entry {e.get("when")}')
        t = ', ' + publaw.stat(pl)
        out.append((m.end(), m.end(), t + (',' if re.match(r' [a-z]', c[m.end():]) else '')))
        cited.add(pl)
    return out


def congress(day):
    y = int(day[:4])
    return str((y - 1787) // 2 if day[5:] >= '01-03' else (y - 1788) // 2)


def main():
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
            if 'Stat.' not in c + note and not PL.search(c + note) and not BARE.search(c + note) and not told:
                continue
            if e.get('work'):
                if any(edits(x, 'n', False, lambda *a: None) for x in (c, note)):
                    say("in a work's card", e['work'])
                continue
            ec = edits(c, 'c', not cal, say)
            newc = put(c, ec)
            cited = {m[1] or publaw.at(m[3], m[4], m[5]) for m in LAWLINK.finditer(newc)} \
                | {f'{m[1]}-{int(m[2])}' for m in PL.finditer(c)} \
                | {publaw.BARE[m[1]] for m in BARE.finditer(c)}
            if told:
                ec += signings(e, c, byb, cited, say)
                newc = put(c, ec)
            en = edits(note, 'n', not cal, say, cited)
            if not ec and not en:
                continue
            n['entries'] += 1
            n['in lines'] += len(ec)
            n['in notes'] += len(en)
            for t, es in ((c, ec), (note, en)):
                for a, b, w in es:
                    shown.append(f"{e['id']}  …{t[max(0, a - 60):a]}⟦{w}⟧{t[b:b + 25]}…")
            if write:
                if ec:
                    moved = [[p + sum(len(w) - (b - a) for a, b, w in ec if a <= p), k] for p, k in e.get('cuts') or []]
                    cuts.set_line(e, newc, moved)
                    if (e.get('src') or {}).get('c') == claims.chash(c):
                        e['src']['c'] = claims.chash(newc)
                if en:
                    e['n'] = put(note, en)
                changed[id(sec)] = sec
        for sec in changed.values():
            series.save_section(sec)
    text = [f"{'Changed' if write else 'Would change'} {n['entries']} entries: {n['in lines']} places in lines, {n['in notes']} in notes.", '']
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
