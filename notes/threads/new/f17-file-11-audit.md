# Threads filing, file 11: the audit

This is the audit of `f17-file-11.tsv`, the threads filing of data rows 2371-2607 of `notes/leftovers/threads-to-file-2026-12-16.tsv` (file lines 2372-2608, 237 entries). I mended the TSV in place. Nothing was applied or committed.

## What I read

- The job brief (`rules/briefs/job.md`) and the assignment.
- The owner's words of Dec. 16 in `rules/owner-words/2026-12.md`: the "# threads" notes and the answers to "Threads, 1 of 8" to "8 of 8".
- `notes/proposals/regional-threads-2026-11-28.md`.
- The STYLE note at the head of `tools/threads/rebuild.py`, and `tools/threads/apply_new.py`.
- The statements in `lists/cal/th.yaml` of the threads I needed: Vietnam, Vietnam: Diplomacy, Africa: Algeria and Morocco, and the parents of the China threads in the file.
- The two earlier reports: the first pass (237 rows, 41 unsure) and the unsure pass (41 rows settled, basis "settled:").

The rules I audited against:

- Europe and the alliance holds NATO and the other security arrangements with non-Bloc European states to which the U.S. is a party. Any other entry on a European nation goes to that nation's thread.
- An entry on a Communist party of a noncommunist state goes to the nation's thread, with `communist-parties-abroad` in also.
- Overseas Chinese is a top-level thread. It goes in also where the line has an item of its own on the overseas Chinese, not where they are only named among guests.
- A China subthread is used only where it is the entry's matter.
- The Turkish coup entries outside April-June 1960 go to Turkey or to Turkey: 1960 coup, by their matter.

## The checks by script

I ran these over the whole TSV, before and after the mends. All passed both times.

- One row for each of the 237 ids of the slice. No id is missing, none is doubled, and none is from outside the slice.
- Every row has four columns. No `also` holds a space.
- Every slug, primary and also, is in `lists/cal/th.yaml`.
- No row has its primary in its also, and no also lists a thread twice.
- No row puts a thread beside its own parent or child (checked up each thread's line of parents).
- Every id is an entry in the calendar.

## What I read by eye

Each row below was read whole with `./bib show`, against the row's primary, also and basis, and against the slice's thread, also, proposal and reason.

- All 41 rows whose basis begins "settled:".
- A sample of one in five of the other 196 rows: 40 rows, drawn with Python's `random.sample` and seed 1117.
- The sample had four faulty rows, which is more than two. So I then read the other 156 rows too. Every row of the file has been read.

## Faults found, by kind

16 faults in 14 rows. Two rows had two faults each.

- An also dropped although the entry's matter holds it: 5.
  - `cal.1969-09-07.china-leadership`: vietnam-paris put back. The line gives China's stand on the Paris talks.
  - `cal.1960-02-01.united-nations-4`: europe-and-the-alliance put back. The good offices are the NATO Secretary-General's.
  - `cal.1960-03-04.europe-and-the-alliance`: european-community put back. The embassy recommends that Greece be brought into the Common Market.
  - `cal.1960-05-09.indonesia`: europe-and-the-alliance put back. The line weighs what NATO can give on the Dutch naval visit.
  - `cal.1960-05-01.europe-and-the-alliance-2`: turkey-1960-coup put back. The line has the press line on Turkey's internal situation, May 1, 1960, inside the coup's months.
- Overseas Chinese left out where the line has an item of its own on them: 6.
  - `cal.1960-01-12.indonesia` (Decree No. 10 and the alien retailers)
  - `cal.1960-02-17.china-leadership-7` (Liao's report on returning overseas Chinese)
  - `cal.1960-08-24.vietnam` (NSC 6012, paragraphs 29 and 30)
  - `cal.1961-12-25.china-leadership-2` (the Chinese in Indonesia)
  - `cal.1964-07-11.china-leadership` (Zhou's instruction on the Chinese in Burma)
  - `cal.1966-06-09.china` (the note's demand to protect the overseas Chinese)
- A primary that does not fit the entry's matter: 4.
  - `cal.1963-02-19.china-leadership-5`: China: Iron and steel became China: Finance and economy, with steel and agriculture in also. The letter covers ore, palm oil, tropical crops and Guilin; the iron mine is only one of these.
  - `cal.1960-08-03.europe-and-the-alliance-2`: Turkey: 1960 coup became Europe and the alliance, with turkey-1960-coup, france and defense in also. Most of the talk is on SACEUR's tenure and NATO nuclear control. France was also put back in also, for the French submarine.
  - `cal.1960-08-24.vietnam`: Vietnam: Diplomacy became Vietnam, as the entry stood. NSC 6012 is not an approach to Hanoi.
  - `cal.1962-03-18.africa`: Africa became Africa: Algeria and Morocco. The Evian cease-fire is Algeria's.
- An also added with no ground in the line: 1. Testing was taken out of `cal.1960-05-01.europe-and-the-alliance-2`, whose line has no disarmament.

Where the faults were found: 7 rows among the settled rows, 4 in the sample, and 3 in the reading of the rest.

No fault of the alliance rule's own kind was found. Each NATO entry keeps the alliance, and each one-nation entry goes to the nation's thread or, where the nation has none, to the thread of its matter.

## Rows changed

14 rows changed. I kept each row's basis and added a note in brackets beginning "audit:". The other 223 rows are unchanged.

## Health

0 rows have a basis beginning "health:".

## Left for the owner

These are defaults, not faults:

- Greece, Spain, Portugal, Norway, Sweden, the Netherlands and the Vatican have no thread of their own. Their entries stay in Europe and the alliance, or in the thread of their matter (Africa, foreign aid, Indonesia, Italy). The clearest cases are the Greek King's move against the junta (`cal.1967-12-13.europe-and-the-alliance`), Eisenhower at Lisbon (`cal.1960-05-19.europe-and-the-alliance-4`, `-11`), and the Pope and Cardinal Agagianian, filed under Italy (`cal.1960-05-10.europe-and-the-alliance`).
- Kennedy in Europe is still a child of Europe and the alliance, and the owner has not ruled on it. Five rows on the Italian part of the trip keep it as primary, with Italy in also.
- SEATO was read as one of the "other security arrangements", because Britain and France are members. This leaves the alliance in also on `cal.1961-03.europe-and-the-alliance-france`.
