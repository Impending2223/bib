"""title_case.py: "from" in lower case inside a title, by the Bluebook's rule 8(a) (the owner, Dec. 19, 2026: "a lower
case 'from' in our citations"). The rows are the series' own lines and the daybook's titles, as written Dec. 20, 2026.
"""
import pytest

from cites import title_case as T

CHANGED = [
    # after an em dash: not a colon (the owner, Dec. 19)
    ("The Cold War in Africa—From Eisenhower to Kennedy", "The Cold War in Africa—from Eisenhower to Kennedy"),
    ("Africa — From Eisenhower", "Africa — from Eisenhower"),
    # a FRUS heading, alone (the daybook) and at the head of a note
    ("Telegram From the Embassy in Saigon to the Department of State",
     "Telegram from the Embassy in Saigon to the Department of State"),
    ("n: 'Memorandum From Secretary of State Rusk to President Kennedy, [FRUS 1961–63, XXIV, doc. 4](https://history."
     "state.gov/historicaldocuments/frus1961-63v24/d4).'",
     "n: 'Memorandum from Secretary of State Rusk to President Kennedy, [FRUS 1961–63, XXIV, doc. 4](https://history."
     "state.gov/historicaldocuments/frus1961-63v24/d4).'"),
    # inside a parenthesis after a cite
    ("doc. 326 (Telegram From the Department of State to the Embassy in Korea).",
     "doc. 326 (Telegram from the Department of State to the Embassy in Korea)."),
    # the Public Papers
    ("Remarks by Telephone to the Apollo 8 Crew Members Following Their Return From the Moon",
     "Remarks by Telephone to the Apollo 8 Crew Members Following Their Return from the Moon"),
    # a headline, ours in English; twice in one title; at its end
    ('("Chinese People Will Organize Protest Delegations to Stop Kishi From Going to America to Sign")',
     '("Chinese People Will Organize Protest Delegations to Stop Kishi from Going to America to Sign")'),
    ('"From Ape to Man and From Man to Ape,"', '"From Ape to Man and from Man to Ape,"'),
    ('"Where Do Correct Ideas Come From?"', '"Where Do Correct Ideas Come from?"'),
    # a card's title: before the colon only
    ("Deliver Us From Evil: The Story of Viet Nam's Flight to Freedom",
     "Deliver Us from Evil: The Story of Viet Nam's Flight to Freedom"),
    # after a comma, after a closing quotation mark that follows a word, joined by a hyphen
    ("Letter to State and County Chairmen, From Vice President Richard Nixon",
     "Letter to State and County Chairmen, from Vice President Richard Nixon"),
    ('Remarks on the "Report to the Nation" From the Boy Scouts of America',
     'Remarks on the "Report to the Nation" from the Boy Scouts of America'),
    ("Public Support of Freedom-From-Hunger Campaign", "Public Support of Freedom-from-Hunger Campaign"),
    # a link's text is a title; its address is never touched
    ("[Where Do We Go From Here?](https://kinginstitute.stanford.edu/where-do-we-go-From-here)",
     "[Where Do We Go from Here?](https://kinginstitute.stanford.edu/where-do-we-go-From-here)"),
]

UNCHANGED = [
    "From the Iron Curtain to the Berlin Wall",                       # the first word
    "Reflections of a Cold Warrior: From Yalta to the Bay of Pigs",   # after a colon
    "c: From Jan. 1 the Czechoslovak Party",                          # a field's first word
    '("From Coast to Coast")',                                        # the opening of a quotation
    "Dellinger, *From Yale to Jail* (1993), 208–15",                  # the opening of an italic title
    "n: '\"[From the Diary of Shcherbakov I.S.",                      # the opening of a bracket
    "''From Marx to Mao Tse-tung''",                                  # YAML's doubled apostrophe, opening
    "the start of 1960. From mutual fear the world's two",            # a sentence's first word
    'I have gotten the idea." From his trips: "we are going',         # after a quotation that ends a sentence
    '"From now on, I am telling the lawyers how to fight"',          # a quotation of a sentence
    "spread everywhere.{1} From province to commune",                 # after a cut mark
    "Political Tendencies; From Thurmond to Wallace",                 # after a semicolon
    "A Swiss Paper Says / From Office",                               # after a slash
    "从海岸到海岸 From",                                              # after the characters of the original
    "Telegram FROM the Embassy",                                      # capitals throughout, as printed
    "a letter from Gu Jiayi",                                         # already in lower case
    "[[w.from-x]] and https://example.org/Excerpts-From-Speech",      # an id, an address
    "",
]


@pytest.mark.parametrize("before,after", CHANGED)
def test_changed(before, after):
    assert T.title_case(before) == after
    assert T.places(before) and not T.places(after)


@pytest.mark.parametrize("text", UNCHANGED)
def test_unchanged(text):
    assert T.title_case(text) == text
    assert T.places(text) == []


def test_none():
    assert T.title_case(None) is None and T.places(None) == []


def test_word_list_is_one_constant():
    assert T.SHORT == ("from",)


def test_rewrite_lines_skips_ids_and_addresses():
    lines = ["  - id: cal.1961-02-01.x\n", "    url: https://x.org/Telegram From\n",
             "    n: 'Telegram From the Embassy in France.'\n", "    tags: [Letter From]\n"]
    out, changes = T.rewrite_lines(lines)
    assert out == [lines[0], lines[1], "    n: 'Telegram from the Embassy in France.'\n", lines[3]]
    assert [n for n, _, _ in changes] == [3]


def test_claim_map_takes_the_new_hash():
    c_old = '"Missiles From Turkey":{1} Turks man the Jupiters.'
    c_new = '"Missiles from Turkey":{1} Turks man the Jupiters.'
    entry = "entries:\n  - id: cal.x\n    c: '{}'\n    src:\n      c: {}\n      rows: ['w.a 1: all']\n"
    old = entry.format(c_old, T.chash(c_old))
    new = entry.format(c_new, T.chash(c_old))
    text, done = T.fresh_hashes(old, new)
    assert done == ["cal.x"] and f"c: {T.chash(c_new)}\n" in text
    assert T.chash("a{1} b") == T.chash("a b")                      # made on the line without its cut marks


def test_a_stale_map_stays_stale():
    entry = "entries:\n  - id: cal.x\n    c: '{}'\n    src:\n      c: 0000abcd\n      rows: []\n"
    text, done = T.fresh_hashes(entry.format("Kishi From Going"), entry.format("Kishi from Going"))
    assert done == [] and "c: 0000abcd" in text


def test_check_finds_what_is_left():
    from bib.check import title_case_left
    e = {"id": "cal.x", "c": "Telegram From Paris.", "n": "From Jan. 1.", "src": {"rows": ["Letter From X"]},
         "url": "Letter From X", "gloss": [{"text": "Return From the Moon"}]}
    assert title_case_left(e) == [("c", "From"), ("gloss.text", "From")]
