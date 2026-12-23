from tools.works.quote_check import Text, look

BOOK = Text('Khrushchev told them, “We will not be the fir-\nst to  shoot,” and left. Later he said the plan was dead.')


def test_a_quotation_is_found_across_a_broken_word():
    yes, no = look({"c": 'Khrushchev: "we will not be the first to shoot."', "n": "[[w.x]], 3."}, {"w.x": BOOK})
    assert len(yes) == 1 and not no and "Khrushchev told them" in yes[0][2]


def test_words_changed_are_not_found_and_the_near_passage_is_given():
    yes, no = look({"c": 'He: "We shall never be first to be shooting"; "the plan … dead."', "n": "[[w.x]], 3."}, {"w.x": BOOK})
    assert [q for q, _, _ in yes] == ["the plan … dead."]
    assert "shoot" in no[0][1]


def test_an_entry_citing_another_card_is_not_looked_for():
    assert look({"c": '"We will not"', "n": "[[w.y]], 3."}, {"w.x": BOOK}) == ([], [])


def test_a_misread_letter_does_not_hide_a_quotation():
    assert look({"c": '"We will not be tbe first to shoot"', "n": "[[w.x]], 3."}, {"w.x": BOOK})[0]


def test_the_claim_map_says_which_parts_are_the_cards():
    e = {"c": 'One "never said".{1} Two "the plan was dead".{2}', "n": "[[w.x]], 3; [[w.y]], 4.",
         "src": {"rows": ["w.x 3: 2", "w.y 4: 1"]}}
    yes, no = look(e, {"w.x": BOOK})
    assert len(yes) == 1 and not no
