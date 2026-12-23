"""tools/threads/file_sorted.py: what a sorter's rows make of an entry's threads."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "threads"))
import file_sorted as F

UP = {"india": "south-asia", "pakistan": "south-asia", "ghana": "africa", "tunisia": "africa"}


def test_a_region_gives_way_to_a_country():
    assert F.filed("africa", [], [("ghana", "P")], UP) == ("ghana", [])
    assert F.filed("south-asia", ["foreign-aid"], [("india", "A"), ("pakistan", "A")], UP) == ("india", ["foreign-aid", "pakistan"])


def test_a_holder_that_is_no_ancestor_stays_beside():
    assert F.filed("foreign-aid", [], [("ghana", "P")], UP) == ("ghana", ["foreign-aid"])


def test_a_specific_thread_keeps_its_entry():
    assert F.filed("congo", ["africa"], [("ghana", "P")], UP) == ("congo", ["ghana"])
    assert F.filed("testing", [], [("india", "A")], UP) == ("testing", ["india"])


def test_what_the_entry_has_is_not_added():
    assert F.filed("ghana", ["congo"], [("congo", "A"), ("ghana", "P")], UP) == ("ghana", ["congo"])
