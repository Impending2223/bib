"""patchcheck.py STYLE 12 (Nov. 20, 2026): the day's order (dayorder.problems) on the entries a patch touches, before
the merge, as check holds it once merged. A `follows` across days, or between two loosely dated entries, is taken
(dayorder STYLE 2; the owner, Dec. 15, 2026); one to an entry dated wholly after the follower is refused. On the
fixture (April and August 1961)."""
from bib import patchcheck, store

EID = "cal.1961-04-30.cuba-bay-of-pigs"          # the fixture's


def run(tmp_path, ops):
    series = store.Series()
    p = tmp_path / "2026-11-20-fx.yaml"
    p.write_text("patch: fx-day-order\nby: tests\nops:\n" + ops, encoding="utf-8")
    errors, _ = patchcheck.check(series, str(p))
    return [x for x in errors if "[day-order]" in x]


def add(eid, when, date, follows):
    return ("  - add:\n      section: '196104'\n"
            f"      entry: {{id: {eid}, when: '{when}', date: '{date}', thread: cuba-bay-of-pigs, "
            f"c: An event., n: A note., follows: [{follows}]}}\n")


def test_follows_a_later_day(tmp_path):
    errs = run(tmp_path, add("cal.1961-04-29.fx", "Apr. 29", "1961-04-29", EID))
    assert errs == [f"cal.1961-04-29.fx: follows {EID}, an entry of a later date (1961-04-30, this one 1961-04-29) "
                    "[day-order]"]


def test_follows_an_earlier_day(tmp_path):
    # a letter dated one day and delivered another (the CPSU letters, 1963): two entries, `follows:` across days
    ops = (add("cal.1961-04-29.fx", "Apr. 29", "1961-04-29", "cal.1961-04-27.fx")
           + "  - add:\n      section: '196104'\n      entry: {id: cal.1961-04-27.fx, when: Apr. 27, date: '1961-04-27', "
             "thread: cuba-bay-of-pigs, c: A letter is dated., n: A note.}\n")
    assert run(tmp_path, ops) == []


def test_day_and_month_of_one_month(tmp_path):
    # a day and its month overlap: either may follow the other
    assert run(tmp_path, add("cal.1961-04.fx", "Apr.", "1961-04", EID)) == []
    ops = ("  - add:\n      section: '196104'\n      entry: {id: cal.1961-04.fx, when: Apr., date: '1961-04', "
           "thread: cuba-bay-of-pigs, c: An event., n: A note.}\n"
           + add("cal.1961-04-29.fx", "Apr. 29", "1961-04-29", "cal.1961-04.fx"))
    assert run(tmp_path, ops) == []


def test_month_follows_a_later_month(tmp_path):
    errs = run(tmp_path, add("cal.1961-04.fx", "Apr.", "1961-04", "cal.1961-08-04.china-leadership-4"))
    assert errs == ["cal.1961-04.fx: follows cal.1961-08-04.china-leadership-4, an entry of a later date (1961-08-04, "
                    "this one 1961-04) [day-order]"]


def test_follows_the_same_day(tmp_path):
    assert run(tmp_path, add("cal.1961-04-30.fx", "Apr. 30", "1961-04-30", EID)) == []


def test_follows_between_month_dated_entries(tmp_path):
    ops = (add("cal.1961-04.fx", "Apr.", "1961-04", "cal.1961-04.fx-2")
           + "  - add:\n      section: '196104'\n      entry: {id: cal.1961-04.fx-2, when: Apr., date: '1961-04', "
             "thread: cuba-bay-of-pigs, c: Another event., n: A note.}\n")
    assert run(tmp_path, ops) == []    # whatever their `at:` (the owner, Dec. 15, 2026: "Fix both")


def test_follows_between_month_dated_entries_at_two_points(tmp_path):
    ops = ("  - add:\n      section: '196104'\n      entry: {id: cal.1961-04.fx, when: Apr., date: '1961-04', "
           "at: after 1961-04-17, thread: cuba-bay-of-pigs, c: An event., n: A note., follows: [cal.1961-04.fx-2]}\n"
           "  - add:\n      section: '196104'\n      entry: {id: cal.1961-04.fx-2, when: Apr., date: '1961-04', "
           "at: before 1961-04-17, thread: cuba-bay-of-pigs, c: Another event., n: A note.}\n")
    assert run(tmp_path, ops) == []



def test_follows_between_month_dated_entries_at_one_point(tmp_path):
    # two entries of one month placed at one point ('at:') are of one day for the order (the owner, Dec. 3, 2026)
    ops = ("  - add:\n      section: '196104'\n      entry: {id: cal.1961-04.fx, when: Apr., date: '1961-04', "
           "at: before 1961-04-17, thread: cuba-bay-of-pigs, c: An event., n: A note., follows: [cal.1961-04.fx-2]}\n"
           "  - add:\n      section: '196104'\n      entry: {id: cal.1961-04.fx-2, when: Apr., date: '1961-04', "
           "at: before 1961-04-17, thread: cuba-bay-of-pigs, c: Another event., n: A note.}\n")
    assert run(tmp_path, ops) == []

A, B = "cal.1961-08-04.china-leadership-4", "cal.1961-08-04.china-leadership-5"   # the fixture's: B follows A, untimed


def test_cycle_on_the_other_end(tmp_path):
    # the search meets the back edge at B, which the patch does not touch
    assert run(tmp_path, f"  - follows: {{id: {A}, add: [{B}]}}\n") == [
        f"{B}: a cycle of follows: {A} -> {B} -> {A} [day-order]"]


def test_followed_entry_moved_to_a_later_day(tmp_path):
    base = store.rev(store.Series().get(A)[2])
    ops = f"  - edit:\n      id: {A}\n      base: '{base}'\n      set: {{when: Aug. 5, date: '1961-08-05'}}\n"
    assert run(tmp_path, ops) == [f"{B}: follows {A}, an entry of a later date (1961-08-05, this one 1961-08-04) "
                                  "[day-order]"]


def test_followed_entry_moved_to_an_earlier_day(tmp_path):
    base = store.rev(store.Series().get(A)[2])
    ops = f"  - edit:\n      id: {A}\n      base: '{base}'\n      set: {{when: Aug. 3, date: '1961-08-03'}}\n"
    assert run(tmp_path, ops) == []


def test_see_as_form(tmp_path):
    ops = ("  - add:\n      section: '196104'\n      entry: {id: cal.1961-04-29.fx, when: Apr. 29, date: '1961-04-29', "
           "thread: cuba-bay-of-pigs, c: An event., n: A note., see_as: 'delivered (by hand).'}\n")
    assert run(tmp_path, ops) == ["cal.1961-04-29.fx: see_as 'delivered (by hand).': a few plain words, at most six, "
                                  "no brackets, links or full stop ('delivered'; dayorder STYLE 8) [day-order]"]


def test_followed_entry_deleted(tmp_path):
    base = store.rev(store.Series().get(A)[2])
    assert run(tmp_path, f"  - delete:\n      id: {A}\n      base: '{base}'\n") == [
        f"{B}: follows {A}: no such entry [day-order]"]
