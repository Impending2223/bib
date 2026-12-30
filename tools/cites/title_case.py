"""The short words of a title in the Bluebook's case, rule 8(a) (the owner, Dec. 19, 2026: "a lower case 'from' in our
citations"): the words of a heading or title are capitalized, but not the articles, conjunctions and prepositions of
four or fewer letters, unless one begins the title or follows a colon. SHORT holds the words this applies to: "from"
alone for now; the owner may widen it to every short article, conjunction and preposition.

    title_case(text)            the text with each short word inside a title in lower case
    places(text)                [(offset, word)]: where title_case would change the text (check's [title-case])
    python3 -I tools/cites/title_case.py              a dry run over lists/*/*.yaml and works/*.yaml: each change
    python3 -I tools/cites/title_case.py --write      the files rewritten in place
    --root DIR                                        another checkout, or a copy

STYLE
1. A word is "inside a title" where it follows another word of the same title. In the series' running text a
   capitalized "From" after a word occurs only inside a title (a FRUS heading, a Public Papers title, a headline),
   since a sentence writes the word in lower case; so one test serves a title given alone (the daybook's) and a title
   inside a note ("Telegram From the Embassy in Saigon to the Department of State" -> "Telegram from the ...").
2. The word follows a word where, after the space before it, the text before ends in a letter or a digit ("Kishi
   From Going"), a comma ("Chairmen, From Vice President"), a closing parenthesis or bracket, or a closing quotation
   mark or italic mark that itself follows a letter ('"Report to the Nation" From the Boy Scouts'); or where it is
   joined by a hyphen to a word before it ("Freedom-From-Hunger"). A letter of Chinese, Japanese or Korean does not
   count as a word of the title: a romanized title stands after the characters of the original.
3. Never inside a title, so left as written: the first word of the text; a word after a colon (a subtitle, or a
   field's key); after an opening quotation mark, italic mark, bracket or parenthesis, with no space between (the
   opening of a quotation or of an italic title: '"From Coast to Coast"', '*From Yale to Jail*', "[From the Diary
   ..."); after a semicolon, a slash or a cut mark (an em dash is not a colon: after it the word is mid-title, the owner, Dec. 19) ("{1}"); after the end of a sentence (". From", '." From',
   "? From"). These are the places a title or a sentence begins, so a quotation of a sentence that opens with "From",
   and a sentence of the note's own, keep the capital.
4. Only the capitalized form ("From") is changed; a word in capitals throughout ("FROM") is left as printed.
5. Never inside an address or an id: a link's address ("](...)"), a bare URL, an [[id]] and a `code` span are held
   apart while the text is read (the en-dash script's mask, tools/works/endash.py). The rewrite touches every text
   line of the hand-kept lists and the cards, never the lines of an id, an address, a tag or an alias.
6. A calendar entry whose `c` changes and whose claim map (`src`) was made against the old `c` takes the new `c`'s
   hash (tools/bib/claims.py, chash): the change is one of case only, so the map's parts still fit.
7. The daybook (daybook/<YYYY-MM>.yaml) is generated and is not rewritten: the build applies title_case where it shows
   a document's title (tools/bib/daybook.py doc_html; tools/bib/opinions.py; tools/bib/ebooks.py; tools/bib/lives.py
   through markup.lower_from).
"""
import glob
import hashlib
import os
import re
import sys

SHORT = ("from",)               # the owner may widen it: the articles, conjunctions and prepositions of four letters or fewer
CAPS = tuple(w.capitalize() for w in SHORT)
WORD = re.compile(r"\b(" + "|".join(w.capitalize() for w in SHORT) + r")\b")
MASK = re.compile(r"\]\([^)\s]*\)|\[\[[^\]]*\]\]|https?://\S+|`[^`]*`")
CLOSERS = "\"'”’*"
SPACE = " \t\u00a0"


def _word_char(ch):
    """A letter or digit of a Latin, Greek or Cyrillic title (STYLE 2): not the characters of Chinese, Japanese or
    Korean, which stand before a romanized title."""
    return ch.isalnum() and ord(ch) < 0x2E80


def _mid(t, i):
    """Whether the word at offset i of t follows another word of its title (STYLE 2 and 3)."""
    j = i
    while j > 0 and t[j - 1] in SPACE:
        j -= 1
    if j == 0:
        return False
    ch = t[j - 1]
    if j == i:                                   # joined to what stands before it
        return ch in "-\u2010\u2014" and j >= 2 and _word_char(t[j - 2])
    if _word_char(ch) or ch in ",)]\u2014":
        return True
    if ch in CLOSERS:                            # a closing quotation or italic mark: after a word, or after a sentence
        k = j - 1
        while k > 0 and t[k - 1] in CLOSERS:
            k -= 1
        return k > 0 and (_word_char(t[k - 1]) or t[k - 1] in ",)")
    return False


def _masked(t):
    held = []
    m = MASK.sub(lambda x: held.append(x.group(0)) or f"\x00{len(held) - 1}\x00", t)
    return m, held


def _unmask(t, held):
    return re.sub(r"\x00(\d+)\x00", lambda x: held[int(x.group(1))], t)


def places(text):
    """[(offset in the masked text, word)]: each short word inside a title that is not yet in lower case."""
    if not text or not isinstance(text, str) or not any(w in text for w in CAPS):     # (most texts: no such word)
        return []
    t, _ = _masked(text)
    return [(m.start(), m.group(1)) for m in WORD.finditer(t) if _mid(t, m.start())]


def title_case(text):
    """The text with each short word (SHORT) inside a title in lower case (STYLE 1-5): 'Memorandum From Rusk to
    Kennedy' -> 'Memorandum from Rusk to Kennedy'; 'From Coast to Coast' and '*Reflections: From Yalta*' unchanged."""
    if not text or not isinstance(text, str):
        return text
    t, held = _masked(text)
    out = WORD.sub(lambda m: m.group(1).lower() if _mid(t, m.start()) else m.group(1), t)
    return _unmask(out, held) if held else out


# ---------------------------------------------------------------- the rewrite of the hand-kept files

KEY_LINE = re.compile(r"^(\s*-?\s*)([\w-]+):(\s|$)")
SKIP_KEYS = {"id", "url", "urls", "copy", "tags", "aliases", "alias", "key", "base", "href", "link", "drive", "file"}


def chash(c):
    """tools/bib/claims.py's hash of a `c` (STYLE 6), made on the line as the store reads it: its cut marks
    ("{1}", tools/bib/cuts.py) taken out."""
    return hashlib.sha1(re.sub(r"\{\d+\}", "", c or "").encode("utf-8")).hexdigest()[:8]


def rewrite_lines(lines):
    """(new lines, [(line number, old, new)]): every text line with its titles' short words in lower case."""
    out, changes = [], []
    for n, line in enumerate(lines, start=1):
        k = KEY_LINE.match(line)
        if k and k.group(2) in SKIP_KEYS:
            out.append(line)
            continue
        new = title_case(line)
        if new != line:
            changes.append((n, line, new))
        out.append(new)
    return out, changes


def _entries(data):
    """The entries of a list's file, or the cards of a works file: every dict with an id, anywhere."""
    if isinstance(data, dict):
        if "id" in data:
            yield data
        for v in data.values():
            yield from _entries(v)
    elif isinstance(data, list):
        for v in data:
            yield from _entries(v)


def fresh_hashes(old_text, new_text):
    """new_text with each claim map made against an old `c` that the rewrite changed given the new `c`'s hash
    (STYLE 6); and the ids so updated."""
    import yaml
    old = {e["id"]: e for e in _entries(yaml.safe_load(old_text))}
    done = []
    for e in _entries(yaml.safe_load(new_text)):
        o = old.get(e["id"])
        src = e.get("src")
        if not o or not isinstance(src, dict) or o.get("c") == e.get("c"):
            continue
        if src.get("c") == chash(o.get("c")) and isinstance(o.get("c"), str):
            a, b = f"c: {src['c']}\n", f"c: {chash(e.get('c'))}\n"
            if new_text.count(a) == 1:
                new_text = new_text.replace(a, b)
                done.append(e["id"])
    return new_text, done


def main(argv):
    root = argv[argv.index("--root") + 1] if "--root" in argv else os.path.dirname(os.path.dirname(os.path.dirname(
        os.path.abspath(__file__))))
    write = "--write" in argv
    files = sorted(glob.glob(os.path.join(root, "lists", "*", "*.yaml"))) + sorted(
        glob.glob(os.path.join(root, "works", "*.yaml")))
    total, hashed = 0, []
    for path in files:
        text = open(path, encoding="utf-8").read()
        lines, changes = rewrite_lines(text.splitlines(keepends=True))
        if not changes:
            continue
        new = "".join(lines)
        new, done = fresh_hashes(text, new)
        hashed += done
        rel = os.path.relpath(path, root)
        for n, a, b in changes:
            print(f"{rel}:{n}: {a.strip()[:160]}")
        total += sum(len(places(a)) for _, a, _ in changes)
        if write:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new)
    print(f"{total} words in lower case{'' if write else ' (dry run: --write to rewrite)'}; "
          f"{len(hashed)} claim maps given the new hash: {', '.join(hashed)}")


if __name__ == "__main__":
    main(sys.argv[1:])
