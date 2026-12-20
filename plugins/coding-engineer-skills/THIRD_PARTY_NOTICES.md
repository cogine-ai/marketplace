# Third-party notices

This plugin contains Cogine-authored material and redistributed third-party
skill content. The repository-level `LICENSE` applies to Cogine-authored
packaging and material unless a skill or source states otherwise.

## Lauren Tan

The 24 rules in `engineering-principles/references`, along with
`unslop`, `bro`, `benchmark-checklist`, `blast-radius`, `reframe`,
`sharpen`, and `in-your-own-words`, come from
[Lauren Tan’s pstack](https://github.com/cursor/plugins/tree/aa9d1dfec8a1e0a24e6cd71fb4f85d8ce66e75cb/pstack),
copyright (c) 2026 Lauren Tan. The MIT license and copyright notice are
included in `LICENSES/MIT-Lauren-Tan.txt`.
The design comparison in `architect`, the captured-evidence path in
`diagnosing-bugs` and the creation and upkeep
workflow in `project-verification` also adapt this source.

## Matt Pocock

Nine skills are copied or adapted from
[mattpocock/skills](https://github.com/mattpocock/skills), copyright (c) 2026
Matt Pocock, under the MIT License. The license text is retained in
`LICENSES/MIT-Matt-Pocock.txt`.

The skills are `code-review`, `codebase-design` (references under `architect`), `diagnosing-bugs`,
`domain-modeling`, `grilling`,
`improve-codebase-architecture`, `tdd`, `to-spec`, and `to-tickets`.

## Theo Browne

`full-send`, `full-stop`, `sol-loop`, `leaving-pr-comments`, `modernize`, and
`takeover` use the unmodified workflows from
[t3dotgg/tstack at b4260d8](https://github.com/t3dotgg/tstack/tree/b4260d887cf22bd26617cdf86847138577d46414/skills).
From the same revision, `council` adds Claude Opus access through Cursor or
Antigravity, Grok fallback, and score attribution. It also requests each
provider's latest flagship by default and uses `GPT` in both examples.
`catch-up` adapts the workflow to existing task permissions and namespaced
skill calls.
`babysit-pr` and its `pr-wait` script adapt the same revision to wait for
CodeRabbit reviews where configured. `file-pr` adds one instruction to update
a matching PR instead of creating a duplicate.

The MIT copyright and license text is retained in `LICENSES/MIT-Theo-Browne.txt`.

## Anthropic

`frontend-design` is adapted from
[anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official)
under Apache License 2.0. Its in-skill `LICENSE.txt` and a copy of the
repository license are retained.

## OpenAI

`shadcn` is adapted from the OpenAI `build-web-apps` plugin version `0.1.2`.
That package declares the MIT License and points to
[openai/plugins](https://github.com/openai/plugins) as its repository.

## Vercel

`vercel-react-best-practices` is the Vercel Engineering agent skill snapshot
version `1.0.0`, which declares the MIT License.

## Superpowers

`worktree-management` is adapted from `using-git-worktrees` in
[obra/superpowers](https://github.com/obra/superpowers), copyright (c) 2025
Jesse Vincent, under the MIT License. The license text is retained in
`LICENSES/MIT-Superpowers.txt`.

## Cogine adaptations

The Cogine Dev Skillset includes adaptations informed by other open-source
work. Its bundled skill-level licenses, reference files, and attribution are
retained in the copied directories. See the source repository's
`THIRD_PARTY_NOTICES.md` for the full upstream record.

`backlog-ready-spec` selectively incorporates workflow ideas from
[GStack spec](https://github.com/garrytan/gstack), copyright (c) 2026 Garry Tan,
under the MIT License. It remains a Cogine-authored adaptation, without the
GStack runtime.

## Good Offence references

`good-offence` includes unmodified reference text from Dietrich Gebert's
[Ponytail v4.13.0](https://github.com/DietrichGebert/ponytail/tree/08e952d7a8057a57ce561ff1330d093fd92eec67)
and Rob Morris's [agent-skills](https://github.com/Rob-Morris/agent-skills/tree/022f6dcd3c412a49163682218f3346a5f0299201),
each under the MIT License. Full copyright/license notices remain at
`skills/good-offence/references/upstream/ponytail/LICENSE` and
`skills/good-offence/references/upstream/rob-morris/LICENSE`.
The Cogine-authored policy, metadata and synthetic evaluation materials use
Apache-2.0; raw reference files keep their original licenses. Exact upstream
revisions and blob hashes are in the skill's `references/sources.md`.
