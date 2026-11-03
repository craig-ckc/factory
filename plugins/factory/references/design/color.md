# Color

Color should establish the product's character and explain relationships, priority, state, and action. Decide what each use means before choosing its hue. Neither a neutral screen nor a colorful one is inherently considered.

## Establish the palette's jobs

Inspect the actual product tokens, themes, assets, and state treatments. Distinguish primitive colors from semantic roles: main and supporting text, page and raised surfaces, borders, interactive controls, selection, focus, danger, warning, success, and data series.

For an extension, reuse the existing role rather than finding a visually similar raw color. For a new or replacement direction, choose the palette from product context, real materials or assets, intended environment, and the requested character. A category does not automatically imply a dark theme, a pale background, or a particular accent.

State the role and relative emphasis of each color. If a hue marks the primary action, decide how it differs from selected navigation and critical status. If several series need colors, keep their identities stable across the experience.

## Diagnose what the colors are doing

- Where does the eye land first? A saturated decorative region should not outrank the information or action that matters.
- Can the user distinguish interactive, selected, disabled, and unavailable states without guessing? Gray text can accidentally make an available control appear disabled.
- Are colors performing the same job across screens? A color that means warning in one place should not become decorative celebration nearby.
- Do nested surfaces remain distinguishable? Choose a coherent relationship between background tone, borders, and elevation rather than applying all three to every panel.
- Is the palette specific to the direction, or an unexamined default? Diagnose the fit; do not blacklist a legitimate brand color because it is common elsewhere.
- Does “muted” text remain readable on its actual background, including tinted surfaces, images, selected rows, and overlays?

## Apply with control

- Keep supporting chrome quiet enough for content and meaningful states to lead in repeated-work interfaces. Express brand through the chosen system rather than coloring every heading, icon, and panel.
- Let an expressive page use committed color fields when they reinforce its argument and visual direction. Do not confine every design to a neutral template with one decorative accent.
- Group related tones by role and maintain a clear lightness relationship. Adding many almost-identical grays usually creates accidental hierarchy and maintenance cost.
- Use borders, tone changes, and shadows for their structural jobs. A boundary may clarify a dense table; a shadow may clarify a floating menu. Their usefulness depends on the surface and state.
- Treat gradients, texture, transparency, and image treatments as authored materials with a purpose. Check legibility, continuity, and rendering cost; they are neither automatic polish nor universal defects.
- Apply opacity with awareness of the composite background. A token's source color is not its final contrast after transparency and blending.
- Pair state color with a visible label, shape, symbol, position, or other meaningful cue. Do not communicate danger, success, or a chart series through hue alone.

## Theme and state coverage

Map semantic roles per supported theme rather than inverting a palette mechanically. Inspect text, surfaces, native controls, icons, focus indicators, selection, disabled controls, hover, active, loading, and validation states.

For a dark theme, verify that raised surfaces and subtle boundaries remain visible without washing out the page. For a light theme, verify subdued text and tinted states against the surface on which they actually appear. Use the platform's color-scheme mechanism when applicable so browser-controlled surfaces fit the supported theme.

In data displays, color should mean the same thing as the metric: an increase in error rate is adverse even though it is “up.” Preserve neutral treatment when a change has no established good or bad interpretation. See [data visualization](data-visualization.md).

| Symptom | Better decision |
| --- | --- |
| Every card has its own unrelated accent. | Use color to identify real categories or states; use structure and type for the remaining hierarchy. |
| Supporting text disappears on a colored alert. | Define an appropriate foreground for that surface and measure its rendered contrast. |
| The same object changes hue across charts. | Give the object a stable series role across the relevant views. |
| Selection, focus, and error all use the same outline. | Make their meanings distinguishable in combination, including keyboard and non-color cues. |

## Verify

Measure relevant foreground/background pairs using computed rendered colors, and inspect visual contrast where imagery or blending makes calculation insufficient. Use the criteria and evidence requirements in [accessibility](accessibility.md). Do not report a ratio or accessibility pass that was not measured.

Inspect the whole composition, supported themes, and actual states. A passing contrast check does not establish a coherent palette or sensible emphasis.

Practitioner source context: [design sources](sources.md).
