---
name: interface-review
description: Review every change affecting visuals or UI behavior, including asset-only and motion-only changes. Independently assess the actual experience, accessibility, visual quality, and regressions, distinct from implementation Code Review.
---

# Interface Review

Judge the rendered experience against its purpose, design authority, and craft. Separate arbitrary preference from reasoned visual judgment: name the specific element, its visible or behavioral consequence, and the improvement it needs.

Apply the [Factory visual and interface acceptance gate](../factory/SKILL.md#visual-and-interface-acceptance) regardless of the selected playbook or apparent simplicity of the change. Review the full affected experience, not a closed checklist of UI properties. Asset replacements and changes over time are included even when structure and styling are unchanged.

## Approach

1. Scope the affected screens or PR diff; trace changed components to user-visible surfaces.
2. Read the original user problem, intended use context, [design direction and authority](../../references/design/direction.md), preserve/change boundary, and launch/interaction instructions for the actual revision. Inspect the render and task before the implementer's self-assessment to reduce anchoring. For open new or replacement foundations, inspect the three materially different studies, actual-reference calibration, selected study, and compact [visual grammar](../../references/design/art-direction.md). A settled extension needs no identity round. Do not penalize familiar controls for being familiar or accept a redesign that merely repaints the discarded direction.
3. First assess design and interaction on their own terms using the questions below; then combine that judgment with mechanical and functional evidence. A clean scan, correct token use, or readable text does not establish a considered composition. Use the relevant [craft references](../interface-design/SKILL.md#craft-references); these guide judgment without limiting the scope of review.
4. Classify each issue as introduced, regression, or pre-existing; avoid blocking a change on unrelated existing defects.
5. Verify the changed result with rendered evidence and appropriate functional checks. Confirm that assets load and behave correctly through the product in the relevant supported environments; a reachable URL alone does not prove that. Use interaction or time-based evidence when a still image cannot establish the result. Record reproducible findings, source paths, and actual content.
6. Prioritize issues by user impact, but resolve introduced visual and functional defects before a PASS. Lower severity determines repair order, not whether a visible defect may be dismissed as polish. Route repairs back to the implementer and review the affected result again. When the premise is weak, the replacement retains the rejected identity, or fidelity fails across major regions, give a **REBUILD** repair disposition with FAIL: name the foundational cause and return it to Design. Do not translate that failure into a long list of local polish fixes.
7. Return actionable findings to Design/Interface Build without rewriting implementation while acting as independent reviewer.

## Questions that change the verdict

Select questions appropriate to the affected experience and inspect actual content and behavior. Do not convert this into a checklist answered from source code alone.

- **Purpose and hierarchy:** Can a person identify what matters and what to do next? Do the most prominent elements answer the important question, or do decorative headings, metrics, or containers take priority?
- **Composition and rhythm:** Do grouping, alignment, type contrast, spacing, and density establish meaningful relationships? Squint at the render: do the primary element and major groups remain clear? Does a stock arrangement force unlike information into equal boxes?
- **Product fit and cohesion:** Do the visual language, controls, terminology, and motion belong together and suit this use context? Is a meaningful product identity present where appropriate? Does the extension preserve useful patterns, or has the redesign achieved its chosen replacement direction? Compare topology, type character/scale, palette coverage, media/material, density, and states to the selected study; matching mood or accent color is insufficient.
- **Content and evidence:** Are sections and visualizations justified by actual content? Are data, units, comparisons, media, claims, and action labels honest and intelligible? Inspect beyond the first viewport; a distinctive opening does not excuse generic or unfinished later sections.
- **Flow and control:** Can users navigate, act, understand status, undo or recover, and retain their work through alternate and failure paths? Are first use, no results, loading, permissions, and errors meaningfully distinguished where relevant?
- **Interaction feel:** Are controls responsive, predictable, and consistent across pointer, keyboard, and touch? Do focus, overlays, transitions, interruption, and repeated actions work through the real product? Use time-based evidence where a still cannot answer.
- **Adaptation and inclusion:** Does the task remain usable through relevant widths, zoom, localization, input methods, reduced motion, and assistive technology? Reflow should preserve priority and useful context, not merely fit boxes.

For each finding, report observation → consequence → proposed correction with evidence. Distinguish functional/accessibility defects, craft/direction mismatches, and optional exploration. Avoid unsupported scores, universal style bans, and novelty as a quality criterion. A craft defect can be material even when every control works.

## Output

Scope, design authority, coverage, what works, prioritized actionable findings with reproduction/evidence, and PASS/FAIL/INCONCLUSIVE verdict for the inspected revision and requested change. State visual/craft acceptance and functional evidence separately; neither substitutes for the other. For a failed premise or wholesale fidelity failure, include REBUILD and the responsible foundation.

## Finish

The approval applies only to the revision, interfaces, states, and supported contexts actually inspected. Missing evidence requires INCONCLUSIVE. Completion requires a PASS for the affected experience; re-review the affected result after fixes. User rejection or contradictory evidence reopens acceptance after PASS: include it in a fresh assessment, identify premise versus translation failure, and review the corrected result. A builder's self-assessment, a functional pass, or small responsiveness/focus gains cannot overrule rejection of the foundations.
