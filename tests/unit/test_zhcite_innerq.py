"""An item's title holding a quotation in double marks reads wrong to the build (only its tail is italic): the check
calls it an error (zhcite.text_problems; the owner, Dec. 20, 2026)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools"))
from bib import zhcite  # noqa: E402

GOOD = ('"Yagai-Fulangxirong: \'Zhongguo laidaole feizhou\' (xuwan)" 雅盖─弗朗西荣：“中国来到了非洲”（续完） '
        '("Jaquet-Francillon: \'China Has Come to Africa\' (Concluded)"), [[w.cankao-xiaoxi]], [Jan. 21, 1960, 1](u).')
BAD = GOOD.replace("'Zhongguo laidaole feizhou'", '"Zhongguo laidaole feizhou"')


def test_inner_double_marks_an_error():
    assert any("double marks" in m for lv, m in zhcite.text_problems(BAD) if lv == "error")
    assert not any("double marks" in m for _, m in zhcite.text_problems(GOOD))


def test_inner_single_marks_italic_whole():
    assert zhcite.italic(GOOD).startswith('*Yagai-Fulangxirong: "Zhongguo laidaole feizhou" (xuwan)* 雅盖')
