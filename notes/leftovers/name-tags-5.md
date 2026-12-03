# Name tags, sweep 5 (calendar entries dated 1965–1970)

Patch: `inbox/2026-12-03-name-tags-5.yaml`. List: `notes/names/sweep-5.tsv` (309 rows, 286 entries). Ruling 130.

## Counts

- The script's prefilled ops: 66 `names` ops carrying 70 tags. Kept as written: 55. Corrected (another key put in the place of the one given): 6 (cal.1965-03-05.vietnam-2, cal.1965-12-28.vietnam-pause-2 and cal.1968-12-03.vietnam from a namesake to the President, whom the line names; cal.1966-04-27.soviet-union-leadership from FRUS's K. V. Novikov to Ignaty Novikov; cal.1968-08-25.soviet-union-leadership from Georgiyi Rodionov to a register row; cal.1969-10-02.soviet-union-leadership from Ivan Ilichev to Ilyichev, the tag the entry already has). Dropped: 9 (a false surname hit: "Aspen Lodge", "Christian Science Monitor", "the Harmel Report" (a work named for him, not the man); "Walt Rostow" read as Lewis Walt, three times; "Russell Long" read as Richard Russell, twice; William Bundy where the line says Bundy of the NSC meeting).
- Tags added beyond the script's: 31 (the register rows' people, the President where a line names him by title or surname, Vivian and Harris of cal.1965-02-18.voting-rights, Read, Xuân Thủy and Hà Văn Lâu of cal.1968-10-16.vietnam-2, Aleksandrov-Agentov in three entries, Rusk and Rønne of cal.1968-05-31.defense-thule). The patch has 75 `names` ops with 86 tags in all.
- Edits (`kind: correct`, with `base`): 41. 16 restore a "Names:" line that had run on into a sentence of the note (the sentence moved before "Names:"); 21 write a name in the form that settles against the person's tag (Takasaki, Pahlavi for "the Shah", Aden for Aden Abdullah Osman, Saleh, Kaysone, Clark, Ilyichev, Aleksandrov-Agentov, "Habib Bourguiba Jr.", "U. Alexis Johnson", "Hill", "Lê Trọng Tấn", "Wang Xiaoyu"); 2 replace a tag by the key the person's entry has (huang-zhen to huang-chen; arafat-yasser to arafat-yassir); 1 (cal.1968-02-20.vietnam) joins two "Names:" lines and moves them before "Check:", the Check named in `settles` because the old Check sentence ran on into the old Names line.
- Register rows added at the end of `sources/people.yaml`: frank-cousins, william-h-mckeon, c-t-vivian, t-o-harris, ignaty-novikov, rodionov, le-trong-tan, nguyen-dinh-trong, kozyrev, gutierrez, said, williams.

## Rows not tagged, with the ground

- "Names: none", "Names: none with entries" (cal.1965-05-08.soviet-union-leadership, cal.1966-06.vietnam-hanoi-3, cal.1967-03-18.china-seizures, cal.1968-07-03.soviet-union-leadership, cal.1968-07-03.soviet-union-leadership-4, cal.1968-07-27.soviet-union-leadership): the line names no person; the word "none" is what the tool reads as a name. Nothing to tag.
- FRUS rows where the entry tags the person the line means and the row is the namesake (William Bundy beside McGeorge Bundy, McGeorge beside William, U. Alexis Johnson and Thomas F. Johnson beside the President, Eugene beside Walt Rostow and the reverse, Bromley Smith beside Margaret Chase Smith, Patrick Dean beside Arthur Dean, Kermit Gordon beside Walter Gordon, Richard Russell beside Russell Long, Lewis Walt beside Walt Rostow): the line names the other man; the row is dropped.
- Thomas F. (Tom) Johnson, where the entry already tags johnson-tom or names him only as the taker of the notes in a citation; Walt Rostow in cal.1968-10-23.elections-1968, named only in a cited book's account.
- Harmel (cal.1967-12-13.vietnam): "the Harmel Report" is a work named for him; the man is not named.
- Row "Williams" (cal.1965-03-14.china-leadership) and "Hill": Williams of the New Zealand party is now a register row with the name as written; his given name is not in the line. Hill is Ted Hill (e-f-hill; the entry's Hill of the Australian Marxist-Leninist party).

## For a later reader

- Names whose person is not settled by the line, entered as register rows with the surname alone: Kozyrev (cal.1967-07-08.soviet-union-leadership; FRUS lists two forms of a Semen P. Kozyrev, not tied to this talk), Rodionov (Brezhnev's physician; FRUS's Georgiyi Rodionov not tied to him), Gutiérrez (the Bolivian Politburo member), Said (the President's adviser leading the Pakistani delegation, cal.1968-10-01.china-leadership), Williams. `./bib check` may ask for `apart:` on these.
- The first names behind McKeon (William H. McKeon, New York Democratic chairman) and Keogh (James Keogh, tagged keogh-james) are from memory, not read in the entry's source; a reader with the source should confirm.
- Novikov of cal.1966-04-27.soviet-union-leadership is Ignaty T. Novikov (the cited source's initials, И.Т.); FRUS's novikov-k-v is another man.
- The entries' lines were read at their opening and in the context of each surname the sweep matched, not every word of every `c`; a full read of the 286 for other unnamed people is a job for another pass.
- Warnings that remain after the patch: "Names: Williams" resolved only by the new row; the patch-check warns of "sets only n" on the 41 edits, which restore or reform a line and add nothing new.
