---
name: project-verification
description: Create or maintain a project-local verify skill and feature map that exercise an app through its real user-facing interfaces. Use for authoring, updating, or checking these acceptance instructions for drift.
---

# Project verification

Deliver a reusable `verify-<app>` skill in the target repository. It should let a fresh agent launch the project, drive a named feature and see whether the user got the expected result. For a request to run an existing acceptance check, use the project's verifier directly.

## Locate the verifier

Read the repository's skill conventions, launch instructions, user-facing entry points and existing test drivers. Look for an existing verifier by its contents as well as its name, including project-specific, Codex, Claude Code and Cursor skill directories. Follow aliases to their owning source. For an existing target, maintain it in place, preserving hand-written checks and supported hosts. When several apps have verifiers, use the one matching the request. Clarify only if the target remains ambiguous.

Create a missing verifier when creation is in scope. For a maintenance-only request with no matching verifier, report the missing target. Use the project's established location. For a new Codex project without a convention, use `.agents/skills/verify-<app>/SKILL.md`. For Claude Code or Cursor use the corresponding project skill directory. Check that the intended host can discover the result from the normal project root. If access to its skill directory is blocked, report the exact destination and keep any draft clearly separate. Switching to a different working directory to make a draft discoverable would change the project’s normal entry point.

## Create

- Pick a public surface such as a CLI command, GUI interaction, HTTP route or library API. Inspect how it actually starts and which inputs, build, seed data, permissions and state it requires. Reuse an existing driver when it exercises that surface.
- Write valid skill frontmatter with the project-specific name and trigger. Give the reader exact commands or actions, a check for a usable instance, and teardown. Use an isolated data directory, port or profile where applicable. Clean up only resources the verifier created, including on failure. Store evidence outside disposable state.
- Build a small feature map from real commands, routes, menus or exported operations. For each covered journey identify the entry point, setup, steps, expected observable effect and how to capture it. Include persistence or external effects when the contract depends on them. Keep missing prerequisites and unexercised surfaces visible. A short map can live in the skill itself.
- Run the generated instructions from their documented starting state. Exercise at least one mapped journey through the real interface, check the result, clean up and reopen the evidence. Correct any broken recipe and rerun it. Report the skill path, the journey actually exercised, where its evidence survived and which journeys still need a run. If the app cannot launch, identify the blocker and mark the draft unverified.

## Maintain

- Compare the existing map and driver against the current public interfaces, documented product intent and relevant changes. Identify new or retired entry points, missing prerequisites, stale commands and changed expectations. Preserve unrelated guidance.
- Exercise each journey in the requested scope. A full maintenance pass covers every mapped feature. Shared setup is fine when journeys remain independently observable. Record the actual result and evidence per journey. If a device, account or environment is unavailable, record the attempted path and missing prerequisite; leave its behavior unverified.
- Repair a stale recipe or driver within the verifier's own files, then rerun that journey through the corrected instructions. If the application violates a supported expectation, report the product regression with its evidence and retain the expectation. If intent is unclear, leave it open and say what would settle it.
- Leave an accurate verifier alone when the pass finds no drift. Report corrections, product failures and any coverage gaps separately. Clean up owned test state and confirm retained evidence can still be read.
