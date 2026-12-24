"""How long each agent of the sessions on this machine worked, from the transcripts.

    python3 tools/agents/hours.py [--grep WORDS]

A row an agent: hours at work (the time between its records, a gap of over ten minutes counted as ten, so that a pause
or a usage limit does not count), and its description. The sums stand apart for mergers, checks and readers, told by
the words of the description; look at the rows before using a sum, and use --grep to count one kind of run.
"""
import argparse
import collections
import datetime
import glob
import json
import os
import re

GAP = 600
MERGE = re.compile(r'\bmerg|\bfold', re.I)
CHECK = re.compile(r'check|compar|audit|sample|verif', re.I)


def kind(words):
    return 'merge' if MERGE.search(words) else 'check' if CHECK.search(words) else 'read'


def worked(times):
    """Hours between the first and the last of `times` (seconds), each gap cut to GAP."""
    times = sorted(times)
    return sum(min(b - a, GAP) for a, b in zip(times, times[1:])) / 3600


def rows():
    for path in glob.glob(os.path.expanduser('~/.claude/projects/*/*/subagents/**/*.jsonl'), recursive=True):
        meta = path[:-6] + '.meta.json'
        words = ''
        if os.path.exists(meta):
            with open(meta, encoding='utf-8') as handle:
                words = json.load(handle).get('description', '')
        with open(path, encoding='utf-8') as handle:
            stamps = [m[1] for m in (re.search(r'"timestamp":"(20[^"]+)"', line) for line in handle) if m]
        times = [datetime.datetime.fromisoformat(s.replace('Z', '+00:00')).timestamp() for s in stamps]
        yield kind(words), worked(times), words


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('--grep', default='')
    args = parser.parse_args()
    found = collections.defaultdict(list)
    for sort, hours, words in rows():
        if args.grep.lower() in words.lower():
            found[sort].append((hours, words))
    for sort, seen in sorted(found.items()):
        print(f'{sort}: {len(seen)} agents, {sum(h for h, _ in seen):.1f} hours')
        for hours, words in sorted(seen, reverse=True):
            print(f'  {hours:5.2f} {words[:70]}')


if __name__ == '__main__':
    main()
