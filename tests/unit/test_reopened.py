"""tools/daybook/reopened.py: a document printed by two commands is counted as opened twice; its words in one are not."""
import json

from tools.daybook import reopened as R

A = " ".join(f"alpha{i}" for i in range(300))
B = " ".join(f"beta{i}" for i in range(300))


def log(*outs):
    return [json.dumps({"message": {"content": [{"type": "tool_result", "content": o}]}}) for o in outs]


def test_twice_and_once():
    docs = {"a": f"<p>{A}</p>", "b": B, "short": "too short to test"}
    lines = log([{"type": "text", "text": A.replace(" ", "\n")}], B, "nothing", A) + ["not json", json.dumps({"message": None})]
    assert R.count(lines, docs) == (2, 2, 1)


def test_never_opened():
    assert R.count(log("other words"), {"a": A}) == (1, 0, 0)


def test_the_command_itself_does_not_count():
    line = json.dumps({"message": {"content": [{"type": "tool_use", "input": {"command": A}}]}})
    assert R.count([line], {"a": A}) == (1, 0, 0)


def test_a_newspapers_items():
    copy = "##### 1960-02-20 p. 1 (1 items)\n\n=== One\n" + "甲乙丙丁" * 5 + "戊己庚辛" * 10 + "\n##### 1960-02-20 p. 2 (1 items)\n\n=== Two\nshort\n"
    docs = R.items(copy)
    assert list(docs) == ["p. 1 One", "p. 2 Two"]
    assert R.openings(log(copy, copy, "x"), docs, 40, 20) == {"p. 1 One": 2}
