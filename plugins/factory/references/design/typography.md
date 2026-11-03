# Typography

Type establishes hierarchy and voice before decoration does. Judge the actual font at its rendered size, weight, width, and background; a list of nominal sizes is not a typographic system.

## Establish roles and authority

Inspect the product's real font assets, computed styles, tokens, and representative screens. Identify the roles the work needs: display, page title, section heading, body, control, label, metadata, code, and numeric data. Preserve authoritative roles when extending the product; a new typeface or display treatment is a direction decision under [design direction](direction.md).

- Repeated-work interfaces benefit from stable role sizes, compact but readable labels, and numbers that compare easily.
- Reading surfaces need a comfortable measure and sustained paragraph rhythm.
- Persuasive or expressive surfaces can use stronger display contrast when it carries the subject's identity and leaves the offer understandable.

Choose the fewest roles and families that make those distinctions clear. An additional family should have a specific job, not merely make the page look designed.

## Diagnose the rendered type

Ask these questions using screenshots and computed values:

1. Can title, body, label, metadata, and data roles be distinguished without reading their words? Adjacent roles with nearly identical size and weight may not carry different priorities.
2. Is the strongest text the fact or action the user needs first, or an incidental greeting, percentage, or decorative slogan?
3. Does the same role remain consistent across components, screens, themes, and states?
4. Can a reader track long lines, distinguish similar characters, and read subdued text at the actual working size?
5. Are real font files and weights loaded, or is the browser silently substituting a fallback or synthesizing a weight?
6. Do realistic names, values, translations, and fallback fonts expose awkward wrapping, clipped controls, or unstable alignment?

## Set a useful scale

Use role tokens and a deliberate combination of size, weight, space, and tone. Size alone should not have to distinguish every level. Where a system exists, use its scale and change it only within the authorized design scope.

For a new web reading surface, body text around 1rem and a measure around 45–75 characters are useful starting points; tune to the face, language, width, audience, and content. Compact product data can use a different established role. Do not enlarge a dense working interface into a marketing page merely to apply a generic body-size rule.

Tune line height with measure and the font's shape. Longer prose lines generally need more leading; large display text can often sit tighter. Check accents, tall scripts, mixed weights, and inline controls before tightening. Do not use a universal leading or tracking value across every language and role.

Dark and light settings can make the same font feel different. Inspect weight, spacing, and contrast together; compensate only for an observed problem rather than automatically making all dark-mode text heavier or lighter.

## Compose the actual words

- Let headings break at meaningful phrases. `text-wrap: balance` and `text-wrap: pretty` can improve supported browsers, but do not substitute for testing real copy.
- Inspect authored line breaks at every relevant width. A desktop break that creates a dangling word on a phone needs revision or a responsive treatment.
- Resolve an overlong heading by editing with care, changing its available measure, or reconsidering hierarchy before shrinking it until it loses its role. Preserve required factual and domain meaning.
- Use paragraph spacing or indentation deliberately. Keep headings visually attached to the content they introduce.
- Prefer sentence case for ordinary controls unless the established system has a reason for another treatment. Check the legibility and translation consequences of long uppercase labels.

## Handle data, truncation, and delivery

- Align numeric columns consistently; use tabular figures where changing digits must not move the layout. Apply decimal precision and units consistently per metric.
- Use code or monospaced roles where character identity and alignment help: IDs, code, timings, or measurement. They are a functional choice, not a universal signal of technical quality.
- Make truncation intentional. Preserve identifying differences between records and offer access to essential full values through a reachable detail, expansion, or equivalent accessible mechanism. A hover-only title is insufficient for touch and keyboard users.
- Load the actual families, styles, and weights used. Reserve stable layout, inspect fallback metrics, and avoid unnecessary font payloads. Verify font loading in the production output.
- Preserve zoom, text resizing, language direction, and platform text settings. Controls must grow or reflow when text does.

| Symptom | Repair to investigate |
| --- | --- |
| A large title and similarly large section headings flatten the screen. | Give the roles a clearer contrast in weight, scale, or surrounding space. |
| Amounts jitter while a table refreshes. | Use tabular figures and consistent precision; keep their column and alignment stable. |
| Every label is pale, small, and tightly tracked. | Restore readable contrast and spacing; subordinate only information that is actually secondary. |
| The chosen face looks correct locally but changes on deployment. | Verify loaded files and weight mappings rather than adding compensating margins. |

## Verify

Inspect the final font after loading, representative widths, zoom, missing weights, long and localized text, and the supported themes. Record remaining fallback or language limitations. Judge hierarchy in the complete surface, not in an isolated font specimen.

Practitioner source context: [design sources](sources.md).
