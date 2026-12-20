"""The readings of the characters the tree uses, from the Unicode Consortium's Unihan database, for the names table
(tools/names/table.py; the owner, Dec. 16, 2026, rules/owner-words/2026-12.md, '# "names"' and the answers after it:
"readings by script"). Run once, and again when the tree takes characters the file lacks; the build and check read
the file it writes and need no network.

    python3 -I tools/names/unihan.py DIR        DIR holds Unihan_Readings.txt and Unihan_Variants.txt, unzipped from
                                                https://www.unicode.org/Public/UCD/latest/ucd/Unihan.zip (fetched into
                                                the scratchpad, never the repository)

Writes sources/unihan-readings.tsv: a row a character the tree writes (lists/, works/, sources/people.yaml,
sources/name-forms.yaml), tab-separated: the character; its Mandarin readings (kMandarin, then kHanyuPinyin and
kXHC1983, in Pinyin with tone marks, the first the usual one); its Japanese on and kun readings (kJapaneseOn,
kJapaneseKun, in Unihan's capitals); its Korean reading in hangul (kHangul, a reading marked N, for names, first);
its Sino-Vietnamese reading (kVietnamese); and its traditional form (kTraditionalVariant) where it differs. A
simplified character Unihan gives no Japanese, Korean or Vietnamese reading for takes its traditional form's.

STYLE
1. Readings are Unihan's, as given; nothing is added by hand. A character Unihan gives no reading for has a row with
   the fields blank. The readings by script (tools/bib/nameforms.py) are worked out from these: a guide for a reader,
   never an authority for a Japanese or Korean reading (C13).
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, "sources", "unihan-readings.tsv")
HAN = re.compile(r"[㐀-䶿一-鿿豈-﫿𠀀-𪛟]")
FIELDS = ("kMandarin", "kHanyuPinyin", "kXHC1983", "kJapaneseOn", "kJapaneseKun", "kHangul", "kVietnamese")


def tree_chars():
    found = set()
    pats = ["lists/*/*.yaml", "works/*.yaml", "sources/people.yaml", "sources/name-forms.yaml"]
    for pat in pats:
        for p in glob.glob(os.path.join(ROOT, pat)):
            found |= set(HAN.findall(open(p, encoding="utf-8").read()))
    return found


def parse(d):
    data, trad = {}, {}
    for line in open(os.path.join(d, "Unihan_Readings.txt"), encoding="utf-8"):
        if not line.startswith("U+"):
            continue
        cp, field, val = line.rstrip("\n").split("\t", 2)
        if field in FIELDS:
            data.setdefault(chr(int(cp[2:], 16)), {})[field] = val
    for line in open(os.path.join(d, "Unihan_Variants.txt"), encoding="utf-8"):
        if not line.startswith("U+"):
            continue
        cp, field, val = line.rstrip("\n").split("\t", 2)
        if field == "kTraditionalVariant":
            trad[chr(int(cp[2:], 16))] = chr(int(val.split()[0][2:], 16))
    return data, trad


def mandarin(r):
    out = []
    for v in r.get("kMandarin", "").split():
        out.append(v)
    for f in ("kHanyuPinyin", "kXHC1983"):        # "10019.020:tiān" / "1123.050:yuán,huán"
        for chunk in r.get(f, "").split():
            for v in chunk.split(":", 1)[-1].split(","):
                out.append(v)
    seen = []
    for v in out:
        if v and v not in seen:
            seen.append(v)
    return seen


def hangul(r):
    vals = r.get("kHangul", "").split()
    named = [v.split(":")[0] for v in vals if ":" in v and "N" in v.split(":")[1]]
    return named + [v.split(":")[0] for v in vals if v.split(":")[0] not in named]


def rows(chars, data, trad):
    for ch in sorted(chars):
        r = dict(data.get(ch, {}))
        t = trad.get(ch, "")
        t = t if t != ch else ""
        tr = data.get(t, {}) if t else {}
        for f in ("kJapaneseOn", "kJapaneseKun", "kHangul", "kVietnamese"):
            if not r.get(f) and tr.get(f):
                r[f] = tr[f]
        yield [ch, " ".join(mandarin(r)), r.get("kJapaneseOn", ""), r.get("kJapaneseKun", ""), " ".join(hangul(r)),
               r.get("kVietnamese", ""), t]


def main(argv):
    if len(argv) != 1:
        sys.exit(__doc__)
    data, trad = parse(argv[0])
    out = list(rows(tree_chars(), data, trad))
    with open(OUT, "w", encoding="utf-8") as f:
        f.write("# Readings of the characters the tree writes, from Unihan (tools/names/unihan.py). Generated: do not edit.\n")
        f.write("char\tmandarin\tja_on\tja_kun\thangul\tvietnamese\ttraditional\n")
        for r in out:
            f.write("\t".join(r) + "\n")
    print(f"{len(out)} characters -> {os.path.relpath(OUT, ROOT)}")


if __name__ == "__main__":
    main(sys.argv[1:])
