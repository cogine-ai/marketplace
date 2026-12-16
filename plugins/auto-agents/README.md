# Auto Agents

Two explicit commands for coordinating Cogine repositories manually. Installing
the plugin does not start any workers or schedule background jobs.

## Installation and migration

Install this optional plugin before upgrading Coding Engineer Skills to 0.7.0.
Use the command for your host after adding the Cogine AI Marketplace.

```bash
codex plugin add auto-agents@cogine-ai
# or
claude plugin install auto-agents@cogine-ai
```

Start a new session. Use the [Auto-agents checkout](https://github.com/cogine-ai/auto-agents)
as the working directory so the workflows can read `shared/target-repos.md`
and `registry/local-cron-agents.yaml`. Both commands require access to Codex
thread tools. A host without them can read the instructions but cannot manage
worker threads.

| Mode | Codex | Claude Code | Existing ledger |
| --- | --- | --- | --- |
| One WORK thread per active repository and one shared TEST thread for independent verification | `$auto-agents:cogine-orchestrator` | `/auto-agents:cogine-orchestrator` | `~/cogine-orchestrator.md` |
| One worker per active repository, with verification in that worker | `$auto-agents:cogine-multirepo-worker` | `/auto-agents:cogine-multirepo-worker` | `~/.codex/state/cogine-multirepo-worker/ledger.md` |

Replace the old `coding-engineer-skills:` prefix in saved calls with
`auto-agents:`. The old qualified names retire when Coding is upgraded.
Before resuming work, confirm the selected command can read its existing
ledger and match active workers to their threads. Keep the two files separate.
No ledger migration, thread recreation or job restart is needed.

## Source

The [Auto-agents workflows](https://github.com/cogine-ai/auto-agents/tree/f99ccd0c265d124c3ca4e99bbbcf64e479b3d1bb/skills)
supply the two skill bodies. Marketplace keeps the explicit invocation metadata
from Coding 0.6.4 for both hosts. See the [source registry](../../maintenance/skill-sources.json).
