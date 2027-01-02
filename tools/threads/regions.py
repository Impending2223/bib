#!/usr/bin/env python3
"""The nations' threads under their regions (the owner, Jan. 1, 2027: "bring them back for the top-level nations, but
*suppress* their inline display"). Writes `region:` on each thread below in lists/cal/th.yaml, moves North Africa's
threads from Africa's to the Middle East's, and puts the file in the order of check.thread_key (the United States' threads first). Run again after a new
nation's thread is added to REGIONS: it changes nothing that is already right.

    python3 tools/threads/regions.py [--dry]
"""
import os
import re
import sys
import types

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(ROOT, "tools"))
PATH = os.path.join(ROOT, "lists", "cal", "th.yaml")

MENA = "Middle East and North Africa"
CARIB = "Latin America: Central America and the Caribbean"
SOUTH = "Latin America: South America"
REGIONS = {
    # the owner, Jan. 1, 2027: socialist Europe, Yugoslavia, Albania and Romania in, Finland out
    "Comecon": "albania bulgaria czechoslovakia east-germany hungary mongolia poland romania yugoslavia",
    "Europe and the alliance": "andorra austria belgium berlin-and-vienna britain canada cyprus denmark "
        "european-community finland france franco-german-relations greece iceland ireland italy luxembourg malta monaco "
        "netherlands norway portugal south-tyrol spain sweden switzerland turkey vatican west-germany",
    MENA: "africa-algeria-morocco africa-wheelus egypt iran iraq israel jordan lebanon libya middle-east-gulf "
        "middle-east-kuwait middle-east-south-arabia middle-east-yemen morocco saudi-arabia syria tunisia",
    "Africa": "africa-rhodesia angola burundi cameroon central-african-republic chad congo congo-brazzaville dahomey "
        "ethiopia gabon gambia ghana guinea ivory-coast kenya lesotho liberia madagascar malawi mali mauritania "
        "mauritius mozambique niger nigeria rwanda senegal sierra-leone somalia south-africa sudan tanzania togo "
        "uganda upper-volta zambia",
    "South Asia": "afghanistan bhutan ceylon india nepal pakistan",
    "Southeast Asia": "burma cambodia indonesia laos malaya philippines seato singapore thailand vietnam",
    "Japan, Korea, Taiwan": "japan korea taiwan",
    CARIB: "cuba jamaica latin-america-costa-rica latin-america-dominican-republic latin-america-el-salvador "
        "latin-america-guatemala latin-america-haiti latin-america-honduras latin-america-mexico "
        "latin-america-nicaragua latin-america-panama latin-america-trinidad missile-crisis",
    SOUTH: "latin-america-argentina latin-america-bolivia latin-america-brazil latin-america-british-guiana "
        "latin-america-chile latin-america-colombia latin-america-ecuador latin-america-paraguay latin-america-peru "
        "latin-america-uruguay latin-america-venezuela",
}
OF = {slug: region for region, slugs in REGIONS.items() for slug in slugs.split()}
TO_MENA = {"africa-algeria-morocco", "africa-wheelus", "libya", "morocco", "tunisia"}


def quoted(s):
    return "'" + s.replace("'", "''") + "'" if re.search(r": |^[*\[\"']|, ", s) else s


def main(dry=False):
    from bib import check, store
    text = open(PATH, encoding="utf-8").read()
    head, *rows = re.split(r"(?m)^(?=  - id: )", text)
    out, seen = [], set()
    for r in rows:
        slug = re.match(r"  - id: cal\.thread\.(\S+)", r)[1]
        seen.add(slug)
        if slug == "middle-east":
            r = re.sub(r"(?m)^    s: .*$", "    s: " + MENA, r)
        elif re.search(r"(?m)^    parent: middle-east$", r) and slug not in OF and "    whole:" not in r:
            s = re.search(r"(?m)^    s: (.*)$", r)[1].strip().strip("'").replace("''", "'")
            r = re.sub(r"(?m)^(    s: .*\n)", lambda m: m[1] + "    whole: " + quoted("Middle East: " + s) + "\n", r, count=1)
        if slug in TO_MENA:
            r = re.sub(r"(?m)^    parent: africa$", "    parent: middle-east", r)
        r = re.sub(r"(?m)^    region: .*\n", "", r)
        if slug in OF:
            r = re.sub(r"(?m)^(    s: .*\n)", lambda m: m[1] + "    region: " + quoted(OF[slug]) + "\n", r, count=1)
        out.append((slug, r if r.endswith("\n") else r + "\n"))
    missing = sorted(set(OF) - seen)
    if missing:
        sys.exit("no such thread: " + ", ".join(missing))
    if dry:
        print(len(OF), "threads under a region")
        return
    import yaml
    body = {e["id"].split(".", 2)[2]: e for e in yaml.safe_load(head + "".join(r for _, r in out))["entries"]}
    lst = types.SimpleNamespace(threads=lambda: body)
    out.sort(key=lambda x: check.thread_key(lst, x[0]))
    store.atomic_write(PATH, head + "".join(r for _, r in out))
    print(len(OF), "threads under a region;", len(out), "threads in order")


if __name__ == "__main__":
    main("--dry" in sys.argv)
