"""What each agent of a session cost, from the transcripts on this machine.

    python3 tools/agents/cost.py [DIR] [--grep WORDS]

DIR is the session's directory under ~/.claude/projects/ (default: the newest one with a `subagents` directory). A row
an agent: the assignment it was given, its model, its turns; tokens written out, sent afresh (written to the cache) and
sent again (read from it), in thousands; the lapses, turns at which a context of over 60,000 tokens was sent afresh
because the wait before them outlasted the cache; and the dollars at list price, each reply priced by its own model
(`tools/workflow/usage.py`, PRICES). Divide by the entries added to compare readings.
"""
import argparse
import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'workflow'))
import usage as prices  # noqa: E402


def rows(directory):
    for path in glob.glob(os.path.join(directory, 'subagents', '**', '*.jsonl'), recursive=True):
        turns, dollars, first, model = {}, {}, '', ''
        with open(path, encoding='utf-8') as handle:
            for line in handle:
                try:
                    record = json.loads(line)
                except ValueError:
                    continue
                message = record.get('message') or {}
                if not first and record.get('type') == 'user':
                    content = message.get('content') or ''
                    first = content if isinstance(content, str) else ' '.join(
                        part.get('text', '') for part in content if isinstance(part, dict))
                usage = message.get('usage')
                if usage and message.get('id'):
                    model = message.get('model', '')
                    key = prices.model_key(model)
                    dollars[message['id']] = prices.price(usage, key)[0] if key else 0.0
                    turns[message['id']] = [usage.get(key) or 0 for key in (
                        'output_tokens', 'cache_creation_input_tokens', 'cache_read_input_tokens')]
        if not turns:
            continue
        seen = list(turns.values())
        out, fresh, again = (sum(turn[k] for turn in seen) for k in range(3))
        lapses = [turn[1] for turn in seen[1:] if turn[1] > 60000 and turn[1] > turn[2]]
        name = re.search(r'(?:assign|sheets)/([\w.-]+)\.md', first)
        yield (name[1] if name else ' '.join(first.split())[:44], model.replace('claude-', ''), len(seen), out, fresh,
               again, len(lapses), sum(dollars.values()))


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('dir', nargs='?')
    parser.add_argument('--grep', default='')
    args = parser.parse_args()
    found = glob.glob(os.path.expanduser('~/.claude/projects/*/*/subagents'))
    directory = args.dir or (os.path.dirname(max(found, key=os.path.getmtime)) if found else '')
    if not directory:
        raise SystemExit('no session with agents found under ~/.claude/projects')
    print(f"{'agent':44} {'model':12} {'turns':>5} {'out k':>6} {'fresh k':>8} {'again k':>8} {'lapses':>6} {'dollars':>8}")
    for name, model, turns, out, fresh, again, lapses, cost in sorted(rows(directory)):
        if args.grep.lower() in name.lower():
            print(f'{name[:44]:44} {model[:12]:12} {turns:5} {out / 1e3:6.0f} {fresh / 1e3:8.0f} {again / 1e3:8.0f} '
                  f'{lapses:6} {cost:8.2f}')


if __name__ == '__main__':
    main()
