# Responsive behavior and input

Adapt the task and information relationships to available space and input. A narrow desktop window, a touch tablet, browser zoom, and a phone with its keyboard open expose different constraints; viewport width alone does not identify the user or their input.

## Decide what survives each transformation

Identify primary actions, information needed for comparison, current context, and recoverable secondary detail. Observe where content stops working, then choose a breakpoint or container behavior. Do not start from a fixed list of devices.

| Relationship | Adaptation to consider | Failure to avoid |
| --- | --- | --- |
| Reading plus navigation | Reflow the column; provide discoverable contents/location and a clear way back | Hiding all wayfinding behind an unlabeled icon |
| Dense comparison table | Retain important columns, deliberate column disclosure, or a labeled scroll region with useful row identity | Automatically replacing rows with cards that make comparison impractical |
| Master/detail work | Split regions when space permits; preserve selection, back behavior, and context when stacked | Opening details with no route back to the same list position |
| Form and help | Keep labels, errors, and needed constraints beside the field; reflow supporting help | Moving recovery instructions away from the failed field |
| Chart plus explanation | Retain the question, units, important labels, and accessible values; simplify marks if needed | Shrinking the whole chart until labels are unreadable |
| Toolbar and batch action | Keep scope and primary action apparent; group secondary actions in a named overflow | Hiding the task's main action at the narrow width |

These are choices, not universal recipes. Keep DOM order, reading order, focus order, and visual order coherent after rearrangement. An accessible linear order is part of the composition.

## Pointer, touch, keyboard, and focus

- Make important actions discoverable without hover. A row action that appears on hover also needs keyboard focus and touch access; essential information cannot live only in a tooltip.
- Use hover treatments only when supported. Prefer `(hover: hover)` and appropriate pointer conditions for optional hover effects; hybrid devices may use both touch and a fine pointer.
- Preserve adequate hit areas independently of the visible icon size. Compact desktop layout does not justify overlapping touch targets or tiny interactive marks. Use the accessibility reference for target criteria.
- Let keyboard focus remain visible when the layout scrolls or an overlay opens. Avoid sticky headers, bottom bars, or dialogs covering the focused control.
- On touch forms, use suitable input types/input modes and sensible autocomplete. Verify that the virtual keyboard does not hide the active field, error, or submit path. Avoid scroll locks that strand content.
- Respect safe-area insets when drawing edge controls. Test landscape, short viewports, and browser chrome where the supported platform makes them relevant.

## Text, locale, and content extremes

Test zoom and text resizing with real content. Inspect long names, URLs, amounts, translated labels, and error messages. Fix with reflow, useful wrapping, or deliberate disclosure rather than globally shrinking text. Important truncated information needs an accessible way to reveal it.

Localization affects meaning and geometry:

- Use logical layout properties where appropriate; verify RTL reading/navigation order and which directional icons should mirror. Do not mirror photographs, logos, or non-directional symbols by reflex.
- Format dates, times, numbers, currencies, units, and plural forms for the intended locale. A date such as `03/04` is not an adequate universal label.
- Keep labels and values associated through wrapping and expansion. Avoid constructing sentences from fragments that cannot be reordered by translation.
- Preserve useful numeric alignment and magnitude visibility when separators, currency placement, or digit lengths change.

## Verify the actual layout

Use the supported extremes plus an intermediate size where the composition changes. Inspect both the initial viewport and the full affected path; check horizontal overflow, clipped content, sticky collisions, overlays, focus, and scrolling. A screenshot at two endpoints can miss the broken width between them.

Drive the primary task with relevant input methods. A browser's touch emulation helps expose layout and hover assumptions; it does not establish physical-device gesture or virtual-keyboard behavior. State what was actually exercised.

Example diagnosis: a filter bar fits at 1440px and wraps at 390px, but at 800px its action overlaps the date range. Repair the grouping or container breakpoint and recheck keyboard order; adding a smaller font only at 800px conceals the structural problem.

See [Layout](layout.md), [Interaction](interaction.md), and [Accessibility](accessibility.md). [Source provenance](sources.md) records the adapted material.
