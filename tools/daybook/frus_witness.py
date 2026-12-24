"""A witness row for each FRUS document of a reading list that has none (C30; the reader read it: `read: true`).

    python3 -I tools/daybook/frus_witness.py 1966-11-1 TEXT.txt inbox/witnesses/PATCH.yaml [--dry-run]

TEXT is the list's text as tools/daybook/frus_texts.py prints it. A document whose number already stands in the
`copies` of a row, in the registry or in any waiting file, is left alone, and so is an editorial note (it is FRUS's own
account, no document). From the page: the heading (what, kind, who writes), the source note (where), the day.
"""
import glob
import os
import re
import sys

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
COPY = re.compile(r"FRUS 1964[–-]68, ([IVXL]+)(, pt\. \d)?, docs?\. (\d+)")
KIND = [("telephone conversation", "transcript"), ("minutes", "minutes"), ("notes of", "notes"), ("summary notes", "notes"),
        ("telegram", "telegram"), ("airgram", "telegram"), ("letter", "letter"), ("message", "telegram"),
        ("memorandum", "memorandum"), ("intelligence note", "report"), ("record of", "minutes"), ("intelligence estimate", "report"), ("report", "report"), ("paper", "report"),
        ("statement", "statement")]
CLASS = re.compile(r"\. (?=(?:Top Secret|Secret|Confidential|Limited|Official|Unclassified|No classification|"
                   r"Personal|Eyes|Sensitive|For |Drafted|Repeated|Received|Printed|The |This |A |Also|Attached|Sent|"
                   r"Priority|Immediate|Flash|Nodis|Exdis|Limdis|Transmitted|Copies|Initialed|Regarding|There|No ))")


def rows(text):
    for block in re.split(r"(?m)^(?=frus:frus)", text)[1:]:
        lines = block.split("\n")
        _, cite, date = [x.strip() for x in lines[0].split(" | ")][:3]
        num = cite.rsplit(" ", 1)[1]
        head = next((x for x in lines[1:] if re.match(rf"{num}\. ", x)), "")
        head = re.sub(r"\[n\.[\d*†]+\]", "", head[len(num) + 2:]).strip()
        if not head or head.startswith("Editorial Note"):
            continue
        low = head.lower()
        kind = next((k for w, k in KIND if w in low), "other")
        note = re.search(r"(?m)^\W*(?:n\.)?1\W+Source: (.*)", block)
        where = CLASS.split(note.group(1), maxsplit=1)[0].rstrip(".") if note else "not given in the volume"
        row = {"id": "x.%s.frus-%s-%s" % (date, cite.split(", ")[1].lower() + ("p" + re.search(r"pt\. (\d)", cite).group(1)
                                                                             if "pt. " in cite else ""), num),
               "what": f"{head}, {cite}", "kind": kind, "date": date, "where": where}
        frm = re.search(r"\bFrom (.*?)(?: to |$)", head)
        if frm and kind in ("memorandum", "letter", "telegram", "report") and "of conversation" not in low:
            who = re.findall(r"\(([^()]+)\)", frm.group(1))
            who = who[-1] if who else re.sub(r"^(?:the )?(?:President(?=’s)|Acting |Secretary of \w+ |President )", "", frm.group(1))
            who = re.sub(r"^(?:Secretary of \w+|President(?=\s)) ?|^the (?=(?:Embassy|Department|Station|Mission|Consulate))"
                         r"| of the National Security Council Staff$", "", who)
            row["agent"] = [who]
        row.update(made="contemporaneous", form="original", open="not held", copies=[cite], read=True)
        yield cite, row


def main():
    a = [x for x in sys.argv[1:] if x != "--dry-run"]
    have = set()
    for f in glob.glob(f"{ROOT}/sources/witnesses/*.yaml") + glob.glob(f"{ROOT}/inbox/witnesses/*.yaml"):
        for line in open(f, encoding="utf-8"):
            if "what:" not in line and "where:" not in line:
                have.update(COPY.findall(line))
    new = [r for c, r in rows(open(a[1], encoding="utf-8").read()) if COPY.findall(c)[0] not in have]
    out = yaml.safe_dump(new, allow_unicode=True, sort_keys=False, width=10 ** 6) if new else ""
    if "--dry-run" in sys.argv:
        print(out)
    elif new:
        old = open(a[2], encoding="utf-8").read().rstrip("\n") if os.path.exists(a[2]) else ""
        yaml.safe_load(old + "\n" + out)
        open(a[2], "w", encoding="utf-8").write((old + "\n" if old else "") + out)
    print(f"{a[0]}: {len(new)} rows", file=sys.stderr)


main()
