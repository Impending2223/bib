import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "workflow"))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
import daysheets  # noqa: E402


def test_new_ids(tmp_path):
    p = tmp_path / "2026-12-16-frus-1961-02-4.yaml"
    p.write_text("patch: x\nops:\n  - add:\n      entry: {id: cal.a, date: '1961-02-08'}\n  - edit: {id: cal.b}\n")
    assert daysheets.new_ids([str(p)]) == {"cal.a": "4"}


def test_sheets_only_days_with_new_entries_new_first():
    es = [
        {"id": "cal.old", "date": "1961-02-08", "thread": "cuba", "also": ["laos"], "when": "Feb. 8", "c": "Old  one."},
        {"id": "cal.new", "date": "1961-02-08", "thread": "congo", "when": "Feb. 8", "c": "New one."},
        {"id": "cal.other", "date": "1961-02-09", "thread": "cuba", "c": "Other day."},
        {"id": "cal.month", "date": "1961-02", "thread": "cuba", "c": "Month."},
    ]
    out = daysheets.sheets(es, {"cal.new": "4"})
    assert list(out) == ["1961-02-08"]
    assert out["1961-02-08"] == ["NEW 4\tcal.new\tcongo\tFeb. 8\tNew one.",
                                 "old\tcal.old\tcuba+laos\tFeb. 8\tOld one."]
