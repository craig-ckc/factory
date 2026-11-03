# Accessibility

Accessible behavior is part of the design, including compact and expressive interfaces. Apply the project's stated platform and accessibility standard, and distinguish an observed check from an assumption or a broader conformance claim.

## Build on native behavior

Prefer semantic platform controls and established accessible primitives. A visual match made from generic containers can discard names, roles, states, keyboard behavior, and focus management that users already rely on.

- Use links for navigation and buttons for actions. Keep visible labels and accessible names aligned.
- Structure headings and landmarks so the surface can be understood without its visual styling. Use actual tables when row/column relationships convey meaning.
- Keep input labels available after typing; placeholders are examples, not labels. Associate instructions, format constraints, required state, and errors with their controls.
- Give icon-only actions a specific accessible name. Hide decorative icons from the accessibility tree rather than making every symbol an announcement.
- Use the platform's established menu, dialog, tab, tree, and selection patterns when those semantics fit. See [interaction](interaction.md) for behavior decisions.

## Exercise the complete task by keyboard

Use the primary path and relevant alternate/failure paths, rather than checking only the first control:

1. Can users reach every necessary action in a sensible order, operate it, and tell where focus is?
2. Do visual and keyboard order still agree after responsive reordering and disclosure?
3. Does opening an overlay put focus where the task requires, and does closing it return focus sensibly? Test Escape and dismissal without losing the user's place or entered work.
4. Do sticky headers, scroll containers, and overlays obscure the focused control or its feedback?
5. Can pointer-dependent information and actions also be obtained with keyboard and touch? Test hover-revealed actions, tooltips, charts, and drag operations.

Use a visible focus treatment that survives the supported themes and backgrounds. Do not remove the browser indicator without supplying an effective replacement.

## Make state and recovery perceivable

Announce meaningful async results, validation errors, progress, and selection changes through appropriate platform mechanisms. Keep routine updates from overwhelming assistive technology. Do not move focus on every background refresh or use an urgent announcement for ordinary success.

Show what failed and how to recover near the affected task. Preserve valid input and selection after failure where possible. Identify first-use emptiness, filtered results, lack of permission, and a failed load as different states.

Ensure the same meaning survives removal of color, animation, sound, or imagery. Important status needs text or another understandable cue; charts need access to their significant values and findings, not a color legend alone.

## Check visual access and target geometry

For web work using WCAG 2.2 AA, useful checks include:

- Ordinary text needs at least 4.5:1 contrast; qualifying large text needs at least 3:1. Large text is generally 18pt or 14pt bold. Check the actual role, background, and applicable exceptions rather than treating every heading as large. [Text contrast guidance](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html).
- Visual information needed to identify controls, their states, and meaningful graphics generally needs 3:1 contrast against adjacent colors, with defined exceptions. Decorative lines are different from a boundary needed to identify an input. [Non-text contrast guidance](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html).
- Pointer targets generally need at least 24 by 24 CSS pixels, or the criterion's permitted spacing or other exceptions. Prefer a more generous usable target where the task and platform support it. The visible mark and its hit area need not be identical. [Target-size guidance](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html).

These examples are not a complete conformance checklist. Dense interfaces can retain their useful information density while providing effective target areas, readable roles, keyboard access, and a supported zoom/reflow path.

Test text resizing and browser zoom, narrow containers, translated strings, RTL where supported, and relevant platform text settings. Content must not become clipped or unreachable. Where two-dimensional relationships require scrolling, preserve understandable row/column context and access to actions.

## Motion, media, and evidence

Respect reduced-motion preferences and avoid essential information conveyed only through movement. Provide an intelligible static state and appropriate pause or control for ongoing media. Apply [motion guidance](motion.md) without substituting a global transition hack for a considered reduced-motion experience.

Supply useful alternatives for informative media; use empty alternatives for purely decorative repetitions. Check captions, audio alternatives, or descriptions when the actual media and intended information require them.

Record what was exercised: keyboard path, focus behavior, computed contrast pairs, zoom/reflow conditions, and assistive-technology checks when performed. Automated scans and source semantics complement direct use; they do not prove the complete accessible experience. Mark untested screen-reader or platform behavior explicitly.

Practitioner source context: [design sources](sources.md).
