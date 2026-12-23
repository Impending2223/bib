"""STYLE: an agent run's real token use and its price, from its transcript (the JSONL the harness writes for a
background agent). Reads only.

    python3 tools/workflow/usage.py TRANSCRIPT [TRANSCRIPT...]
    python3 tools/workflow/usage.py --model haiku TRANSCRIPT      # a transcript whose replies name no model

1. Each model reply is counted once (by its message id: a reply can stand on several lines of the transcript, each
   with the same usage).
2. Each reply is priced by its own model (the reply's `model`, or --model where the reply names none), at the list
   prices in PRICES: fresh input, cache writes (5-minute and 1-hour, from the reply's `cache_creation` breakdown;
   a write with no breakdown is taken as 5-minute, the API's default), cache reads at the model's own cache price
   (a twentieth of fresh input for Opus and Sonnet 5.5 and 5.6, a tenth for the rest), and output.
3. Haiku 5.5 is priced request by request: a request whose prompt (fresh input, cache reads and cache writes
   together) is over 100,000 tokens pays the higher card for all of its tokens, output included. Where a reply's
   usage lists several `iterations` (several requests behind one reply), each is priced on its own.
4. Printed for each transcript: tool calls; fresh input, cache reads, cache writes, output; Haiku requests over the
   step; dollars; and "weighted": dollars over the model's own fresh-input price, in tokens (for Haiku, the price
   under the step). Weighted tokens compare runs of one model; dollars compare models. With several transcripts, a
   total line follows.
5. The prices: Anthropic's pricing page (platform.claude.com/docs/en/about-claude/pricing), read Dec. 16, 2026.
   Sonnet 5.6 and Opus 5.6 read there Dec. 23, 2026: until then the script took them for Sonnet 5 and Opus 5, whose
   cache reads cost more, and so priced their runs too high. A model of a new number needs a row of its own.
   The old script weighed every cache read at a tenth and every cache write at 1.25 for all models (corrected Dec.
   16, 2026, work/proposals/model-trials.md, section 8).
"""
import json
import sys

STEP = 100_000  # Haiku 5.5: a prompt over this many tokens pays the higher card

# dollars a million tokens: input, 5-minute cache write, 1-hour cache write, cache read, output
PRICES = {
    "opus-5-6": {"input": 4.0, "write_5m": 5.0, "write_1h": 8.0, "cache_read": 0.20, "output": 20.0},
    "sonnet-5-6": {"input": 2.0, "write_5m": 2.50, "write_1h": 4.0, "cache_read": 0.10, "output": 10.0},
    "opus-5-5": {"input": 4.0, "write_5m": 5.0, "write_1h": 8.0, "cache_read": 0.20, "output": 20.0},
    "sonnet-5-5": {"input": 2.0, "write_5m": 2.50, "write_1h": 4.0, "cache_read": 0.10, "output": 10.0},
    "haiku-5-5": {"input": 0.10, "write_5m": 0.125, "write_1h": 0.20, "cache_read": 0.01, "output": 0.50},
    "haiku-5-5-over": {"input": 0.50, "write_5m": 0.625, "write_1h": 1.0, "cache_read": 0.05, "output": 2.50},
    "opus-5": {"input": 5.0, "write_5m": 6.25, "write_1h": 10.0, "cache_read": 0.50, "output": 25.0},
    "sonnet-5": {"input": 2.0, "write_5m": 2.50, "write_1h": 4.0, "cache_read": 0.20, "output": 10.0},
}
SHORT = {"opus": "opus-5-6", "sonnet": "sonnet-5-6", "haiku": "haiku-5-5"}


def model_key(name):
    """'claude-sonnet-5-5', 'sonnet' or 'claude-haiku-5-5[1m]' -> a key of PRICES, or None."""
    if not name:
        return None
    n = name.lower().split("[")[0]
    if n in SHORT:
        return SHORT[n]
    n = n.replace("claude-", "", 1)
    for k in sorted(PRICES, key=len, reverse=True):
        if k.endswith("-over"):
            continue
        if n == k or n.startswith(k + "-"):
            return k
    return None


def price(u, key):
    """One request's usage dict -> (dollars, over the Haiku step?). key: a model key of PRICES."""
    fresh = u.get("input_tokens", 0) or 0
    read = u.get("cache_read_input_tokens", 0) or 0
    write = u.get("cache_creation_input_tokens", 0) or 0
    out = u.get("output_tokens", 0) or 0
    cc = u.get("cache_creation") or {}
    w1h = cc.get("ephemeral_1h_input_tokens", 0) or 0
    w5m = write - w1h if cc else write
    over = key == "haiku-5-5" and fresh + read + write > STEP
    p = PRICES[key + "-over" if over else key]
    dollars = (fresh * p["input"] + w5m * p["write_5m"] + w1h * p["write_1h"] + read * p["cache_read"]
               + out * p["output"]) / 1e6
    return dollars, over


def usage(lines, model=None):
    """Transcript lines -> totals. model: the model to assume where a reply names none ('haiku', 'claude-...')."""
    t = {"calls": 0, "input": 0, "cache_read": 0, "cache_write": 0, "output": 0, "dollars": 0.0, "over_step": 0,
         "requests": 0, "unpriced": 0, "models": {}}
    seen = set()
    for line in lines:
        try:
            d = json.loads(line)
        except ValueError:
            continue
        m = d.get("message")
        if not isinstance(m, dict):
            continue
        u = m.get("usage")
        if u and m.get("id") not in seen:
            seen.add(m.get("id"))
            t["input"] += u.get("input_tokens", 0) or 0
            t["cache_read"] += u.get("cache_read_input_tokens", 0) or 0
            t["cache_write"] += u.get("cache_creation_input_tokens", 0) or 0
            t["output"] += u.get("output_tokens", 0) or 0
            key = model_key(m.get("model")) or model_key(model)
            its = u.get("iterations") or []
            reqs = its if len(its) > 1 else [u]
            t["requests"] += len(reqs)
            if key is None:
                t["unpriced"] += len(reqs)
            else:
                t["models"][key] = t["models"].get(key, 0) + len(reqs)
                for r in reqs:
                    dl, over = price(r, key)
                    t["dollars"] += dl
                    t["over_step"] += over
        c = m.get("content")
        if isinstance(c, list) and m.get("role") == "assistant":
            t["calls"] += sum(1 for b in c if isinstance(b, dict) and b.get("type") == "tool_use")
    keys = list(t["models"])
    base = PRICES[keys[0]]["input"] if len(keys) == 1 else None
    t["weighted"] = round(t["dollars"] / base * 1e6) if base else None
    return t


def fmt(name, t):
    w = t["weighted"] if t["weighted"] is not None else "-"
    extra = ""
    if t["unpriced"]:
        extra += "\tunpriced requests %d (no model; give --model)" % t["unpriced"]
    if len(t["models"]) > 1:
        extra += "\tmodels %s" % ",".join(sorted(t["models"]))
    return ("%s\tcalls %d\tinput %d\tcache read %d\tcache write %d\toutput %d\tover step %d\tdollars %.2f\tweighted %s%s"
            % (name, t["calls"], t["input"], t["cache_read"], t["cache_write"], t["output"], t["over_step"],
               t["dollars"], w, extra))


def main(argv):
    model = None
    if argv[:1] == ["--model"]:
        model, argv = argv[1], argv[2:]
    total = None
    for p in argv:
        with open(p) as f:
            t = usage(f, model)
        print(fmt(p, t))
        if total is None:
            total = {k: (dict(v) if isinstance(v, dict) else v) for k, v in t.items()}
        else:
            for k, v in t.items():
                if k == "models":
                    for mk, n in v.items():
                        total["models"][mk] = total["models"].get(mk, 0) + n
                elif k != "weighted":
                    total[k] += v
    if total and len(argv) > 1:
        keys = list(total["models"])
        total["weighted"] = round(total["dollars"] / PRICES[keys[0]]["input"] * 1e6) if len(keys) == 1 else None
        print(fmt("total", total))


if __name__ == "__main__":
    main(sys.argv[1:])
