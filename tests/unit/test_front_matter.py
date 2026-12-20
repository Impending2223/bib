"""tools/works/front_matter.py: the lines kept from a book's front matter (STYLE 4)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "tools", "works"))
import front_matter  # noqa: E402


def test_keep_first_three_and_publication_lines():
    lines = ["", "革命造反年代", "李逊 著", "上册", "第一章", "这是正文", "2015年3月第1版",
             "ISBN 978-962-996-123-4", "没有年份的一行"]
    assert front_matter.keep(lines) == ["革命造反年代", "李逊 著", "上册", "2015年3月第1版",
                                        "ISBN 978-962-996-123-4"]


def test_keep_years_in_span_only():
    assert front_matter.keep(["a", "b", "c", "in 1890", "in 1966", "in 2031"]) == ["a", "b", "c", "in 1966"]


def test_pages_first_eight_and_last_three():
    assert front_matter._pages(5) == [1, 2, 3, 4, 5]
    assert front_matter._pages(20) == [1, 2, 3, 4, 5, 6, 7, 8, 18, 19, 20]


def test_digest_keeps_title_and_publication_lines():
    rows = [("a.pdf", "1", "ocr", "革命造反年代"), ("a.pdf", "1", "ocr", "李逊 著"), ("a.pdf", "1", "ocr", "第三行"),
            ("a.pdf", "3", "ocr", "版 次 2015年3月第1版"), ("a.pdf", "9", "ocr", "1966年8月的事"),
            ("a.pdf", "3", "ocr", "ISBN 978-962-996"), ("a.pdf", "3", "ocr", "ISBN 978-962-996")]
    assert front_matter.digest(rows) == {"a.pdf": ["革命造反年代", "李逊 著", "版 次 2015年3月第1版", "1966年8月的事",
                                                   "ISBN 978-962-996"]}
