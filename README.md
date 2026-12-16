# Agent Skills

Each skill lives in `skills/<name>/` or `skills/pstack/<name>/` alongside its supporting files.

## Installing

```sh
npx skills add thiskevinwang/skills
# or
gh skill install thiskevinwang/skills
```

## Refresh imported skills

Run `mise tasks` to list the available refresh commands.

- `mise run sync:pstack` merges changes from the pinned revision below to upstream
  `main` using Git and Python 3. Review the diff for new tool or model assumptions.
  The script leaves additional ports alone and stops before applying merge conflicts,
  skill removals, or recognized agent-specific instructions.
- `mise run sync:leaf` refreshes Leaf skills from the installed Leaf CLI.

## Available skills

- [go-callgraph](skills/go-callgraph/SKILL.md): Build and display Go call graphs.
- [review-log](skills/review-log/SKILL.md): Keep branch review findings, coverage, and decisions in a terse ledger.
- [codex-queue-message](skills/codex-queue-message/SKILL.md): Send a message to an existing Codex thread with `codex queue`.
- [codex-thread-summary](skills/codex-thread-summary/SKILL.md): Get a read-only summary of a Codex thread by forking it.

### Leaf

- [leaf](skills/leaf/SKILL.md)
- [leaf-config](skills/leaf-config/SKILL.md)
- [leaf-plan](skills/leaf-plan/SKILL.md)
- [leaf-review](skills/leaf-review/SKILL.md)
- [leaf-sim](skills/leaf-sim/SKILL.md)

Run `leaf agent setup` to install the skills and configure local review hooks.
Each skill includes the upstream MIT
license. [Leaf source](https://github.com/DeepanshuMishraa/leaf/tree/c763a23eb4679aada5d97c614e6702c12228d10b/skills)

### pstack

These ports follow [cursor/plugins at ddb8f8d](https://github.com/cursor/plugins/tree/ddb8f8d2a0ba1b73f23431b5f03c80a3dfc6a108/pstack).
Use skill names with your agent’s invocation syntax. Delegation, model selection,
and history access depend on the tools available in the session.

- [architect](skills/pstack/architect/SKILL.md)
- [arena](skills/pstack/arena/SKILL.md)
- [automate-me](skills/pstack/automate-me/SKILL.md)
- [benchmark-checklist](skills/pstack/benchmark-checklist/SKILL.md)
- [blast-radius](skills/pstack/blast-radius/SKILL.md)
- [bro](skills/pstack/bro/SKILL.md)
- [correct](skills/pstack/correct/SKILL.md)
- [create-formal-verification-skill](skills/pstack/create-formal-verification-skill/SKILL.md)
- [create-verification-skill](skills/pstack/create-verification-skill/SKILL.md)
- [figure-it-out](skills/pstack/figure-it-out/SKILL.md)
- [how](skills/pstack/how/SKILL.md)
- [in-your-own-words](skills/pstack/in-your-own-words/SKILL.md)
- [interrogate](skills/pstack/interrogate/SKILL.md)
- [ketchup](skills/pstack/ketchup/SKILL.md)
- [ketchup-video](skills/pstack/ketchup-video/SKILL.md)
- [maintain-formal-verification-skill](skills/pstack/maintain-formal-verification-skill/SKILL.md)
- [maintain-verification-skill](skills/pstack/maintain-verification-skill/SKILL.md)
- [make-bot-ui](skills/pstack/make-bot-ui/SKILL.md)
- [no-comments](skills/pstack/no-comments/SKILL.md)
- [no-prose](skills/pstack/no-prose/SKILL.md)
- [poteto-help](skills/pstack/poteto-help/SKILL.md)
- [poteto-mode](skills/pstack/poteto-mode/SKILL.md)
- [recall](skills/pstack/recall/SKILL.md)
- [reflect](skills/pstack/reflect/SKILL.md)
- [reframe](skills/pstack/reframe/SKILL.md)
- [setup-pstack](skills/pstack/setup-pstack/SKILL.md)
- [sharpen](skills/pstack/sharpen/SKILL.md)
- [show-me-your-work](skills/pstack/show-me-your-work/SKILL.md)
- [statechart](skills/pstack/statechart/SKILL.md)
- [swarm](skills/pstack/swarm/SKILL.md)
- [tdd](skills/pstack/tdd/SKILL.md)
- [teach](skills/pstack/teach/SKILL.md)
- [technical-writing](skills/pstack/technical-writing/SKILL.md)
- [typescript-best-practices](skills/pstack/typescript-best-practices/SKILL.md)
- [unslop](skills/pstack/unslop/SKILL.md)
- [why](skills/pstack/why/SKILL.md)

#### Principles

- [principle-attack-the-premise](skills/pstack/principle-attack-the-premise/SKILL.md)
- [principle-boundary-discipline](skills/pstack/principle-boundary-discipline/SKILL.md)
- [principle-build-the-lever](skills/pstack/principle-build-the-lever/SKILL.md)
- [principle-encode-lessons-in-structure](skills/pstack/principle-encode-lessons-in-structure/SKILL.md)
- [principle-exhaust-the-design-space](skills/pstack/principle-exhaust-the-design-space/SKILL.md)
- [principle-experience-first](skills/pstack/principle-experience-first/SKILL.md)
- [principle-explain-the-number](skills/pstack/principle-explain-the-number/SKILL.md)
- [principle-fix-root-causes](skills/pstack/principle-fix-root-causes/SKILL.md)
- [principle-foundational-thinking](skills/pstack/principle-foundational-thinking/SKILL.md)
- [principle-guard-the-context-window](skills/pstack/principle-guard-the-context-window/SKILL.md)
- [principle-laziness-protocol](skills/pstack/principle-laziness-protocol/SKILL.md)
- [principle-make-operations-idempotent](skills/pstack/principle-make-operations-idempotent/SKILL.md)
- [principle-migrate-callers-then-delete-legacy-apis](skills/pstack/principle-migrate-callers-then-delete-legacy-apis/SKILL.md)
- [principle-minimize-reader-load](skills/pstack/principle-minimize-reader-load/SKILL.md)
- [principle-model-the-domain](skills/pstack/principle-model-the-domain/SKILL.md)
- [principle-never-block-on-the-human](skills/pstack/principle-never-block-on-the-human/SKILL.md)
- [principle-outcome-oriented-execution](skills/pstack/principle-outcome-oriented-execution/SKILL.md)
- [principle-prove-it-works](skills/pstack/principle-prove-it-works/SKILL.md)
- [principle-redesign-from-first-principles](skills/pstack/principle-redesign-from-first-principles/SKILL.md)
- [principle-separate-before-serializing-shared-state](skills/pstack/principle-separate-before-serializing-shared-state/SKILL.md)
- [principle-sequence-verifiable-units](skills/pstack/principle-sequence-verifiable-units/SKILL.md)
- [principle-subtract-before-you-add](skills/pstack/principle-subtract-before-you-add/SKILL.md)
- [principle-test-behavior-not-implementation](skills/pstack/principle-test-behavior-not-implementation/SKILL.md)
- [principle-type-system-discipline](skills/pstack/principle-type-system-discipline/SKILL.md)

See [statechart](skills/pstack/statechart/SKILL.md) for TLA+ and Lean 4 setup.

### Thermos

- [thermo-nuclear-code-quality-review](skills/thermo-nuclear-code-quality-review/SKILL.md)

## Install one skill

Replace `go-callgraph` with any skill name listed above.

```sh
npx skills add thiskevinwang/skills --skill go-callgraph
# or
gh skill install thiskevinwang/skills go-callgraph
```

If a client does not refresh its skill list, start a new chat or restart that client.
