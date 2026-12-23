#!/usr/bin/env python3
"""The pinyin a reader wrote, held against the characters after it (L7 [775c]; the owner, Dec. 22, 2026: one Haiku
reader and this script for the lists of Chinese titles).

    python3 tools/works/zh_pinyin_check.py PATCH...     '"Pinyin" 漢字' or '*Pinyin* 漢字' in a patch's words

STYLE
1. Letters only: capitals, spaces, apostrophes, punctuation and tones are not compared (zh_pinyin.py divides words).
   ü may be written ü, u or v.
2. A character passes with any of its readings in pypinyin (行 hang, xing), so a wrong reading of such a character is
   not caught. A number in figures passes in figures or in words (30周年 "sanshi zhounian"). The first place the letters part from the characters is printed, with the machine's pinyin.
3. A foreign name in its own spelling before characters (*Blitz* 闪电报) is printed too, where it looks like pinyin at
   its first letters or not: a reader settles it. Exit 1 where anything is printed.
Needs pypinyin (requirements-dev.txt)."""
import re
import sys
import unicodedata

import yaml
from pypinyin import Style, lazy_pinyin, pinyin

H = "㐀-䶿一-鿿々〇"
PAIR = re.compile(rf"(?:\"([^\"\n]+)\"|\*([^*\n]+)\*) ([《〈“]?[{H}][{H}\d、，。：；·・“”‘’「」『』《》〈〉（）()！？!?—－\-〇%％—… ]*)")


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
                    latin, zh = m.group(1) or m.group(2), re.sub(r"[ (（]+\d*$", "", m.group(3))
                    seen += 1
                    i = parts_at(latin, zh)
                    if i is not None:
                        bad += 1
                        print(f"{eid}\t{latin}\t{zh}\tparts at character {i + 1}; machine: {' '.join(lazy_pinyin(zh))}")
    print(f"{seen} titles, {bad} to look at")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
