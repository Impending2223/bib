# Places an entry names: why the Feb. 6, 1960 Zhou entry has none, and what to do

The owner asked on Nov. 28, 2026, about 3:15 p.m., of `cal.1960-02-06.china-leadership`: is it intended that it has no place, how did the location pass work, why did it miss these, what does it cost, and can we change it.

## The short answer

It is not intended. The entry should say it took place on Hainan. The location pass missed it, and it missed many others. The pass was built to record only where an act was done, and to leave a place out whenever there was doubt. It recorded nothing about the places an entry only names. I think you are right that leaving those out costs more than it saves. They can be added by the build itself, from the entry's own words, at no cost in reading.

## Two things the series records about a place

The series keeps two things, and they are easy to confuse.

- The place field (`place:`). It says where the act was done: the city or region where the actor was. The dateline at the right of the entry's heading prints it. The location pass set it.
- The place tags (`city:`, `state:`, `place:`, `province:` among an entry's tags). They say what places the entry is about. They put an entry on a place's page and in its "Places:" sentence. Readers add them by hand, and few do, outside the American States and cities.

Since Nov. 27, one kind of "about" place has been worked out by the build instead of stored. A Chinese province the line names counts as a place the entry is about (your question of that day). No other kind of place is worked out that way.

## How the location pass worked

The pass ran on Nov. 18–19. It covered the whole calendar in 23 parts by date, plus the Public Papers and FRUS headings and the recordings. A reader went through each part, and an Opus audit checked each reader's work.

Each reader had a table of entries with each entry's id, date, thread, tags, line, and the first 500 characters of its note. The reader set a place only where the record fixed where the act was done (`notes/briefs/places.md`, rules P1 to P6). The brief told readers that a place named in the line is not always the scene ("Kennedy, in Washington, on Berlin"), and that "a wrong place is worse than none." Readers were told to make no entry where they were unsure.

So the pass did two things by design. It set no "about" places at all; the brief left those to the tags, and it made no tags. It also left out any entry whose scene was in doubt.

## Why it missed this entry

The entry was in the calendar on Nov. 17, before the pass began. Its line opens with the place: "Hainan Island, Feb. 6–10." The rules called for a place here (P1, and P5 for a tour: the first stop). The part that covered it set a place on the entry next to it (`-3`, Canton and Conghua) but not on this one. The readers' working tables were not kept, so I cannot say for certain why. The likeliest reason is that a tour of several sites looked uncertain, and the rule said to leave out what was uncertain.

Nothing else caught it. Hainan was part of Guangdong in 1966, so it is not one of the provinces the Nov. 27 rule finds. Yulin, Wenchang and the farms are named in the line, but nothing turns a named city into a tag.

## How large the gap is

Counted on the tree today:

- The calendar holds 60,494 entries. 32,008 have a place field; 28,486 have none.
- 9,119 of the 28,486 name, in their line, a place the gazetteer already holds.
- 7,586 of those 9,119 were in the calendar when the pass ran. The other 1,533 came in later. Readers since have been asked to set the place on every entry they add (the reader's brief, R25a, of Nov. 19), and many have not.
- 201 entries open their line with the place, as this one does ("Hainan Island, Feb. 6–10."; "Charlotte: ..."; "Peking, the Yinian Tang."), and still have no place field.

## What it would cost

There are two separate jobs.

**The "about" places: no reading at all.** The build can treat every gazetteer place an entry's line names as a place the entry is about, as it already does for the provinces. That costs no model tokens and changes no entry. It covers new entries the day they come in. It adds about 8,100 entries to their places' pages and "Places:" sentences.

Some names would be wrong. A short list of names that are also people's names would be left out: Washington, Scranton, Lincoln, Cleveland, Houston, Montgomery, Lawrence, Gary and a few others. They come up in about 1,000 entries. Those need a stored tag from a reader, as now. A test of the other matches would be read before it goes live.

**The place field (where it happened): reading.** Whether a named place is the scene is a reader's judgment, so under the standing rule it goes to Sonnet readers first, then Opus audits.

- The 201 entries that open with their place: one Sonnet reader and one audit.
- The rest of the 9,119: about 23 Sonnet runs of 400 entries each, and 23 audits. Each row would show the place the script found, so a reader confirms or declines rather than searching. Runs of that size today use about 250,000 to 500,000 tokens each, so roughly 10 to 20 million tokens in all.

The location pass itself did not record its token use, so I cannot give its cost.

## The defaults taken (ruling 88), and the work started

1. The build counts every gazetteer place a line names as a place the entry is about, except the names that are also people's names. This is the Nov. 27 rule for provinces made general. The "Places:" sentence keeps its form and its order. A named place with no page of its own still shows as plain text, not linked. That is one change of style: today the sentence lists only places that have a page.
2. This entry and the other 200 that open with their place go to a Sonnet reader, then an audit. This entry should take `place: hainan`; it waits for that reader only because China batches now running may hold edits to the same entries.
3. `./bib patch-check` warns when an added entry's line names a gazetteer place and the entry sets no place field, so R25a is held by the tool and not only by the brief.
4. The rest of the place-field gap waits behind the R27 batches now running, unless you move it up.

## What you might change

- Have "about" places stored as tags instead of worked out by the build. That costs a script pass and edits to about 8,100 entries, and new entries would need the same pass again.
- Leave named places with no page out of the "Places:" sentence, as now.
- Move the 9,000-entry reading of the place field ahead of the China batches.
- A provenance and address distinction later: the two things above are already that distinction (the place field is where the act was done, the "about" places what it concerns). Showing it would be a change of display only.

## The four entries of Feb. 7–9, 1960 (the owner, Nov. 28, about 3:50 p.m.)

Two separate faults show here.

**Tongwei, Las Vegas and Nanchong are recorded, but the "Places:" sentence leaves them out.** Each entry has its place field set (`tongwei`, `las-vegas`, `nanchong`), and the dateline at the right of the heading prints it. The "Places:" sentence lists only places that have a page of their own, and a city gets a page only with 50 entries or more (ruling 66, Nov. 26). Tongwei has 9 entries and Las Vegas 10, so neither has a page, and the sentence falls back to the province or State. That is not what you wanted. The fix is the same as ruling 88's second item, made wider: every place the entry's place field, its tags or its line gives appears in the sentence, linked where it has a page and as plain text where it has none. The coding agent building ruling 88 has this added to its work.

**The sit-ins entry of Feb. 8 has no place at all.** It has no place field and no place tags, so the only place shown is the nation, from the visibility record. The location pass left it out: it names two cities, and the brief's rule for a run across cities (take the first, or two at most) was not applied. Under ruling 88 the build will find Durham in the line, and with it North Carolina. It will not find Winston-Salem, because the gazetteer has no row for it. Places the gazetteer lacks need a reader to add a row. The Sonnet reader of the 201 entries that open with a place will take this entry too, and add the missing row.
