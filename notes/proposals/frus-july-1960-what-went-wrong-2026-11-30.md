# The FRUS entries of July 1960: what went wrong, and the fix

The owner asked on Nov. 30, 2026, of the two sessions that read the uncited FRUS documents of July 1960 (PRs #247–#249), against the session that read the Chinese press of Jan. 6–12, 1960 (PRs #245–#246): "They left interesting material in the document, unused ... But then they fill the entries with totally vacuous material ... And they include totally unhelpful material in the entry. "telegram 18," "airgram A–2"! Who cares??? Claude. Do you know what the hell happened here?"

I did not run those sessions. What follows comes from their briefs, their notes and the entries they merged.

## What happened

**1. The brief made the document the unit, not the event.** The reading brief (`notes/briefs/frus-reading-template.md`) said: read every document on the list, and "for each event it records" find or make the calendar's entry; "the document itself is an entry where R8 makes it one." Nothing in it said what the line should hold. So the readers did the simplest thing a document offers: they turned its heading into the line. FRUS heads a document "Letter From the Secretary of State to the Secretary of Defense", with a sentence of summary. That became "Herter writes Gates on the foreign policy considerations bearing on the defense posture." The line is true, and it says nothing the heading did not.

**2. Nothing told them to choose.** A newspaper item has already been chosen and cut by an editor: its headline is the news, and its few paragraphs are the substance. A FRUS document is a record of people deliberating: the substance is inside it, and the reader has to find it and decide what matters. The brief gave no rule for that. The readers then did two opposite things, both wrong:
- For a long, rich document they wrote one line, because the calendar's rule for a line is "one to three clipped sentences", and a heading fits in one. That is your Nkrumah meeting: "Hare and Nkrumah ... talk briefly before the republic's inauguration."
- For a meeting of several items they gave each item a fragment of equal weight, because the brief said "a meeting of several items is one entry with each item a part of it." So the minutes' housekeeping went in beside the decisions: "The Deputies to keep meeting."

**3. The record's form went into the line.** The readers wrote what a document is (who sent it to whom, its form, its number) into the line, where only the act belongs. "Department to Cairo, telegram 18:" and "airgram A–2" are the document's address, which belongs in the cite. Before these sessions, the lines of July 1960 held one telegram number; now they hold 118.

**4. A transmittal became an entry.** "The NSC Executive Secretary to the Council, memorandum on paragraph 13 of NSC 5906/1 ..., with a draft NSC action for the members' vote" is the covering memo. The stakes are in the documents it covered: Smith's paper to Herter, and Herter's concurrence, each now its own entry. The covering memo adds nothing and is the first thing a reader meets.

**5. The style pass could not fix any of this.** You asked for a style audit, and its brief (`notes/briefs/frus-1960-07a-style.md`) said: "Change the words, not the facts: every fact the line now holds stays." So it could not add the substance that was missing, and it could not cut the procedure or the telegram numbers, which it took for facts. It was told to match 82 earlier FRUS entries, and it measured their surface: how a line opens, its length, the link's form. It found that a few of the earlier August entries give a telegram's number ("Bonsal, telegram 153 from Havana: ...") and wrote that down as the norm, so the numbers stayed.

**6. The audits checked truth, not worth.** Each Opus audit read the document and asked whether the line was borne out. A heading restated is always borne out. No brief asked an auditor whether the line said the thing most worth saying.

The Chinese-press pass did well for the reason in point 2. A newspaper item maps onto an entry almost one to one, so the same kind of brief worked.

## The fix

**A rule, so this does not recur.** Into the reader's brief, as R8a, from your words of Nov. 30:

- R8a. A record's entry gives the act and its substance: what was proposed, argued, asked, refused or decided, and the figures, in the record's terms. The considerations, the initiative, the terms of the action are the entry; that a letter "on" a subject was written is not. A document's form and number (telegram 18, airgram A–2, despatch 4) and its transmission go in the cite, never the line. A covering memorandum is no entry where what it covers is entered; it is cited there. In the minutes of a meeting, the entry gives what was decided or argued that bears on policy, not the agenda or the housekeeping. Where a record is rich, the line may run past three sentences, or the record's acts may each be an entry (R17); the cap on a line's length never makes a heading out of a substantive record.

The audit briefs get the matching question: does the line give the record's substance, and would a reader of the calendar learn from it what the document says? A style pass is never again told to keep every fact the line holds: it may cut what R8a puts out.

**The repair of July 1960.** The four runs added or redrafted about 800 entries from about 220 documents (`notes/frus-reading/1960-07[a-d]-style-ids.txt`). The repair re-reads each document and rewrites its entries under R8a: the substance in, the procedure, transmittals and document numbers out (the numbers to the cite). It is the same pattern as before, a Sonnet reader per run and an Opus audit that reads the documents. I would start with a trial on July 1–8 (53 documents, about 190 entries) and show you the result before doing the rest. My guess at the cost of the trial is 400,000 to 600,000 tokens; the whole repair, about 2 to 2.5 million.

**The older lines with telegram numbers.** Outside July 1960 about 70 lines in the calendar carry a telegram's number. The same repair takes them: the number to the cite, the line kept.

## Defaults taken

- R8a goes into the reader's brief now, with your words quoted, and into the FRUS reading and audit templates.
- The July 1–8 trial runs next in the queue, ahead of the script jobs, since it repairs entries already on the site. The rest of the repair waits for your look at the trial.

Yours to choose: whether R8a says it the way you want; whether a rich record should rather become several entries (one act an entry) than one long line; and whether the repair should run now or take a place later in the queue.
