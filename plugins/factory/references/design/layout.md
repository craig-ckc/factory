# Layout and hierarchy

Layout should make the important relationship easy to see: what belongs together, what leads, where the user is, and what happens next. A grid or component library supplies mechanics; the task and content determine the arrangement. Set the intended scope and visual authority with [design direction](direction.md) before changing an established structure.

## Establish the spatial intent

Identify the primary task or reading path, supporting questions, navigation scope, and the hardest realistic content. Decide which element deserves the strongest emphasis and which regions should remain stable during use.

| Surface | Priorities that should shape the layout |
| --- | --- |
| Repeated work: queues, editors, operations | Stable landmarks, comparison across objects, useful information density, direct access to frequent actions. |
| Persuasive or exploratory pages | A clear argument, a focal point drawn from the subject, evidence near claims, a useful next action. |
| Reading and reference | Comfortable text measure, navigable hierarchy, orientation, and room for examples, tables, and annotations. |

These priorities can coexist. A product overview may introduce a task while its table supports sustained work; tune each region to its job.

## Diagnose before rearranging

- Blur or squint at the render. Can the primary element, secondary element, and major groups still be distinguished? If every region has the same weight, improve the hierarchy before decorating individual components.
- Trace the expected eye path. Is the next action near the information needed to choose it? Are controls visibly scoped to the content they affect?
- Check grouping. Would related items still read as a group without their card border? Use proximity and alignment before adding a container.
- Inspect repetition. Are equal cards genuinely equivalent objects, or are unrelated facts forced into the same component? Keep repetition where it supports comparison and recognition.
- Check navigation and orientation. Can users tell where they are, what the available destinations contain, and how to return? A creative composition still needs recognizable links and controls.
- Look for competing edges, arbitrary gaps, and large regions with neither content nor a compositional purpose. Equal spacing everywhere usually hides the difference between a group and a section.

## Choose structure and density deliberately

Use a table for repeated records that need column comparison; a list for scanning identities and next actions; a split view when selection and detail must stay connected; a sequence when order changes understanding. Do not choose the familiar dashboard or card grid before identifying these relationships.

For an existing product, inspect representative neighboring surfaces: row and control heights, horizontal padding, visible information, disclosure, navigation, and action placement. Preserve the useful conventions within the requested scope. Measure density by what someone can read, compare, and act on at the working viewport, rather than by a label such as “comfortable.”

For a new direction, choose the density from session length, information complexity, input method, and consequences of error. More information is useful only when grouping, contrast, and alignment keep it readable. More whitespace is useful only when it improves comprehension or emphasis.

| Weak result | Better decision |
| --- | --- |
| Every datum gets its own card, so the relationship disappears. | Group the related values and give the comparison a shared alignment or scale. |
| A new control makes an operational table's rows twice as tall. | Fit the control to the established row and target geometry, or move the less frequent detail into an appropriate disclosure. |
| A marketing page repeats the same three-column block for every claim. | Choose each section's form from its evidence: demonstration, comparison, sequence, image, or concise text. |
| A sidebar compresses the main task on a narrow screen. | Reconsider navigation and priority at that width instead of shrinking every region. |

## Tune rhythm and adaptation

- Use the existing spacing and container tokens. In a new system, establish a small repeatable spacing scale with steps fine enough for controls and generous enough for sections; do not invent a new value for every gap.
- Make within-group spacing clearly tighter than between-group spacing. Give a heading more connection to the content it introduces than to the content above it.
- Align text baselines, numeric columns, media slots, and trailing actions consistently. Correct optical alignment after inspecting the render.
- Let content reveal responsive breakpoints. Decide what reflows, reorders, collapses, scrolls, or remains pinned; a phone view is a priority decision, not just fewer columns.
- Keep DOM and focus order consistent with visual order. Maintain current selection, navigation context, and action scope when the structure adapts.
- Preserve comparison when it matters. A deliberately scrollable table with clear overflow can serve better than cards that lose column relationships. Keep key identities and actions reachable.
- Test sticky regions, overlays, safe areas, intermediate widths, and zoom. Avoid nested scrolling unless the work genuinely needs independently moving regions and their boundaries are clear.

## Verify the composition

Use actual content at representative small, typical, and large sizes. Inspect long names, expanded translations, missing media, empty results, permission differences, and RTL where supported. Confirm that the primary task and reading order survive narrow and wide containers, not just the chosen screenshot width.

Record the structural decision and the rendered evidence supporting it. A page with correct spacing tokens can still have weak hierarchy; a responsive screenshot alone cannot prove keyboard order or discoverability.

Practitioner source context: [design sources](sources.md).
