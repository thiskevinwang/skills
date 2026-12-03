---
name: codex-thread-summary
description: Get a read-only summary of an existing Codex thread from Claude, by forking it with `codex exec --sandbox read-only fork`. Use this whenever the user wants to summarize, recap, catch up on, check the status of, or see the goals, decisions, completed work, verification, or remaining work of a Codex session or thread, by UUID or session name, even if they only say "what did that codex thread do", "catch me up on codex session X", or "where did codex get to". Do not use it to send a message to a thread; use codex-queue-message for that.
---

# Summarize a Codex thread

This skill asks Codex for a status summary of an existing thread. It forks the thread into a new session in a read-only sandbox, so the summary does not change the source thread's work. The forked session runs a prompt that asks for a summary only. The prompt tells Codex not to run tools and not to continue the implementation.

## Inputs

- **Thread**: a Codex session UUID, or the exact thread name. Ask for it if the user did not give one.

If the thread is missing, ask one short question. Do not guess a thread id.

## Command

Run this form exactly, with only the thread value changed:

```bash
codex exec --sandbox read-only fork <thread> \
  "Summarize goals, decisions, completed work, verification, and remaining work. Do not run tools or continue implementation."
```

Keep the prompt text as written. It sets the output sections the user expects. Do not add or remove sections unless the user asks for a different summary.

## Side effects

`fork` creates a new session. The source thread is not changed, but the new fork stays saved in the Codex session list. If the user does not want saved forks, tell them and offer to run the same command with `--ephemeral` added after `exec`, so no session files are written. Add that flag only when the user asks.

## Report the result

- The command prints the summary to standard output. Return it to the user with the same section order that the prompt asked for.
- If the output does not follow the five sections, say so and show the raw output. Do not rewrite it into a different structure.
- `Error:` line: show the error text unchanged. Common causes are an unknown thread id or name, or a thread with no saved rollout.

## Limits

- The summary reflects the thread's saved history when the fork starts. Messages still queued or running in the source thread are not included.
- The summary is what Codex wrote. Check claims such as "tests pass" against the repo or the thread's own output before you act on them.
