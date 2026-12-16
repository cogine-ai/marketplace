# Version 0.1.2 validation

On 2026-12-16, Codex 0.178.0 and Claude Code 2.1.311 installed and enabled
the candidate from the local Marketplace in separate temporary configurations
on macOS. Codex skill discovery and Claude Code's inventory both found the
skill. The plugin and catalog passed Claude strict validation. All seven setup
helper tests passed.

The helper fetched the pinned GitHub commit into a fresh cache. Both installed
helpers reused it with network Git transports disabled. Library validation
found 93 templates. Their metadata totaled 1,424 slides. All 46 upstream tool
tests passed.

- Chrome opened six one-slide previews and six edited output decks. The visual
  validator targeted the output directory at 1280 × 720. Keyboard navigation
  covered all 90 slides. All 44 presenter notes followed the active slide.
- Checks covered a revised monthly user target, its bar and tooltip, a renamed
  station, an event count, two-line contact details, adjusted model inputs,
  a revised exhibitor total and the alternate design pitch cover.
- A separate roadmap copy removed slide three and its note. All ten remaining
  slides passed navigation, presenter sync and visual validation.
- Mobile emulation at 390 × 844 and 844 × 390 covered all 90 slides. Swipes and
  rotation were exercised on each deck.

These were scripted checks on edited copies. Physical touchscreens and live model
invocations were outside this test. Source and license records accompanied the
outputs. The checks do not establish third-party redistribution rights.

## Version 0.1.1 validation

Verified on macOS on 2026-11-19. Both Codex and Claude Code installed the candidate from the local Marketplace in isolated host configurations. The setup helper fetched the exact upstream commit on first use and passed all seven regression tests. Claude strict validation passed for the plugin and the Marketplace catalog.

The pinned library passed structural validation with 87 templates and 1,334 example slides. All six additions (151 slides) passed the upstream Chrome visual validator at 1280 × 720 on copies outside the library. A Plotwise copy with adapted cover text also passed keyboard navigation through all 16 slides and back to the cover without page errors.

## Version 0.1.0 validation

2026-11-16; macOS, Node.js 24.22.1, Google Chrome at 1280×720.

- Native Codex and Claude Code local-marketplace installation succeeded in
  separate temporary host configurations. Both reported enabled version 0.1.0;
  the installed setup helpers returned the pinned library path and 81 templates.
- A real first-use GitHub fetch checked out the pinned commit. Repeat setup
  reused the same cache. Seven regression tests cover fetching, offline reuse,
  dirty-cache preservation, download failure cleanup, incomplete libraries,
  occupied paths, and symlinked installed/cache paths.
- Strict Claude plugin and marketplace manifest validation passed. Native
  Codex installation accepted its manifest and catalog. Existing Coding bundle
  validation also passed.
- The pinned source passed 81-template structural validation and 46 tool tests.
  Six asset manifests passed; 75 templates were outside that manifest review.
- Assisted direct-template and raw-notes/selection smoke cases each produced an
  eight-slide HTML deck. Both passed the pinned visual validator across all
  slides, and explicit ArrowRight/End/Home navigation checks. Two candidate
  previews rendered as one-slide decks. No page exceptions were recorded.
- Cover, agenda and candidate-preview screenshots were inspected. Overlong cover
  text and terminal whitespace in initial fixture substitutions were corrected
  before final verification. Template CSS and runtime were preserved.

Inputs, reproduction steps and artifact hashes are recorded in
[the acceptance receipt](https://github.com/cogine-ai/marketplace/tree/main/maintenance/reviews/ai-slide-templates-0.1.0).
They stay outside the installable plugin package. These checks do not establish
an autonomous model success rate, all-template browser acceptance, Windows/Linux
or real touchscreen coverage, native PPTX support, or universal asset clearance.
The PR prepares 0.1.0; marketplace publication requires its merge.
