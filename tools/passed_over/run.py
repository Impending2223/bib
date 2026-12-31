#!/usr/bin/env python3
"""Lists the book-check "passed over" rows whose ground rules/content.md no longer gives, to
notes/book-checks/passed-over-for-reader.tsv (queue: "Re-read passed-over rows", step one).

STYLE:
 1. Run from the repository's root: python3 tools/passed_over/run.py. About four minutes. Changes no data.
 2. Stages 1-7 run in order and pass JSON files through a temporary directory ($WORK).
 3. Grounds are sorted by pattern (3_grounds.py); "already in the calendar" is a word-overlap test (5_calendar.py),
    not proof. The `first` rows and the rows found in the calendar by hand are keyed by note file and line
    (7_write.py), so those lists go stale when a note is edited.
 4. Notes first committed on or after Dec. 22, 2026 are left out (2_columns.py).
"""
import json, os, subprocess, sys, tempfile

work = tempfile.mkdtemp()
first, day = {}, None
log = subprocess.run(['git', 'log', '-M', '--reverse', '--name-status', '--format=@%ad', '--date=short', '--', 'notes'],
                     capture_output=True, text=True, check=True).stdout
for line in log.splitlines():
    if line.startswith('@'):
        day = line[1:]
    elif line:
        p = line.split('\t')
        if p[0][0] == 'A':
            first.setdefault(p[1], day)
        elif p[0][0] in 'RC':
            first[p[2]] = first.get(p[1], day)
with open(os.path.join(work, 'first.json'), 'w') as fh:
    json.dump(first, fh)
here = os.path.dirname(os.path.abspath(__file__))
for name in sorted(n for n in os.listdir(here) if n[0].isdigit()):
    with open(os.path.join(work, name + '.log'), 'w') as out:
        subprocess.run([sys.executable, os.path.join(here, name)], env={**os.environ, 'WORK': work}, stdout=out, check=True)
    if name == '7_write.py':
        print(open(os.path.join(work, name + '.log')).read())
