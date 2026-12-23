# lnc-11-1967 (Haiku reader), Dec. 23, 2026

## Copy and offset

- Book: de Gaulle, *Lettres, notes et carnets*, tome 11 (1966–1969), card `w.gaulle-lettres-notes-et-carnets-1987`. An e-book with no printed pages: each cite is by date and addressee (C23); the witness edge `at:` is "1967 n.N".
- Copy: the text files of the run folder (the whole volume's text; the 1967 letters, notes and communiqués; the 1967 part of the chronology; the editor's notes). No Drive fetch was needed.
- Offset: none. The chronology and the notes are read for the 1967 span only.

## Pages read

- The 1967 section of the text, from the year's opening to the last letter of Dec. 31, 1967: every heading (about 190) checked against its printed date line.
- The 1967 part of the chronology: read; its acts wait for a Sonnet reader (see the last section of the Passed over list).
- The editor's notes cited by the 1967 letters: read for the notes attached to Feb. 12, Mar. 17, Mar. 22, May 27, June 5, June 13, June 15, July 15 and Oct. 28 letters.

## Cites held up

- Every entry's date and addressee agree with the book's heading and printed date line.
- The bodies were read against the text letter by letter. Corrections made to the drafts on that reading: Mar. 3 (Wilson): an invented closing sentence removed; Apr. 19 (Adenauer's family): the telegram's text added; Sept. 6 (Tito): two claims the letter does not make removed; Oct. 9 (Macmillan): an invented closing phrase removed; Oct. 28 (Kosygin): tightened to the letter; Nov. 13 (Fumet): an invented final sentence removed; Dec. 4 (Marie Noël): an invented quotation removed; Dec. 19 (Philippe): a remark about Rio that the letter does not contain removed; Dec. 30 (Ben-Gurion): unsupported claims replaced by what the letter says; May 12 (Cailliau): she is de Gaulle's sister, not his niece; Sept. 20 (Philippon): "de Brébisson" as printed; Oct. 21 (Vendroux): the husband is Jean Vendroux, not the brother.
- The July 31 Council communiqué, the June 21 communiqué, the Mar. 22 communiqué and the Apr. 10 note were checked and stand.
- The Jan. 20 Harriman note and its "Check: whether Sainteny declined" stand; the See-link to `cal.1967-01.vietnam-diplomacy` is added.

## Passed over (waits for a Sonnet reader)

- The chronology's dated acts for 1967 (Élysée audiences and state visits, the Adenauer funeral on Apr. 25, the Colbert and Quebec trip of July 15–26, the Poland visit of Sept. 6–12, the Nov. 22 UN resolution, the Six-Day War steps) are dated acts the chronology gives, not letters or notes the volume prints. They wait for a Sonnet reader, who checks each against the calendar's existing entries (cite where entered, a new entry where not).
- Editor's note 60, attached to the May 27 Wilson message, describes a note handed to ministers that the editor ties to Le Figaro of Aug. 29, 1968. It does not match the May 27 message, so nothing is registered from it; a Check on the note's source is the lead below.
- Editor's note 73 (Ayub Khan's message) is used for the witness row `x.1967-07-15.ayub-khan-message` (not held).
- Notes 96 and 97 are book subjects (Chenot's *Être ministre*, Dutourd's *Pluche*), not witnesses; they appear only in the Chenot and Dutourd letters.

## Leads

- Harriman's letter to Sainteny (Jan. 1967), which the Jan. 20 note describes: not in the volume; a lead for the Harriman papers or the Sainteny papers.
- Roger Barberot's study of Mar. 23, 1967 (ambassador in Uruguay), on Algeria: not in the volume; the apostille on it has no printed date of its own and is dated by the study it answers.
- Jacques Chastenet, *En avant vers l'Orient*: the letter's title; check the book's title and date.
- Michel Debré: the Mar. 16 letter gives him as minister of economy and finance; the Oct. 28 heading gives him as Premier ministre. Check.
- The May 13 Pompidou letter is dated May 13 by the book and refers to the press conference of Tuesday (May 16) as still ahead. Check the day.
- Ayub Khan's message of July 15, 1967: a witness row, not held. Open: find the Pakistani record.
- Threads wanting (none made): Algeria (the entries use `africa-algeria-morocco`); Belgium (the Bronne letter uses `europe-and-the-alliance`); India (the Gandhi letters use `south-asia`). Name Algeria, Belgium and India as wanting for the owner.
- Same-day duplicate flags (about 28 warnings in patch-check): letters of the same thread on one day; the merger settles them as distinct letters.
- Name rows and polities: new rows in `sources/people.yaml` (94 lines added); `general-de-brebisson` is a new row whose given name is not printed.

## Patch

- `inbox/2026-12-23-lnc-11-1967-haiku.yaml`: 194 add ops (the 1967 letters, notes, communiqués and the Jan. education note (month only) and the Feb. 23–26 apostille) and 60 `follows` ops, each on the printed order alone within its day (the basis says so). `./bib patch-check` reports 0 errors.
- `inbox/witnesses/2026-12-23-lnc-11-1967-haiku.yaml`: one row, `x.1967-07-15.ayub-khan-message`.
- `sources/witnesses/by-work/gaulle-lettres-notes-et-carnets-1987.yaml`: one edge, `at: '1967 n.73'`.
