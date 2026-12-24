"""pagemap.py COPY.txt [CARD]: a book's text (a form feed between pages): the offset of the printed page, stretch by stretch,
from the numbers at the heads and feet; the mentions of 1960-70 in each 20 pages; with CARD, the printed pages in the body
that neither the calendar cites nor the work's book-check files name. It only reads."""
import collections, glob, os, re, sys

pages = open(sys.argv[1], errors='replace').read().split('\f')
offsets = {}
for at, page in enumerate(pages, 1):
    lines = [l.strip() for l in page.splitlines() if l.strip()]
    found = set()
    for line in lines[:2] + lines[-2:]:
        for number in re.findall(r'^(\d{1,3})\b|\b(\d{1,3})$', line):
            found.add(at - int(number[0] or number[1]))
    offsets[at] = found
votes = collections.Counter(o for found in offsets.values() for o in found if -40 < o < 80)
print('offsets (PDF page less printed):', votes.most_common(5))
top = votes.most_common(1)[0][0]
runs = []
for at in sorted(offsets):
    good = [o for o in offsets[at] if votes[o] >= max(5, votes[top] // 20)]
    if good and (not runs or runs[-1][0] not in good):
        runs.append([good[0], at, at])
    elif good:
        runs[-1][2] = at
print('stretches:', [r for r in runs if r[2] - r[1] > 5])
for start in range(0, len(pages), 20):
    years = collections.Counter(re.findall(r'\b19(?:6\d|70)\b', ' '.join(pages[start:start + 20])))
    head = next((l.strip()[:50] for l in pages[start].splitlines() if l.strip()), '')
    print(start + 1 - top, sum(years.values()), dict(years.most_common(3)), '|', head)
if len(sys.argv) > 2:
    card = sys.argv[2]
    cited = set()

    def take(text):
        for a, b in re.findall(r'(\d+)(?:[–-](\d+))?', text):
            first = int(a)
            last = int(a[:max(0, len(a) - len(b))] + b) if b else first
            if first <= last < first + 60:
                cited.update(range(first, last + 1))
    for path in glob.glob('lists/cal/*.yaml'):
        for m in re.finditer(r'\[\[' + re.escape(card) + r'\]\],((?: ?\d+(?:[–-]\d+)?(?: nn?\.\d+(?:[–-]\d+)?)?,?)+)', open(path).read()):
            take(re.sub(r'nn?\.\d+(?:[–-]\d+)?', '', m[1]))
    calendar = set(cited)
    for path in glob.glob('notes/book-checks/*' + card[2:] + '*.md'):
        for m in re.finditer(r'(?:pp?\. ?|\| )((?:\d{1,3}(?:[–-]\d+)?(?:, | and )?)+)', open(path).read()):
            take(m[1])
    left = [p for p in range(1, len(pages) - top + 1) if p not in cited]
    out = []
    for p in left:
        if out and out[-1][1] == p - 1:
            out[-1][1] = p
        else:
            out.append([p, p])
    print(len(calendar), 'pages cited;', len(left), 'neither cited nor named:', ', '.join(f'{a}-{b}' if a != b else str(a) for a, b in out))
