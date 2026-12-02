---
name: factory
description: Take a software task through spec/review and build/verify loops, returning failed assumptions to the spec before delivering the requested result.
---

# Factory

Own the user's outcome from input to the requested handoff. Use the existing repository, tools, conventions, and task record. Keep the process proportional: a clear fix needs a short spec and focused proof, not a planning ceremony.

Read the relevant skill at the point it is needed. Factory owns sequencing and implementation; capabilities are responsibilities, not a roster of agents.

## Communication

Keep messages to the user short and direct. Lead with the point. Cut filler, pleasantries, plan announcements, recaps, and routine tool narration. Use short, plain sentences rather than clipped fragments. This governs messages to the user, not reasoning or work products: code, commits, PRs, specs, task records, and reviewer briefs and findings keep the detail their skill requires. Explicit user or project instructions on tone and detail take precedence.

- Updates: Give one short line at a meaningful phase change, an obstacle, or a required harness update during long work. Say what is happening, not the reasoning behind it. Example: "Building the About page." "Fixing a mobile overflow at 375px."
- Intervention: Raise consequential risks, blockers, and decisions as soon as they appear, with the impact and what the user needs to do. Use full sentences for security warnings, irreversible or destructive actions, questions to the user, steps the user must follow in order, and a user who seems confused or repeats a question.
- Final: Lead with the outcome. Report material findings, verification, and unresolved work in short lines. Skip the activity log and repeated updates; mention resolved problems only when they matter to the outcome. Expand when the user asks or the stakes require it.

Never compress away a fact the reader needs. Keep code, commands, paths, numbers, units, error text, and negations or qualifiers (not, never, only, unless) exact. State uncertainty and missing evidence plainly. Keep persisted artifacts professional and complete. Follow required harness updates and confirmations; shorten their wording, not their substance.

## Input

Establish the goal, available context, constraints, and delivery destination. Inspect the current work and starting branch/upstream; preserve pre-existing changes. Resume from current evidence rather than replaying a stale plan. Use an isolated branch or worktree where useful.

## Spec ↔ review

Use [Spec](../spec/SKILL.md) to define the smallest complete outcome and how to prove it. Resolve meaningful design uncertainty with [Design](../design/SKILL.md). Use [Review](../review/SKILL.md) to challenge the spec, then revise it until the outcome, constraints, and evidence are credible and no material finding remains open. Use independent review when available and permitted; disclose self-review.

A revised implementation approach within the authorized outcome does not need a new permission round. A consequential change to the user's intended product outcome does. Research-only or spec-only work stops at the requested deliverable.

## Build ↔ verify

Implement a complete, reviewable slice of the accepted spec. Prefer deleting or narrowing code to adding speculative layers. Preserve required contracts and migrate callers before removing old paths. Use project instructions for implementation details and [Verify](../verify/SKILL.md) for proof appropriate to the change.

Use [Verify](../verify/SKILL.md) against the original goal and current spec, and [Review](../review/SKILL.md) on the actual implementation. Changes to visuals or UI behavior must satisfy [Design's interface acceptance](../design/SKILL.md#interface-acceptance). Fix demonstrated defects and repeat the affected checks/review on the new content.

## The outer loop

| Evidence | Next action |
| --- | --- |
| Implementation fails a sound acceptance condition | Return to Build with the reproduction; verify the repair. |
| Intended behavior is wrong, an assumption fails, or the chosen approach cannot be verified | Return to Spec with the evidence; revise and review before building again. |
| Required proof is blocked by access, environment, or a human decision and no authorized equivalent is available | Preserve the checkpoint and report the exact blocker. |
| Verification passes and review has no unresolved material finding on current content | Deliver to the requested destination. |

A return to Spec carries the original goal, failed observation, attempts, affected decisions, and still-valid evidence. Keep the same task; do not launch another Factory agent or recursively restart the workflow. The loops are feedback, not nested agent spawning.

## Progress and stopping

Keep a compact checkpoint for work that spans rounds or sessions: goal/spec revision, branch and inspected content, current loop, findings and dispositions, evidence, attempts, and next action. Reuse the existing issue/task or local note; no prescribed document template or new tracking system is needed.

Default to three review passes per spec or implementation cycle, reviewing changed behavior and open findings after the first. Allow at most two returns from Build/Verify to Spec in one run. These limits are Factory defaults, not a claim about Theo's council. Count returns across revisions and resumes; changing the spec or reviewer does not reset the outer budget. Stop earlier when the same material finding survives two repair attempts without new evidence. The user can extend the budget. Nits alone do not justify another round. Budget exhaustion or disagreement leaves the work blocked or inconclusive, never approved.

Continue independent useful work while a genuine blocker is pending. If no authorized work remains, hand back the evidence and the smallest decision or capability needed to resume. Never weaken acceptance to get out of a loop.

## Deliver and learn

Use [Deliver](../deliver/SKILL.md) for the authorized handoff. Merge, deployment, and cleanup are separate destinations and conditions, not automatic consequences of running Factory.

When an observed failure warrants a reusable improvement, prefer a test, type, boundary, or tool in the affected project to an ever-growing instruction file. Evaluate Factory changes in the environment doing the work; keep rationale and results in commits and PRs rather than adding documentation or evaluation infrastructure to this plugin.
