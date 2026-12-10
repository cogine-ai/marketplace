# AMind FDE

Use this skill to decide which enterprise AI workflow to pilot, what evidence to require before launch, and who will operate it. The December 9, 2026 evidence snapshot covers 22 sources and 45 attributed claims, including all four articles visible in Anthropic’s *Notes from the Field* collection that day. Eight worksheets cover discovery through handoff. Both command-line helpers run offline with Python 3.9 or later.

## Install and use

Register the [Cogine AI Marketplace](../../README.md#install-the-marketplace) in your host. If it was already registered, refresh the catalog before installing.

```sh
# Codex
codex plugin marketplace upgrade cogine-ai
codex plugin add amind-fde@cogine-ai

# Claude Code
claude plugin marketplace update cogine-ai
claude plugin install amind-fde@cogine-ai
```

In Codex, ask `用 $amind-fde:amind-fde 设计一个售后工单试点，列出人工接管条件和上线前需要的证据。` In Claude Code, use `/amind-fde:amind-fde` with the same request. To verify the packaged helpers from this plugin directory, run the following commands.

```sh
python3 skills/amind-fde/scripts/evidence.py --id episode-02
python3 skills/amind-fde/scripts/pilot_value.py skills/amind-fde/assets/pilot.json
```

The first command locates an interview answer about selecting customer engagements. The sample calculator reports 50 hours of monthly capacity and CNY 1,080 in monthly running costs. Cash payback requires an estimate of realizable cash savings.

For subsequent plugin versions, refresh the catalog again. Codex installs the new version with the same `plugin add` command. In Claude Code, run `claude plugin update amind-fde@cogine-ai`.

## Maintainer updates

The source skill and its version live in AMind. This package tracks the December 9 skill from AMind commit `7e8b249351201711546da1dc8725ed1bf25f82dc`. [Pinned source](https://github.com/lc708/AMind/tree/7e8b249351201711546da1dc8725ed1bf25f82dc/skills/amind-fde).

For the next release, copy the complete `skills/amind-fde` directory and the root `LICENSE` and `NOTICE` from the reviewed upstream commit. In the packaged skill’s `agents/openai.yaml`, qualify the default prompt with `$amind-fde:amind-fde`. Record the commit in the [source registry](../../maintenance/skill-sources.json) and here. Set the release version in both host manifests and the Claude catalog, update the changelog, then test installation and both offline commands in each host.

The [license](LICENSE) covers original AMind material. The [upstream notice](NOTICE) documents rights in third-party source material and the independent project’s use of names and marks.
