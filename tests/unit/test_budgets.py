"""The budget tables' balance line (tools/bib/budgets.py, STYLE 4)."""
import re

from bib import budgets as b


def cells(fy, line):
    m = re.search(rf'<tr class="bgt"><td>{re.escape(line)}</td>(.*?)</tr>', b.block(fy))
    return re.findall(r">([^<]+)</td>", m[1])


def col(**kw):
    return {"receipts": {"total": 86376, "unit": "m", "basis": "administrative"},
            "expenditures": {"total": 92.6, "unit": "bn", "basis": "administrative"}, **kw}


def test_the_balance_is_the_totals_difference_or_the_one_kept():
    assert "−6.2<" in b.balance_cell(col())
    assert "−6.3<" in b.balance_cell(col(balance={"m": -6266, "source": "the Report"}))


def test_a_total_that_is_not_the_budgets_gives_no_balance():
    c = col()
    c["expenditures"]["total_label"] = "before deductions"
    assert b.balance_cell(c) == b.NA


def test_the_years_tables_have_it():
    if not b.budgets():
        return
    assert cells(1963, b.BALANCE) == ["0.5", "−6.3"]
    assert "−0.8%" in b.block(1963)
    assert not b.problems()
