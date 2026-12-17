"""Every season word a Chinese source gives, placed by the Chinese reckoning (C6 [69ba]; the owner's answer of Dec. 15,
2026 to item 13 of archive/proposals/old-rulings-short-list.md, over old minor ruling 158; notes/guide/entries.md,
"Loose dates"). Nothing is read from a source and nothing is cited: each entry changed carries "Check: the season's
days." until an authority on the Chinese calendar is read (queue: "An authority on the Chinese seasons").

    python3 tools/dates/chinese_seasons.py            a dry run: each change, and the counts
    python3 tools/dates/chinese_seasons.py --write    the calendar's files rewritten in place, and the list for a
                                                      reader written (LIST)
    --root DIR                                        another checkout, or a copy

STYLE
1. In scope: a calendar entry whose `when` names a season (spring, summer, autumn, fall, winter; not the Spring
   Festival) and does not yet say "(Chinese seasons)".
2. A Chinese source (source_kind): the note quotes a season's character (春 夏 秋 冬; 春节 is a festival, not a
   season), or every work it cites by card before "Made public:" is a Chinese-language card: characters in the
   card, or, on an entry of a China thread, a translated title (`trans`) in a card with none. A note that cites Chinese and other cards is "mixed": which gave the season is for a reader (LIST).
   Any other note is left: its season is the house's (the equinox or solstice).
3. The Chinese seasons by month (the guide: they open about six weeks before the equinox or solstice; early winter
   is November): spring February to April, summer May to July, autumn August to October, winter November to
   January. Early, mid-, late: the season's first, second, third month. A late winter is January of the next year.
4. A year-dated entry ("1961, early winter"; "1961, autumn's end"; "1963–64, winter"; "1965, by spring"): `at`
   becomes `before YYYY-MM`, the month the season or its third opens (the month form: the days wait for the
   authority). A late winter, or any wording this does not read ("winter–spring", "spring or early summer"), goes to
   LIST.
5. A month-dated entry ("Mar., in spring"; "Oct., late autumn"): where the month lies in the Chinese season (and in
   its third, where one is named), the date stands and its `at` goes: the `when` names nothing but the season, so
   the `at` came from the house's equinox or solstice, and the Chinese season fills the month. Where it does not, and the note says the month is the house's ("Check: the month"), the
   entry moves to the season's month: `date` and the month in `when`; `check` then asks for the entry in its new
   month's file, a move made by hand (one entry on Dec. 17, 2026, `cal.1961-12.china-agriculture`). Otherwise LIST.
6. `when` takes " (Chinese seasons)"; `n` takes "Check: the season's days." at its end, once.
7. Only the entry's `when`, `date`, `at` and `n` lines change, as text; the rest of the file is left byte for byte.
"""
import argparse
import glob
import os
import re
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))

LIST = os.path.join("notes", "dates", "chinese-seasons-for-reader.tsv")
CHECK = "Check: the season's days."
SEASON_RE = re.compile(r"\b(spring|summer|autumn|fall|winter)\b", re.I)
START = {"spring": 2, "summer": 5, "autumn": 8, "fall": 8, "winter": 11}
THIRD = {"early": 0, "mid": 1, "late": 2}
CJK = re.compile(r"[\u3400-\u9fff]")
ZH_SEASON = re.compile(r"[春夏秋冬]")
LINK = re.compile(r"\[\[(w\.[^\]]+)\]\]")
MONTHS = ["Jan.", "Feb.", "Mar.", "Apr.", "May", "June", "July", "Aug.", "Sept.", "Oct.", "Nov.", "Dec."]
NOT_SOURCE = re.compile(r"\b(Made public|Printed for internal circulation|Circulated in|To check|See \[\[|Names:|Check:)")


def card_langs(root):
    """{card id or alias: 'zh' where the card has characters, 'foreign' where it has a translated title (`trans`) and
    none, else False}."""
    out = {}
    for f in sorted(glob.glob(os.path.join(root, "works", "*.yaml"))):
        with open(f, encoding="utf-8") as fh:
            d = yaml.safe_load(fh) or {}
        for w in d.get("cards") or []:
            if isinstance(w, dict) and "id" in w:
                zh = bool(CJK.search(repr({k: v for k, v in w.items() if k not in ("n", "id")})))
                lang = "zh" if zh else ("foreign" if w.get("trans") else False)
                for k in [w["id"]] + list(w.get("aliases") or []):
                    out[k] = lang
    return out


def source_kind(n, langs, thread=""):
    """'zh', 'mixed' or None (STYLE 2)."""
    n = n or ""
    if ZH_SEASON.search(re.sub("春[节節]", "", n)):
        return "zh"
    m = NOT_SOURCE.search(n)
    head = n[:m.start()] if m else n
    cards = LINK.findall(head)
    if not cards:
        return "zh" if CJK.search(head) else None
    china = str(thread).startswith("china")
    zh = [langs.get(c) == "zh" or (langs.get(c) == "foreign" and china) for c in cards]
    if all(zh):
        return "zh"
    return "mixed" if any(zh) else None


def parse_q(q):
    """(season, third or None, 'by' or '') from a `when`'s words after the date, or None where not read."""
    q = q.strip().lower()
    q = re.sub(r"^(in|the) ", "", q)
    m = re.fullmatch(r"(by )?(?:(early|mid-?|late) )?(spring|summer|autumn|fall|winter)(?:, (early|mid|late))?"
                     r"(?:'s end)?", q)
    if not m:
        return None
    by, pre, s, post = m.group(1), m.group(2), m.group(3), m.group(4)
    if pre and post:
        return None
    third = (pre or post or "").rstrip("-") or None
    if q.endswith("'s end"):
        if third:
            return None
        third = "late"
    return s, third, "by" if by else ""


def season_month(y, s, third):
    """(year, month) the season, or its third, opens in."""
    m = START[s] + (THIRD[third] if third else 0)
    return (y + 1, m - 12) if m > 12 else (y, m)


def in_season(month, s, third):
    ms = [((START[s] + i - 1) % 12) + 1 for i in range(3)]
    return month == ms[THIRD[third]] if third else month in ms


def plan(e, langs):
    """(changes {field: new value or None to drop}, reason) or (None, reason): reason 'changed', a reason for LIST,
    or None (not in scope)."""
    w = str(e.get("when") or "")
    if not SEASON_RE.search(w) or "Chinese seasons" in w or re.search(r"spring festival", w, re.I):
        return None, None
    kind = source_kind(e.get("n"), langs, e.get("thread") or "")
    if kind is None:
        return None, None
    if kind == "mixed":
        return None, "Chinese and other works cited: which gives the season"
    d = str(e.get("date") or "")
    n = e.get("n") or ""
    addn = n if CHECK in n else (n.rstrip() + " " + CHECK).strip()
    if re.fullmatch(r"\d{4}", d):
        m = re.fullmatch(r"(\d{4})(?:–\d{2})?, (.+)", w)
        p = parse_q(m.group(2)) if m and int(m.group(1)) == int(d) else None
        if not p:
            return None, "a wording the script does not read"
        s, third, _ = p
        y, mo = season_month(int(d), s, third)
        if y != int(d):
            return None, "a late winter: January of the next year"
        return {"when": w + " (Chinese seasons)", "at": f"before {d}-{mo:02d}", "n": addn}, "changed"
    m = re.fullmatch(r"(\d{4})-(\d{2})", d)
    if m:
        mw = re.fullmatch(r"([A-Z][a-z]+\.?), (.+)", w)
        p = parse_q(mw.group(2)) if mw else None
        if not p or p[2]:
            return None, "a wording the script does not read"
        s, third, _ = p
        y, mo = int(m.group(1)), int(m.group(2))
        ch = {"when": w + " (Chinese seasons)", "n": addn}
        if in_season(mo, s, third):
            if e.get("at"):
                ch["at"] = None
            return ch, "changed"
        if "Check: the month" in n:
            ny, nm = season_month(y, s, third)
            if ny != y:
                return None, "a late winter: January of the next year"
            ch["date"] = f"{y}-{nm:02d}"
            ch["when"] = MONTHS[nm - 1] + w[len(mw.group(1)):] + " (Chinese seasons)"
            ch["at"] = None
            return ch, "changed"
        return None, "the month is outside the Chinese season"
    return None, None


def _scalar(v):
    """A plain scalar where YAML reads it back as the same string, else single-quoted."""
    plain = str(v)
    try:
        ok = yaml.safe_load(plain) == plain and ": " not in plain and " #" not in plain
    except yaml.YAMLError:
        ok = False
    return plain if ok and plain[:1] not in "'\"*[{&!|>%@`" else "'" + plain.replace("'", "''") + "'"


def apply_block(lines, ch):
    """The entry's lines with the changes made (STYLE 7)."""
    out, seen = [], set()
    for ln in lines:
        m = re.match(r"    (when|date|at|n): ", ln)
        if m and m.group(1) in ch:
            f = m.group(1)
            seen.add(f)
            if ch[f] is None:
                continue
            out.append(f"    {f}: " + _scalar(ch[f]))
            continue
        out.append(ln)
        if ln.startswith("    date: ") and "at" in ch and ch["at"] is not None and not any(
                x.startswith("    at: ") for x in lines):
            out.append("    at: " + _scalar(ch["at"]))
            seen.add("at")
    return out


def change_file(text, langs):
    """(new text, [(id, when, reason)])."""
    data = yaml.safe_load(text) or {}
    byid = {e["id"]: e for e in data.get("entries") or [] if isinstance(e, dict)}
    lines = text.split("\n")
    out, log, i = [], [], 0
    while i < len(lines):
        m = re.match(r"  - id: (\S+)$", lines[i])
        if not m:
            out.append(lines[i])
            i += 1
            continue
        j = i + 1
        while j < len(lines) and not re.match(r"  - id: ", lines[j]) and not re.match(r"\S", lines[j]):
            j += 1
        block = lines[i:j]
        e = byid.get(m.group(1))
        if e is not None:
            ch, why = plan(e, langs)
            if why:
                log.append((e["id"], str(e.get("when")), why))
            if ch:
                block = apply_block(block, ch)
        out += block
        i = j
    return "\n".join(out), log


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--root", default=os.path.dirname(os.path.dirname(HERE)))
    a = ap.parse_args(argv)
    langs = card_langs(a.root)
    allog = []
    for f in sorted(glob.glob(os.path.join(a.root, "lists", "cal", "*.yaml"))):
        with open(f, encoding="utf-8") as fh:
            text = fh.read()
        new, log = change_file(text, langs)
        allog += log
        if a.write and new != text:
            with open(f, "w", encoding="utf-8") as fh:
                fh.write(new)
    rows = [r for r in allog if r[2] != "changed"]
    for r in allog:
        print("\t".join(r))
    if a.write:
        os.makedirs(os.path.join(a.root, os.path.dirname(LIST)), exist_ok=True)
        with open(os.path.join(a.root, LIST), "w", encoding="utf-8") as fh:
            fh.write("id\twhen\twhy the script left it\n")
            for r in rows:
                fh.write("\t".join(r) + "\n")
    print("changed", sum(1 for r in allog if r[2] == "changed"), "for a reader", len(rows), file=sys.stderr)


if __name__ == "__main__":
    main()
