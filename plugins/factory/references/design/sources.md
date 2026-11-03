# Practitioner sources and adaptation

Factory's design references integrate and adapt practitioner guidance from the projects below. These are rewritten, reorganized resources for Factory's product/design/build/review workflow, not unmodified upstream skills. They require no upstream scripts, installers, hooks, agents, remote services, or runtime dependencies.

The pinned revisions make the adaptation reviewable. Industry adoption motivates studying these sources; it does not by itself establish that every rule improves every product. Factory evaluates actual outputs and retains contextual exceptions.

| Source and pinned revision | Material informing Factory | License |
| --- | --- | --- |
| [Emil Kowalski — skills, f1090bec277140d02ed202440185ad9d02ac1490](https://github.com/emilkowalski/skills/tree/f1090bec277140d02ed202440185ad9d02ac1490) | `emil-design-eng`: animation purpose/frequency, perceived responsiveness, component detail, origins, tooltip behavior, gestures, interruption, and inspection; `review-animations/STANDARDS.md`: temporal diagnosis | [MIT, copyright 2026 Emil Kowalski](../../third-party/emil-LICENSE.txt) |
| [Paul Bakaus — Impeccable, 9fadc41729c38fd47d7ae622b501558653f9d2e9](https://github.com/pbakaus/impeccable/tree/9fadc41729c38fd47d7ae622b501558653f9d2e9) | `skill/reference/layout.md`, `typeset.md`, `polish.md`, `clarify.md`, `critique.md`, `animate.md`, `harden.md`, `adapt.md`, `onboard.md`: diagnostic craft, use-context priorities, content, whole-path interaction, responsive behavior, and separate design/mechanical assessment | [Apache License 2.0](../../third-party/impeccable-LICENSE.txt); [retained upstream notices](../../third-party/impeccable-NOTICE.md) |
| [Leonxlnx — Taste Skill, 12af471f627f866411b4bd785b19646d3672784c](https://github.com/Leonxlnx/taste-skill/tree/12af471f627f866411b4bd785b19646d3672784c) | `skills/taste-skill/SKILL.md` and references `copy.md`, `app-screens.md`, `imagery.md`, `type.md`, `colour.md`, `layout.md`: subject-specific direction, claims/evidence and data/jobs determining structure, honest assets and data, typography/composition, and rendered critique | [MIT, copyright 2026 Leonxlnx](../../third-party/taste-LICENSE.txt) |

## Where the ideas are used

- [Direction](direction.md) connects context, design authority, appropriate references, product-specific composition, and a concrete handoff. It distinguishes refinement, extension, authorized redesign, and new surfaces.
- [Art direction](art-direction.md) adapts Impeccable's category-prior challenge, contrasting visual worlds, purpose-specific high-fidelity studies, selected system grammar, and foundation rebuild. The actual production visual cards referenced by Impeccable's runtime are not present in this package; none are fabricated from its test fixtures.
- The [candidate catalogue](catalog/README.md) adapts Taste's pinned `library/directions.json`, `type.json`, `palettes.json`, `heroes.json`, `sections.json`, `sites.json`, and `app.json`. It retains positive design vocabulary and concrete candidate grammar, with normalization and source hashes recorded in its [manifest](catalog/manifest.json). The [lookup helper](../../scripts/design_catalog.py) retrieves bounded typed records without fetching, executing, downloading, or selecting a design randomly.
- [Craft execution](execution.md) adapts upstream construction sequences, contextual geometry/type recipes, and the movement from actual content through a realistic slice to critique and correction. Its worked examples are Factory-authored applications, not upstream example sites.
- [Layout](layout.md), [typography](typography.md), and [color](color.md) turn broad qualities into observable diagnosis and context-sensitive repairs.
- [Writing](interface-writing.md), [media](media.md), and [data visualization](data-visualization.md) make actual claims, questions, evidence, assets, and data determine the interface rather than filling a template.
- [Interaction](interaction.md), [motion](motion.md), and [responsive behavior](responsive.md) connect craft to navigation, state, control, input, continuity, recovery, and real runtime behavior.
- [Component recipes](component-recipes.md) turns relevant web state/focus/async/motion mechanics into concrete construction examples. They are adapted integration examples with scoped checks, not guarantees for every runtime or a substitute for established components.
- [Accessibility](accessibility.md) retains direct links to primary W3C guidance for the specific criteria it discusses. Factory does not claim these references constitute a complete accessibility standard or conformance audit.

## Adaptation choices

Factory retains useful concrete defaults and examples with their conditions. It does not import blanket font/color/container bans, required image or animation counts, mandatory novelty, random direction selection, a universal scale-on-press effect, or a universal prohibition on keyboard-triggered animation. Existing design authority and explicit user intent remain meaningful.

Catalogue descriptions and numbers describe particular candidate systems or historical source observations. They are not global Factory rules. Provider HTML is normalized into discovery metadata; reported gallery scores remain source observations, not acceptance grades. Linked sites and font providers require actual inspection and rights/availability checks when used. Six upstream direction-to-site identifiers have no corresponding site record in the pinned data and are declared unresolved rather than supplied with invented references.

Sources sometimes disagree about motion properties, type treatment, layout, and restraint. Factory resolves these through task context, platform, source fidelity, accessibility, and observed rendering/behavior. Property names or library choices alone do not prove performance. Numerical aesthetic scores and clean pattern scans are not evidence of good design by themselves.

The package-local license files preserve upstream terms for adapted material, including the catalogue's MIT-licensed text/data. The upstream Impeccable notice is retained for completeness; Factory has not imported its native-platform reference files or their third-party content. No linked website image, font binary, example website, upstream runtime script, installer, or engine binary is redistributed by this adaptation.
