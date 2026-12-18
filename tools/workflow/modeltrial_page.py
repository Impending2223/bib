"""STYLE: the owner's questionnaire of the model trials (work/proposals/model-trials.md, section 4, "Fourth"), as a
page: the items of notes/model-trial/ref/judge/questionnaire.json (tools/workflow/modeltrial_judge.py questionnaire),
each with what the judges saw and the judges' questions, the answers kept in the page's database (collection
`answers`, a row per item: item, act, date, facts, one or same, note).

    python3 tools/workflow/modeltrial_page.py OUT.html

1. The page carries only what the judges saw: the passage, the entry's facts or the versions' facts, by letter. Not
   the item's group (it names the list and the thread), not which pool it was drawn from, not a judge's answer.
2. Each source names its FRUS document and links to the copy at history.state.gov; the whole document, from the
   series' copy (the judges' `doc`), opens under the passage, so the owner marks against the whole source.
3. The answers go back with `modeltrial_judge.py owner FILE`, FILE the rows that db_list gives.
4. The page made on Dec. 17, 2026: artifact b73d7c53-9180-4e48-b161-7dedf11644ac (private to the owner), its store
   declared (db), collection `answers`.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import modeltrial_judge as judge  # noqa: E402

FIELDS = ("date", "when", "place", "docs", "names", "line")


def strip(it):
    out = {"item": it["item"], "kind": it["kind"],
           "passage": [[judge.cite(k), k.split(":", 1)[-1], ps, judge.marks.passages(k)] for k, ps in it["passage"]]}
    if it["kind"] == "entry":
        out["facts"] = {k: it["facts"].get(k) for k in FIELDS}
        out["facts"]["docs"] = [judge.cite(d) for d in it["facts"]["docs"]]
    else:
        out["versions"] = [dict({k: v.get(k) for k in FIELDS}, letter=v["letter"],
                                docs=[judge.cite(d) for d in v["docs"]]) for v in it["versions"]]
    return out


def page(items):
    data = json.dumps([strip(it) for it in items], ensure_ascii=False).replace("<", "\\u003c")
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "modeltrial_page.html")) as f:
        tpl = f.read()
    return tpl.replace("/*ITEMS*/[]", data).replace("{{N}}", str(len(items)))


def main(argv):
    if len(argv) != 1:
        sys.exit(__doc__)
    with open(os.path.join(judge.JUDGE, "questionnaire.json")) as f:
        items = json.load(f)
    with open(argv[0], "w") as f:
        f.write(page(items))
    print(argv[0], len(items), "items")


if __name__ == "__main__":
    main(sys.argv[1:])
