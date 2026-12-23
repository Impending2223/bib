# FRUS documents of Oct. 28-31, 1961 (frus-1961-10-10-haiku, Haiku reader, Dec. 22, 2026)

Patch: `inbox/2026-12-22-frus-1961-10-10-haiku.yaml` (patch frus-1961-10-10-haiku). Witnesses: `inbox/witnesses/2026-12-22-frus-1961-10-10-haiku.yaml`.

## Copy and pages

FRUS 1961–63 as printed, the text copy of the 28 documents in the assignment, held in the reader's scratch directory (592 lines, read in full). Offset: none; the documents are cited by series and document number, not by page.

Read: all 28 documents of the list (I, docs. 198–201, 203; VII–IX supp., docs. 63, 396; VII, docs. 88, 89; VIII, doc. 53; XIII, docs. 21, 115, 291; XIV, docs. 198–201; XVII, docs. 134, 135; XX, doc. 134; XXI, doc. 52; XXII, doc. 244; XXIII, doc. 76; XXV, docs. 17, 45, 46, 47, 131), with their footnotes.

## Cites held up

The 28 documents are cited in the patch's notes, one or more each. Each entry's cite was checked against the copy for document number, date, sender and addressee as the copy prints them. Existing calendar cites to these documents were not audited in full in this run; the auditor should read them.

## Faults found and fixed in the run

- A minister's name in the Korea entry (cal.1961-10-28.korea-3) was first written as "Chong Hae-hyok", which the copy does not print; the copy has "Chonghmae-hyok" and the entry now says so, with a Check.
- Three name tags had been dropped to pass the check; restored with register rows (see below), as C13 requires.

## Names

Register rows added to `sources/people.yaml` (each from the copy's own spelling):
- ricardo-lombardi: Ricardo Lombardi (Italy)
- huynh-van-diem: Huynh Van Diem (Viet-Nam)
- nguyen-thanh-lap: Nguyen Thanh Lap (Viet-Nam)
- truong-van-le: Truong Van Le (Viet-Nam)
- chonghmae-hyok: Chonghmae-hyok (Korea; the spelling to check)
- shah-mohammad-reza-pahlavi: Shah Mohammad Reza Pahlavi (Iran)
- col-nam: Col Nam (Viet-Nam)

Left open, with `ok:name-untagged` on cal.1961-10-27.vietnam-8: "Colonel Yankee" and "General La", named by title; the copy gives no polity for Yankee, and "General La" has no register row yet (the copy gives only that form).

## Passed over

None on a ground C10 does not give. Items the copy does not carry in full are told as stubs with a "To check":
- cal.1961-10-30.press-and-broadcasting: the Stephens memorandum, whose text is not declassified in the copy (FRUS XXV, doc. 131).
- cal.1961-11-29.transition-and-staff and cal.1961-12-12.transition-and-staff-2: the news conference remarks and the swearing-in, cited to Public Papers pp. 759 and 798, not in the copy.
- cal.1961-10-31.transition-and-staff-nsc-2: the covering note is described from the memorandum's footnote, not read as a document of its own.

Told without a new entry, by another entry already in the tree: cal.1961-10-12.testing (the letter of Oct. 9 forwarded on Oct. 12) is cal.1961-10-12.testing-3 (not my entry); cal.1961-09-01.vietnam-kontum is the same unit as cal.1961-09-01.vietnam-operations, so I added the Kontum words to that entry (add-words) and dropped my claim.

## Leads

- Public Papers 1961, p. 759 (Nov. 29 news conference) and p. 798 (Dec. 12 swearing-in): not in the copy; they would settle the two transition stubs.
- Telegrams cited in footnotes and not read: Bangkok 615 and 626 (the Taylor visit, FRUS I, doc. 197 for Bangkok 626); Phnom Penh 312 and 388; Tokyo 1277; Brussels 748, 1020 and the consulate telegrams of Oct. 27 and 30; London 1764 and 1833; Ecbus 291; Tehran 297 (read as doc. 135); CINCPAC message DTG 180444Z, Oct. 18 (cited in FRUS I, doc. 203 n.2; not held).
- Seaborg, Journal, vol. 2, p. 186 (the Christmas Island survey, Sept. 21).
- The Chamber of Deputies record of the Lombardi debate (Oct. 18), cited in FRUS XIII, doc. 291.
- The McGarr September 1 report, FRUS I, doc. 200 n.2: a packet of papers, not read.

## Day order

`follows` set in the patch: cal.1961-10-29.iran-2 after cal.1961-10-28.iran-4 (Telegram 341: "The Shah returned to our conversation of Saturday"); cal.1961-10-31.congo after cal.1961-10-29.congo-2 (the measures follow the Rusk letter).

Pairs the pages read give no order, named for the auditor: the Oct. 28 Italy trio (cal.1961-10-28.italy-4 to -3); the Oct. 31 pair of the transition memorandum and its covering note (cal.1961-10-31.transition-and-staff-nsc and -nsc-2); the McGarr letter entries of Oct. 30 (vietnam-2 to -7), one letter with no printed chronology.

## Merger (stage 1, before any merge)

The patch is rewritten against the Sonnet reader's: its repeats are taken out and their ledger claims released; what it adds is `add-words` on the Sonnet entries, with one entry kept (cal.1961-11-29.transition-and-staff, the news conference). Register rows dropped: truong-van-le (truong-vinh-le), chonghmae-hyok (chong-rae-hyok), shah-mohammad-reza-pahlavi (pahlavi-mohammed-reza), col-nam (hoang-thuy-nam). The "Read" counts and fixes above describe the patch as handed in.
