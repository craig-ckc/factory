---
name: interface-build
description: Build production interfaces from approved designs or a resolved design direction, preserving the intended visual language and behavior. Use for design-to-code, new surfaces, redesigns, and interface changes.
---

# Interface Build

Implement the intended design within the real product.

## Approach

1. Read the original design source or resolved [design direction](../../references/design/direction.md), alongside the actual components, tokens, content, and behavior. For Figma work, follow the available Figma integration skills and tools; if access is unavailable, identify the missing source rather than inventing values. When foundational decisions are unresolved, use [Interface Design](../interface-design/SKILL.md) before filling gaps with defaults.
2. Treat source design values as exact when available; label screenshot-derived dimensions as estimates.
3. Respect the preserve/extend/redesign boundary. Reuse matching components and tokens in an extension; build the chosen replacement language in an authorized redesign while retaining required product behavior. Existing code is evidence, not a veto on a requested new direction. Propose a new token/variant when justified; never silently distort a visible design.
4. Capture the existing affected experience when one exists. Use [Craft execution](../../references/design/execution.md) for unresolved construction choices and [component recipes](../../references/design/component-recipes.md) for the relevant web behavior. Build the composition and primary task with realistic content first; compare a representative wide and narrow rendered slice early, before propagating a weak pattern. Write down the visible weaknesses and correct the consequential ones. Then finish the requested surfaces and their responsive/interaction states. Don't redesign adjacent screens or add decorative systems to compensate for unresolved hierarchy.
5. Wire actual data paths where available; explicitly identify mocked or unwired behavior.
6. Use the relevant [craft references](../interface-design/SKILL.md#craft-references) as implementation guidance, including actual font loading, meaningful content/data, media treatment, focus, asynchronous state, and motion behavior. Fit and consistency apply across the full path, not just the hero or default state.
7. Run the UI at relevant widths, input modes, content extremes, and states. Compare the actual result to its authoritative reference or direction side by side. Exercise controls and transitions, including rapid reuse or interruption where meaningful. When exact visual parity is required, keep an immutable reference and use rendered image differences; ordinary design work does not require zero pixel difference.
8. Resolve the highest-impact mismatch first: task/structure, composition/hierarchy, system/cohesion, then component detail. Inspect the result after corrections. Escalate conflicts between approved visuals and accessibility/technical constraints rather than hiding deviations.

Follow the [Interface playbook](../../playbooks/interface.md) when composing this work with design and review. Keep the existing framework, data contracts, and component boundaries unless the task requires changing them.

## Output

Production UI, visual comparison evidence, and a concise list of deviations or unresolved design decisions.

## Finish

The interface matches the intended design, fits the existing product, and satisfies the [Factory visual and interface acceptance gate](../factory/SKILL.md#visual-and-interface-acceptance) for the affected experience.
