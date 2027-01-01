"""Angola keeps its Places page: its gazetteer row is no `kind: region`, which has a page only as a province
(placepages.where); the page was nearly lost that way on Jan. 1, 2027."""
import os

from bib import store

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def test_angola_is_no_region():
    rows = {r["key"]: r for r in store.load_yaml(os.path.join(ROOT, "sources", "places.yaml"))}
    assert rows["angola"].get("kind") != "region"
