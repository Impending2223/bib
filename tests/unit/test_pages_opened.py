"""tools/docreads/pages_opened.py: which pages an agent opened, by its transcript."""
import json

from tools.docreads import pages_opened as p

PAGE = '==== PDF p. %d ====\n' + 'x' * 2000


def use(key, name, given, result=None):
    lines = [json.dumps({'message': {'content': [{'type': 'tool_use', 'id': key, 'name': name, 'input': given}]}})]
    if result is not None:
        lines.append(json.dumps({'message': {'content': [
            {'type': 'tool_result', 'tool_use_id': key, 'content': result}]}}))
    return lines


RUN = (use('a', 'Bash', {'command': 'sed text.txt'}, PAGE % 7 + PAGE % 8 + PAGE % 9)
       + use('b', 'Bash', {'command': 'grep PDF text.txt'}, '==== PDF p. 7 ====\n==== PDF p. 8 ====')
       + use('c', 'Read', {'file_path': 'img/p-0007.png'}, 'image')
       + use('d', 'Bash', {'command': 'python3 show.py'}, 'y' * 5000)
       + use('e', 'SubagentHandback', {'message': 'done'})
       + use('f', 'Bash', {'command': 'sed text.txt'}, PAGE % 8 + PAGE % 8)
       + ['not json'])


def test_the_pages_of_each_part_and_what_was_opened_once_or_never():
    first, second = p.parts(p.uses(RUN))
    assert [(i, sorted(opened), bare) for i, opened, bare in first] == [(0, [7, 8, 9], False), (2, [7], False),
                                                                        (3, [], True)]
    assert p.opened_once(first, [7, 8, 9, 10]) == ([10], [8, 9])
    assert p.opened_once(second, [7, 8]) == ([7], [8])


def test_a_list_of_headings_opens_no_page():
    assert p.pages('Bash', '{}', '==== PDF p. 7 ====') == set()
