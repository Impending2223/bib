#!/usr/bin/env python3
"""The pinyin a reader wrote, held against the characters after it (L7 [775c]; the owner, Dec. 22, 2026: one Haiku
reader and this script for the lists of Chinese titles).

    python3 tools/works/zh_pinyin_check.py PATCH...     '"Pinyin" 漢字' or '*Pinyin* 漢字' in a patch's words

STYLE
1. Letters only: capitals, spaces, apostrophes, punctuation and tones are not compared (zh_pinyin.py divides words).
   ü may be written ü, u or v.
2. A character passes with any of its readings in pypinyin (行 hang, xing), so a wrong reading of such a character is
   not caught. A number in figures passes in figures or in words (30周年 "sanshi zhounian"). The first place the letters part from the characters is printed, with the machine's pinyin.
3. A title in English before its characters (the line's form, L4 [5232]) is not looked at: words of which fewer than
   four in five are pinyin syllables. A title wholly in another language is passed over with it. Exit 1 where anything
   is printed.
Needs pypinyin (requirements-dev.txt)."""
import functools
import re
import sys
import unicodedata

import yaml
from pypinyin import Style, lazy_pinyin, pinyin
from pypinyin.pinyin_dict import pinyin_dict

H = "㐀-䶿一-鿿々〇"
PAIR = re.compile(rf"(?:\"([^\"\n]+)\"|\*([^*\n]+)\*) ([《〈“「『]?[{H}](?:[{H}\d、，。：；·・“”‘’「」『』《》〈〉（）！？!?—－\-%％… ]*[{H}\d》〉”’」』）])?(?: ?\([{H}]+\))?)")


def flat(s):
    s = unicodedata.normalize("NFD", s.lower().replace("ü", "v").replace("ǚ", "v"))
    return re.sub(r"[^a-z0-9]", "", s)


def readings(ch):
    out = set()
    for r in pinyin(ch, style=Style.NORMAL, heteronym=True, v_to_u=False)[0]:
        out |= {r, r.replace("v", "u")}
    return {flat(r) for r in out}


def number(d):
    say = lambda t: "".join(lazy_pinyin(t))
    zh, n = "零一二三四五六七八九", int(d)
    out = {d, say("".join(zh[int(c)] for c in d))}
    if 10 <= n < 100:
        out.add(say(("" if n < 20 else zh[n // 10]) + "十" + (zh[n % 10] if n % 10 else "")))
    return out


def parts_at(latin, zh):
    """The index of the character where no reading fits what is left of the letters; None where all fit."""
    text, chars = flat(latin), re.findall(rf"[{H}]|[0-9]+", unicodedata.normalize("NFKC", zh))
    at = {0}
    for i, ch in enumerate(chars):
        opts = number(ch) if ch.isdigit() else readings(ch)
        nxt = {p + len(r) for p in at for r in opts if r and text.startswith(r, p)}
        if not nxt:
            return i
        at = nxt
    return None if len(text) in at else len(chars)


@functools.lru_cache(None)
def syllables():
    return frozenset(flat(r) for c, v in pinyin_dict.items() if 0x4E00 <= c < 0x9FA6 for r in v.split(","))


def is_pinyin(latin):
    """Four in five of the words divide into pinyin syllables (STYLE 3)."""
    ws = [w for w in re.findall(r"[^\W\d_]+", latin.replace("'", "").replace("’", ""))]

    def ok(w):
        at = {0}
        for i in range(len(w)):
            if i in at:
                at |= {i + k for k in range(1, 7) if w[i:i + k] in syllables() and i + k <= len(w)}
        return len(w) in at
    return bool(ws) and sum(ok(flat(w)) for w in ws) >= 0.8 * len(ws)


def words(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for v in x.values():
            yield from words(v)
    elif isinstance(x, list):
        for v in x:
            yield from words(v)


def main(paths):
    bad = seen = 0
    for p in paths:
        for op in (yaml.load(open(p, encoding="utf-8"), Loader=yaml.CSafeLoader) or {}).get("ops") or []:
            body = next(iter(op.values()))
            eid = body.get("id") or (body.get("entry") or {}).get("id")
            for t in words(body):
                for m in PAIR.finditer(t):
                    latin, zh = m.group(1) or m.group(2), re.sub(r" \d+$", "", m.group(3))
                    if not is_pinyin(latin):
                        continue
                    seen += 1
                    i = parts_at(latin, zh)
                    if i is not None:
                        bad += 1
                        print(f"{eid}\t{latin}\t{zh}\tparts at character {i + 1}; machine: {' '.join(lazy_pinyin(zh))}")
    print(f"{seen} titles, {bad} to look at")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
