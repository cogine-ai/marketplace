# Upstream sources

## Coding 0.8.0

`prior-art` is a Cogine workflow. `architect` adapts Lauren Tan’s
[pstack architect](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/architect/SKILL.md).
The Marketplace entry supports automatic selection, checks for reusable
solutions through `prior-art` and uses Design It Twice for deeper comparisons.
Its three references retain Matt Pocock’s `codebase-design` source paths and
per-file commits in `UPSTREAM_LOCK.json`. The two entry points and their
host metadata are maintained here.

## Coding 0.7.0 — 2026-12-16

The Marketplace adaptation of `devex-review` combines design and hands-on
review in one skill. It replaces the separate `plan-devex-review` entry.
The two orchestration workflows now ship in [Auto Agents](../auto-agents/README.md).
The original imports of `planmode-engineer`, `fix-ci` and `run-smoke-tests`
are retired. Earlier import records below describe their original distributions.

## pstack — 2026-12-05

The seven explicit skills come from [Lauren Tan’s pstack v0.15.51](https://github.com/cursor/plugins/tree/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills).
`unslop`, `bro`, `reframe`, `sharpen`, and `in-your-own-words` retain their original Markdown. `benchmark-checklist`
uses host-appropriate CPU discovery, balances the order of paired measurements and gives standalone investigation advice. `blast-radius` supports local diffs and
runs independently of pstack’s other commands. The host metadata is local.
The original MIT license is in `LICENSES/MIT-Lauren-Tan.txt`.

`engineering-principles` uses the same pinned revision. Its bilingual index
maps the 24 `pstack/skills/principle-*/SKILL.md` files to
`skills/engineering-principles/references/principle-*.md`. The two links to
companion skills resolve to the packaged benchmark checklist and upstream
TypeScript guide. All other reference bytes match upstream. The index and
Codex invocation metadata are maintained here.

The captured-evidence path in `diagnosing-bugs` adapts pstack’s
[`trace-forensics` playbook](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/poteto-mode/playbooks/trace-forensics.md).
The existing reproduction workflow retains its Matt Pocock source pin in
`UPSTREAM_LOCK.json`. `project-verification` combines pstack’s
[`create-verification-skill`](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/create-verification-skill/SKILL.md) and
[`maintain-verification-skill`](https://github.com/cursor/plugins/blob/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack/skills/maintain-verification-skill/SKILL.md)
into one portable workflow for repository-local skills.

## Good Offence — 2026-10-28 (package 0.2.6 candidate)

`good-offence` is maintained here, adapted from Cogine's
[auto-agents skill at e779a80](https://github.com/cogine-ai/auto-agents/tree/e779a8098a2744e1e2e8627b198c993e511ed744/skills/goodoffencse).
It gives agents a focused review goal, useful questions and examples, leaving
investigation and judgment to the agent. Supporting references are read as needed.
Ponytail **v4.13.0**, the Rob Morris reviewers and their MIT notices retain the
pins in `skills/good-offence/references/sources.md`. The Ponytail archive uses
an ordinary Markdown filename. The Cogine adaptation is Apache-2.0.

Auto-agents keeps a reviewed copy with its legacy invocation metadata and a
simple source record. Scheduling, publication, and local state belong to that
automation. Development cases live under `maintenance/evals/good-offence`,
outside the installed skill.

## Current source unification — 2026-10-08 (package 0.2.5)

[The source registry](../../maintenance/skill-sources.md) selects the edit
authority and retained consumer aliases. [The bounded transfer ledger](../../maintenance/source-unification-2026-10-08.json)
records the local domain/integration changes. Upstream pins and historical
sync records are unchanged; this is a prepared local candidate, not a new
upstream snapshot or installed update.

## Previous local maintenance — 2026-10-08 (package 0.2.4)

CoginePowerGates now follows its canonical Cogine-authored local repository,
commit `d95315bb9a2357d0f6f7ff573ab5db73e102e234`, plan v0.6.0. Its four runtime Markdown files
are byte-identical to that source; existing Marketplace invocation metadata
is retained. No configured source remote exists, so this record does not invent
an external upstream URL or HEAD.

[LOCAL_MAINTENANCE_2026-10-08.json](LOCAL_MAINTENANCE_2026-10-08.json) records
these current hashes. The earlier `UPSTREAM_SYNC_2026-10-08.json` describes
0.2.3 and remains historical evidence; only the Power runtime hashes are
superseded. Other bundled skill bytes and upstream pins are unchanged.
See the [bounded behavior review](../../maintenance/reviews/power-gates-2026-10-08.md)
and [standalone repair record](../../maintenance/standalone-skills/README.md).
This is a prepared source candidate, not publication or installation.

## Previous upstream snapshot — 2026-10-08 (package 0.2.3)

Follow Matt source changes with per-file pins, exact vendor files and raw spans; retain tracker discovery, committed review scope, pre-commit review, multi-context setup and native invocation policies. GStack contributes selected portable methods only. The retired merge-conflict source remains at its historical pin.

`UPSTREAM_SYNC_2026-10-08.json` records the reviewed frozen sources, actual
file hashes and the distinction between raw copies and local adaptations.
Earlier pins and notes below describe historical imports; they are not a
claim that every current file equals a single repository HEAD. Versions are
prepared in source; this maintenance entry does not establish publication or
installation.

## Historical import records

Packaged on 2026-08-25; selectively updated on 2026-09-08. Skill directories are copied into this plugin so that
Codex and Claude Code can discover the same bundle from one Marketplace entry.

## Cogine Dev Skillset — 13 skills

- Repository: https://github.com/cogine-ai/cogine-dev-skillset
- Branch: `main`
- Pinned commit: `a823bcaef7e932a06ecd86e57d0354c4814539b2`
- License: Apache-2.0, with per-skill third-party notices where applicable

## Auto Agents — 2 skills

- Repository: https://github.com/cogine-ai/auto-agents
- Branch: `main`
- Pinned commit: `f3c21e6ddbe52d4a0c47777c5a9fec2233468fac`
- Skills: `cogine-orchestrator`, `cogine-multirepo-worker`
- Maintainer: Cogine AI

## Cogine local skills — 3 skills

- Skill: `cogine-power-gates`
- Source: Cogine-authored global Codex installation
- Snapshot date: 2026-07-18
- Skills refreshed from newer global Codex installations on 2026-07-22:
  `fix-ci` and `review-and-ship`
- `loop-on-ci` was also refreshed on 2026-07-22 and is retired from the bundle.

## Matt Pocock skills — 9 skills

- Repository: https://github.com/mattpocock/skills
- Branch: `main`
- Current pinned commit: `6654f6b60cd9d5be8b54c6fafe44346dabeb3b76`
- License: MIT

`code-review`, the `codebase-design` references in `architect`, `diagnosing-bugs`, `domain-modeling`,
`grilling`,
`improve-codebase-architecture`, and `tdd` are recorded in the current
lock. The local `fix-merge-conflicts` entry was retired in Coding 0.4.0
after upstream retired `resolving-merge-conflicts`.
`setup-matt-pocock-skills` was retired from the bundle in Coding 0.5.2.
Its prior provenance is recorded in [the November 7 sync record](UPSTREAM_SYNC_2026-11-07.json).

`code-review` was checked against Matt's upstream commit
[`5863806`](https://github.com/mattpocock/skills/tree/5863806dd4e15c63174bee4e7515a4256792ecfa/skills/engineering/code-review).
Its committed-change scope and host metadata are retained. It can resolve
specs from existing tracker workflows, PRs, commit references, or local files.
Each axis sub-agent returns its own report without reloading the skill or
spawning further sub-agents.

`to-spec` and `to-tickets` remain the previously reviewed Matt-derived
local adaptations based on commit
`2ab958093e83e0ec752e6c1c5932da465bf23e0c`. They continue to prefer
`docs/agents/issue-tracker.md` when present and fall back safely when setup
has not run.

`backlog-ready-spec` is not a Matt Pocock skill: it is a Cogine-authored
adaptation from Cogine Dev Skillset, informed by GStack's `spec` workflow.
On 2026-07-29, `backlog-ready-spec` and `devex-review` selectively absorbed
current GStack checks without importing its runtime or preamble.

The machine-readable file [UPSTREAM_LOCK.json](./UPSTREAM_LOCK.json) records
the current Matt commit, upstream and packaged SHA-256 hashes for all 33 files
in the 10 distributed imports, and the complete adaptation whitelist.

## Frontend Design — 1 skill

- Repository: https://github.com/anthropics/claude-plugins-official
- Baseline commit: `81500db67345a66d99f8330eafff911553475217`
- Selective update: `85cce0381e7860082641b59d961a2b8c368b8b79`
- License: Apache-2.0

The update adopts typography roles, reading measure, explicit alignment,
information-led grouping, and action-responsive motion. It retains brief/brand
priority without importing blanket aesthetic bans or mandatory reconfirmation
of a supplied subject. This is an adaptation, not a byte-identical snapshot.

## Build Web Apps — 1 skill

- Repository: https://github.com/openai/plugins
- Package: `build-web-apps` version `0.1.2`
- Skill: `shadcn`
- License declared by the package: MIT

## Vercel React Best Practices — 1 skill

- Source: [Vercel Engineering agent skill](https://github.com/vercel-labs/agent-skills/tree/063bee94c3f4df8453406c830b0a7df0f2860278/skills/react-best-practices) verified in the [October audit](UPSTREAM_SYNC_2026-10-08.json#L2529). The July snapshot did not record an upstream commit.
- Skill: `vercel-react-best-practices`
- Snapshot version: `1.0.0` with 70 rules
- Snapshot date: 2026-07-22
- License declared by the skill: MIT

## Superpowers — 1 adapted skill

- Repository: https://github.com/obra/superpowers
- Package version: `6.1.1`
- Source skill: `using-git-worktrees`; packaged as `worktree-management`
- License: MIT

## Explicit exclusions

- The full `superpowers` workflow pack is intentionally excluded. Only its
  worktree isolation workflow is adapted as a narrowly triggered lifecycle.
- Matt's `ask-matt` router, `wayfinder`, `research`, `prototype`, and
  `triage` are intentionally excluded from this P0/P1 bundle.
- Matt's `grill-with-docs` is intentionally excluded because it is only a
  cross-skill alias for the separately bundled `grilling` and
  `domain-modeling` skills and has no independent workflow contract.
- iOS, macOS, Cloudflare, Lark, calendar, email, storage, and other
  platform/vendor companion packs are not part of the Coding Engineer core.
- Temporary, deprecated, in-progress, and one-repository-only skills are not
  included.

## Cross-platform compatibility adjustments

Invocation policy is expressed natively for both hosts:

- The 11 explicit-only workflow commands retain
  `disable-model-invocation: true` for Claude Code and set
  `policy.allow_implicit_invocation: false` in `agents/openai.yaml` for
  Codex.
- The 18 model-invokable skills omit both controls and use the host defaults.
- Every skill has `agents/openai.yaml`.

For the Matt imports, raw source regions and supporting files are retained
where recorded in the current per-file ledger. The adaptation whitelist is limited to local namespace and
host-safety requirements plus verified functional corrections:

1. Fully qualifying operational cross-skill calls as
   `coding-engineer-skills:<skill>`.
2. Scoping `code-review` discovery to committed changes since a fixed point,
   matching the diff it actually reviews.
3. Removing setup-document references to the excluded `grill-with-docs`
   alias while keeping direct `domain-modeling` routing.
4. Resolving `CONTEXT-MAP.md` before domain reads and writes, and preserving an
   existing multi-context setup.
5. Correcting the GitHub triage command, dependency query, local issue path,
   and ADR zero-padding instructions so their documented contracts execute as
   written.
6. Creating architecture reports through a secure unique temporary file,
    stating their CDN requirement, HTML-escaping repository-derived content,
    and using Mermaid's strict security mode.

`local-ultra-review` is Cogine-owned and separately hardened for portable
skill-root resolution, explicit argv, honest packet-versus-execution status,
and a separate independent verifier context. `worktree-management` retains the
upstream isolation detection and native-tool-first flow, narrows automatic
triggering, makes dependency setup proportional, and adds confirmation-gated
cleanup for manually created worktrees.

## Approved selective update — 2026-09-08

- `backlog-ready-spec` adopts issue-data trust boundaries and the distinction
  between successful zero matches, successful matches, and failed lookups from
  [GStack spec](https://github.com/garrytan/gstack/blob/0530392821c277b95e5cd65aa9d9fda4248718b2/spec/SKILL.md.tmpl).
  This is a secondary upstream reference, not a wholesale GStack sync. The
  Product Manager copy remains identical; no GStack runtime is imported.
- `shadcn` replaces the Claude-only dynamic shell injection with an explicit
  project-runner command and distinguishes lookup failures from an absent
  project. Its source snapshot is otherwise retained.
- `local-ultra-review` defaults every target, including a current-repo PR URL,
  to local output. Posting requires explicit arguments reflecting user
  authorization; the existing independent execution and verification contract
  is retained.

The Matt lock and the other skill entries are unchanged. See the marketplace
[update record](../../docs/skill-updates-2026-09-08.md) for scope and validation.

## Complete upstream refresh with retained local adaptations — 2026-09-15

`to-spec` and `to-tickets` are refreshed from Matt `3cca18b368ae95cdbdebbff572ccafa662551015`. Preserve short explicit triggers, native host policies, repository tracker discovery, safe local fallback, and existing-label-only publication. The 33-file lock for the ten other Matt imports is unchanged. Worktree management was reviewed against Superpowers v6.3.0 (`b36e0829c6d0140e93cfef2ca599b1b07d4a7797`); the upstream rationalization-table rewrite does not add behavior missing from the deliberately shorter local flow. The five GStack-derived workflows were reviewed against `4a3c6a8a3cad82cfffdaa4d152e1c5ae5c4af659`: redaction, failed-evidence handling, live-vs-untested reporting and portable review already cover the applicable deltas. Provider-specific reviewer/Aside runtime changes remain outside these documented portable adaptations.

See `UPSTREAM_SYNC_2026-09-15.json` for the per-entry overlay ledger. The refresh ships as version 0.2.2 in both Codex and Claude Code manifests and the Claude marketplace catalog.
