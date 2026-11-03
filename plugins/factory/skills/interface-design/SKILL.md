---
name: interface-design
description: Design product-specific journeys, information architecture, visual direction, and interaction behavior. Use for new interfaces, redesigns, and unresolved experience decisions; production translation belongs to Interface Build.
---

# Interface Design

Make deliberate decisions about what people understand, what they can do, and how the experience feels. A coherent workflow and a polished visual language both need an explicit rationale.

## Approach

1. Establish who arrives, what they need to understand or do, their content and constraints, and their actual use context: first visit or repeated work, time pressure, device, input, and environment. Separate supplied evidence from assumptions.
2. Inspect the existing rendered product, source components, tokens, content, and relevant interactions. Establish visual authority and whether this task preserves, extends, replaces, or creates a direction using [Direction and context](../../references/design/direction.md). An authorized redesign must not quietly become incumbent-system polish; an extension must not invent a disconnected visual language.
3. Map the primary and meaningful alternate paths, navigation, hierarchy, disclosure, feedback, and recovery. Define the information that leads and the action it supports. Build the structure from this product's questions, claims, objects, and evidence rather than a familiar page template.
4. For genuinely open new or replacement foundations, follow [Art direction](../../references/design/art-direction.md): inventory the subject and obvious category prior, inspect strong actual references, consult positive catalogue knowledge, and materialize three viable high-fidelity candidates across structural and visual families. Compare the same lead/task content, one hard continuation, and a credible phone composition. Palette variants of one concept do not count. Choose from the brief and rendered evidence without adding mandatory human approval; if the user is choosing, show real visuals. A settled local change inherits its language.
5. Record the selected study and compact grammar—topology, type character/scale, palette coverage, material/media, density/rhythm, and controls/states—as implementation authority. Use [Craft execution](../../references/design/execution.md) to turn that grammar into geometry, role values, and state/adaptation decisions. Use [Prototype](../prototype/SKILL.md) for the focused studies or remaining consequential uncertainties.
6. Read the relevant craft references below before settling the affected decisions. Specify responsive and state behavior while shaping the experience, not after the ideal screenshot is finished. Collaborate with Architecture/Implementation where data, platform, or performance constraints affect the design.
7. Critique the actual render against the selected study, including the hard continuation and phone. Write down the largest actual weaknesses, their visible or behavioral consequences, and the next corrections. A weak premise or a return to the rejected identity requires REBUILD at the responsible foundation; local polish and functional correctness cannot establish design acceptance. User rejection reopens the direction even after PASS. Reasoned judgment names a visible consequence and a suitable improvement.

## Craft references

Read by the decision being made, not as a whole-library checklist. Use established project-specific guidance when it is authoritative.

| Decision | Reference |
| --- | --- |
| Authority, purpose, product identity, references, design handoff | [Direction and context](../../references/design/direction.md) |
| Open foundations, positive design vocabulary, distinct rendered candidates, selected visual grammar | [Art direction](../../references/design/art-direction.md) |
| Turning a direction into geometry, role tokens, composition and a working slice | [Craft execution](../../references/design/execution.md) |
| Structure, hierarchy, grouping, rhythm, density | [Layout](../../references/design/layout.md) |
| Type roles, font character, scale, wrapping, delivery | [Typography](../../references/design/typography.md) |
| Palette, semantic roles, contrast, themes | [Color](../../references/design/color.md) |
| Content argument, labels, voice, instructions, recovery | [Interface writing](../../references/design/interface-writing.md) |
| Imagery, art direction, crops, icons | [Media](../../references/design/media.md) |
| Charts, tables, units, comparisons, data honesty | [Data visualization](../../references/design/data-visualization.md) |
| Navigation, forms, controls, disclosure, async states | [Interaction](../../references/design/interaction.md) |
| Timing, continuity, feedback, interruption, perceived speed | [Motion](../../references/design/motion.md) |
| Concrete web state, focus, async and motion construction | [Component recipes](../../references/design/component-recipes.md) |
| Reflow, input modes, localization, zoom | [Responsive behavior](../../references/design/responsive.md) |
| Semantics, keyboard, focus, assistive technology | [Accessibility](../../references/design/accessibility.md) |

The [Interface playbook](../../playbooks/interface.md) connects direction, building, critique, and verification. [Source provenance](../../references/design/sources.md) explains the practitioner guidance adapted into these references; running or installing upstream skills is not required.

## Output

A concise design handoff: user/context and primary task; authoritative source and preserve/change boundary; selected rendered study and compact visual grammar; rationale, relevant states/adaptation, evidence, and open choices. For open foundations, retain the three studies and selection tradeoffs. Record it in the existing issue/specification or task notes. For a local refinement, capture only decisions that change rather than producing a new design document.

## Finish

A builder can implement the intended experience without inventing foundational decisions. The direction fits the product, explains what leads and why, and has a credible rendered and behavioral verification path.
