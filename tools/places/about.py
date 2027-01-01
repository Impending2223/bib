"""The places a line names, as hidden `a:` tags, and the regions they pair with (the owner, Dec. 16, 2026, his notes
"# places:" and the answers after them, rules/owner-words/2026-12.md; the queue's "Places").

    python3 -I tools/places/about.py --dry-run     what would change; the list written all the same
    python3 -I tools/places/about.py               the gazetteer's regions and the entries' tags written

Run it again after a merge that adds or changes calendar lines: the build reads the tags, not the lines
(tools/bib/placepages.py, STYLE 11). A second run changes nothing.

STYLE
 1. The regions (REGIONS): the Länder of West Germany (Hamburg and Bremen, city-states, are their cities' rows; West
    Berlin its own); East Germany's old Länder, dissolved in 1952, whose names a line may still give, and its Bezirke
    of 1952-1990, the regions its places lie in; the States of India of 1960-1974 (Bombay State until Apr. 30, 1960;
    Madras State, Tamil Nadu from Jan. 14, 1969; Mysore State, Karnataka from Nov. 1, 1973, as dated names), and the
    North-East Frontier Agency; the DRV's Việt Bắc (the
    autonomous region, 1956-1975). Each a gazetteer row `kind: region` (tools/bib/places.py, STYLE 7), added where the
    gazetteer lacks it; a row of the same key is left as it stands.
 2. Each place of the gazetteer in those nations takes its region (PLACE_REGION; `region:` on its row, dated where it
    changed). A row that has a `region:` already is left as it stands. A place in no region (New Delhi, East and West
    Berlin, Hamburg) has none.
 3. The tags: tools/bib/about.py, STYLE 1-4, for every calendar entry with a line and a `when` (the entries the
    "Places:" line is built for); a thread's statement (th.yaml) takes none, and any it has are dropped.
 4. The list for the second pass by eye (notes/places/about-exempt-<date>.tsv): each exempt name a line gives that
    its own places do not settle (tools/bib/about.py, STYLE 3), a row each: id, name, the tag it would take, why it is
    exempt, the words around it. Sorted by name, then id. The eye adds the tag (`./bib tag ID +a:place:KEY`) or leaves
    it off; the script never adds an exempt name's tag on its own, so a later run keeps the eye's tags only where the
    line's places hold them. (A tag added by eye for an exempt name is kept: STYLE 5.)
 5. Kept by a run: an `a:` tag for an exempt name (the eye's) whose name the line still gives; dropped: any other `a:`
    tag the line no longer gives. `--drop-exempt` drops the first kind too: for a run after the exempt names have
    grown, before the eye has added any (it would drop the eye's tags).
 6. `--by-hand`: an `a:` tag that answers to no name in the line was a reader's, for a place implied or addressed: it
    becomes `i:` (tools/bib/about.py, STYLE 6) and is kept. Run so once, on Dec. 30, 2026; readers write `i:` since.
"""
import argparse
import csv
import datetime
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.abspath(os.path.join(HERE, "..", "..")))

from tools.bib import about, placepages, places, store, vis  # noqa: E402

TODAY = datetime.date.today().isoformat()
DE, IN = "Europe/Berlin", "Asia/Kolkata"

REGIONS = [
    # West Germany's Länder (STYLE 1)
    ("baden-wurttemberg", "Baden-Württemberg", "de", DE, None),
    ("bavaria", "Bavaria", "de", DE, None),
    ("hesse", "Hesse", "de", DE, None),
    ("lower-saxony", "Lower Saxony", "de", DE, None),
    ("north-rhine-westphalia", "North Rhine-Westphalia", "de", DE, None),
    ("rhineland-palatinate", "Rhineland-Palatinate", "de", DE, None),
    ("saarland", "the Saarland", "de", DE, None),
    ("schleswig-holstein", "Schleswig-Holstein", "de", DE, None),
    # East Germany: the old Länder, and the Bezirke
    ("brandenburg", "Brandenburg", "ddr", DE, None),
    ("mecklenburg", "Mecklenburg", "ddr", DE, None),
    ("saxony", "Saxony", "ddr", DE, None),
    ("saxony-anhalt", "Saxony-Anhalt", "ddr", DE, None),
    ("thuringia", "Thuringia", "ddr", DE, None),
] + [(f"bezirk-{k}", f"Bezirk {n}", "ddr", DE, None) for k, n in [
    ("rostock", "Rostock"), ("schwerin", "Schwerin"), ("neubrandenburg", "Neubrandenburg"), ("potsdam", "Potsdam"),
    ("frankfurt-oder", "Frankfurt (Oder)"), ("cottbus", "Cottbus"), ("magdeburg", "Magdeburg"), ("halle", "Halle"),
    ("erfurt", "Erfurt"), ("gera", "Gera"), ("suhl", "Suhl"), ("dresden", "Dresden"), ("leipzig", "Leipzig"),
    ("karl-marx-stadt", "Karl-Marx-Stadt")]] + [
    # India's States, 1960-1974, and the North-East Frontier Agency
    ("andhra-pradesh", "Andhra Pradesh", "in", IN, None),
    ("assam", "Assam", "in", IN, None),
    ("bihar", "Bihar", "in", IN, None),
    ("bombay-state", "Bombay State", "in", IN, None),
    ("gujarat", "Gujarat", "in", IN, None),
    ("haryana", "Haryana", "in", IN, None),
    ("himachal-pradesh", "Himachal Pradesh", "in", IN, None),
    ("jammu-and-kashmir", "Jammu and Kashmir", "in", IN, None),
    ("karnataka", "Karnataka", "in", IN, [{"name": "Mysore State", "until": "1973-10-31"}]),
    ("kerala", "Kerala", "in", IN, None),
    ("madhya-pradesh", "Madhya Pradesh", "in", IN, None),
    ("maharashtra", "Maharashtra", "in", IN, None),
    ("manipur", "Manipur", "in", IN, None),
    ("meghalaya", "Meghalaya", "in", IN, None),
    ("nagaland", "Nagaland", "in", IN, None),
    ("nefa", "the North-East Frontier Agency", "in", IN, None),
    ("orissa", "Orissa", "in", IN, None),
    ("punjab-india", "Punjab", "in", IN, None),
    ("rajasthan", "Rajasthan", "in", IN, None),
    ("tamil-nadu", "Tamil Nadu", "in", IN, [{"name": "Madras State", "until": "1969-01-13"}]),
    ("tripura", "Tripura", "in", IN, None),
    ("uttar-pradesh", "Uttar Pradesh", "in", IN, None),
    ("west-bengal", "West Bengal", "in", IN, None),
    # the DRV
    ("viet-bac", "Việt Bắc", "drv", "Asia/Bangkok", None),
]

PLACE_REGION = {
    "augsburg": "bavaria", "bonn": "north-rhine-westphalia", "frankfurt": "hesse", "heidelberg": "baden-wurttemberg",
    "kiel": "schleswig-holstein", "rhondorf": "north-rhine-westphalia", "stuttgart": "baden-wurttemberg",
    "wiesbaden": "hesse",
    "babelsberg": "bezirk-potsdam", "dresden": "bezirk-dresden", "erfurt": "bezirk-erfurt",
    "leipzig": "bezirk-leipzig", "marienborn": "bezirk-magdeburg", "potsdam": "bezirk-potsdam",
    "rostock": "bezirk-rostock",
    "agra": "uttar-pradesh", "bangalore": "karnataka", "calcutta": "west-bengal", "chushul": "jammu-and-kashmir",
    "dhola": "nefa", "gauhati": "assam", "kalimpong": "west-bengal", "kottayam": "kerala",
    "ladakh": "jammu-and-kashmir", "pandu": "assam", "patna": "bihar", "sarnath": "uttar-pradesh",
    "srinagar": "jammu-and-kashmir", "thag-la": "nefa",
    "bombay": [{"key": "bombay-state", "until": "1960-04-30"}, {"key": "maharashtra", "from": "1960-05-01"}],
}


def gazetteer(dry):
    """STYLE 1, 2: the regions added, the places' regions set. ([added keys], [rows given a region])."""
    rows, idx = places._load()
    added, given = [], []
    for key, name, pol, zone, names in REGIONS:
        if key in idx:
            continue
        row = {"key": key, "name": name, "zone": zone, "in": pol, "kind": "region"}
        if names:
            row["names"] = names
        rows.append(row)
        idx[key] = row
        added.append(key)
    for key, rg in PLACE_REGION.items():
        r = idx.get(key)
        if r is not None and not r.get("region"):
            r["region"] = rg
            given.append(key)
    if (added or given) and not dry:
        places.write()
        places.reset()
    return added, given


def tag_entries(series, dry, drop_exempt=False, by_hand=False):
    """STYLE 3-5: (entries changed, sections changed, the list's rows, a count of each tag kind)."""
    idx = about.Index(series)
    cal = series.lists["cal"]
    names = {}
    for n, (ns, k) in (idx.of.items() if by_hand else ()):
        names.setdefault(ns + k, []).append(n)
    nations = about.thread_nations(cal, idx)
    changed, secs, rows = 0, {}, []
    counts = {"a:place": 0, "a:polity": 0, "entries tagged": 0}
    for sec, e in cal.entries():
        if not e.get("c") or "when" not in e:      # STYLE 3: a thread's statement is no entry of a day
            if about.apply(e, []):
                changed += 1
                secs[id(sec)] = sec
            continue
        us = None
        if e.get("thread"):
            us = str((cal.threads().get(cal.thread_line(e["thread"])[-1]) or {}).get("s")).startswith("U.S.: ")
        tags, exempt = about.about(e, idx, us, nations.get(e.get("thread")))
        eye = [] if drop_exempt else [str(g) for g in e.get("tags") or []       # STYLE 5: the eye's, kept
                                      if str(g).startswith((about.NS_PLACE, about.NS_POLITY))
                                      and str(g) not in tags and any(x[1] == str(g) and x[2] not in (about.CALLED_WHY, about.TAGGED_WHY, about.BARE_WHY) for x in exempt)]
        tags = tags + eye
        cur = [str(g) for g in e.get("tags") or []]
        more = [g for g in about.implied(e, about._text(e["c"]), nations.get(e.get("thread")))         # about.py, STYLE 9
                if g not in tags and "x:" + g[2:] not in cur]
        if more:                                    # not one the entry's place, or a tag it has, gives already
            w = placepages.where(series, cal, dict(e, tags=[g for g in cur if not g.startswith((about.NS_PLACE, about.NS_POLITY))] + tags))
            has, date = w["there"]["nation"] | w["tagged"]["nation"], vis.iso(e.get("date")) or "1960-01-01"
            more = [g for g in more if not set(placepages._with_parents(placepages._fold(g[9:]), date)) <= has]
        for g in more:
            tags.append(g)
            counts["implied"] = counts.get("implied", 0) + 1
        rows += [(e["id"], name, tag, why, words) for name, tag, why, words in exempt if tag not in eye]
        counts["a:place"] += sum(1 for t in tags if t.startswith(about.NS_PLACE))
        counts["a:polity"] += sum(1 for t in tags if t.startswith(about.NS_POLITY))
        counts["entries tagged"] += bool(tags)
        if by_hand:                                 # a reader's `a:` tag for what no name in the line gives: `i:` (STYLE 6)
            cur = [str(g) for g in e.get("tags") or []]
            text = about._text(e["c"])
            for g in cur:
                if g.startswith((about.NS_PLACE, about.NS_POLITY)) and g not in tags and not any(x[1] == g for x in exempt) \
                        and not any(n in text for n in names.get(g, ())) and "i:" + g[2:] not in cur:
                    e["tags"] = [t for t in e["tags"] if t != g] + ["i:" + g[2:]]
                    counts["a: to i:"] = counts.get("a: to i:", 0) + 1
                    secs[id(sec)] = sec
        at_seat = about.seat(e, us)                 # about.py, STYLE 7
        if at_seat:
            e["tags"] = list(e.get("tags") or []) + ["i:place:washington"]
            counts["i:place:washington"] = counts.get("i:place:washington", 0) + 1
        if about.apply(e, tags) or at_seat:
            changed += 1
            secs[id(sec)] = sec
    if not dry:
        for sec in secs.values():
            series.save_section(sec)
    rows.sort(key=lambda r: (r[1], r[0]))
    return changed, len(secs), rows, counts


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--date", default=TODAY)
    ap.add_argument("--drop-exempt", action="store_true", help="drop the a: tags of exempt names too (STYLE 5)")
    ap.add_argument("--by-hand", action="store_true", help="an a: tag no name in the line gives becomes i: (STYLE 6), not dropped")
    a = ap.parse_args(argv)
    added, given = gazetteer(a.dry_run)
    print(f"sources/places.yaml: {len(added)} regions added, {len(given)} places given their region")
    series = store.Series(store.ROOT)
    changed, nsec, rows, counts = tag_entries(series, a.dry_run, a.drop_exempt, a.by_hand)
    out = os.path.join(store.ROOT, "notes", "places", f"about-exempt-{a.date}.tsv")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, delimiter="\t", lineterminator="\n")
        w.writerow(["id", "name", "tag", "why", "words"])
        w.writerows(rows)
    for k, v in counts.items():
        print(f"{k}: {v}")
    print(f"entries changed: {changed} in {nsec} files" + (" (dry run: not written)" if a.dry_run else ""))
    print(f"{os.path.relpath(out, store.ROOT)}: {len(rows)} rows, {len({r[1] for r in rows})} names")
    return 0


if __name__ == "__main__":
    sys.exit(main())
