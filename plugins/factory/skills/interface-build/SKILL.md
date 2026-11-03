---
name: interface-build
description: Build production interfaces from approved designs or a resolved design direction, preserving the intended visual language and behavior. Use for design-to-code, new surfaces, redesigns, and interface changes.
---

# Interface Build

Implement the intended design within the real product.

## Approach

1. Read the original design source or selected study and compact [visual grammar](../../references/design/art-direction.md#5-choose-on-evidence-and-freeze-a-compact-grammar), alongside the actual components, tokens, content, and behavior. For Figma work, follow the available Figma integration skills and tools; if access is unavailable, identify the missing source rather than inventing values. When foundational decisions are unresolved, use [Interface Design](../interface-design/SKILL.md) before filling gaps with defaults; new or replacement open foundations need its three rendered candidates.
2. Treat source design values as exact when available; label screenshot-derived dimensions as estimates.
3. Respect the preserve/extend/redesign boundary. Reuse matching components and tokens in an extension; build the chosen replacement language in an authorized redesign while retaining required product behavior. Existing code is evidence, not a veto on a requested new direction. Propose a new token/variant when justified; never silently distort a visible design.
4. Capture the existing affected experience when one exists. Use [Craft execution](../../references/design/execution.md) to construct the chosen language and [component recipes](../../references/design/component-recipes.md) for relevant web behavior. Derive role values from the selected grammar; the reference examples are not a universal skin. Build the primary task and hard continuation with realistic content first; compare wide and phone renders side by side with the selected study before propagating the pattern. Preserve topology, type character/scale, palette coverage, media/material, density, and control/state hierarchy. Then finish the requested surfaces and their responsive/interaction states.
5. Wire actual data paths where available; explicitly identify mocked or unwired behavior.
6. Use the relevant [craft references](../interface-design/SKILL.md#craft-references) as implementation guidance, including actual font loading, meaningful content/data, media treatment, focus, asynchronous state, and motion behavior. Fit and consistency apply across the full path, not just the hero or default state.
7. Run the UI at relevant widths, input modes, content extremes, and states. Compare the actual result to its authoritative reference or direction side by side. Exercise controls and transitions, including rapid reuse or interruption where meaningful. When exact visual parity is required, keep an immutable reference and use rendered image differences; ordinary design work does not require zero pixel difference.
8. Resolve the highest-impact mismatch first: task/structure, concept/topology, composition/hierarchy, system/cohesion, then component detail. A weak premise or wholesale mismatch is REBUILD: return to the responsible foundation instead of accumulating local polish fixes. User rejection reopens acceptance even after builder PASS. Inspect and re-review the corrected result. Resolve conflicts between authoritative visuals and accessibility/technical constraints explicitly rather than hiding deviations.

Follow the [Interface playbook](../../playbooks/interface.md) when composing this work with design and review. Keep the existing framework, data contracts, and component boundaries unless the task requires changing them.

## Output

Production UI, visual comparison evidence, and a concise list of deviations or unresolved design decisions.

## Finish

The interface matches the intended design, fits the existing product, and satisfies the [Factory visual and interface acceptance gate](../factory/SKILL.md#visual-and-interface-acceptance) for the affected experience.
