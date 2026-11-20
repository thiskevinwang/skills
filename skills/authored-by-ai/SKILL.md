---
name: authored-by-ai
description: Add AI attribution when drafting or writing GitHub pull request reviews, including review summaries, inline comments, and replies in review threads.
---

# Authored by AI

End each review summary, inline comment, and review thread reply you write with its own Markdown blockquote. Put a blank line before the blockquote and make it the last line of that body.

Use the harness and model that wrote the text. Take both from the authoring session or a confirmed delegate result. If only one is known, use that name. If neither is known, use `> Authored by AI`.

Examples:

```markdown
> Authored by Codex (GPT-6.2-Sol)
```

```markdown
> Authored by Claude Code (Claude Haiku 5.5)
```
