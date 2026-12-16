# Distribution source

- [AI Slide Templates](https://github.com/cogine-ai/ai-slide-templates) maintains the workflow and templates.
- The library is pinned to `32b854e6b09d49d085d2078b66e9d6b2c22996ad`.
- The packaged workflow follows [the upstream skill](https://github.com/cogine-ai/ai-slide-templates/blob/161bcf34d344303d0df22c6426c2c8d8054049ed/skills/ai-slide-templates/SKILL.md).
- Version `0.1.2` selects 93 templates and 1,424 demo slides through `library.json`.

The workflow revision changes only `SKILL.md`. The setup helper downloads the
templates and notices from the merged library commit. The plugin includes a
copy of the upstream MIT license.

The packaged skill retains the upstream selection, outline, layout, data editing,
attribution and verification instructions. Marketplace adapts repository setup,
keeps previews and browser dependencies outside the cache, and namespaces the
Codex default prompt. The pinned library's `AGENTS.md` governs deck construction.
The plugin uses `library.json` to select a fixed revision at runtime.

For updates, change canonical presentation behavior upstream first. Review the
new source commit, deliberately refresh the packaged skill and library.json,
retain documented packaging adaptations and host invocation metadata, bump both
host manifest versions and the Claude catalog entry, then repeat installation
and output-deck validation. Do not edit installed caches. The legacy
cogine-dev-skillset skill and any local overrides remain separate consumers;
this release neither overwrites nor disables them.
