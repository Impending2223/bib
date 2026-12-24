# Asking the owner so that the question reaches the phone

Drafted by the queue session, Dec. 23, 2026, at the owner's request. It would replace the last sentence of S2 [bc8d] ("Ask with the questionnaire tool, in plain words that stand on their own.").

**On hold, Dec. 23, 2026.** The owner first tries one session that asks the other sessions' questions by questionnaire ("Questions for you (Bib 1968 series)"). The rules session drafts the rule after about five questions; the wording below stands ready if the trial fails.

## What a questionnaire does

A questionnaire holds the session that asks it until the owner answers. In this session's record, the two of Dec. 22 held it for 12 minutes and for 6, and it did nothing in either time. No agents were running then, so the record does not show whether agents go on during a wait. Even if they do, the session cannot take up what they finish, start the next reader or merge. Claude Code's documentation says the same: a question stays open until it is answered. It has a setting that lets a question lapse after 1, 5 or 10 minutes, but not for sessions of every kind, and it does not say how cloud sessions stand.

A session can also send a notification to the phone by itself, with the PushNotification tool, and that holds nothing. The documentation says it works from a cloud session.

## The rule proposed, as the rules session amended it

In S2 [bc8d], for the last sentence:

> Ask in plain words that stand on their own, at the end of the reply, and send one push notification for the reply (the PushNotification tool), saying in a line what is asked. Send no second one while the question waits, and none to report progress. Use the questionnaire tool, which holds the session until the owner answers, only when the owner asks for it.

In `rules/README.md`, "Questions": "is asked once more with the questionnaire tool" becomes "is asked once more, as S2 says".

It would go to all the sessions at once by message, and to `rules/running.md` by the next pull request. Not to be adopted until a notification is known to have reached the owner's phone.
