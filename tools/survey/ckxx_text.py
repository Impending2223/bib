"""The text of *Cankao xiaoxi* from cn.govopendata.com, cleaned, one file a month, for the shared Drive.

The owner, Dec. 22, 2026: the paper's text is put in a folder on the Drive before it is read, as OCR texts are.

    python3 tools/survey/ckxx_text.py 1960-02 --dir SCRATCH          # one month
    python3 tools/survey/ckxx_text.py 1960-01 --from 22 --dir SCRATCH

The upload is not done here.

STYLE (keep it):
 0. It fetches nothing since Dec. 30, 2026: the site disallows Anthropic's agents by name (robots.txt) and answers
    scripts with a bot check. It only cleans pages already in SCRATCH/pages (saved by hand, as DATE-P.html or, as a
    browser saves a whole page, DATE-P.mht: of that the text/html part is read). `clean(saved(f))` reads a page of the
    site's *Renmin ribao* too.
 1. Pages stay in SCRATCH only, never the repository (which is public). An
    issue whose page 1 the site lacks (404), and a later page it lacks, are listed in the file's head as not on the
    site; any other failure is listed apart and the run ends with status 1: run it again.
 2. The text is the site's, uncorrected: only its markup, menus and advertisements go. "##### DATE p. N (n items)"
    opens a page; "=== " opens an item, with its headline.
 3. The page's own list of contents gives the number of items; a page whose headlines are not all found again in its
    text is named on the screen. A page of one item has no such list: its first line is the headline.
 4. Python only, no package outside the standard library. Fetched pages are untrusted: they are read as text.
"""
import argparse
import calendar
import datetime
import email
import html
import os
import re
import sys

URL = "https://cn.govopendata.com/cankaoxiaoxi/{}/{}/"


def fetch(date, p, d):
    """The page's saved file, or why there is none."""
    for kind in ("html", "mht", "mhtml"):
        f = os.path.join(d, "pages", f"{date}-{p}.{kind}")
        if os.path.exists(f):
            return f, "200"
    return None, "not saved"


def saved(f):
    """A saved page's HTML: the file, or the first text/html part of a .mht."""
    with open(f, "rb") as fh:
        b = fh.read()
    if f.endswith((".mht", ".mhtml")):
        part = next(x for x in email.message_from_bytes(b).walk() if x.get_content_type() == "text/html")
        b = part.get_payload(decode=True)
    return b.decode("utf-8", "replace")


def clean(t):
    """The page's items as [(headline, [paragraph, ...])], and the number its contents list gives."""
    t = re.sub(r"(?s)<(script|style)\b.*?</\1>|<!--.*?-->", "", t)
    t = re.sub(r"(?i)<br[^>]*>|</p>", "\n", t)
    t = html.unescape(re.sub(r"&nbsp;?", " ", re.sub(r"<[^>]+>", "", t)))
    a = t.find("本页目录")
    one = a < 0
    if one:
        a = t.index("返回当日全部版面")
    b = t.find("查看同日", a)
    lines = [x.strip(" \t\r\u3000\xa0") for x in t[a:b if b > 0 else None].split("\n")]
    lines = [x for x in lines if x]
    if one:
        lines = [x for x in lines[1:] if x != "后一天同版" and not re.fullmatch(r"\d{4}-\d\d-\d\d", x)]
        return [(lines[0], lines[1:])], 1
    n = int(re.search(r"（(\d+) 篇）", lines[0]).group(1))
    heads, items = lines[1:1 + n], []
    for x in lines[1 + n:]:
        if len(items) < n and x == heads[len(items)]:
            items.append((x, []))
        elif items:
            items[-1][1].append(x)
    return items, n


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("month", help="YYYY-MM")
    ap.add_argument("--from", dest="first", type=int, default=1)
    ap.add_argument("--dir", required=True)
    a = ap.parse_args(argv)
    os.makedirs(os.path.join(a.dir, "pages"), exist_ok=True)
    y, m = map(int, a.month.split("-"))
    last = calendar.monthrange(y, m)[1]
    body, have, lack, bad = [], [], [], []
    for day in range(a.first, last + 1):
        date = f"{a.month}-{day:02d}"
        for p in range(1, 5):
            f, code = fetch(date, p, a.dir)
            if not f:
                if code == "404":
                    lack.append(str(day) if p == 1 else f"{day} p. {p}")
                    if p == 1:
                        break
                    continue
                bad.append(f"{date} p. {p} ({code})")
                continue
            items, n = clean(saved(f))
            if len(items) != n:
                print(f"{date} p. {p}: {len(items)} of {n} headlines found")
            body.append(f"\n##### {date} p. {p} ({n} items)\n" +
                        "".join(f"\n=== {h}\n" + "".join(x + "\n" for x in ps) for h, ps in items))
            if p == 1:
                have.append(str(day))
    name = f"Cankao xiaoxi {a.month}-{a.first:02d} to {a.month}-{last}.txt"
    head = (f"参考消息 Cankao xiaoxi, {a.month}-{a.first:02d} to {a.month}-{last}: the text of cn.govopendata.com\n"
            f"Made: {datetime.date.today().isoformat()}, by tools/survey/ckxx_text.py in the 1968 series' repository\n"
            f"Page addresses: {URL.format('YYYY/MM/DD', 'P')}. The text is as the site prints it, uncorrected; there is "
            "no page image.\n\"##### DATE p. N (n items)\" opens a page; \"=== \" opens an item, with its headline.\n"
            f"Issues here, by day: {', '.join(have) or 'none'}. Not on the site (404): {', '.join(lack) or 'none'}."
            + (f" Pages not got: {'; '.join(bad)}." if bad else "") + "\n")
    out = os.path.join(a.dir, name)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(head + "".join(body))
    print(f"{out}: {len(have)} issues, {os.path.getsize(out)} bytes" + (f"; NOT GOT: {bad}" if bad else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
