# Design It Twice

Explore alternative interfaces for a chosen module using John Ousterhout’s Design It Twice method.

Uses the vocabulary in [Deep modules](deep-modules.md): **module**, **interface**, **seam**, **adapter**, **leverage**.

## Process

### 1. Frame the problem space

Before comparing alternatives, write a user-facing explanation of the problem space for the chosen candidate:

- The constraints any new interface would need to satisfy
- The dependencies it would rely on, and which category they fall into (see [Deepening](deepening.md))
- A rough illustrative code sketch to ground the constraints, not a proposal, just a way to make the constraints concrete

Share the constraints with the user and proceed to the comparison.

### 2. Develop independent designs

When delegation is available and authorized, use at least three independent agents in parallel, each with fresh context. Otherwise work through three contrasting constraints locally and describe the comparison as a single-agent exercise. Each design should produce a **radically different** interface for the deepened module.

Give each design a separate technical brief (file paths, coupling details, dependency category from [Deepening](deepening.md), what sits behind the seam). Use the same contract for all candidates. Give each a different constraint.

1. "Minimize the interface: aim for 1–3 entry points max. Maximise leverage per entry point."
2. "Maximise flexibility: support many use cases and extension."
3. "Optimise for the most common caller: make the default case trivial."
4. When applicable, design around ports and adapters for cross-seam dependencies.

Include both [Deep modules](deep-modules.md) vocabulary and the active project glossary, if available, in the brief so each design names things consistently with the architecture language and the project's domain language.

For each design, give:

1. Interface (types, methods, params, plus invariants, ordering, error modes)
2. Usage example showing how callers use it
3. What the implementation hides behind the seam
4. Dependency strategy and adapters (see [Deepening](deepening.md))
5. Trade-offs: where leverage is high, where it's thin

### 3. Present and compare

Present designs sequentially so the user can absorb each one, then compare them in prose. Contrast by **depth** (leverage at the interface), **locality** (where change concentrates), and **seam placement**.

Recommend one design and explain why. If a disputed choice depends on runtime behavior, test the smallest representative use case under the same conditions for each candidate. Recheck any combined design against the original contract. Mark untested assumptions explicitly.
