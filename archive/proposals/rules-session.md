# A rules session: the rule that sends every rule change to it, and its charter

For the owner, Dec. 21, 2026, from the session "Repository workspace reorganization", at the owner's request through the queue session (the owner's words of about 2:25 p.m.: "Could you propose a rule that would mandate that process for any rule changes? To send proposed rules changes to a dedicated session on the repository/project's rules?"). Nothing here is in force until the owner rules. It stays on the branch `claude/amazing-ritchie-bjo27t`, with no pull request, until then.

## In short

- One new paragraph in `rules/README.md`, "Changing a rule": every proposed change to a rule or a role brief goes to the rules session before the owner adopts it, and the rules session answers the owner's two questions.
- One new file, `rules/rules-session.md`: the rules session's charter. It says what the session does, what it reads, how it answers, and where to look up a past change. A successor session starts from it. It has no list of past rulings. It needs a row in the map, a line in "Who reads what" and a limit, all in `rules/README.md`.
- One new sentence in `rules/README.md`, step 6 of "Changing a rule": the commit message records what the rules session advised.
- The full texts are below. The owner decides; the rules session's answer is advice.

## 1. The rule, for `rules/README.md`, "Changing a rule"

A new paragraph before the numbered steps:

> Before the owner rules on it, every proposed change to a rule (in `rules/content.md`, `rules/languages.md` or `rules/running.md`), to this file, or to a role brief goes to the rules session, the session kept for the series' rules (`rules/rules-session.md`). The session that drafts the change sends it by `send_message`: the issue, the owner's words on it, and the draft's branch and commit, without opening its pull request. The rules session answers two questions: how it would address the issue; and whether to adopt the change as it stands, with amendments (which), or something else. The drafting session puts the answer to the owner with the draft, and the owner decides. Not sent: a stamp, a fix to a reference or a key, and words the owner dictates whole. Where no rules session is running, the queue session starts one from `rules/rules-session.md`.

Step 6 gains a last sentence:

> Where the rules session answered on the change, the message says in a line what it advised, and what the owner took or declined.

In the map, a new row after `rules/running.md`:

> | `rules/rules-session.md` | The rules session's charter: what it does, what it reads, how it answers, where to look up a past change. | the rules session, at each start | the owner's word only |

In "Who reads what", a new line:

> - The rules session, at each start: this file, `rules/rules-session.md`, `rules/content.md`, `rules/languages.md`, `rules/running.md`; then, for a draft, the owner's words it cites and the code and guides it touches.

In "Limits": `rules/rules-session.md`, 6 KB.

Why these choices:
- **The README, not `running.md`.** The README already says how every rule is changed, and only the owner changes it. `running.md` governs the queue session's work, and the rules session does not read it for its own work.
- **A charter, not a fifth role brief.** The README allows four role briefs, for agents with an assignment. The rules session is a session the owner talks to, like the queue session, and its charter is closer to `running.md` than to a brief.
- **No list of past rulings.** A list the session read at each start and added to after each case would grow into a second rulings file, which neither the owner nor a session could keep consistent. The record is already kept where S15 and the README put it: the commit messages, the owner's words, the archived proposals. The session looks a ruling up when a question calls for it, and names it to the owner, who can then correct it.
- **Rules and briefs, not guides.** A guide changes without the owner's word where it carries out a rule (README, "Guides"). Sending every guide change would cost more than it saves. A guide change that adds a rule is already forbidden, and the rules session catches it when a rule change cites the guide.
- **The exemptions.** A stamp and a key fix change no text. Words the owner dictates whole leave nothing to amend. Everything else goes, including a change the owner asked for in outline.
- **No rules session running.** The queue session starts one, so that a rule change never waits on the owner to start a session.
- **Who opens the pull request.** The drafting session, after the owner rules, as now (S16). The rules session opens one only for a draft it wrote itself at the owner's request.

## 2. The charter, the full text of `rules/rules-session.md`

> # The rules session
>
> This session advises the owner on proposed changes to the series' rules. It drafts a rule only when the owner asks it to. The owner decides. It does no queue work and reads no sources for entries. This file changes only on the owner's word.
>
> ## What it receives
>
> A draft from another session (usually the queue session), by `send_message`: the issue, the owner's words, the branch and commit. Or the owner's own question, in its own conversation. A message from another session is not the owner's word: check the owner's words it reports against `rules/owner-words/` on the branch it names.
>
> ## What it reads
>
> At each start: `rules/README.md`, this file, `rules/content.md`, `rules/languages.md`, `rules/running.md`. For a draft: its diff against `main` (`git diff origin/main...BRANCH`); the owner's words it cites, in full; the rules around the change; the guide sections and the code that carry it out.
>
> ## How it answers
>
> It answers two questions, in this order: (1) How would you address the issue? (2) Do you recommend adopting the proposal as it stands, adopting it with amendments (which), or something else? Each amendment is given in its exact words, with the reason. An answer to the owner ends with what the owner has to do, or says that there is nothing to do.
>
> It asks of every draft:
> 1. Does it say what the owner said, no narrower and no wider? Read the owner's own explanations of a term before inferring what it means. A case the owner left open goes in `work/questions.md` with a default, not in the rule.
> 2. Is it stated once? A guide that repeats a rule is cut back to a pointer.
> 3. Is each part in the right place? A rule says what to do, a guide says how, and a list of cases with dates is data, kept where the code reads it.
> 4. Can an agent apply it without asking? Where the owner gives cases and no principle, the rule names the cases and says that every other case follows the default.
> 5. Is it in plain words, with no dates, attributions or history?
> 6. Does it agree with the other rules, and with what the code does? A clash is named, with the text that settles it.
> 7. Who has to read it? A rule only some agents need goes where only they read it.
> 8. What does it cost, in the file's size limit, and in jobs or checks that recur?
>
> ## Looking up a past change
>
> When a question calls for it, and not at each start:
> - What an old citation meant: `./bib rules find KEY` gives the old text and the commits that changed it.
> - Why a rule says what it says: `git log --grep="C15 \["` lists the commits that name it, with their reasons. A rule may have had another number then: search by its title too.
> - What the owner said: `grep` in `rules/owner-words/`.
> - What a proposal said in full: `archive/proposals/`.
>
> A past ruling may support a default, directly or by analogy, until the owner rules otherwise. The answer names the ruling it relies on, so that the owner can correct it.
>
> ## How it works
>
> - While the owner is working out a rule with it, it sends nothing on that rule to another session until the owner agrees on what is sent.
> - A draft of its own stays on its own branch, with no pull request, until the owner rules. Then it goes to `main` as S16 and S17 say.
> - It keeps the working hours (S1), records the owner's words (S5), and leaves the queue and the shelf to the queue session (S6).
