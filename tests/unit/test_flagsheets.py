import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "workflow"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
import flagsheets  # noqa: E402


def test_blocks_and_cut():
    ents = {"a": {"id": "a", "thread": "t", "also": ["u"], "when": "Feb. 7", "c": "One  act.", "n": "Source."},
            "b": {"id": "b", "thread": "t", "when": "Feb. 7", "c": "Other.", "n": ""}}
    out = flagsheets.blocks([("a", ["b"]), ("a", ["missing"])], ents)
    assert out == ["## FLAG 1\nA\ta\tt+u\tFeb. 7\tOne act.\tsource: Source.\nB1\tb\tt\tFeb. 7\tOther.\tsource: "]
    assert flagsheets.cut(["x" * 10] * 4, 2) == [["x" * 10] * 2, ["x" * 10] * 2]
