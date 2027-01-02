"""The month tables' charts (tools/bib/indchart.py, STYLE 6): a row that stacks figures, a country's, a gap in the months."""
from bib import indchart as c


def budget(**kw):
    return {"id": "b", "name": "Budget", "freq": "FY", "fields": ["receipts", "balance"], **kw, "rows": [
        {"p": "FY1961", "unit": "millions of dollars", "first": {"receipts": 77659, "balance": -3856}},
        {"p": "FY1962", "unit": "billions of dollars", "first": {"receipts": 81.4, "balance": 1.0}}]}


def test_a_stacked_row_has_a_line_a_figure_in_billions_and_opens_on_its_balance():
    p = c.payload({"b": budget()})["b"]
    assert [m["l"] for m in p["m"]] == ["Receipts", "Balance"] and p["d"] == 1
    bal = p["m"][1]
    assert bal["a"] == [-3.856, 1.0]
    assert bal["ya"] == [None, 4.86] and bal["yy"] == "diff" and bal["lv"]      # never a percent across zero


def test_a_year_before_is_found_by_its_date_not_by_counting_rows():
    rows = [{"p": f"1967-{m:02d}", "now": 100 + m} for m in range(1, 13)] + [
        {"p": f"1968-{m:02d}", "now": 200 + m} for m in range(1, 13) if m != 5]
    f = c.payload({"x": {"id": "x", "name": "X", "freq": "M", "rows": rows}})["x"]
    at = dict(zip(f["p"], f["yb"]))
    assert at["1968-06"] == round((206 / 106 - 1) * 100, 2)


def test_abroad_has_a_chart_a_country_and_the_war_none():
    of = {"uk": {"id": "uk-cpi", "freq": "M", "now": {"unit": "2015=100"}}}
    s = {"id": "abroad-cpi", "name": "Consumer prices abroad", "kind": "abroad", "freq": "M", "of": of,
         "rows": [{"p": f"1960-0{m}", "by": {"uk": {"p": f"1960-0{m}", "now": 5.0 + m}}} for m in (1, 2)]}
    assert list(c.payload({"abroad-cpi": s})) == ["abroad-cpi.uk"]
    assert not c.chartable("war-deaths", {"kind": "war", "rows": [{"p": "1965", "first": 1}, {"p": "1966", "first": 2}]})
    assert 'data-p="1960-01"' in c.button("abroad-cpi.uk", "1960-01")


def test_a_misprint_is_a_gap():
    s = {"id": "oil-production", "name": "Oil", "freq": "M", "rows": [
        {"p": "1960-01", "first": 200000, "unit": "thousands of barrels"},
        {"p": "1960-02", "first": 999999, "unit": "thousands of barrels", "note": "as printed, 999,999"},
        {"p": "1960-03", "first": 210000, "unit": "thousands of barrels"}]}
    a = c.payload({"oil-production": s})["oil-production"]["a"]
    assert a[1] is None and a[0] and a[2]
