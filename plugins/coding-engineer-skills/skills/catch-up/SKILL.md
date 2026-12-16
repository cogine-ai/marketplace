---
name: catch-up
description: Use when the user says 'catch up' or 'catch me up' to resume an old task or check whether it still matters.
---

# Catch Up

Read the thread to recover the original goal, decisions, and outstanding work.
A catch-up request calls for a status check and recommendation. Carry out
follow-up actions only within the user's existing authorization. Report any
remaining actions as next steps. Never merge or close a teammate's PR.

## Check whether the work is still needed

Fetch the latest base and check the live PR, linked issues, CI, and reviews
when available. Compare the original problem with the current default branch.
Look for a merged fix, a replacement design, or a teammate's more advanced PR.
If evidence is missing, say what you could verify.

Choose **DROP** only when the evidence clearly shows the work is obsolete or
complete. Choose **CONTINUE** if it still matters or the decision is close.

## DROP

Explain what superseded the work and link to the evidence.

- When authorized, close this task's open PRs and obsolete issues with a
  brief reason. Leave shared issues open for a teammate's pending fix.
- With explicit permission, post a handoff on the teammate's PR linking to
  the closed PR. Use `coding-engineer-skills:leaving-pr-comments` for comments.
- For authorized cleanup, identify resources by their recorded task ID,
  verified PID and command, or exact branch or database name. Preserve user
  edits and any shared resources or resources of uncertain ownership.
  Report anything left over.
- In T3 Code, stop the task's watcher when handing off. Settle the thread only
  when authorized and all requested actions succeeded.

## CONTINUE

Check for changed APIs, ownership, invariants, or deleted paths. If the
implementation no longer fits, describe the smallest viable rewrite before
pushing. When authorized to update a PR, use
`coding-engineer-skills:modernize` to rebase, compare the commit series,
run focused checks, and push with a lease on the original head. Without a PR,
only rebase a clean local branch when authorized. Preserve unrelated edits.

## Report

Give a summary the user can scan in 15 seconds in their language.

- State the recommendation and why the original problem matters or is resolved.
- Link the PR or issue and summarize current work, CI, and review status.
- List up to three remaining tasks or blockers and one concrete next step,
  if any. Distinguish completed actions from recommendations.
