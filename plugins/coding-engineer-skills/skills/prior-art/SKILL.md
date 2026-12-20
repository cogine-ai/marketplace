---
name: prior-art
description: Research how mature products, libraries and standards solve an engineering problem. Use before building a custom solution, for reuse decisions, or to challenge a proposed fix or PR against real precedents and counterexamples.
---

# Prior art

Start with the behavior the user needs and the constraint most likely to rule out a ready-made solution. Write down what would disprove the preferred approach before looking for supporting examples. For a fix or PR, derive the intended behavior from the report, contract and callers independently of the patch.

## Find the strongest existing option

- Trace the relevant path in this project. Look for existing implementations, shared utilities, installed dependencies, platform APIs and prior decisions. Check actual versions and configuration. Identify what can be reused as-is and what would still need code.
- Search for the same mechanism in mature products, maintained projects, official specifications or libraries. Try the terms used in adjacent domains if the project's terminology hides a match. Use public descriptions of the problem in external queries. Keep private code, logs and identifiers local.
- Open each original source you cite and check that the specific passage, implementation or test supports the claim. Follow links to standards and other projects before citing them directly. A product demo can establish what the user sees. Claims about its internals need separate evidence. If evidence is inaccessible, name the gap and limit the conclusion to what you verified.

## Try to overturn the choice

Compare the strongest reuse option and the proposed approach against the same requirements, including the failure case that matters here. Distinguish reusing code, adopting a design idea and writing a missing piece. Give a concrete reason for each departure from an established solution. If a dependency or platform already covers the contract, show the call site and how much custom work disappears.

When a small experiment can resolve the decision, run it within the task's permissions. Use the same input on both sides. For a completed change, inspect the actual diff and challenge it with a case that could still fail. Record the commands or steps, expected behavior and observations. If a check cannot run, say which conclusion remains open and what would settle it.

Lead with the recommendation and the strongest evidence against it. Explain which constraint or engineering principle changed the decision, link each material claim to its source, and state what would reverse the recommendation. Report confirmed defects even when they undermine the proposed fix. Keep research-only requests read-only.
