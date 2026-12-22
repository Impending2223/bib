"""The calendar's cites of works read through another work, turned into links to the works' cards: the third step of "Works
cited second-hand, carded" (the owner, Dec. 19, 2026, rules/owner-words/2026-12.md), after the cards (second_hand_cards.py).

    python3 tools/works/second_hand_links.py             a dry run: every change, before and after, and what is left
    ... --write            the changes, in lists/cal/ (only when no reader is at work there)
    --root DIR             another copy of the tree
    --sample N FILE        N changes spread over the calendar, written to FILE
    --left FILE            the cites left, with the reason
    --quiet                the counts alone

STYLE
1. A cite is changed only in a clause that says "(cited by [[w.x]], ...)" or "quoted in", as second_hand.py finds them, and only
   where the work is one of the cards of notes/works/second-hand-cards.tsv.
2. From the author's name to the parenthetical with the place, publisher and year is the link; the pinpoint follows it as every
   linked cite has it: 'Fager, *Selma 1965* (Boston: Beacon, 1985), pp. 26–27 (cited by ...)' becomes '[[w.fager-selma-1965]],
   26–27 (cited by ...)'. The build prints the work in the Bluebook's form, with no place and no publisher. The volume, the page,
   "(cited by ...)", "marking not seen" and every word after stay as they are.
3. A chapter's cite, with its collection's, is one link, to the chapter's card, and an article's, with its journal, number and
   date. Where the chapter has no card and its collection has, the collection alone is linked.
4. Nothing is lost: each word, number and character the link replaces is on the card, on its collection's, or in the row of the
   list it was made from (`lost`). Otherwise the cite is left, and listed with what the card lacks. So is a cite of another
   year (another edition), one two cards answer to, and one inside a web link.
5. The claim map holds: a change that would leave a `src` row naming nothing (claims.resolve) is not made.
6. A second run changes nothing: a linked cite is no longer a title in the text.
"""
import argparse
import collections
import glob
import os
import re
import sys

import yaml

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(REPO, "tools"))
sys.path.insert(0, HERE)

from bib import claims, works as W  # noqa: E402
from newspaper_cites import emit, values  # noqa: E402
import second_hand as S  # noqa: E402
import second_hand_cards as C  # noqa: E402

NUM = r"(?:\d+(?:[–-]\d+)?|[ivxlc]+(?:[–-][ivxlc]+)?)(?![\w])"
PIN = re.compile(rf"\s*[,:，]?\s*(?:(?:at\b|pp?\.?)\s?|第(?=[\d–-]+[頁页]))?(?={NUM}|[\d–-]+[頁页])")
VOL = re.compile(r",? (?:vol\. ?\d+|[IVX]+)(?=,)")
YEAR = re.compile(r"\b(?:1[89]|20)\d\d\b")
COMMON = set("in ed eds and the a an of trans with vol vols no nos pp p et al with at press n d original printed ms".split())


class Cards:
    """The cards of the list, each with what a cite may say of it."""

    def __init__(self, root):
        self.cat = W.Catalogue(root)
        rows = {C.row_key(r): r for r in C.read_tsv(os.path.join(root, C.NOTES, "second-hand-works.tsv"))}
        S.card_rows()                              # the kinds and titles of cards, which S.read asks for
        self.items = []
        self.info = {}
        for m in C.read_tsv(os.path.join(root, C.NOTES, "second-hand-cards.tsv")):
            card = self.cat.get(m["card"])
            row = rows.get(m["key"])
            if card is None:
                continue
            self.info[m["card"]] = self.known(card, row)
            forms = [self.form(self.cat.fields(m["card"]) or {}, m["kind"])]
            if row:
                forms.append(self.of_row(row))
            self.items.append((m["card"], card, m["kind"], forms))

    @staticmethod
    def form(f, kind):
        names = [(S.CJK_RUN.sub("", n).strip(), "".join(S.HANC.findall(n))) for n in (f.get("author") or f.get("editor") or [])]
        t, zh = str(f.get("title") or ""), str(f.get("script") or "")
        pin = bool(zh) or S.is_pinyin(t)
        return S.keys(S.blank(kind=kind, authors=names, pinyin=t if pin else "", title="" if pin else t, script=zh,
                              year=str(f.get("year") or "")))

    @staticmethod
    def of_row(r):
        rom = [x.strip() for x in re.sub(r"\s*\(ed\.\)$", "", r["author"]).split(";") if x.strip()]
        han = [x.strip() for x in r["author_characters"].split(";") if x.strip()]
        names = list(zip(rom, han)) if len(rom) == len(han) else [(x, "") for x in rom] + [("", x) for x in han]
        return S.keys(S.blank(kind=r["kind"], authors=names, pinyin=r["pinyin"], title=r["title"], script=r["characters"],
                              journal=r["journal"], year=r["year"]))

    def known(self, card, row):
        """Every word a cite may say and the card answers for."""
        parts = [self.cat.render(card["id"])] + [str(card.get(k) or "") for k in ("place", "publisher", "year", "paren", "title")]
        box = self.cat.get(card["in"]) if card.get("in") else None
        if box:
            parts += [self.cat.render(box["id"])] + [str(box.get(k) or "") for k in ("place", "publisher", "year", "paren", "n")]
        if row:
            parts += [row[k] for k in ("author", "author_characters", "journal", "journal_characters", "title", "pinyin",
                                       "characters", "issue")]
        t = " ".join(parts)
        return {S.fold(w) for w in re.findall(r"[^\W\d_]+", S.CJK_RUN.sub(" ", t))}, set(re.findall(r"\d+", t)), S.simplify(t), S.letters(t)

    def match(self, w):
        """(the card of a cite read by second_hand.read, or None; why not)."""
        w = S.keys(dict(w))
        hits = []
        for cid, card, kind, forms in self.items:
            if any(S.same(w, dict(f, year=w["year"] if not f["_y"] else f["year"])) for f in forms):
                hits.append((cid, card, forms))
        if w["year"]:
            near = [h for h in hits if str(h[1].get("year") or (self.cat.fields(h[0]) or {}).get("year") or "") in ("", w["year"])
                    or w["year"] in self.info[h[0]][1]]
            if hits and not near:
                return None, f"another year than the card's ({hits[0][0]})"
            hits = near
        if w["journal"] and w["kind"] == "article":
            j = S.letters(w["journal"])
            hits = [h for h in hits if j[:6] in S.letters(" ".join(sorted(self.info[h[0]][0]))) or not j
                    or all(S.fold(x) in self.info[h[0]][0] for x in re.findall(r"[^\W\d_]+", w["journal"]))]
        if len(hits) > 1:
            named = [h for h in hits if w["authors"] and h[1].get("author")]
            hits = named if len(named) == 1 else hits
        if len(hits) == 1:
            return hits[0], ""
        return None, "two cards answer to it: " + ", ".join(h[0] for h in hits) if hits else ""


def lost(span, info, gloss=()):
    """What the card does not say of the words the link replaces."""
    for g in gloss:
        span = span.replace(g, " ") if g else span
    words, nums, zh, run_together = info
    span = re.sub(r"\[\[[^\]]*\]\]", " ", span)
    for rom, han in re.findall(f"([A-Z][A-Za-z' -]+?) ?([{S.HAN}]+)", span):    # "Zhonggong dangshi chubanshe 中共黨史出版社"
        if len(S.letters(rom)) > 6 and S.letters(rom) in run_together and S.reads_as(rom, han):
            span = span.replace(han, " ", 1)
    for part in [k[1] for k in S.tokens(span)] + re.findall(r"[A-ZÀ-ỹ][\w'’-]+(?: [\w'’-]+)+", span):
        if len(S.letters(part)) > 6 and S.letters(part) in run_together:      # "qinli ji", "Shishi" on a card's "qinliji", "Shi Shi"
            span = span.replace(part, " ".join(re.findall(r"\d+", part)), 1)
    out = []
    for run in re.findall(f"[{S.HAN}]+", span):
        s = re.sub("年第?|第|期|編著|编著|主編|主编|編|编|香港|北京|等|月|載|载", "", run)
        if s and S.simplify(run) not in zh and S.simplify(s) not in zh:
            out.append(run)
    bare = S.CJK_RUN.sub(" ", span)
    for x in re.findall(r"[^\W\d_]+", bare):
        f = S.fold(x)
        if f in words or f in COMMON or any(f[:3] == k[:3] for k in words if f[:3] in C.MONTHS and len(k) > 2):
            continue
        out.append(x)
    return out + [n for n in re.findall(r"\d+", bare) if n not in nums]


def lead_start(text, a, b, names):
    """Where the names before a title begin in text[a:b], or None where other words stand between (`names` as S.authors
    reads them)."""
    seg = text[a:b]
    at = None
    for r, h in names:
        for x in (r, h):
            i = seg.find(x) if x else -1
            if i >= 0 and (at is None or i < at):
                at = i
    if at is None:
        return None
    rest = seg[at:]
    for r, h in sorted(names, key=lambda n: -len(n[0])):
        for x in (r, h):
            rest = rest.replace(x, " ") if x else rest
    if re.sub(r"[\s,;:：.&()·、，]|\b(?:and|with|eds?|et al|Jr|Sr|comps?)\b|主編|編著|編|等", "", rest):
        return None
    return a + at


def own_volume(text, e, render):
    """The end of ", vol. 70, *Gongchandang zhi* 《共產黨志》" after a set's title, where the card is that volume's."""
    m = re.match(r",? vol\. ?(\d+)", text[e:])
    if not m or f"vol. {m.group(1)}:" not in render:
        return e
    e += m.end()
    m = re.match(r", (?=[*《])", text[e:])
    k = next(iter(S.tokens(text[e + m.end():e + m.end() + 200])), None) if m else None
    if k and k[4] == 0 and (k[1] or k[2]) and k[1] in render and S.simplify(k[2]) in S.simplify(render):
        e += m.end() + k[5]
    return e


def printed(text, i, info, card):
    """(end, what is kept) of the parenthetical after a title, place, publisher and year; (i, "") where there is none."""
    z = re.match(rf"\s*[,，]\s*((?:[{S.HAN}]+[：:])?[{S.HAN}]*(?:出版社|書局|书局|書店|书店))[,，]\s*((?:1[89]|20)\d\d)年(?:\d+月)?", text[i:])
    if z:                                                       # ',江蘇人民出版社,1990年,第69頁'
        bad = lost(z.group(1) + z.group(2), info)
        return (i, "", bad) if bad else (i + z.end(), "", [])
    m = re.match(r"\s*\(((?:[^()]|\([^()]*\))*)\)", text[i:])
    if not m:
        return i, "", []
    if re.match(r"[A-Z][a-z][^\d;\"\[]+$", m.group(1)) and not lost(m.group(1), info) and not C.S.PRESS.search(m.group(1)):
        return printed(text, i + m.end(), info, card)           # the title's English, which the card gives
    parts = re.split(r"; ", m.group(1))
    head = parts[0]
    if not (YEAR.search(head) or re.search(r"dissertation|thesis", head) or head in ("n.d.",) or C.S.PRESS.search(head)) or re.match(r"(?:cited|quoted) (?:by|in)\b", head) \
            or len(re.findall(r"[a-z]", head)) > 90:
        return i, "", []
    if lost(head, info):
        return i, "", lost(head, info)
    keep = "; ".join(parts[1:])
    return i + m.end(), f" ({keep})" if keep else "", []


def after_journal(text, k):
    """The end of an article's number and date, `k` the end of its journal's name; None where none is read."""
    vol, no, date, n = C.issue_of(text[k:k + 160])
    return k + n if n else None


def change(text, cards, memo, log):
    """The text with its second-hand cites of carded works linked; each change and each refusal goes to `log`."""
    pos = 0
    for item, _ in list(S.cites(text)):
        key = item[:60]
        a = text.find(key, pos)
        if a < 0:
            a = text.find(item[:25], pos)
        if a < 0 or "[[" in item[:2]:
            continue
        if item not in memo:
            kind, ws = S.read(item)
            memo[item] = [(w, *cards.match(w)) for w in ws if w["kind"] in C.WORK]
        end = min([m.end() for m in S.CITED.finditer(text, a)][:1] or [len(text)])
        done = False
        for w, hit, why in sorted(memo[item], key=lambda x: x[0]["kind"] not in ("chapter", "article", "thesis")):
            if done and w["kind"] == "book":
                continue
            if hit is None:
                if why:
                    log.append(("left", why, item))
                continue
            new, reason = link(text, a, end, w, hit, cards)
            if new is None:
                log.append(("left", reason, item))
                continue
            before, after, text2, shift = new
            log.append(("change", hit[0], before, after))
            text, end, done = text2, end + shift, True
        pos = a + 1
    return text


def of_card(tok, w, forms):
    """Whether a title in the text is the card's own, not its journal's or its collection's."""
    p, ti, s, _ = S.named(tok)
    x = S.keys(S.blank(kind=w["kind"], authors=w["authors"], pinyin=p, title=ti, script=s, year=w["year"]))
    return any(S.same_title(x, f) for f in forms)


def link(text, a, end, w, hit, cards):
    """((before, after, the new text, the change of length), "") or (None, why)."""
    cid, card, forms = hit
    info = cards.info[cid]
    seg = text[a:end]
    want = [w["title"] or w["pinyin"], w["script"]]
    if "Almanac" in w["title"]:
        return almanac(text, a, end, cid, card)
    toks = [k for k in S.tokens(seg) if (k[1] and k[1] in want or k[2] and k[2] == want[1]) and of_card(k, w, forms)]
    if not toks and want[0] and not w["script"] and seg.count(want[0]) == 1 and seg.find(want[0]) == S.tidy(seg).find(want[0]):
        x = seg.find(want[0])                            # a title in plain type: 'Whitehead, Attack on Terror (1970), 202'
        toks = [k for k in [("I", want[0], "", "", x, x + len(want[0]), 0)] if of_card(k, w, forms)]
    if not toks:
        return None, "its title is not read in the text"
    k = toks[0]
    lv = S.levels(text[:a + k[5]] + "]")
    if re.search(r"\[[^\[\]]*$", text[a:a + k[4]]) or lv[a + k[4]] and text[:a + k[4]].count("[") > text[:a + k[4]].count("]"):
        return None, "inside a web link"
    i, e = a + k[4], a + k[5]
    gloss = [k[3]] if k[3] else []
    start = i
    lead0 = a
    if w["kind"] == "book":
        ms = list(re.finditer(r"\bin (?=[A-Z\u3400-\u9fff*《])|; |\) and ", text[a:i]))
        lead0 = a + (ms[-1].end() if ms else 0)
    if w["authors"]:
        start = lead_start(text, lead0, i, w["authors"])
        if start is None:
            return None, "other words between the author and the title"
    else:
        names = [(S.CJK_RUN.sub("", n).strip(), "") for n in (card.get("author") or card.get("editor") or [])]
        names += [(W.surname(n), "") for n, _ in names if n]
        near = lead0 + max(text[lead0:i].rfind(" in ") + 4, text[lead0:i].rfind(" from ") + 6, 0) if " " in text[lead0:i] else lead0
        before = lead_start(text, near, i, [n for n in names if n[0]]) if names else None
        if before is not None:
            start = before
        elif card.get("author") and re.search(r"[A-Za-z]{3}", text[lead0:i]) or re.search(r"\beds?\., $", text[lead0:i]):
            return None, "the words before the title are not read as its author"
        elif not re.search(r"(?:^|[;:,.(\[，：—][\"”]? ?|\b(?:in|and|see|of|from|the|or|by|also|as|on|with) )$", text[a:i]):
            return None, "other words run into the title"
        m = re.search(r"《([^《》]+)》 vol\. ?(\d+), $", text[a:i])       # '《河北省志》 vol. 71, 《公安志》'
        if m and f"vol. {m.group(2)}:" in cards.cat.render(cid):
            start = a + m.start()
    kept = ""
    e = own_volume(text, e, cards.cat.render(cid))
    if w["kind"] == "article":
        rest = text[e:end]
        own = re.match(r"[,.]? (?:in )?\[\[" + re.escape(w["in"]) + r"\]\]", rest) if w["in"] else None
        jt = next((x for x in S.tokens(rest) if x[0] in "IG" and x[4] < 60), None)
        if own:
            at = e + own.end()
        elif jt:
            at = e + jt[5]
        else:
            m = re.match(r",? (?:in )?(?:the )?" + re.escape(w["journal"]), rest) if w["journal"] else None
            p = C.PAGED.match(rest.lstrip(", "))
            if p:
                stop = e + len(rest) - len(rest.lstrip(", ")) + p.start("page") + len(p.group("page"))
                tail = text[stop:]
                y = re.match(r"((?:, [\d–-]+)*) \(" + p.group("year") + r"\)", tail)
                if card.get("vol") != p.group("vol") or not y or card.get("page") != p.group("page"):
                    return None, "another volume or page than the card's"
                return splice(text, start, stop + y.end(), f"[[{cid}]]" + y.group(1))
            if not m:
                return None, "its journal is not read in the text"
            at = e + m.end()
        n = after_journal(text, at)
        if n is None:
            return None, "its journal's number or date is not read in the text"
        e = n
    elif w["kind"] == "chapter" and (w["journal"] or w["jscript"]):
        box = next((x for x in S.tokens(text[e:end]) if x[0] in "IG" and (x[1] == w["journal"] or x[2] == w["jscript"] != "")), None)
        if not box:
            return None, "its collection is not read in the text"
        gloss += [box[3]] if box[3] else []
        e += box[5]
        e, kept, bad = printed(text, e, info, card)
        if bad:
            return None, "not on the card: " + " ".join(bad)
    elif w["kind"] == "chapter" and w["in"]:
        m = re.match(r"[,.]? (?:in )?\[\[" + re.escape(w["in"]) + r"\]\]", text[e:])
        if not m:
            return None, "its collection's link is not beside it"
        e += m.end()
        return splice(text, start, e, f"[[{cid}]]")
    else:
        e, kept, bad = printed(text, e, info, card)
        if bad:
            return None, "not on the card: " + " ".join(bad)
    bad = lost(text[start:e].replace(kept.strip(" ()"), " ") if kept else text[start:e], info, gloss)
    if bad:
        return None, "not on the card: " + " ".join(bad)
    if gloss and not (card.get("trans") or "[" in str(card.get("c") or "")):
        return None, "the English in the cite is not on the card"
    after = f"[[{cid}]]"
    v = VOL.match(text[e:])
    if v and re.search(r"vol\. ?\d+$", v.group(0)) and v.group(0).strip(", ") + "\n" in cards.cat.render(cid) + "\n":
        e += v.end()                                     # "in *The Johnson Years*, vol. 3" is the card's own
    elif v:
        after += v.group(0) if v.group(0).startswith(",") else "," + v.group(0)
        e += v.end()
    if re.match(r",? pp?\.?(?= ?[(;,])", text[e:]):
        return None, "a page sign with no page"
    m = PIN.match(text[e:])
    if m and not re.match(YEAR.pattern + r"\b(?!–)", text[e + m.end():]):
        pages = re.match(rf"[\d–-]+(?:[頁页]、[\d–-]+)*(?=[頁页])|{NUM}(?:(?:, | and | n\.? ?){NUM})*", text[e + m.end():]).group(0)
        after += ", " + re.sub("[頁页]、", ", ", pages)
        e += m.end() + len(pages)
        e += text[e:e + 1] in ("頁", "页")
        y = re.match(r" \((" + YEAR.pattern + r")\)", text[e:])
        if y and y.group(1) == str(card.get("year") or ""):
            e += y.end()
    return splice(text, start, e, after + kept)


def almanac(text, a, end, cid, card):
    y = re.search(r"\d{4}$", card["c"]).group(0)
    m = re.search(rf"(?:{y} )?\*?(?:{y} )?(?:CQ|Congressional Quarterly) Almanac(?:,? {y})?\*?(?:,? \(?{y}\)?)?", text[a:end])
    if not m or y not in m.group(0):
        return None, "the almanac's year is not beside its name"
    e = a + m.end()
    p = PIN.match(text[e:])
    out = f"[[{cid}]]"
    if p:
        out, e = out + ", ", e + p.end()
    return splice(text, a + m.start(), e, out)


def splice(text, start, e, new):
    if start and text[start - 1] == "[" or text[e:e + 2] == "](":
        return None, "inside a web link"
    out = text[:start] + new + text[e:]
    lo, hi = max(0, start - 60), 110
    return ((text[lo:e + hi], out[lo:start + len(new) + hi], out, len(new) - (e - start)), "")


def run(root, write=False, only=None):
    """(changes, left): [(entry, field, card, before, after)], [(entry, reason, item)]."""
    cards, memo = Cards(root), {}
    changes, left = [], []
    for path in sorted(glob.glob(os.path.join(root, "lists", "cal", "*.yaml"))):
        raw_text = open(path, encoding="utf-8").read()
        lines = raw_text.split("\n")
        ents, touched = None, False
        for i, pre, raw, eid, fld in values(lines):
            if not S.CITED.search(raw) or only and eid not in only:
                continue
            v = yaml.safe_load(raw)
            if not isinstance(v, str):
                continue
            log, new, was = [], v, None
            while new != was:                      # a link made beside a cite can let the next be read
                was, again = new, []
                new = change(was, cards, memo, again)
                log = [x for x in log if x[0] == "change"] + again
            left += [(eid, x[1], x[2]) for x in log if x[0] == "left"]
            if new == v:
                continue
            if fld == "n":
                ents = ents or {e["id"]: e for e in (yaml.load(raw_text, S.LOADER) or {}).get("entries") or []}
                e = ents.get(eid)
                if e and e.get("src"):
                    ok = lambda n: {r for r, kind, *_, item in claims.resolve(dict(e, n=n)) if kind and item is not None}  # noqa
                    if not ok(v) <= ok(new):
                        left.append((eid, "a row of the claim map would name nothing", v[:120]))
                        continue
            changes += [(eid, fld, x[1], x[2], x[3]) for x in log if x[0] == "change"]
            line = emit(pre, raw, new)
            assert yaml.safe_load(line[len(pre):]) == new, (path, i + 1)
            lines[i], touched = line, True
        if touched and write:
            with open(path, "w", encoding="utf-8") as fh:
                fh.write("\n".join(lines))
    return changes, left


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--root", default=REPO)
    ap.add_argument("--sample", nargs=2, metavar=("N", "FILE"))
    ap.add_argument("--left", metavar="FILE")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args(argv)
    changes, left = run(a.root, a.write)
    if not a.quiet:
        for eid, fld, cid, before, after in changes:
            print(f"{eid} ({fld}) {cid}\n  before: {before}\n  after:  {after}")
    print(f"{len(changes)} cites of {len({c[2] for c in changes})} works linked, in {len({c[0] for c in changes})} entries"
          + ("" if a.write else " (dry run)"))
    print(f"{len(left)} cites of carded works left:",
          dict(collections.Counter(re.sub(r"[:(].*", "", r).strip() for _, r, _ in left).most_common()))
    if a.sample:
        n = int(a.sample[0])
        pick = [changes[i * len(changes) // n] for i in range(min(n, len(changes)))]
        with open(a.sample[1], "w", encoding="utf-8") as fh:
            fh.write(SAMPLE.format(n=len(pick), total=len(changes)))
            for k, (eid, _, cid, before, after) in enumerate(pick, 1):
                fh.write(f"## {k}. {eid}\n\nBefore:\n\n```\n{before}\n```\n\nAfter:\n\n```\n{after}\n```\n\n")
    if a.left:
        with open(a.left, "w", encoding="utf-8") as fh:
            fh.write(C.tsv(["entry", "why", "cite"], left))


SAMPLE = """# The calendar's second-hand cites as links: {n} of {total} changes

Made by `tools/works/second_hand_links.py --sample`, a dry run: no entry is changed yet. Each shows the cite in its place, cut to the words around it. The build prints `[[w.x]]` as the work's citation in the Bluebook's form.

"""


if __name__ == "__main__":
    main()
