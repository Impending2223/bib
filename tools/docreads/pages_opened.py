"""pages_opened.py: the pages of its source an agent opened, and how many at a time, by its own transcript.

    python3 -I tools/docreads/pages_opened.py AGENT.jsonl TEXT [--uses]

AGENT.jsonl is the agent's transcript (~/.claude/projects/<project>/<session>/subagents/, or the task's output file);
TEXT the run's text of the source, each page headed "==== PDF p. N ====". It answers two questions about a reader who
says every line was compared with its page: was each page opened a second time, after the first reading; and in passes
of how many pages. It only reads.

STYLE
1. A page is opened when a tool's result prints its heading, or when its image (a file name ending "-N.png") is read.
   A result under 1,500 letters is a search or a list of headings, not a page.
2. The transcript is cut at each hand-back (SubagentHandback): part 1 is the run as first handed in, part 2 what the
   reader did when it was sent back, and so on.
3. In part 1 a page opened once was read and not opened again for the comparison: those are listed. So is a page never
   opened. In a later part once is enough, and only "never opened" tells. A page counts once for each tool use, however often the result prints it.
4. What it cannot see: lines compared with pages printed earlier and still in the agent's context; pages printed
   without their headings, by a reader's own script (the uses are then listed with "?" when the command names TEXT or a script printed over 4,000
   letters: look at them with --uses before you call a page unchecked). A page opened again shows that it was opened, not how closely it was read.
"""
import argparse
import json
import re
import statistics

HEADING = re.compile(r'==== PDF p\. (\d+)')
IMAGE = re.compile(r'-0*(\d+)\.png"')


def uses(lines):
    """[(tool, input as text, result as text)] in order, from a transcript's lines."""
    order, results = [], {}
    for line in lines:
        try:
            content = (json.loads(line).get('message') or {}).get('content')
        except ValueError:
            continue
        for block in content if isinstance(content, list) else ():
            if block.get('type') == 'tool_use':
                order.append((block['id'], block['name'], json.dumps(block['input'], ensure_ascii=False)))
            elif block.get('type') == 'tool_result':
                results[block['tool_use_id']] = json.dumps(block.get('content'), ensure_ascii=False)
    return [(name, given, results.get(key, '')) for key, name, given in order]


def pages(name, given, result):
    """The pages one tool use opened (STYLE 1)."""
    image = IMAGE.search(given) if name == 'Read' else None
    if image:
        return {int(image[1])}
    return {int(p) for p in HEADING.findall(result)} if len(result) >= 1500 else set()


def parts(all_uses):
    """[[(index, pages, unnumbered)]] for each part of the transcript (STYLE 2)."""
    out = [[]]
    for i, (name, given, result) in enumerate(all_uses):
        if name == 'SubagentHandback':
            out.append([])
            continue
        opened = pages(name, given, result)
        bare = not opened and name == 'Bash' and len(result) > 4000
        if opened or bare:
            out[-1].append((i, opened, bare))
    return [part for k, part in enumerate(out) if part or k == 0]


def opened_once(part, whole):
    """(pages never opened, pages opened once) of `whole` in a part (STYLE 3)."""
    count = {p: sum(p in opened for _, opened, _ in part) for p in whole}
    return [p for p in whole if not count[p]], [p for p in whole if count[p] == 1]


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('transcript')
    parser.add_argument('text')
    parser.add_argument('--uses', action='store_true', help='list each tool use and its pages')
    args = parser.parse_args()
    with open(args.text, encoding='utf-8') as handle:
        whole = sorted({int(p) for p in HEADING.findall(handle.read())})
    with open(args.transcript, encoding='utf-8') as handle:
        found = parts(uses(handle))
    print(f'{len(whole)} pages, {whole[0]}-{whole[-1]}' if whole else 'the text has no page headings')
    for k, part in enumerate(found, 1):
        never, once = opened_once(part, whole)
        sizes = [len(opened) for _, opened, _ in part if opened]
        print(f'part {k}: {len(sizes)} openings, pages at a time: '
              + (f'median {statistics.median(sizes):g}, {min(sizes)} to {max(sizes)}' if sizes else 'none')
              + f'; long results without page numbers: {sum(bare for *_, bare in part)}')
        print('  never opened:', never or 'none')
        print('  opened once:', once or 'none') if k == 1 else None
        if args.uses:
            for i, opened, _ in part:
                print(f'  use {i}:', ' '.join(map(str, sorted(opened))) or '?')


if __name__ == '__main__':
    main()
