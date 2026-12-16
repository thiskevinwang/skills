---
name: setup-pstack
description: Choose optional models for pstack roles and review existing preferences.
license: MIT
---

# Setup pstack

Check which models the current agent can actually delegate to. If selection is unavailable, explain that delegates inherit the session default. Never guess model IDs.

Read existing preferences in the active instructions. Apply requested changes or ask which roles to adjust. Offer supported models and inheritance. For panels, each entry represents one reviewer. Repeated models give separate opinions from the same family.

Use these role names when relevant:

- feature, refactoring, bug-fix, perf-issue, judgment and prose
- how explorer, how explainer, how critics
- why investigators, why synthesizer
- reflect tooling, reflect judgment, reflect divergent, reflect synthesizer
- arena runners, arena cross-judge pool, architect runners, interrogate reviewers, swarm workers

Use session preferences unless the user requests persistence. For persistent choices, update only the selected roles in the user's chosen instruction file under a pstack heading, one role per line. Preserve unrelated settings. Read back and report the choices and their scope.
