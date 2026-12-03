---
name: codex-queue-message
description: Send a message to an existing Codex thread from Claude, using `codex queue`. Use this whenever the user wants to send, queue, forward, pass along, or deliver a message, instruction, follow-up, or note to a Codex session or thread, by UUID or by session name, even if they only say "tell codex", "ping that codex thread", "queue this for the codex session", or paste a thread id with a message. Do not use it to read or summarize a thread; use codex-thread-summary for that.
---

# Queue a message to a Codex thread

This skill sends one text message to an existing Codex thread. It runs `codex queue`, which adds the message to the thread's queue. With `--resume`, the command also tries to resume the thread so the message is picked up.

## Inputs

- **Thread**: a Codex session UUID, or the exact session name. Ask for it if the user did not give one.
- **Message**: the text to send. Use the user's wording exactly. Do not rewrite or shorten it unless the user asks.

If either input is missing, ask one short question for the missing value. Do not guess a thread id.

## Command

Run this form:

```bash
codex queue \
  --thread "<thread>" \
  --message "<message>" \
  --resume
```

Quote both values. When the message contains double quotes, `$`, backticks, or backslashes, use single quotes around the message, and close and reopen the quote around any single quote in the text (`'it'\''s done'`). When the message has several lines, keep the newlines inside the quotes.

Keep `--resume` unless the user says not to resume. Without it, the message stays queued and the thread is not woken up.

## Check the result

- Exit code 0 and no `Error:` line: the message is queued. Report the thread and say whether resume succeeded. A resume failure prints a warning, and the command still exits 0. Show that warning to the user.
- `Error:` line: show the error text unchanged. Common causes are an unknown thread id or name, or a thread with no saved rollout. Do not retry with a different id unless the user gives one.

## Notes

- The message goes to the thread's model (the model the thread already uses). The thread acts on it, so do not send instructions the user has not approved.
- The command returns after queueing. It does not wait for the thread to answer. To read the answer, use `codex-thread-summary` after the thread has run.
