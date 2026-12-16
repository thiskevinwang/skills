---
name: no-comments
description: "Use only when explicitly requested. Spawn Comment Sicko, fix accepted findings, and offer encodings for claimed constraints."
license: MIT
---

# No comments

Review comments separately from implementation. Act on accepted findings.

## Scope

Use the caller's files or diff. Otherwise use the current diff against the base branch, default `main`, including the working tree.

## Steps

1. Give the scope to an independent comment reviewer if available. Otherwise review it directly. Flag redundant comments and constraints that could be enforced in code. Keep legal notices, required directives and documented external constraints. Report proposed deletions and reasons.
2. Check each finding against the code and the scope. Reject changes to behavior. Investigate unclear constraints with the how or why skill. Remove only comments confirmed redundant and report unresolved constraints.
3. Fix trivial accepted flags directly by deleting a dead path, dropping a parameter, or using the real API. If any fix needs a shape, run `/architect` once for the accepted set and surrounding code. Stop at the sketch. Architect shapes. Step 4 implements.
4. Implement the smallest root-cause fix in scope. Remove every named workaround. If the root cause is out of scope, land the smallest in-scope fix and report the rest open. The **principle-fix-root-causes** and **principle-redesign-from-first-principles** skills guide intent only: fix real causes, redesign as if requirements always existed, never bolt on symptom guards. Neither authorizes widening the fence nor fixing instances outside it.
5. Constraint comments say `do not remove`, `do not change wording`, or `talk to X before changing`. Leave keeps about things we cannot change. Offer the cheapest in-scope type, runtime, test, or CI lint. Wait for interactive approval. Unattended and eval require caller pre-approval. If approved, encode then delete. Otherwise delete, report the constraint open, and sketch out-of-scope work.
6. Report the deletion count, restored comments, reruns, architect sketch, fixes, encoding offers, encodings, unenforced constraints, and other open work.
