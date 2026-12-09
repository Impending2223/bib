"""tools/vis/seed.py, STYLE 4: a rerun keeps a file's header, its block notes, its hand rows as written (a dated row
among them) and its order; it only adds the new keys (handoff item 32, Dec. 3, 2026)."""
import importlib.util
import os

import yaml

SEED = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "tools", "vis", "seed.py")


def _seed():
    spec = importlib.util.spec_from_file_location("vis_seed", SEED)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


OLD = """# The polities, kept by hand after the seed.
# `region: true`: a regional grouping (owner-rulings 102).

# Top level (§2): us, ussr, prc, fr, de, uk.
polities:
  us: {name: 'United States', tag: 'US', top: true}
  de: {name: 'West Germany', tag: 'FRG', top: true}

threads:
  africa: {polities: [us], region: true, doubtful: 'many states'}

names:
  zeta-a: {polity: us, basis: 'kjc III.K'}
  souphanouvong:                     # dated (the owner, Nov. 13, 2026); hand
    - {polity: pathet-lao, until: '1962-06-23', hand: true, basis: 'vn III.I'}
    - {polity: la, from: '1962-06-23', hand: true, basis: 'Deputy Premier'}
  alpha-b: {polity: prc, hand: true, basis: 'kja III.J'}
"""


def test_a_rerun_keeps_the_hand_text_and_adds_only_the_new_rows(tmp_path):
    seed = _seed()
    path = str(tmp_path / "polities.yaml")
    open(path, "w", encoding="utf-8").write(OLD)
    old = yaml.safe_load(OLD)
    names = seed.merged(old["names"], {"souphanouvong": {"polity": "la", "basis": "seeded"},
                                       "mid-c": {"polity": "uk", "basis": "seeded"}}, False)
    seed.write(path, ["A header the seed would write."],
               [("polities", seed.merged(old["polities"], {"us": {"name": "United States", "tag": "US"}}, False),
                 ["Top level (§2): us, ussr, prc, fr, frg, uk."]),
                ("threads", seed.merged(old["threads"], {"africa": ["us"]}, False), []),
                ("names", seed.in_order(old["names"], names), [])], False)
    new = open(path, encoding="utf-8").read()
    for line in OLD.splitlines():                      # every line of the old file is still there, as it was
        assert line in new.splitlines(), line
    assert "A header the seed would write." not in new and "frg" not in new
    assert "  mid-c: {polity: uk, basis: seeded}" in new
    order = [ln.split(":")[0].strip() for ln in new.split("names:")[1].splitlines() if ln.startswith("  ") and not ln.startswith("    ")]
    assert order == ["mid-c", "zeta-a", "souphanouvong", "alpha-b"]   # the old order; the new key before the first that sorts after it
    assert yaml.safe_load(new)["names"]["souphanouvong"] == old["names"]["souphanouvong"]


def test_a_dated_row_gives_each_of_its_polities():
    seed = _seed()
    dated = [{"polity": "pathet-lao", "until": "1962-06-23"}, {"polity": "la", "from": "1962-06-23"}]
    assert seed.row_polities(dated) == ["pathet-lao", "la"]
    assert seed.row_polities({"polity": dated}) == ["pathet-lao", "la"]
    assert seed.row_polities({"polities": ["rvn", "drv"]}) == ["rvn", "drv"]
    assert seed.row_polities(["us"]) == ["us"] and seed.row_polities({"polity": "us"}) == ["us"]
