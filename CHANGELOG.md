# Changelog

## Coding Engineer Skills 0.8.0 — local candidate

- Add `prior-art` to check existing implementations, verify external precedents and challenge a proposed design or fix.
- Move `codebase-design` into `architect`. Use `architect` for design comparisons, the deep-module glossary, dependency guidance and Design It Twice. TDD and architecture reviews now read the same references directly.

## Coding Engineer Skills 0.7.1 — 2026-12-19

- `council` now asks for each provider's latest flagship unless you name the reviewers. Both the instructions and the score table use `GPT` in the examples.

## Coding Engineer Skills 0.7.0 and Auto Agents 0.1.0 — 2026-12-16

- Retire `planmode-engineer`, `fix-ci` and `run-smoke-tests`. Ask the agent directly for engineering plan review, CI repair or a project smoke run.
- Move `cogine-orchestrator` and `cogine-multirepo-worker` to [Auto Agents](plugins/auto-agents/README.md). Install it before upgrading Coding if you use either workflow. The prefix changes to `auto-agents:` and both ledger paths stay the same.
- Merge `plan-devex-review` into `devex-review`. Review a design, try a working product or combine both perspectives without a required scorecard or report template.
- Coding now includes 40 skills, with 13 explicit commands and 27 available for automatic invocation.
- Product Manager 0.2.9 and Founder/CEO 0.1.6 remove handoffs to the retired engineering plan command. Update both alongside Coding if installed.

## Coding Engineer Skills 0.6.4 — 2026-12-16

- Sync `file-pr` verification and attribution guidance while retaining updates to matching PRs.
- Sync model attribution in `leaving-pr-comments` and simplify the `modernize` workflow for older PRs.
- Sync `babysit-pr` and include the upstream `pr-wait` watcher with CodeRabbit review support.
- Add `catch-up` to reassess old tasks and recommend whether to continue or drop them.
- Sync `council` and `sol-loop` review guidance, including target scores for `council`.
- Sync `full-send` and `full-stop` delivery workflows. The phrase “full stop” can now trigger the skill, including at the end of a sentence. User pushback moves an open PR to draft with a WIP title.

## AI Slide Templates 0.1.2 — 2026-12-16

- Add six templates for product roadmaps, scroll exhibitions, developer launches, investment reviews, book fairs and design pitches. The library now has 93 templates and 1,424 demo slides.
- Keep charts, model inputs and speaker notes in sync during edits. Check the finished deck for font fallback, navigation and touch controls.

## AMind FDE 0.1.0 — 2026-12-10

- Add one enterprise field engineering skill for Codex and Claude Code. The release includes 22 sources, 45 traceable claims, eight delivery worksheets and an offline pilot cost calculator.

## Coding Engineer Skills 0.6.3 — 2026-12-05

- Diagnose incidents from existing captures when a reproduction is unavailable.
- Add `project-verification` to create and maintain a project-local acceptance skill and exercise its documented user journeys.

## Coding Engineer Skills 0.6.2 — 2026-12-05

- Add `in-your-own-words` to restate a goal, `reframe` to find precise terminology, and `sharpen` to rewrite a prompt. Each skill runs on explicit invocation.

## Coding Engineer Skills 0.6.1 — 2026-12-05

- Add `engineering-principles` with 24 pstack principles selectable by scenario, English or Chinese name, or upstream ID.

## Coding Engineer Skills 0.6.0 — 2026-12-05

- Add four explicit pstack skills. `unslop` edits a draft, `bro` simplifies the previous reply, `benchmark-checklist` validates performance measurements, and `blast-radius` traces downstream effects.

## Coding Engineer Skills 0.5.4 — 2026-11-21

- Allow `council` to invoke Claude Opus through Cursor or Antigravity and use
  Grok as a fallback reviewer when Opus is unavailable.

## AI Slide Templates 0.1.1 — 2026-11-19

- Add six template systems and 151 example slides. The pinned library now includes 87 templates and 1,334 example slides.

## Design Engineer Skills 0.2.2, Product Manager Skills 0.2.8 and Founder/CEO Skills 0.1.5 — 2026-11-19

- Fall back to the first prototype variant for out-of-range links and identify SVG as Satori’s output format.
- Add Kubernetes, CNCF and Databricks diagram icons, with gallery logo support for Kubernetes and CNCF.

## Product Manager Skills 0.2.7 and Design Engineer Skills 0.2.1 — 2026-11-19

- Document IME-safe Enter handling in web textareas and add a searchable rule.
- Correct the Motion spring example and align component timing guidance across design and review skills.

## CogineX 0.2.3 candidate — 2026-11-17

- Correct Bot credential handoff and separate Pipeline entry fields from company properties.
- Clarify Cursor installation boundaries, Agent session routing and historical capability headings.

## CogineX 0.2.2 candidate — 2026-11-17

- Retain the existing shared package structure; add Cursor connection guidance without host-specific packaging changes.
- Distinguish OAuth, tool discovery and object access; fully restart Cursor after stale-process discovery failures and evaluate fresh logs before attributing errors to the service.
- Refresh guidance for images, task document links, colleague messages, team calendars, routines, agents, CRM and Notion import review.
- Mark October capability and deployment notes as historical; preserve existing manifests, root catalogs, invocation metadata and installed origins. The user confirmed Cursor resumed working after a full process restart; broader business-tool coverage remains untested.

## Coding Engineer Skills 0.5.3 candidate — 2026-11-17

- Keep `code-review` axis sub-agents to their own report: they no longer reload
  the skill or spawn further sub-agents.

## AI Slide Templates 0.1.0 candidate — 2026-11-16

- Add an independent Codex and Claude Code plugin for HTML presentation creation.
- Fetch and reuse a pinned 81-template library; keep the media library outside the plugin package.
- Preserve template selection, visual previews, content adaptation and finished-deck verification.
- Record canonical source ownership and retain legacy installed skill entries.

## Coding Engineer Skills 0.5.2 candidate — 2026-11-14

- Retire `setup-matt-pocock-skills` from the Marketplace bundle.
- Let `code-review` use existing tracker configuration, PR and commit
  references, and local specs without a separate setup step.

## Coding Engineer Skills 0.5.1 candidate — 2026-11-13

- Retire `loop-on-ci`. Use `fix-ci` to diagnose and repair failures or explicitly ask `babysit-pr` to follow a PR to a stated outcome.

## Coding Engineer Skills 0.5.0 — 2026-11-13

- Add nine tstack skills for PR delivery, review, and handoff.

## Founder/CEO Skills 0.1.4 candidate — 2026-11-11

- Add `founder-ceo-skills:stack-diagram` for product module maps and technical
  architecture diagrams. It shares its source with the Product Manager entry.

## Product Manager Skills 0.2.6 candidate — 2026-11-11

- Add `stack-diagram` for branded technical diagrams and product architecture
  maps with module counts, domain groups, and directed relationships. Inspect
  HTML in a browser and use Playwright for requested PNG exports. The upstream
  public gallery is available on explicit request.

## Coding Engineer Skills 0.4.0 and Design Engineer Skills 0.2.0 candidates — 2026-11-11

- Retire `coding-engineer-skills:fix-merge-conflicts` from both bundles. Ask
  your coding agent to resolve conflicts against the merge goal and specify
  any confirmation you want before it completes the merge or rebase.
- Retire `design-engineer-skills:animation-vocabulary` from both bundles.
  Describe the motion directly to your agent to find its name.

## Coding Engineer Skills 0.3.0 candidate — 2026-11-08

- Retire `coding-engineer-skills:implement` from the Codex and Claude Code
  bundles. Ask the coding agent to implement a spec or ticket directly and
  invoke `coding-engineer-skills:tdd` when test-first development is needed.
  The bundle now has 30 skills, including 11 explicit-only commands.

## CogineX 0.2.1 candidate — 2026-10-30

- Use CogineX's X-knot icon in the current orange theme for the Codex listing and composer,
  with the same PNG declared for the Claude plugin directory listing.
- Preserve the theme-neutral SVG geometry, render a 512px transparent PNG in
  the existing brand orange, and record the shape and palette sources.

## CogineX 0.2.0 candidate — 2026-10-30

- Add explicit personal/workspace App binding for native Codex account management,
  retaining default direct MCP and Claude Code OAuth. Keep private App IDs out
  of the canonical package; a tested helper creates separate bound packages.
- Add five shared skills and interface metadata for account setup, tasks,
  knowledge, collaboration and general routing. Respect disabled skill state.
- Verify native Codex skill toggles independently and install both native hosts
  through a separate development marketplace, preserving existing sources.
- Pass native Codex OAuth, live tool discovery and private task create/read/rename/
  delete acceptance. Pass Claude MCP OAuth and connection health; its model-driven
  tool call remains untested because this user has no Claude Code model account.
- Prepare the read-only Profile adapter in CogineX PR #879 with final-base tests;
  retain deployment, refresh/revoke and multiple-account acceptance limits.
- Document Claude's plugin-level toggle boundary, account ownership and sharing,
  plus the GitHub CLI upstream default that must use an explicit CogineX repo.

## CogineX 0.1.0 — 2026-10-29

- Add an internal Codex / Claude Code plugin connecting to the existing CogineX
  Streamable HTTP MCP endpoint through native OAuth, with no local proxy.
- Expose the server's complete discovered toolset and add a shared skill for
  tasks, documents, search, communication, calendar, bots, and CRM.
- Register both host catalogs and preserve the Marketplace as edit authority.
- Record source capability coverage, server gaps, host acceptance limits, and
  Macro naming references that need adjustment. Existing caches and MCP entries
  remain untouched; source preparation does not imply remote publication.

## 2026-10-28 — Coding Engineer Skills 0.2.6 candidate

- Add one portable `good-offence` skill for unnecessary defensive mechanisms,
  with practical review guidance, examples and references available as needed.
  Development cases stay outside the installed skill.
- Preserve pinned upstream text and MIT notices without exposing the Ponytail
  archive as a second skill. Existing runtime consumers keep documented aliases.
- Raise the Coding inventory to 31 skills, including 19 model-invokable entries.


## Product 0.2.4 — 2026-10-11

- Add Cogine-authored `ux-audit` (产品 UX 巡检) for principle-driven product
  walkthroughs with 3–5 prioritized, deduplicated findings and visual evidence.
- Default to intuitive UI structure with minimal explanatory prose; preserve
  necessary labels and operation consequences, and accept another user principle.
- Distinguish live observations, supplied screenshots, source-grounded
  schematics and uncovered areas; provide concrete redesigns and verification.
- Keep the workflow concise; preserve the product's UI language and known
  design system in schematics, and check rendered text before delivery.
- Align Product's two host manifests, Claude catalog and bundle documentation
  for sixteen skills. Existing audit entries and installed consumers are retained.

## Source unification — 2026-10-08

Prepared Coding 0.2.5 and Growth 0.1.6 candidates. Record one edit authority
for shared runtime, preserve distribution metadata and meaningful variants,
and migrate six bounded standalone domain/integration changes into package
sources. Existing upstream pins and historical sync records remain intact.

On the maintenance host, seventeen exact duplicate/legacy paths were disabled
reversibly through native Codex configuration; files remain available to other
hosts. Five donor entries remain active until the replacement packages are
installed and verified. Publication is a separate operation.

## Coding 0.2.4 and standalone repairs — 2026-10-08

Prepared source candidate; the preceding published upstream wave is unchanged.

- Follow canonical CoginePowerGates v0.6: reuse bounded authorization, make
  Discovery decision-oriented, distinguish authorized adaptation from new
  consequential deviation, and calibrate completion to the requested evidence.
- Preserve four modes, five gates, artifact contracts and invocation metadata.
  Record source commit, exact runtime hashes and bounded fresh-context checks.
- Retain exact local standalone repair patches for AI SEO facts, missing
  marketing tool guides, stale AI SEO grader expectations, configured/legacy
  glossary paths and CEO entrypoints.
  Installer locks and host invocation settings remain unchanged.

Eight local Power runs passed their observed task criteria; old/no-skill controls
also succeeded. These checks do not establish quality gains, token savings,
real deployment or automatic skill selection. Publication and installation are
separate operations.

## Role bundle upstream maintenance — 2026-10-08

Prepared source versions: Coding 0.2.3, Product 0.2.3, Design 0.1.5,
Growth 0.1.5, Sales 0.1.2, Founder/CEO 0.1.3. Cursourcing is unchanged.

- Apply the approved whole-file and raw-region copies without formatting
  vendor bytes; record frozen commits and actual hashes per bundle.
- Follow tracker, standards discovery, glossary and testing changes while
  preserving local review, multi-context and invocation contracts.
- Sync Product prototype's SKILL.md, LOGIC.md and UI.md, removing its two
  local UI additions; keep its existing Codex prompt.
- Follow business methods with optional integrations, bundled routes,
  factual bot guidance and authorization/readback for writes.
- Separate founder evidence from choices and CEO review depth from scope;
  preserve settled decisions, accepted constraints and truthful readiness.
- Update UIUX data and scripts, correct React Server Components security
  applicability, and wrap long ASCII/CJK design-system titles.

This entry describes local source maintenance. Publication and installation
are separate operations.


## Cursourcing 0.2.2 - 2026-09-17

- Default to two ownership phases: Cursor completes implementation, self-checks
  and evidence; Codex takes over acceptance and bounded corrections.
- Keep routine review fixes in Codex; retain further delegation for worthwhile
  new investigation, substantial rework or explicit user direction.
- Defer review of changing artifacts until handoff, sequence writes/builds before
  dependent checks, and reuse valid evidence for unchanged parts.
- Let Cursor draft delivery documents when required, with exact check evidence;
  Codex adds its acceptance findings instead of reconstructing the whole history.
- Align MCP tool guidance, skill invocation prompts and both READMEs. Preserve
  permissions, tool schemas, result shapes, quiet waits, bounded history replay
  and session recovery. All 35 offline regressions pass; token savings are unmeasured.
- Refresh the distribution's source commit and bundle provenance. Local eval
  records remain ignored and are not part of the release snapshot.

## Cursourcing 0.2.0 - 2026-09-17

- Delegate complete work units with explicit acceptance evidence; concentrate
  Codex review after delivery and avoid repeating the worker's investigation.
- Default start/wait to compact results; preserve complete pending requests,
  unread reports, configuration evidence, and an opt-in full compatibility view.
- Notify local waits directly on state changes, retaining filesystem watching
  for other runtimes. Document outer/inner wait budgets and single-view output.
- Detect known standalone transport diagnostics returned through a successful
  ACP response, preserving the session without automatic replay.
- Preserve old snapshot fields with `detail: "full"` or `read_task`; existing
  saved sessions remain recoverable. All 27 offline tests pass.
- Keep local `eval/` records outside Git until selected material is ready for publication.

## Cursourcing 0.1.3 - 2026-09-16

- Keep ordinary Cursor progress local during `wait`; return ended turns and
  requests that need attention, with completed reports included directly.
- Acknowledge completed results through cursors so they do not repeatedly wake
  later waits. Use `read_task` for progress and event pages.
- Add explicit per-task `permissions: "full-access"`, using Cursor's `--force
  --sandbox disabled` for already-authorized work and preserving the choice on
  resume. Keep the original sandboxed default.
- Clarify the skill's waiting and permission choices. Plugin/skill validation and
  all 24 automated tests passed; real ACP coordination observations are recorded
  with their limits in the release notes.

## Cursourcing 0.1.2 - 2026-09-16

- License Cursourcing's original material under Apache-2.0 and include `LICENSE`
  and `NOTICE` in the distributed plugin.
- Declare the license in plugin/package metadata and both READMEs, retaining the
  bundled dependencies' existing license notices.

## Cursourcing 0.1.1 - 2026-09-16

- Introduce the Cursourcing icon and share card, English and Chinese READMEs,
  prominent marketplace installation steps, and focused runtime documentation.
- Explain tokenmaxxing across Codex and Cursor: put available Cursor capacity to
  work while the selected Codex model plans, coordinates, and reviews.
- Encourage useful delegation throughout a task, including investigation and
  design exploration before an implementation approach is settled.

## Cursourcing 0.1.0 - 2026-09-16

- Add Cursourcing as the seventh Codex plugin: **Your Codex just hired Cursor.**
- Keep planning and review with the selected Codex model, with Cursor available
  for well-defined subtasks, asynchronous execution, and session recovery.
- Ship the bundled MCP runtime and one `cursourcing` skill from
  `cogine-ai/cursourcing`. The six Claude Code role plugins remain available.

## Design Engineer Skills 0.1.4 - 2026-09-16

- Release Design Engineer Skills 0.1.4 with `marketing-page-design-candidate`
  (候选营销页面设计), for supplementary candidates after a main design exists.
  Preserve the full pinned Taste Skill body, adapting only its name and
  description and adding matching UI metadata and upstream license.

## 0.7.1 - 2026-08-26

- Prepare `product-manager-skills` version `0.2.0` with 15 focused skills.
- Refresh `grilling` and its Codex metadata exactly from Matt Pocock's current
  pinned snapshot, replacing one-question-at-a-time interviews with numbered
  design-tree frontier rounds.
- Make `to-spec` and `to-tickets` explicit-only in both Claude Code and Codex.
- Remove the redundant explicit-only `grill-me` alias; `grilling` remains the
  single interview skill.

## 0.7.0 - 2026-08-25

- Expand `coding-engineer-skills` from 25 to 30 skills and prepare plugin
  version `0.2.0`.
- Restore Matt Pocock's current implementation and architecture stack:
  `code-review`, `setup-matt-pocock-skills`, `domain-modeling`,
  `improve-codebase-architecture`, and `grilling`;
  refresh `diagnosing-bugs`, `tdd`, `codebase-design`, and `implement`;
  and align `fix-merge-conflicts` with upstream
  `resolving-merge-conflicts`.
- Keep `grill-with-docs` out of the bundle because it only aliases the
  separately available `grilling` and `domain-modeling` skills, and retain the
  local `implement` pre-commit review instead of chaining fixed-point review.
- Make 12 workflow commands explicit-only in both Claude Code and Codex while
  keeping 18 focused skills model-invokable, and namespace operational
  cross-skill calls to the local plugin.
- Make Local Ultra Review fail closed: reviewer and verifier contexts emit
  explicit completion receipts, candidate ids are scoped to their originating
  reviewer, light mode retains a dedicated security/privacy pass, all worktree
  phases retain one absolute session artifact root, reports expose incomplete
  execution, and GitHub output refuses to render or post an incomplete review.
- Apply narrow reviewed corrections to the pinned Matt workflows for
  multi-context routing, recoverable conflict handling, executable issue
  tracker commands, and secure architecture report generation.
- Add deterministic inventory, invocation-policy, runtime-placeholder,
  execution, verifier, manifest, and upstream-hash contracts.

## 0.6.3 - 2026-07-29

- Update `design-engineer-skills` to the latest Emil Kowalski snapshot, add
  explicit-only `prototype` and `pick-ui-library`, and release version `0.1.1`.
- Update Growth `pricing` to 2.1.0 with human-buyer and AI-agent pricing-page
  review, the paste test, and `Product`/`Offer` structured-data guidance;
  release `growth-and-gtm-skills` version `0.1.2`.
- Refresh `to-tickets` in Coding Engineer and Product Manager by removing the
  obsolete final `/implement` handoff; release versions `0.1.6` and `0.1.2`.
- Clarify that `to-spec` comes from Matt Pocock while `backlog-ready-spec` is a
  Cogine adaptation informed by GStack's `spec` workflow.
- Selectively strengthen GStack-derived workflows: behavioral demand evidence
  in `founder-office-hours`, preserve/sequence/rollback contracts in
  `backlog-ready-spec`, and a complete evidence-based journey in
  `devex-review`; release `founder-ceo-skills` version `0.1.1`.

## 0.6.2 - 2026-07-22

- Refresh `fix-ci`, `loop-on-ci`, and `review-and-ship` from their newer local
  Cogine snapshots.
- Update `vercel-react-best-practices` from 58 to 70 rules.
- Release `coding-engineer-skills` version `0.1.5`.

## 0.6.1 - 2026-07-22

- Add `worktree-management` to `coding-engineer-skills` as a narrowly triggered
  adaptation of Superpowers' worktree isolation workflow.
- Preserve existing-worktree detection and native-tool preference, make setup
  proportional, and add confirmation-gated cleanup for manual worktrees.

## 0.6.0 - 2026-07-19

- Add the cross-platform `founder-ceo-skills` plugin with 16 focused
  workflows for founder judgment, PMF, strategy, planning, organization,
  finance, fundraising, and board communication.
- Add `measuring-pmf`, `seven-powers`, and a compact, tool-neutral
  `startup-finance` skill for burn, runway, scenarios, and unit economics.
- Keep `planmode-ceo` unchanged and reserve the broad `ceo-advisor` skill
  for explicit requests for comprehensive CEO advice.
- Route `ceo-advisor` analysis to focused strategy, planning, and finance
  skills instead of bundling duplicate upstream Python models, and replace
  fixed capital-allocation recipes with runway-aware guardrails.

## 0.5.0 - 2026-07-19

- Add the cross-platform `sales-skills` plugin with 12 focused workflows for
  founder-led sales, first customers, prospecting, outreach, calls, enablement,
  enterprise execution, pipeline review, and PLG sales assist.
- Replace a basic post-call summary with a compact `call-review` workflow that
  preserves follow-up output and adds evidence-based coaching on request.
- Add `enterprise-account-planning` for stakeholder maps, MEDDPICC, stage
  gates, and mutual action plans without importing the long upstream narrative.
- Expand `growth-and-gtm-skills` from 17 to 18 skills by intentionally sharing
  `plg-sales-integration` across the Growth and Sales role bundles.

## 0.4.1 - 2026-07-19

- Expand `product-manager-skills` from 14 to 16 skills with Lenny's
  `defining-product-strategy` and `product-taste`.
- Keep both skills' sourced insight and framework references available on
  demand without adding more overlapping PRD or roadmap workflows.

## 0.4.0 - 2026-07-19

- Add the cross-platform `growth-and-gtm-skills` plugin with 17 focused
  strategy, channel, acquisition, conversion, retention, measurement, and
  recurring-execution skills.
- Add Lenny's `growth-model` and `acquisition-channels` skills with their
  full on-demand evidence references.
- Consolidate traditional SEO, AI discovery, and programmatic search behind
  `search-visibility`, and harden `growth-experiments` with sample-size,
  SRM, pre-registration, and suspicious-result safeguards.

## 0.3.0 - 2026-07-19

- Add the cross-platform `product-manager-skills` plugin with 14 focused
  product discovery, research, PRD, prototype, roadmap, metrics, design, spec,
  and ticketing skills.
- Add current `interface-design` and `ui-ux-pro-max` snapshots, keeping the
  larger design database explicit-only to limit routine prompt overhead.
- Condense product-management workflows into portable, connector-independent
  skills for Codex and Claude Code.

## 0.2.3 - 2026-07-18

- Let `tdd` apply to suitable feature work without an explicit test-first request.
- Add three concise red/green safeguards without importing Superpowers.

## 0.2.2 - 2026-07-18

- Remove Matt Pocock's `code-review` skill from `coding-engineer-skills`.
- Make `implement` perform a focused final self-review without depending on a
  separate review skill.

## 0.2.1 - 2026-07-18

- Remove `setup-matt-pocock-skills` from `coding-engineer-skills`.
- Make `to-spec`, `to-tickets`, and `code-review` discover repository tracker
  conventions without a separate setup step.

## 0.2.0 - 2026-07-18

- Add the cross-platform `coding-engineer-skills` plugin with 26 skills.
- Prioritize Cogine workflows and Matt Pocock's lightweight engineering chain.
- Include frontend design, React, shadcn, review, security, CI, and Auto Agents
  orchestration skills while explicitly excluding `superpowers`.

## 0.1.0 - 2026-07-18

- Add the cross-platform `design-engineer-skills` plugin.
- Add native marketplace and plugin manifests for Codex and Claude Code.
- Bundle all six skills from `emilkowalski/skills` at commit `6bf24434`.
