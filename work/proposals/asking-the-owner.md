# Asking the owner so that the question reaches the phone

Drafted by the queue session, Dec. 23, 2026, at the owner's request. It would replace the last sentence of S2 [bc8d] ("Ask with the questionnaire tool, in plain words that stand on their own.").

## What a questionnaire does

A questionnaire holds the session that asks it until the owner answers. In this session's record, the two of Dec. 22 held it for 12 minutes and for 6, and it did nothing in either time. No agents were running then, so the record does not show whether agents go on during a wait. Even if they do, the session cannot take up what they finish, start the next reader or merge. Claude Code's documentation says the same: a question stays open until it is answered. It has a setting that lets a question lapse after 1, 5 or 10 minutes, but not for sessions of every kind, and it does not say how cloud sessions stand.

A session can also send a notification to the phone by itself, with the PushNotification tool, and that holds nothing. The documentation says it works from a cloud session.

## The rule proposed

> Put a question to the owner in plain words that stand on their own, as the last paragraph of the reply, and send a push notification with it (the PushNotification tool) that gives the question in one line. One notification a question: not again while it waits, and none for a report of progress. Use the questionnaire tool, which holds the session until the owner answers, only when the session has nothing running and nothing else it can do.

It would go to all the sessions at once by message, and to `rules/running.md` by the next pull request.
