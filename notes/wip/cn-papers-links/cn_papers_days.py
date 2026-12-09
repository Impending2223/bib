"""The days of *Renmin ribao* and *Cankao xiaoxi* that cn.govopendata.com holds, from its month pages, for the
calendar's daily links (tools/bib/daybook.py, CN_PAPERS; the owner, Dec. 3, 2026: "We should probably have a RMRB
and a CKXX link for each day, as we do for the NYT").

    python3 tools/daybook/cn_papers_days.py [FIRST_YEAR LAST_YEAR]     writes daybook/cn-papers-days.json

The file: {"renminribao": {"1960-01": [1, 2, ...], ...}, "cankaoxiaoxi": {...}}. A month the site lacks is absent.
Run again to take in days the site adds; the build links only the days listed.
"""
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "daybook", "cn-papers-days.json")
SITE = "https://cn.govopendata.com"
PAPERS = ("renminribao", "cankaoxiaoxi")


def month_days(paper, y, m):
    url = f"{SITE}/{paper}/{y}/{m:02d}/"
    for tries in range(4):
        try:
            with urllib.request.urlopen(url, timeout=60) as r:
                page = r.read().decode("utf-8", "replace")
            break
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return []
            time.sleep(2 * (tries + 1))
        except OSError:
            time.sleep(2 * (tries + 1))
    else:
        raise SystemExit(f"no answer from {url}")
    pat = re.compile(rf'href="/{paper}/{y}/{m:02d}/(\d\d)/"')
    return sorted({int(d) for d in pat.findall(page)})


def main(first=1957, last=1976):
    out = json.load(open(OUT, encoding="utf-8")) if os.path.exists(OUT) else {}
    for paper in PAPERS:
        got = out.setdefault(paper, {})
        for y in range(first, last + 1):
            for m in range(1, 13):
                days = month_days(paper, y, m)
                key = f"{y}-{m:02d}"
                if days:
                    got[key] = days
                else:
                    got.pop(key, None)
                time.sleep(0.3)
            print(paper, y, sum(len(v) for k, v in got.items() if k.startswith(str(y))), file=sys.stderr)
        out[paper] = dict(sorted(got.items()))
    with open(OUT, "w", encoding="utf-8") as f:
        json.dump(out, f, separators=(",", ":"), sort_keys=True)
        f.write("\n")


if __name__ == "__main__":
    a = [int(x) for x in sys.argv[1:3]]
    main(*a) if a else main()
