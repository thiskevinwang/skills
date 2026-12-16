### Opening a PR

Invoked at the end of every other playbook.

**Worktree.** Check the branch, working directory and uncommitted changes before editing. Give parallel writers separate worktrees and verify each starts at the intended revision. If isolation is unavailable, serialize edits. Preserve unrelated changes.

**Commits.** Commit liberally; rebase into small, ordered commits before opening PRs. Each commit is a future PR: landable, ordered to tell the story. Amend when the fix belongs in a just-made commit; new commit when separable.

**PRs.** Remove unnecessary changes from the diff before commit; apply the **unslop** skill to the PR description and commit bodies. Small PRs, 5 narrow over 1 fat; stack follow-ups, branch off main only for genuinely independent work. For stacked PRs, use whatever stacking tool your team uses; the principle is small, ordered slices with the stack visible to reviewers. `gh pr view <number>` before referencing PR status. Rebase on `main` before substantial stack work. No `## Summary` / `## Test plan` boilerplate on small PRs; commit bodies don't restate the subject. After opening, run a PR monitoring workflow; push back when feedback drifts from intent.

A subagent that opens a PR runs `interrogate` and reviews the diff for unnecessary changes, returns the URL, and does NOT babysit. Return to the parent.
