# What goes after what: how a month is done

The pass over 1960 that gives the calendar's entries their `follows:`. Ordered from the owner's words of Jan. 1, 2027: "I'm more concerned about the sorting and dating (viz., the placement in the calendar more than the precise day-dating) and the "follows:" flow of the calendar as written than naming and itemizing documents." January was the trial (`1960-01.md`). Asked whether the pass should go on through 1960, the owner said: "Yes, with the same care as January."

The months: February to May, the fifth reading session; June to August, the thirteenth; September to December, the eleventh.

Only entries dated to a day. Leave `date`, `when`, `at`, `time` and threads to the fixes session. No source is read. A follower whose leader lies in an earlier month takes it, whoever's month that is: the link stands on the later entry, so nobody writes in another's file.

## The steps

Everything is in `tools/sequence/follow_sheets.py`; run it with plain `python3`. `D` is a folder of your own in the scratchpad.

1. **The leading events.** Write `notes/sequence/2027/leading-1960-02.txt`, one id a line: short (`04.cuba`) for the month itself, whole for an earlier month. It holds 40 to 60 events that later entries answer or report: the month's chief speeches, messages, treaties, crises, votes and journeys, and the earlier months' events still being answered. `leading 1960-02` prints the earlier months' entries with eight followers or more; `leading 1960-02 "La Coubre" "Farm message"` prints the month's own entries whose first 200 letters hold each pattern. Take the entry that tells the event itself, and read its line before you list it.
2. **The sheets.** `days 1960-02` divides the month into sheets of about 300 entries and prints each one's first day, last day and name. Then `sheet 1960-02-02 1960-02-03 D/1960-02-02-03.txt notes/sequence/2027/leading-1960-02.txt`. The name matters: `apply` takes the month from it.
3. **The agents.** One to a sheet, type `lean`, model Sonnet, no more than three at once. `./bib assign job follow-1960-02-02-03 --job "Read the sheet whole, its head first, and write the pairs it asks for. Write no patch and change nothing in the repository. Your report is one line: how many pairs." --inputs D/1960-02-02-03.txt --output D/1960-02-02-03.tsv --others none --owner notes/sequence/2027/owner-words.md --dir D`. The prompt is "Read <the assignment> whole, and do what it says." and nothing more. The brief proper is the head of the sheet (`HEAD` in the script): what makes a pair, what does not, and the two kinds a count found most often unlinked, entries written as a unit and entries on the Forand bill. Change it there, never in a prompt.
4. **The session reads every pair**, with both lines: `pairs D/1960-02-02-03.tsv`. Wait for the agent's report first. Where the lines do not settle it, `./bib show ID`.
5. **Strike and change**: `strike D/1960-02-02-03.tsv notes/sequence/2027/struck-1960-02.tsv -05.laos-3 -06.cuba-2:04.cuba 07.india-4:05.india=05.china-leadership +07.steel-2:04.steel:the settlement`. In order: strike all of an entry's pairs; strike one pair; give a pair another leader; add a pair. It writes `D/1960-02-02-03.ok.tsv`, and the log. Run it once a sheet, with everything in one command (a second run logs twice).
6. **Apply**: `apply 2027-01-01-follows-1960-02-a BY D/1960-02-*.ok.tsv` writes `inbox/<name>.yaml` and prints each pair refused and why: an unknown id; a pair already linked, straight or through others; a leader later than its follower by date or recorded time; a circle; a part of an entry tied to its parent or to an outsider; two entries tied by `perhaps:`. Read the refusals: an unknown id is sometimes a slip you can mend. Then `./bib patch-check`, `tools/withlock.sh ./bib merge --auto`, and `./bib check` (0 errors) before the push.
7. **The record**: `1960-02.md`, as short as January's: links, struck, what to know, cost.

## What January's session struck, and why

Of 1,366 pairs, 37 were struck and 40 given another leader; some 96 in 100 were right as given.

- **The wrong one of several entries that tell an event.** The commonest fault. The Laos coup was tied to the Front's statement about it, not to the entry that tells it. Give the pair the entry that tells the thing.
- **Same subject only.** Two forecasts, two bills, two papers' comments on one matter: no order unless one speaks of the other. Strike.
- **A list beside a list** (chairmen; ranking members; bills by committee): no order. But a run of entries cut from one report, each plainly going on from the last, is a unit: make it a chain.
- **Same day, same reporters.** Two questions at one news conference follow the entry that opens the conference, if there is one; they do not follow each other unless the second goes on from the first.
- **Parts.** An entry with `part_of` already stands under its parent. The sheets mark it, and the script refuses the pair.
- **No entry for the event.** Where the calendar has none, the followers hang on the first entry that speaks of it.
- A long run of followers on one event is no reason to hold links back: the build shows such runs shorter.

## Cost

January: $0.38 for 100 entries, about half of it the agents.

February $15.50, March $18.30 ($0.40 for 100), April $12.20 ($0.34), May $13.60 ($0.38).
