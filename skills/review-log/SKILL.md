---
name: review-log
description: Maintain a terse branch-specific ledger of code review findings, review coverage, fixes, and rejection reasons. Use when reviewers or implementers need to share review history across agents, sessions, branches, or pull requests.
---

# Review Log

Keep findings and decisions in one append-only project file. Read it before reviewing or acting on feedback. A prior review is context, not proof that current code is correct.

## Locate the ledger

- Confirm repository, target branch, base revision, and reviewed revision. For a PR, use its head branch, not the current checkout's branch. Never infer the target from the working directory alone.
- Reuse the target's existing ledger. Otherwise use `.review-log/<branch>.md` at the repository root; branch slashes become subdirectories. Include repository, branch, and PR URL when known in one header.
- Keep the file with branch changes so later sessions and worktrees can receive it. Local, uncommitted entries are unavailable to other clones. Do not commit or push without task authorization.
- For detached revisions, resolve the branch from the requested PR or ref. If unavailable, read available history and ask for the target before creating a new ledger. If only remote access exists, disclose that a local ledger cannot be updated; do not post remote comments as a substitute.

## Ledger format

One header; one bullet per event. No tables, essays, checklists, or repeated summaries.

```markdown
# Review log | repo=acme/api | branch=fix/retry | pr=https://github.com/acme/api/pull/42

- 2026-11-08T18:00Z harness=codex model="6.1 Terra" R-a81f2c review base=12ab340 head=56cd780 scope=src/retry.go context=diff+callers gaps=runtime
- 2026-11-08T18:00Z harness=codex model="6.1 Terra" F-b92e3d open P1 review=R-a81f2c src/retry.go:42@56cd780 — cancellation retries requests; caller deadline ignored
- 2026-11-08T18:04Z harness=claude model="Opus 5.5" F-b92e3d reject @56cd780 — caller checks cancellation before retry; evidence=src/client.go:91@56cd780
- 2026-11-08T18:10Z harness=cursor model="Muse wonder" F-b92e3d reopen @78de901 — retry now bypasses caller check; evidence=src/retry.go:45@78de901
- 2026-11-08T18:15Z harness=codex model="6.1 Terra" F-b92e3d fix @90ef123 — stop on cancellation; check=TestRetryCancellation PASS
- 2026-11-08T18:20Z harness=antigravity model="Gemini 4 argon" F-b92e3d verify @90ef123 — cancellation path checked; TestRetryCancellation PASS
```

- Use UTC time. Sign every event with `harness=<name> model="<exact model name or ID>"`, including review passes, findings, responses, decisions, fixes, and verification. Add a task/session ID when available to distinguish agents with the same harness and model.
- The harness is the agent application, such as Codex, Antigravity, Claude, or Cursor. The model is the actual model used for that event. Read both from explicit runtime or session metadata; do not infer one from the other. Use `harness=unknown` or `model="unknown"` when unavailable; never guess a model version or copy an example identity.
- When collecting another agent's findings or responses, retain that author's harness and model. Sign the collector's own decisions separately. After a model change, use the new model on new entries; do not rewrite earlier signatures.
- Generate stable IDs with a short random suffix: `R-<suffix>` for a review pass; `F-<suffix>` for a finding. Check for collisions before appending. Reuse the finding ID for all later events.
- Each review event records exact base/head revisions, actual scope, available context, and material gaps. Record passes with no findings too; add `result=none`. Use `result=partial` for interrupted passes.
- Each finding records priority, review ID, revision-qualified location, trigger, and consequence. Keep only enough evidence to locate and assess it. Prefer commit permalinks when available.
- When an explicit design decision has no finding, append `decision @<revision> scope=<code> — choice; reason; source=<authority>`. Record established decisions only; proposals are not decisions.
- Revisions must identify observed code. For uncommitted code use `worktree@<HEAD> patch=<digest>` of the reviewed diff, including reviewed untracked content; never label it as committed.

## Review and disposition

1. Read prior coverage, findings, and decisions. Compare recorded revisions with the target. Review new changes and affected behavior; include unchanged areas when the task requires them. Report only coverage actually examined. After a rebase, compare content rather than assuming old commit IDs still describe the code.
2. Check existing findings before adding one. For the same defect, reuse its ID and append new evidence only when useful. For an existing rejection, inspect its reason and supporting code. Reopen only with a concrete rebuttal, changed code, or changed requirements; cite the prior finding.
3. Append findings and a review coverage event. An existing decision can be relevant even when it appears outside the current diff. Missing evidence or context is a gap, not a clean review.
4. Receivers append a disposition under the same finding ID:
   - `accept`: agreed; implementation pending.
   - `reject`: decline; give a concrete reason and evidence or explicit decision authority. Attribute a user decision; do not invent consent.
   - `fix`: implemented; identify changed code and checks actually run. State `check=not-run` when applicable.
   - `verify`: checked the fix against the original failure; state revision and evidence.
   - `reopen`: the finding applies again; state why.
   - `note`: add evidence or clarification without changing disposition.

`open`, `accept`, and `reopen` require action. `reject` records a decision. `fix` records implementation; it does not imply verification. Conflicting dispositions remain unresolved until an explicit follow-up settles them.

## Preserve history

- Append corrections and later decisions; never delete, rewrite, or renumber prior events to match the latest state.
- Before writing, reread the ledger. Append complete lines without replacing the file from an old snapshot. When several reviewers are already running, use one writer to collect their entries where possible. Preserve all events during merge conflicts.
- Keep distinct branch histories separate. For a renamed branch, move its ledger and append the old branch name. For a new branch based on reviewed work, reference the source ledger and applicable revisions; do not claim its coverage as a new review.
- Keep chat output short: ledger path, new finding IDs, and unresolved items. The ledger holds the audit trail.
