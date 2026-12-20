# Coding Engineer Skills

Coding Engineer Skills is a deliberately curated engineering toolkit for
Codex and Claude Code. It favors Cogine's own workflows and lightweight
engineering skills. It does not bundle the full `superpowers` workflow pack.
The plugin contains 41 skills.

Starting with 0.7.0, cross-repository coordination is available separately in
[Auto Agents](../auto-agents/README.md). Install it before upgrading if you use
either coordination command. For CI fixes, smoke tests or engineering plan
reviews, ask the agent directly and use the target project's own instructions.

## Included skills

### Clarifying a request — 3

- `in-your-own-words`
- `reframe`
- `sharpen`

Call `in-your-own-words` to hear how the agent understands your goal.
Use `reframe` when you need terms for the problem, or `sharpen` when you
want a prompt with better evidence, methods, and acceptance criteria.
Each can be invoked independently.

### Specs and delivery — 3

- `backlog-ready-spec`
- `to-spec`
- `to-tickets`

### Architecture, domain, debugging, and testing — 9

- `prior-art`
- `architect`
- `domain-modeling`
- `engineering-principles`
- `grilling`
- `improve-codebase-architecture`
- `diagnosing-bugs`
- `tdd`
- `project-verification`

Use `prior-art` to check what a project can reuse and to challenge a proposed
fix with evidence from comparable systems. Use `architect` to compare two
designs before coding. It replaces `codebase-design` and includes its
[glossary](skills/architect/references/deep-modules.md),
[dependency guidance](skills/architect/references/deepening.md) and
[Design It Twice](skills/architect/references/design-it-twice.md) method.

Use `diagnosing-bugs` with a reproducible failure or a captured incident.
Use `project-verification` to create a repository-local acceptance skill or to
check its feature map and repair stale recipes against the running app.

### Frontend and React — 3

- `frontend-design`
- `vercel-react-best-practices`
- `shadcn`

### Review, security, and developer experience — 9

- `code-review`
- `sol-loop`
- `council`
- `local-ultra-review`
- `good-offence`
- `ai-app-security-audit`
- `security-best-practices`
- `devex-review`
- `cogine-power-gates`

Use `devex-review` to reason through a proposed developer journey, try a
working integration, or compare them when a design is partly implemented.

### Git, CI, worktrees, and shipping — 10

- `worktree-management`
- `review-and-ship`
- `modernize`
- `takeover`
- `catch-up`
- `leaving-pr-comments`
- `file-pr`
- `babysit-pr`
- `full-send`
- `full-stop`

### Performance, change impact, and writing — 4

- `benchmark-checklist`
- `blast-radius`
- `unslop`
- `bro`

Use `benchmark-checklist` to validate a measured speedup or regression and
`blast-radius` to investigate downstream effects of a change. Use `unslop`
to edit a piece of writing and `bro` to simplify the previous reply.
All four run on explicit invocation.

`engineering-principles` is available by scenario or by name. For example,
ask how to handle a write retried after a crash, or ask
“用 engineering-principles 的「质疑前提」看看为什么两次修复都失败了”。
Its [index](skills/engineering-principles/SKILL.md) links all 24 rules.

## Design choices

- Cogine-authored and Cogine-adapted skills are preferred where they solve the
  same problem as a larger generic workflow pack.
- Matt Pocock's `to-spec` chain is included alongside `backlog-ready-spec` on
  purpose: one synthesizes an existing discussion, while the other checks
  readiness, duplication, boundaries, and validation.
- To implement a spec or ticket, ask your coding agent directly. Use `tdd`
  when the work calls for test-first development. Request a commit explicitly
  if you want one. `code-review` reviews committed changes from a fixed point,
  `local-ultra-review` provides deeper read-only review, and `review-and-ship`
  handles an explicitly requested push and pull request.
- `good-offence` guides agents reviewing unnecessary defensive implementations:
  duplicate checks, guards, catches and recovery layers. It offers suggestions,
  with practical examples and deeper references available as needed.
- `improve-codebase-architecture` coordinates `grilling`, `domain-modeling`,
  and `architect`. The pure `grill-with-docs` composition alias is not
  bundled because both underlying skills remain independently available.
- Platform-specialist packs such as iOS, macOS, Cloudflare, and vendor service
  integrations are not part of this core plugin.
- Some skills need local tools or services for their full workflow, such as
  GitHub CLI, Playwright, or a browser-capable host. Their instructions retain
  their own capability checks and fallbacks.
- Thirteen workflow commands are explicit-only in both hosts. The remaining
  twenty-eight skills are model-invokable. Full skill bodies are loaded only
  when invoked.
- Local cross-skill calls use the full `coding-engineer-skills:<skill>`
  identity. The unmodified tstack skills keep their upstream references.
- The larger `superpowers` pack remains out of the always-on index.

See [UPSTREAM.md](./UPSTREAM.md) and
[THIRD_PARTY_NOTICES.md](./THIRD_PARTY_NOTICES.md) for provenance.
