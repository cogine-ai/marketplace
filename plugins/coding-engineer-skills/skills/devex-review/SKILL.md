---
name: devex-review
description: Review the developer experience of a proposed or working API, SDK, CLI, MCP server, plugin, developer tool, integration guide, or onboarding flow. Use for design feedback or hands-on evaluation of developer friction.
---

# Developer experience review

Take the perspective of a developer trying to get something done with this
product. What would they reasonably know, and where does success depend on
knowledge only the maintainers have? A sound implementation can still be
difficult to discover, integrate, debug, or maintain.

Use either perspective below or combine them when part of the design is live.

## Reviewing a design

Imagine the code a developer would write or the commands they would try.
Can they predict the result from the names, types, defaults, and examples?
Consider the most likely mistaken assumption and how the design could help
them recognize and correct it.

A small example can expose a gap in a proposal. If a request times out after
submission, how would the caller know whether it took effect or whether it
is safe to retry? Suggest an observable way to check uncertain behavior
once an implementation exists.

## Trying the product

Where feasible, start with the same documentation, permissions, and tools a
new developer would have. Try a meaningful task and see what actually happens.
Notice when you reach for the source code, a preconfigured environment, or an
undocumented workaround. That moment can be the most useful finding.

Look beyond a successful quickstart. For example, can a developer recognize
a failed operation from the CLI exit status, find a useful diagnostic without
exposing credentials, and recover without repeating a side effect?

## Questions worth exploring

- How much setup stands between discovery and a first useful result?
- What can developers find through help, autocomplete, types, or examples?
- Which conventions from their ecosystem will they expect here?
- What complexity could the product absorb for its callers?
- Where does the example stop helping with a real integration?
- How will callers debug, upgrade, or migrate an existing integration?

Follow the questions that matter for this product. Explain where developers
get stuck, what it costs them, and what change would help most. Distinguish
what you observed from what you infer and what remains untested.
