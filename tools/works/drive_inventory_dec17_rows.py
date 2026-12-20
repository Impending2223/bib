"""STYLE: writes the rows of the Drive inventory of Dec. 17, 2026 (run once; kept for the record).

Inputs (paths given as arguments): the lists of new files (`new.json`, `main.json`: the Drive's listing of the files
created Dec. 9-17 outside the sub-folders and in them), the card run (`cards-run1.tsv`, `cards-run2.tsv`: spec
position, status, card id), the text-extraction log (`invdl/log.tsv`, `invdl/txt/`), the ZIP counts (`zipinfo.tsv`).
Appends one row a file to notes/drive-inventory.tsv (the header's columns, inventoried 2026-12-17) and one row a
file with a card to notes/drive-cards.tsv. Usage: python3 -I tools/works/drive_inventory_dec17_rows.py SCRATCH_DIR
"""
import csv, json, os, re, sys
from datetime import datetime
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drive_inventory_dec17_spec import W, Q

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PT = ZoneInfo("America/Los_Angeles")
UTC = ZoneInfo("UTC")
STAMP = "2026-12-17"


def pt_date(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(PT).strftime("%Y-%m-%d")


def main(sp):
    new = json.load(open(f"{sp}/new.json"))
    main_ = json.load(open(f"{sp}/main.json"))
    run = {}
    for l in open(f"{sp}/cards-run1.tsv", encoding="utf-8"):
        p = l.rstrip("\n").split("\t")
        run[int(p[0])] = p[2].split()[0]
    for l in open(f"{sp}/cards-run2.tsv", encoding="utf-8"):
        p = l.rstrip("\n").split("\t")
        run[int(p[0])] = p[1]
    run[33] = "w.jianguo-yilai-mao-zedong-junshi-wengao"
    run[66] = "w.dangdai-zhongguode-beijing-contemporary"
    run[110] = "w.dommen-conflict-in-laos-1964"
    run[91] = "w.chen-yi-zhuan"
    zips = {}
    for l in open(f"{sp}/invdl/zipinfo.tsv"):
        k, _, n, h = l.rstrip("\n").split("\t")
        zips[k] = (n, h)
    log = {}
    for l in open(f"{sp}/invdl/log.tsv"):
        p = l.rstrip("\n").split("\t")
        log[int(p[0])] = p[2]
    card_of, spec_of = {}, {}
    for n, w in enumerate(W):
        for i in w[0]:
            card_of[i] = run[n]
            spec_of[i] = w
    # files already held: same name (without the extension) and size, earlier inventories
    held = {}
    for p in ("notes/drive-inventory-2026-11-25.tsv", "notes/drive-inventory-2026-12-01.tsv", "notes/drive-inventory.tsv"):
        r = csv.reader(open(os.path.join(ROOT, p), encoding="utf-8", errors="replace"), delimiter="\t", quotechar=None)
        next(r)
        for x in r:
            if len(x) > 5:
                held.setdefault((x[1], x[4]), x[0])
    rows, cards = [], []
    idx_of = {f["id"]: i for i, f in enumerate(main_)}
    chron = {"126": "Oct. 1961", "127": "", "128": "", "129": "", "130": "", "131": "", "132": ""}
    for f in new:
        fid, title, size = f["id"], f["title"], f["fileSize"]
        fo = f["folder"]
        ext = f.get("fileExtension", "")
        i = idx_of.get(fid)
        added, mod = pt_date(f["createdTime"]), pt_date(f["modifiedTime"])
        batch = q = note = card = ""
        if fo.startswith("1968"):
            if i in spec_of:
                w = spec_of[i]
                card, batch, q = card_of[i], w[6], w[7]
                have = log.get(i)
                try:
                    txt = open(f"{sp}/invdl/txt/{i}.txt", errors="replace").read()
                except OSError:
                    txt = ""
                yr = w[4]
                if ext != "pdf":
                    read = "not opened; the card is from the file name"
                    if ext == "zip" and str(i) in zips:
                        read = f"a ZIP of {zips[str(i)][0]} page files; the card is from the file name"
                elif len(txt) < 300:
                    read = "no text layer: the card is from the file name"
                elif yr and yr in txt:
                    read = "the year was found on the copy's first pages"
                elif yr:
                    read = "the year is not on the first pages read"
                else:
                    read = "the copy's first pages give no year"
                note = read + ("; " + w[8] if w[8] else "")
                if "n.d." in note:
                    pass
            elif 126 <= i <= 132:
                card, batch, q = "w.quarterly-chronicle-and-documentation", "P1", Q
                note = "an article of the China Quarterly's Quarterly Chronicle and Documentation (1960-61); the file name gives a page and a year; the issue number is not in the name"
            elif i == 133:
                card, batch, q = "w.china-news-analysis", "P1", Q
                zn = zips.get(str(i), ("?", ""))[0]
                note = f"a ZIP of {zn} page files (an issue of China News Analysis, Hong Kong, 1960)"
        elif fo == "Congressional Quarterly":
            batch, q = "P1", Q
            card = "CQ Weekly " + re.search(r"CQ Weekly (\d{4}-\d{2}-\d{2})", title).group(1)
            note = "an issue of the CQ Weekly Report (a periodical issue, not a card); read by date with P1"
        elif fo == "CIA Daily":
            batch, q = "P2 (proposed)", Q
            card = "Central Intelligence Bulletin " + title[:10]
            note = "an issue of the CIA's Central Intelligence Bulletin (declassified; the number in brackets is the release's); read by date"
        elif fo.startswith("FBIS"):
            batch, q = "P2 (proposed)", Q
            card = "FBIS Daily Report " + title[:10] + (" (supplement)" if "Supplement" in title else "")
            n_, h_ = zips.get(fid, ("?", ""))
            note = f"a ZIP of {n_} page texts of the Foreign Broadcast Information Service's Daily Report (translations of foreign radio); the issue numbers are in the name"
            if h_ == "0":
                note += "; no title line was found in the text read"
        elif fo.startswith("NYT"):
            batch, q = "P1", Q
            card = fo
            note = "a TimesMachine screenshot of a page or part of a page of the New York Times, in the day folder " + fo[4:]
        k = (re.sub(r"\.[a-z]+$", "", title), size)
        key2 = (title, size)
        if key2 in held:
            note += "; the same name and size as a file already inventoried"
        rows.append([fid, title, "1968 series: sources for Claude" + ("" if fo.startswith("1968") else "/" + fo), ext, size, added, mod,
                     "new, no record", card, batch, q, note, STAMP])
        if card.startswith("w."):
            cards.append((card, fid))
    with open(os.path.join(ROOT, "notes/drive-inventory.tsv"), "a", encoding="utf-8") as o:
        for r in rows:
            o.write("\t".join(x.replace("\t", " ").replace("\n", " ") for x in r) + "\n")
    with open(os.path.join(ROOT, "notes/drive-cards.tsv"), "a", encoding="utf-8") as o:
        for c, d in cards:
            o.write(f"{c}\t{d}\t{STAMP}\n")
    print(len(rows), "rows;", len(cards), "card lines")


if __name__ == "__main__":
    main(sys.argv[1])
