"""tools/church_cards.py: the Church Committee's two reports cited by their cards."""
from tools import church_cards as c

U = "https://www.intelligence.senate.gov/x/94465.pdf"


def test_a_link_keeps_its_page():
    assert c.note(f"[S. Rep. No. 94-465, 139 (1975)]({U}#page=149) (the day).") == (f"[[{c.PLOTS}]], [139]({U}#page=149) (the day).", {})
    assert c.note(f"[S. Rep. No. 94-465, 173]({U}#page=1) (1975).")[0] == f"[[{c.PLOTS}]], [173]({U}#page=1)."


def test_a_link_to_the_cover_goes_with_its_row():
    n, gone = c.note(f"X; [S. Rep. No. 94-465]({U}) (1975).")
    assert n == f"X; [[{c.PLOTS}]]." and c.rows([f"{U}: 1, 2", "w.x 3: all"], gone) == [f"{c.PLOTS}: 1, 2", "w.x 3: all"]


def test_typed_forms():
    for t in ("Church committee, *Alleged Assassination Plots Involving Foreign Leaders*, S. Rep. No. 94-465, 72–73 (1975)", "S. Rep. No. 94-465, 72–73"):
        assert c.note(f"To check: {t} (cited by [[w.x]], 4).")[0] == f"To check: [[{c.PLOTS}]], 72–73 (cited by [[w.x]], 4)."
    assert c.note("To check: *Assassination Plots* (Church Committee, 1975), 92; Powers.")[0] == f"To check: [[{c.PLOTS}]], 92; Powers."


def test_the_books():
    assert c.note("Check: S. Rep. 94-755, bk. II, 244–45 & nn.119-120, dates it.")[0] == "Check: [[w.sen-church-final-report-book-ii]], 244–45 & nn.119-120, dates it."
    assert c.note("Made public: S. Rep. No. 94-755, Book III (1976). See")[0] == "Made public: [[w.sen-church-final-report-book-iii]] (1976). See"
    assert c.note("To check: S. Rep. No. 94-755, bk. V, 14 (1976); [[w.y]], 354.")[0] == "To check: [[w.sen-church-final-report-book-v]], 14; [[w.y]], 354."


def test_by_its_title():
    for t, pin in (("Senate Select Committee, *Alleged Assassination Plots Involving Foreign Leaders: An Interim Report* (1975), 83–85", ", 83–85"),
                   ("U.S. Senate, *Alleged Assassination Plots* (1975)", ""), ("the Church Committee, *Alleged Assassination Plots Involving Foreign Leaders* (1975), 196–97", ", 196–97"),
                   ("*Alleged Assassination Plots*, 144", ", 144"), ("Church Committee, Alleged Assassination Plots, 146, 159", ", 146, 159")):
        assert c.note(f"To check: {t} (cited by [[w.x]], 4).")[0] == f"To check: [[{c.PLOTS}]]{pin} (cited by [[w.x]], 4)."
    kept = "Made public: the Church Committee's interim report, *Alleged Assassination Plots Involving Foreign Leaders*, Nov. 20, 1975."
    assert c.note(kept)[0] == kept


def test_the_report_by_its_full_name():
    t = ("Senate Select Comm. to Study Governmental Operations with Respect to Intelligence Activities, *Final Report*, Book III, [489](https://a.org/x), "
         "S. Rep. No. 94-755 (1976) (the request).")
    assert c.note(t)[0] == "[[w.sen-church-final-report-book-iii]], [489](https://a.org/x) (the request)."
