# Interface work

Use for designing, building, extending, redesigning, or refining a user-facing experience. Compose this with the task playbook; it does not replace feature, bug-fix, migration, or delivery responsibilities. Scale effort to the affected decisions, not just the number of changed files.

## 1. Resolve the direction and behavior

Establish the task, content, use context, and [design authority](../references/design/direction.md). Inspect the actual product when one exists. Resolve whether the work preserves, extends, replaces, or creates the direction. An explicit redesign already authorizes the requested design change; preserve required product behavior and boundaries.

Use [Interface Design](../skills/interface-design/SKILL.md) for open decisions. Turn the task into a concrete construction brief: content/flow, what leads, what supports, applicable components, type/spacing/surface roles, important geometry, interaction states, and narrow-screen transformation. Choose actual values or authoritative tokens, not only adjectives. For foundational work, use [Craft execution](../references/design/execution.md) to move from evidence to composition and usable starting recipes; its examples are mechanisms, not layouts to copy. Compare alternatives through [Prototype](../skills/prototype/SKILL.md) only when they settle a meaningful choice.

Checkpoint: the builder can begin without inventing foundational decisions. Keep this in the existing task/specification; a small refinement inherits settled choices and needs only its changed decisions.

## 2. Build and inspect a realistic slice

Use [Interface Build](../skills/interface-build/SKILL.md) to build the primary task in its actual surroundings, with real content/data and the chosen fonts, media, and controls. Inspect a representative wide and narrow render before repeating its structure across the surface. Exercise the interaction that determines whether the slice works. Use [component recipes](../references/design/component-recipes.md) when implementing the relevant web state, focus, or motion lifecycle; prefer matching project primitives.

Compare source and result where fidelity applies. For an extension, compare useful information, geometry, and learned behavior with the incumbent; for a redesign, compare against the chosen replacement direction. Record the largest actual weaknesses and their consequences before listing mechanical checks. Correct a structural or task-priority failure now; local polish will not repair it.

Checkpoint: the slice demonstrates the direction and task in realistic content and contexts. Scale the slice to the change; a local correction does not need a separate prototype or approval.

## 3. Finish, challenge, repair, and re-review

Finish the affected path and relevant states, content extremes, responsive/input behavior, and accessibility. Exercise real controls, async feedback, and changes over time through [UI Inspection](../skills/ui-inspection/SKILL.md), complemented by focused [Testing](../skills/testing/SKILL.md).

Give the [Interface Review](../skills/interface-review/SKILL.md) reviewer the original brief, design authority, affected revision/surfaces, supported contexts, launch/interaction instructions, and available evidence. Have them inspect the render and task before reading the implementer's success narrative. When independent review is available and authorized, use it; otherwise disclose a separate self-review. The reviewer names concrete design/craft and behavioral weaknesses, not just whether the checklist ran.

Repair consequential findings, then have the reviewer inspect the affected result again. Concept failures return to Design; local defects return to Build. Preserve remaining failures or unavailable evidence honestly when resources or access end; do not convert a completed attempt or attractive screenshot into acceptance.

Checkpoint: the [Factory visual and interface acceptance gate](../skills/factory/SKILL.md#visual-and-interface-acceptance) and original task's other acceptance conditions pass for the actual result. Report inspected scope, evidence, deviations, and unverified contexts. A later material edit needs corresponding re-review.

Proof: the actual interface fits its intended use and design authority, communicates deliberate hierarchy and coherent craft, and supports the required user paths in the contexts inspected. Neither correct code nor an attractive isolated screenshot proves the whole result.
