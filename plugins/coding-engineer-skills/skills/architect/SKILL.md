---
name: architect
description: Design a feature or refactor before coding. Compare types, signatures, state ownership and module boundaries. Also use for deep modules, test seams, dependency placement and alternative interfaces.
---

# Architect

For a glossary or test-seam lookup, go straight to [Deep modules](references/deep-modules.md). For an in-depth comparison of module interfaces or a high-cost, contested choice, use [Design It Twice](references/design-it-twice.md) in place of the ordinary two sketches.

## Before writing code

1. Trace the affected systems from a real caller through the state change to the observed result. Identify the invariant, existing owner, failure paths and relevant project decisions. When a mature solution could cover the need, use `coding-engineer-skills:prior-art` to check the best reuse option first. Carry forward evidence already gathered for this decision.
2. Sketch two materially different designs. For each show the caller's use, the essential types or signatures, where the module boundary sits and who owns each piece of mutable state. Include extending the current implementation when viable. If workarounds keep recurring, sketch what you would design with this requirement present from day one.
3. Choose the design that gives each state a single owner, provides one clear path per operation and asks the least of callers. Explain the deciding constraint, the cost of the choice and one concrete case that could overturn it. When a small probe can settle a contested choice, run it within scope and report the result.

For a design request, finish with the recommendation and how to verify it. When implementation is requested, carry the decision through the affected callers and verify the behavior at the public interface. Revisit the design if evidence contradicts it.

## When the module needs a closer look

- [Deep modules](references/deep-modules.md) defines module, interface, depth, seam, adapter, leverage and locality. Use the deletion test to check whether an abstraction earns its place.
- [Deepening](references/deepening.md) covers dependency categories, adapters and moving tests to a stable interface.
- [Design It Twice](references/design-it-twice.md) compares three or more independent interface designs for high-cost or disputed choices. Test the deciding assumption before combining their best parts.
