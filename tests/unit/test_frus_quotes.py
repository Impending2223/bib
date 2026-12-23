"""tools/daybook/frus_quotes.py: what a line quotes or counts that its documents do not hold."""
from tools.daybook import frus_quotes


def test_misses():
    text = "He said it was a wash-sale, worth $1,700 to them [n.3] and no more."
    assert frus_quotes.misses('A "wash sale" worth $1,700 on Oct. 13.', "Oct. 13", [text]) == []
    assert frus_quotes.misses('"To them ... no more", he adds.', "Oct. 1", [text]) == []
    assert frus_quotes.misses('A "farce" worth $85.', "Oct. 1", [text]) == ['"farce"', "85"]
    assert frus_quotes.misses("The mills, $170 million.", "Oct. 1", ["worth $170,000,000 then"]) == []
