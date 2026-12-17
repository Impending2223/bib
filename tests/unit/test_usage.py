import json
import os
import sys

import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "workflow"))
import usage  # noqa: E402


def line(mid, out, cr, tools=0, model=None, fresh=1, write=10, w1h=None, iterations=None):
    u = {"input_tokens": fresh, "output_tokens": out, "cache_read_input_tokens": cr,
         "cache_creation_input_tokens": write}
    if w1h is not None:
        u["cache_creation"] = {"ephemeral_1h_input_tokens": w1h, "ephemeral_5m_input_tokens": write - w1h}
    if iterations is not None:
        u["iterations"] = iterations
    m = {"id": mid, "role": "assistant", "usage": u, "content": [{"type": "tool_use"}] * tools}
    if model:
        m["model"] = model
    return json.dumps({"message": m})


def test_each_reply_once():
    t = usage.usage([line("a", 100, 1000, 1), line("a", 100, 1000, 1), line("b", 50, 2000), "not json"])
    assert t["output"] == 150 and t["cache_read"] == 3000 and t["cache_write"] == 20 and t["input"] == 2
    assert t["calls"] == 2
    assert t["unpriced"] == 2 and t["weighted"] is None and t["dollars"] == 0


def test_model_keys():
    assert usage.model_key("claude-sonnet-5-5") == "sonnet-5-5"
    assert usage.model_key("claude-opus-5-5[1m]") == "opus-5-5"
    assert usage.model_key("claude-haiku-5-5") == "haiku-5-5"
    assert usage.model_key("haiku") == "haiku-5-5"
    assert usage.model_key("claude-sonnet-5") == "sonnet-5"
    assert usage.model_key("claude-sonnet-5-20260101") == "sonnet-5"
    assert usage.model_key("gpt") is None


def test_cache_read_a_twentieth_for_sonnet_and_opus():
    for model, inp in (("claude-sonnet-5-5", 2.0), ("claude-opus-5-5", 4.0)):
        t = usage.usage([line("a", 0, 1_000_000, model=model, fresh=0, write=0)])
        assert t["dollars"] == pytest.approx(inp / 20)
        assert t["weighted"] == 50_000  # a twentieth of a million, in fresh-input tokens


def test_cache_read_a_tenth_for_haiku_under_the_step():
    t = usage.usage([line("a", 0, 90_000, model="claude-haiku-5-5", fresh=0, write=0)])
    assert t["dollars"] == pytest.approx(90_000 * 0.01 / 1e6)
    assert t["weighted"] == 9_000 and t["over_step"] == 0


def test_haiku_step_prices_the_whole_request_higher():
    # 99,000 read + 2,000 fresh + 0 written = 101,000: over the step; output at the higher card too
    t = usage.usage([line("a", 1000, 99_000, model="claude-haiku-5-5", fresh=2000, write=0)])
    assert t["over_step"] == 1
    assert t["dollars"] == pytest.approx((2000 * 0.50 + 99_000 * 0.05 + 1000 * 2.50) / 1e6)
    # weighted in Haiku's own fresh-input units under the step: five times the tokens' low-card weight
    assert t["weighted"] == round((2000 * 0.50 + 99_000 * 0.05 + 1000 * 2.50) / 0.10)


def test_haiku_step_counts_cache_writes():
    t = usage.usage([line("a", 0, 50_000, model="claude-haiku-5-5", fresh=0, write=50_001)])
    assert t["over_step"] == 1
    t = usage.usage([line("a", 0, 50_000, model="claude-haiku-5-5", fresh=0, write=50_000)])
    assert t["over_step"] == 0


def test_one_hour_writes_at_twice_input():
    t = usage.usage([line("a", 0, 0, model="claude-sonnet-5-5", fresh=0, write=1_000_000, w1h=1_000_000)])
    assert t["dollars"] == pytest.approx(4.0)
    t = usage.usage([line("a", 0, 0, model="claude-sonnet-5-5", fresh=0, write=1_000_000)])
    assert t["dollars"] == pytest.approx(2.5)  # no breakdown: the 5-minute price


def test_iterations_priced_one_by_one():
    its = [{"input_tokens": 0, "output_tokens": 0, "cache_read_input_tokens": 60_000,
            "cache_creation_input_tokens": 0},
           {"input_tokens": 0, "output_tokens": 0, "cache_read_input_tokens": 60_000,
            "cache_creation_input_tokens": 0}]
    t = usage.usage([line("a", 0, 120_000, model="claude-haiku-5-5", fresh=0, write=0, iterations=its)])
    assert t["over_step"] == 0 and t["requests"] == 2
    assert t["dollars"] == pytest.approx(120_000 * 0.01 / 1e6)


def test_model_given_where_replies_name_none():
    t = usage.usage([line("a", 0, 1_000_000, fresh=0, write=0)], model="opus")
    assert t["dollars"] == pytest.approx(0.20) and t["unpriced"] == 0


def test_mixed_models_no_weighted():
    t = usage.usage([line("a", 0, 1000, model="claude-opus-5-5"), line("b", 0, 1000, model="claude-haiku-5-5")])
    assert t["weighted"] is None and set(t["models"]) == {"opus-5-5", "haiku-5-5"}
