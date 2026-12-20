# Cogine AI Marketplace

A curated marketplace of role-based skills and agent tools, maintained by Cogine AI.

## Install the Marketplace

### Codex (recommended)

```bash
codex plugin marketplace add cogine-ai/marketplace
```

Then open the Codex App's **Plugins** page, choose **Cogine AI**, and install
only the plugins you want. If the Marketplace does not appear immediately,
restart Codex once.

![Cogine AI Marketplace in Codex](docs/images/cogine-ai-marketplace.png)

### Claude Code

```bash
claude plugin marketplace add cogine-ai/marketplace
```

Adding the Marketplace registers its catalog; it does not install every plugin.

## Available plugins

| Plugin | Skills | Focus |
| --- | ---: | --- |
| [`coginex`](plugins/coginex/README.md) | 5 | CogineX tasks, documents, images, communication, calendar, routines, bots, and CRM through the remote MCP toolset. Shared skills and native OAuth; Codex, Claude Code and Cursor guidance. |
| `design-engineer-skills` | 8 | UI prototyping, supplementary marketing-page candidates, frontend library selection, polish, animation review, and motion design. |
| `coding-engineer-skills` | 41 | Specs, implementation, prior art, domain and architecture design, isolated worktrees, frontend and React work, debugging, testing, independent review, security, and PR delivery. |
| [`auto-agents`](plugins/auto-agents/README.md) | 2 | Optional multi-repository coordination for Cogine. Requires Codex thread tools and the Auto-agents checkout. |
| `product-manager-skills` | 17 | Strategy, product judgment, discovery, research, PRDs, prototypes, roadmaps, metrics, design, architecture diagrams, UX audits, specs, and tickets. |
| `growth-and-gtm-skills` | 18 | Product marketing, growth models, channels, acquisition, conversion, retention, measurement, PLG sales assist, and recurring execution. |
| `sales-skills` | 12 | Founder-led selling, first customers, prospecting, outreach, calls, enablement, enterprise accounts, pipeline review, and PLG sales integration. |
| `founder-ceo-skills` | 17 | Founder judgment, product-market fit, strategy, decisions, planning, architecture diagrams, organization, finance, fundraising, and board communication. |
| [`amind-fde`](plugins/amind-fde/README.md) | 1 | Use Anthropic field reports and interviews for customer discovery, enterprise AI pilots, go-live decisions and handoff. Codex and Claude Code. |
| [`ai-slide-templates`](plugins/ai-slide-templates/README.md) | 1 | Create HTML presentations from 93 templates, with outline preparation, visual previews and browser verification. Codex and Claude Code. |
| [`cursourcing`](https://github.com/cogine-ai/cursourcing) | 1 | **Your Codex just hired Cursor.** Cursor delivers the first complete result; Codex takes over acceptance and local corrections. Codex only. |

The Codex catalog contains eleven plugins. Ten are also available in Claude Code.
Cursourcing targets Codex and requires Node.js 22+ and an authenticated Cursor CLI.

Install any plugin from the table with its ID:

```bash
# Codex
codex plugin add coding-engineer-skills@cogine-ai

# Claude Code
claude plugin install coding-engineer-skills@cogine-ai
```

In an existing Claude Code session, run `/reload-plugins` after installation.

To use Cursourcing in Codex:

```bash
codex plugin add cursourcing@cogine-ai
```

Start a new task and invoke `$cursourcing:cursourcing`. Cursor handles the first
complete result, including investigation and self-checks. Codex supplies constraints
and handles blockers, then takes over acceptance, local corrections and delivery.

Cursourcing **0.2.3** adds 120-second waits with a 150-second MCP deadline,
process cleanup and recovery guards, and actionable failure summaries. The
two-phase workflow remains: routine acceptance corrections stay with Codex;
new investigation, substantial rework or explicit user direction can justify
further delegation. Grok 4.6 xhigh fast remains the execution model. See the
[runtime and migration notes](plugins/cursourcing/docs/runtime.md).

## Upgrading from Coding 0.6.x

If you coordinate multiple repositories, install [Auto Agents](plugins/auto-agents/README.md)
before upgrading Coding to 0.7.0. Change the two orchestration calls from
`coding-engineer-skills:` to `auto-agents:`. The existing ledgers stay in place.
For developer experience reviews, replace `plan-devex-review` with
`devex-review`. The same skill now covers design and hands-on evaluation.

## Source maintenance

CogineX 0.2.2 adds Cursor connection guidance on 2026-11-17. It retains the
existing five shared skills, direct MCP configuration and host manifests,
with refreshed task, knowledge and collaboration guidance. See its
[installation and acceptance notes](plugins/coginex/README.md). This checkout
prepares the plugin; remote catalog availability depends on publication.

Product 0.2.4 adds `ux-audit` (产品 UX 巡检) on 2026-10-11. It walks an existing
product against a design principle and reports its 3–5 strongest violations
with screenshots or labeled schematics. Refresh the Marketplace and update
the Product Manager plugin to use the new skill.

### 2026-10-08

The 2026-10-08 source prepared Coding 0.2.5, Growth 0.1.6, Product 0.2.3,
Design 0.1.5, Sales 0.1.2, and Founder/CEO 0.1.3. The upstream wave is recorded in each
bundle's `UPSTREAM_SYNC_2026-10-08.json`; Coding's bounded Power Gates repair
is recorded separately in `LOCAL_MAINTENANCE_2026-10-08.json`.
[Maintenance sources and consumer aliases](maintenance/skill-sources.md) identify
the editable source, host overlays, and safe duplicate-entry transitions.
[Standalone repairs](maintenance/standalone-skills/README.md) retain exact
patches and hashes for existing local entries without changing installer locks.
Cursourcing remains 0.2.3. See [CHANGELOG.md](CHANGELOG.md) for the changes;
prepared source versions do not imply a published or installed update.

## Compatibility

Codex is the primary target. Auto Agents, AMind FDE, AI Slide Templates, CogineX and the six role-based plugins also ship
native Claude Code manifests that load the same skill folders.

- Codex catalog: `.agents/plugins/marketplace.json`
- Codex manifests: `plugins/*/.codex-plugin/plugin.json`
- Claude Code catalog: `.claude-plugin/marketplace.json`
- Claude Code manifests: `plugins/*/.claude-plugin/plugin.json`

Cursor can use the existing CogineX package through its current Marketplace
loading path; see the plugin's connection and restart notes.

## Update

### Codex

```bash
codex plugin marketplace upgrade cogine-ai
codex plugin add product-manager-skills@cogine-ai
codex plugin list --json
```

Confirm that the plugins you updated report the expected versions. For
Cursourcing, run `codex plugin add cursourcing@cogine-ai` after refreshing the
marketplace, then check for version `0.2.3` in `codex plugin list --json`.
Start a new task after upgrading so its skill index is rebuilt.

### Claude Code

```bash
claude plugin marketplace update cogine-ai
claude plugin update coding-engineer-skills@cogine-ai
claude plugin update product-manager-skills@cogine-ai
claude plugin list --json
```

Restart Claude Code after the plugin update so the new version is loaded.

## Repository layout

```text
.agents/plugins/marketplace.json       # Codex catalog
.claude-plugin/marketplace.json        # Claude Code catalog
docs/images/                           # Marketplace screenshots
plugins/design-engineer-skills/
  .codex-plugin/plugin.json            # Codex manifest
  .claude-plugin/plugin.json           # Claude Code manifest
  skills/                              # 9 shared skills
plugins/coding-engineer-skills/
  .codex-plugin/plugin.json            # Codex manifest
  .claude-plugin/plugin.json           # Claude Code manifest
  skills/                              # 41 shared skills
plugins/auto-agents/
  .codex-plugin/plugin.json            # Codex manifest
  .claude-plugin/plugin.json           # Claude Code manifest
  skills/                              # 2 explicit coordination skills
plugins/product-manager-skills/
  .codex-plugin/plugin.json            # Codex manifest
  .claude-plugin/plugin.json           # Claude Code manifest
  skills/                              # 16 shared skills
plugins/growth-and-gtm-skills/
  .codex-plugin/plugin.json            # Codex manifest
  .claude-plugin/plugin.json           # Claude Code manifest
  skills/                              # 18 shared skills
plugins/sales-skills/
  .codex-plugin/plugin.json            # Codex manifest
  .claude-plugin/plugin.json           # Claude Code manifest
  skills/                              # 12 shared skills
plugins/founder-ceo-skills/
  .codex-plugin/plugin.json            # Codex manifest
  .claude-plugin/plugin.json           # Claude Code manifest
  skills/                              # 17 shared skills
plugins/coginex/
  .codex-plugin/plugin.json            # Codex manifest
  .claude-plugin/plugin.json           # Claude Code manifest
  .mcp.json                           # Full remote CogineX MCP via OAuth
  skills/                              # 5 shared skills
  docs/                                # Capabilities, source review, validation
plugins/amind-fde/
  .codex-plugin/plugin.json            # Codex manifest
  .claude-plugin/plugin.json           # Claude Code manifest
  skills/amind-fde/                    # Offline evidence, delivery worksheets and pilot calculator
plugins/ai-slide-templates/
  .codex-plugin/plugin.json            # Codex manifest
  .claude-plugin/plugin.json           # Claude Code manifest
  library.json                        # Pinned template repository version
  scripts/                            # First-use library preparation
  skills/                             # 1 shared presentation skill
plugins/cursourcing/
  .codex-plugin/plugin.json            # Codex manifest
  .mcp.json                           # Cursor execution bridge
  dist/                                # Bundled runtime and dependency notices
  skills/                              # 1 Codex collaboration skill
```

Cursourcing is maintained in [cogine-ai/cursourcing](https://github.com/cogine-ai/cursourcing).
This repository carries its installable release snapshot; see the plugin's
`UPSTREAM.md` for the pinned source commit.

## Good Offence candidate — 2026-10-28

Coding 0.2.6 adds `coding-engineer-skills:good-offence`, focused guidance for
reviewing unnecessary defensive implementations. Agents choose how to investigate
and judge the target code; examples and optional references support that work.
The Marketplace maintains the skill, and auto-agents carries a reviewed copy
with legacy invocation metadata. Development cases remain outside the package.
