"""STYLE: makes the cards and the card list for the Drive inventory of Dec. 17, 2026 (one run, kept for the record).

Reads `drive_inventory_dec17_spec.W`; for each work runs `./bib works new` (which refuses where a card already
matches: the matching card is then used); writes the run's result, one line a work, to the path given as the first
argument (a TSV: spec position, made|held|refused, card id, citation or the refusal). It changes `works/` only
through `./bib works new` and `./bib works set`. Usage: python3 -I tools/works/drive_inventory_dec17.py OUT.tsv
"""
import os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drive_inventory_dec17_spec import W

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def run(args):
    r = subprocess.run([os.path.join(ROOT, "bib"), "works"] + args, cwd=ROOT, capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()


def main(out):
    with open(out, "w", encoding="utf-8") as o:
        for n, (idx, au, ed, title, year, script, batch, q, note) in enumerate(W):
            args = ["new", "--title", title, "--year", year or "n.d."]
            if au:
                args += ["--author", au]
            if ed:
                args += ["--editor", ed]
            rc, txt = run(args)
            if rc == 0:
                cid = txt.split()[0]
                status = "made"
                if script:
                    run(["set", cid, f"script={script}"])
            else:
                hits = [l.split()[0] for l in txt.splitlines() if l.startswith("w.")]
                cid = " ".join(hits)
                status = "held" if len(hits) == 1 else "refused"
            o.write(f"{n}\t{status}\t{cid}\t{' | '.join(txt.splitlines())[:300]}\n")
            o.flush()


if __name__ == "__main__":
    main(sys.argv[1])
