---
name: engineering-principles
description: >-
  Apply pstack engineering principles to failed fixes, retries, concurrent writes, design decisions, or verification. Match the situation, a principle-* ID, or a named principle.
  Laziness Protocol (最小改动), Foundational Thinking (先定数据结构), Redesign From First Principles (从第一性原理重新设计),
  Attack the Premise (质疑前提), Subtract Before You Add (先减后加), Minimize Reader Load (降低阅读负担),
  Outcome-Oriented Execution (围绕最终结果执行), Experience First (体验优先), Exhaust the Design Space (探索设计空间),
  Build the Lever (构建可复用工具), Model the Domain (领域建模), Boundary Discipline (在边界校验),
  Type System Discipline (用类型表达约束), Make Operations Idempotent (让操作幂等), Migrate Callers Then Delete Legacy APIs (迁移调用方后删除旧接口),
  Separate Before Serializing Shared State (先拆分再串行化共享状态), Prove It Works (验证真实结果), Fix Root Causes (修复根因),
  Sequence work into verifiable units (拆成可验证的小步), Test Behavior, Not Implementation (测试可观察行为), Explain the Number (解释测量数字),
  Guard the Context Window (保护上下文窗口), Never Block on the Human (可逆决定自主推进), Encode Lessons in Structure (把经验固化为结构).
---

# Engineering principles

At the start of a task using this skill, scan the index below. Open the full linked rule for each principle that applies to the decision in front of you. Revisit the index when the situation changes.

When the user names a principle, go directly to its rule. Match the English title, the Chinese name or a natural equivalent, or the upstream ID such as `principle-prove-it-works`. A leading slash and differences in case or punctuation are fine. If the user only names the rule, explain it in the context of the current task. Someone asking for the whole catalog can use the index.

Apply the rule within the task’s existing scope and permissions. In your reply, name each principle that changed a decision and say what you did differently. Cite a rule only after reading it in this session. If a named rule’s preconditions do not hold, explain which condition is missing.

For example, “又超时了，两次延长等待都没用” points to **Attack the Premise**. Check whether the awaited event ever occurs before proposing another timeout. “用验证真实结果看一下导入” calls for **Prove It Works**. Drive the import and read the records it wrote.

## Core

| Principle | 中文名 | When to use it |
| --- | --- | --- |
| [Laziness Protocol](references/principle-laziness-protocol.md) | 最小改动 | A fix is accumulating wrappers, flags, or repeated decisions. |
| [Foundational Thinking](references/principle-foundational-thinking.md) | 先定数据结构 | A new feature needs core types, access patterns, or a choice about who owns shared state. |
| [Redesign From First Principles](references/principle-redesign-from-first-principles.md) | 从第一性原理重新设计 | A new requirement strains the existing design. Sketch how it would fit if it had existed from day one. |
| [Attack the Premise](references/principle-attack-the-premise.md) | 质疑前提 | Two fixes that assume the same thing failed the same check. Test that assumption before a third fix. |
| [Subtract Before You Add](references/principle-subtract-before-you-add.md) | 先减后加 | You are about to add a layer or rewrite a component that already has obsolete parts. |
| [Minimize Reader Load](references/principle-minimize-reader-load.md) | 降低阅读负担 | A reader must follow forwarding layers or track hidden changes to answer where a value came from. |
| [Outcome-Oriented Execution](references/principle-outcome-oriented-execution.md) | 围绕最终结果执行 | A planned, staged migration needs explicit points to verify the target behavior. |
| [Experience First](references/principle-experience-first.md) | 体验优先 | Implementation convenience competes with the experience of a user, caller, or maintainer. |
| [Exhaust the Design Space](references/principle-exhaust-the-design-space.md) | 探索设计空间 | A novel decision depends on feel or has several plausible designs. Compare working alternatives. |
| [Build the Lever](references/principle-build-the-lever.md) | 构建可复用工具 | A nontrivial edit or check can be carried out by a small, rerunnable tool. |

## Architecture

| Principle | 中文名 | When to use it |
| --- | --- | --- |
| [Model the Domain](references/principle-model-the-domain.md) | 领域建模 | Scattered conditionals or synchronized flags encode the same domain rule. |
| [Boundary Discipline](references/principle-boundary-discipline.md) | 在边界校验 | Decide where to parse an external value, validate it, or handle its errors. |
| [Type System Discipline](references/principle-type-system-discipline.md) | 用类型表达约束 | The type checker accepts impossible states, mismatched IDs, or unhandled variants. |
| [Make Operations Idempotent](references/principle-make-operations-idempotent.md) | 让操作幂等 | Retries, restarts, or partial writes can duplicate an effect or leave work half done. |
| [Migrate Callers Then Delete Legacy APIs](references/principle-migrate-callers-then-delete-legacy-apis.md) | 迁移调用方后删除旧接口 | Replacing an internal API allows its callers to migrate together. Check for external compatibility obligations. |
| [Separate Before Serializing Shared State](references/principle-separate-before-serializing-shared-state.md) | 先拆分再串行化共享状态 | Concurrent writers target the same key, file, or branch. Check whether each can own its own state. |

## Verification

| Principle | 中文名 | When to use it |
| --- | --- | --- |
| [Prove It Works](references/principle-prove-it-works.md) | 验证真实结果 | A success claim rests on a green build, cached output, or another agent’s report. Check the real result. |
| [Fix Root Causes](references/principle-fix-root-causes.md) | 修复根因 | A proposed guard or retry hides a symptom. Locate the first faulty decision. |
| [Sequence work into verifiable units](references/principle-sequence-verifiable-units.md) | 拆成可验证的小步 | A sweep, migration, or series of commits needs an observable check after each unit. |
| [Test Behavior, Not Implementation](references/principle-test-behavior-not-implementation.md) | 测试可观察行为 | A test survives broken behavior or fails after an internal refactor that preserves behavior. |
| [Explain the Number](references/principle-explain-the-number.md) | 解释测量数字 | A measured speedup, regression, or eval score will influence a decision. Check noise, completed work, and the limiting factor. |

## Delegation

| Principle | 中文名 | When to use it |
| --- | --- | --- |
| [Guard the Context Window](references/principle-guard-the-context-window.md) | 保护上下文窗口 | Large traces, repeated reads, or verbose worker outputs crowd out the facts needed for a decision. |
| [Never Block on the Human](references/principle-never-block-on-the-human.md) | 可逆决定自主推进 | Work is waiting for approval of a reversible choice already within scope. |

## Meta

| Principle | 中文名 | When to use it |
| --- | --- | --- |
| [Encode Lessons in Structure](references/principle-encode-lessons-in-structure.md) | 把经验固化为结构 | The same instruction or correction keeps recurring. Look for a check, type, or tool that can enforce it. |
