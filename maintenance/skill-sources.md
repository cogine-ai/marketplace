# Maintenance sources and consumer entries

The [registry](skill-sources.json) selects one editable authority for each
reviewed source group. It separates repository sources, role distribution
aliases, installer-managed overlays and local overrides. Paths relative to
the user home or OurSkills root describe this machine, not an installer.

## Edit and distribute

| Group | Edit authority | Consumer rule |
|---|---|---|
| Power Gates | `CoginePowerGates/cogine-power-gates`, main at `d95315b` | Copy runtime Markdown to Coding; preserve each host's agents metadata. Global copy remains disabled in Codex. |
| Auto Agents | [cogine-ai/auto-agents](https://github.com/cogine-ai/auto-agents) | Sync the two workflows listed in the registry to `plugins/auto-agents`. Keep their explicit-only metadata and separate ledger paths. |
| Other Cogine role skills | This repository's `plugins/<role>/skills` | Publish reviewed source, refresh the native catalog, install the desired version and verify hashes. Never edit an installed cache. |
| AMind FDE | [AMind](https://github.com/lc708/AMind), under `skills/amind-fde` | Refresh the pinned skill, license and notice together. The packaged Codex prompt uses the plugin namespace. See the [update steps](../plugins/amind-fde/README.md#maintainer-updates). |
| AI Slide Templates | External `cogine-ai/ai-slide-templates` workflow/templates; Marketplace plugin packaging | Pin the library commit and review workflow adaptations. Preserve existing skillset copies and local entries; no automatic disabling. |
| CogineX plugin | This repository's `plugins/coginex` | Codex and Claude Code share five skills and direct HTTP MCP config; preserve separate native manifests and Codex App mappings. Cursor uses the shared package through its existing loading path. Existing standalone MCP entries are not automatically replaced. |
| Shared grilling, backlog, spec and ticket Markdown | Coding package | Product retains distribution aliases required by existing namespace calls; synchronize shared Markdown while preserving agents metadata. |
| Shared Founder Office Hours | Product package | Founder/CEO retains its namespace alias and metadata. |
| Shared Stack Diagram | Product package | Synchronize the workflow, references, scripts, assets and licenses to Founder/CEO. Preserve its namespace and host metadata. |
| Shared PLG sales integration and references | Growth package | Sales retains its namespace alias; synchronize all shared Markdown, including references. |
| Standalone repository matches | Registry's canonical source folder | Update consumer snapshots from that source; a dirty source folder is identified separately from its commit. |
| Differing standalone local overrides | Registry's selected `.codex/skills` folder | Maintain this override deliberately; do not replace it with a differing historical repository. `.agents` mirrors remain consumers for other hosts. |
| Installer-managed local repairs | Installer origin plus the reviewed [overlay](standalone-skills/2026-10-08.json) | Keep installer locks as origin records. Retain the before/after hashes and patch; do not present overlay hashes as raw upstream identity. |

CEO's previously validated local repair is now committed alone as `5c82799`
in cogine-dev-skillset. Its consumer entrypoints match the source. Unrelated
dirty work in that repository is retained. Power's accepted version branch
has been fast-forwarded into its canonical main; it has no configured remote.

Two Prototype variants have different support assets and behavior. Standalone
AI SEO is also not equivalent to bundled search-visibility. Keep these distinct.
Official/system plugins remain managed by their vendor.

## Local Codex entry selection — 2026-10-08

Seventeen previously enabled paths were disabled through the native
`skills/config/write` API, followed by `skills/list` with `forceReload`:

- Seven byte-equal `.agents` mirrors now use their `.codex` entry.
- Both standalone Founder Office Hours paths now use the Product plugin.
- Seven standalone Growth/Grilling overlaps now use their installed plugins.
- The deprecated `grill-me` alias is disabled.

All directories, support files and installer locks remain intact. This
selection changes Codex discovery only; it does not disable another host.
The registry's local settings are a receipt, not a rule to apply blindly to
another machine. Restore a selected path with the same native API and
`enabled: true` if its replacement is removed or a deliberate rollback is needed.

## Remaining four-entry transition

[Six bounded file transfers](source-unification-2026-10-08.json) preserve the
useful standalone changes in the packaged source:

| Standalone | Prepared replacement | Preserved behavior |
|---|---|---|
| analytics | Growth 0.1.6 | Verify connector/account/property; exports, code or manual validation when access is unavailable. |
| launch | Growth 0.1.6 | Verify partner integration/account; draft an unavailable workflow without claiming it was configured or launched. |
| domain-modeling | Coding 0.2.5 | Explicit domain policy wins over defaults; active legacy paths and existing glossary content remain. |
| improve-codebase-architecture | Coding 0.2.5 | Use the selected glossary/ADRs; retain namespaced calls, secure report files and HTML protections. |

These four standalone entries remain enabled until the candidate is merged,
published/available, installed and read back. Then verify the transferred
rules and disable only their exact `.agents/skills/<name>/SKILL.md` paths.
Prepared package versions do not establish installed state. Existing
agents metadata and historical upstream sync ledgers remain unchanged.

`setup-matt-pocock-skills` was part of the original transition and is retired
from the Marketplace bundle. Its standalone entry remains installer-managed.

## Coding 0.7.0 — 2026-12-16

`planmode-engineer`, `fix-ci` and `run-smoke-tests` are retired from Coding.
The design perspective from `plan-devex-review` now lives in `devex-review`.
Standalone copies and original installer records remain outside this transition.
The [Auto Agents migration](../plugins/auto-agents/README.md)
preserves the two manual workflows. The Founder package uses its own
`planmode-ceo` handoff options. Its standalone source remains separate.

## Good Offence — 2026-10-28

Edit `plugins/coding-engineer-skills/skills/good-offence` here. Auto-agents and
its local standalone entry carry a reviewed copy, retaining the legacy
`goodoffencse` entry name and default-prompt invocation. Record the source commit
when copying the directory. A maintenance agent can compare and copy ordinary
files; a custom sync tool and per-file lock are unnecessary.
