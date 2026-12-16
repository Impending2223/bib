import json
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "workflow"))
import usage  # noqa: E402


def line(mid, out, cr, tools=0):
    return json.dumps({"message": {"id": mid, "role": "assistant",
                                   "usage": {"input_tokens": 1, "output_tokens": out, "cache_read_input_tokens": cr,
                                             "cache_creation_input_tokens": 10},
                                   "content": [{"type": "tool_use"}] * tools}})


def test_each_reply_once_and_weighted():
    t = usage.usage([line("a", 100, 1000, 1), line("a", 100, 1000, 1), line("b", 50, 2000), "not json"])
    assert t["output"] == 150 and t["cache_read"] == 3000 and t["cache_write"] == 20 and t["input"] == 2
    assert t["weighted"] == round(2 + 300 + 25 + 750)
