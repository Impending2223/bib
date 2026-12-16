"""STYLE: an agent run's real token use, from its transcript (the JSONL the harness writes for a background agent).
Reads only.

    python3 tools/workflow/usage.py TRANSCRIPT [TRANSCRIPT...]

1. Each model reply is counted once (by its message id: a reply can stand on several lines of the transcript).
2. Printed: tool calls; fresh input, cache reads, cache writes and output tokens; and a weighted total in units of
   fresh input, by the usual price ratios: a cache read 0.1, a cache write 1.25, output 5. The weighted total is the
   measure of cost; the figure the harness reports when an agent ends ("subagent_tokens") is not: it leaves out most
   of a long run's reading (found Dec. 16, 2026, trial A; notes/workflow-trial.md).
3. Models are not weighted against each other: compare Sonnet with Sonnet and Opus with Opus.
"""
import json
import sys

WEIGHTS = {"input": 1.0, "cache_read": 0.1, "cache_write": 1.25, "output": 5.0}


def usage(lines):
    t = {"calls": 0, "input": 0, "cache_read": 0, "cache_write": 0, "output": 0}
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
            t["input"] += u.get("input_tokens", 0)
            t["cache_read"] += u.get("cache_read_input_tokens", 0)
            t["cache_write"] += u.get("cache_creation_input_tokens", 0)
            t["output"] += u.get("output_tokens", 0)
        c = m.get("content")
        if isinstance(c, list) and m.get("role") == "assistant":
            t["calls"] += sum(1 for b in c if isinstance(b, dict) and b.get("type") == "tool_use")
    t["weighted"] = round(sum(t[k] * w for k, w in WEIGHTS.items()))
    return t


def main(argv):
    for p in argv:
        with open(p) as f:
            t = usage(f)
        print("%s\tcalls %d\tinput %d\tcache read %d\tcache write %d\toutput %d\tweighted %d"
              % (p, t["calls"], t["input"], t["cache_read"], t["cache_write"], t["output"], t["weighted"]))


if __name__ == "__main__":
    main(sys.argv[1:])
