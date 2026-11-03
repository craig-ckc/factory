# Design catalogue

This is a package-local adaptation of Taste Skill's concrete visual vocabulary, pinned to [12af471f627f866411b4bd785b19646d3672784c](https://github.com/Leonxlnx/taste-skill/tree/12af471f627f866411b4bd785b19646d3672784c/skills/taste-skill/library). It contains positive candidate grammars: organizing ideas, typography, palette roles, proportions, geometry, image treatments, content structures, phone transformations, working-product systems, and the source's recorded examples. It is reference material under Factory's [design authority](../direction.md), not an additional policy layer.

Use it with [Art direction](../art-direction.md) when foundations are genuinely open. Choose a fitting grammar and realize its commitments; do not average several candidates back into the familiar default. A settled extension should follow its authoritative product system rather than audition a new identity.

## Retrieve only the material needed

Resolve `<factory-root>` from the loaded Factory skill or reference path. Keep the shell's working directory at the user's project. The helper finds its fixed data beside itself, including from an installed plugin cache; it does not assume that the user's project contains `plugins/factory`.

```sh
python3 "<factory-root>/scripts/design_catalog.py" list directions --limit 20
python3 "<factory-root>/scripts/design_catalog.py" show directions hero-object loud-flat-poster editorial-report
python3 "<factory-root>/scripts/design_catalog.py" list types --tag condensed-heavy
python3 "<factory-root>/scripts/design_catalog.py" list palettes --tag flat-loud
python3 "<factory-root>/scripts/design_catalog.py" list heroes --tag loud-flat-poster
python3 "<factory-root>/scripts/design_catalog.py" list sections --tag loud-flat-poster --tag features
python3 "<factory-root>/scripts/design_catalog.py" show app-kinds support
python3 "<factory-root>/scripts/design_catalog.py" show app-styles framed-sheet data-terminal
python3 "<factory-root>/scripts/design_catalog.py" find app-patterns "solar battery"
python3 "<factory-root>/scripts/design_catalog.py" find sites "typographic" --limit 5
```

`list` and `find` return summaries in stable ID order: eight by default, at most 25, with `--offset` and `next_offset` for pagination. `find` requires every space-separated term to occur in record values; it is literal case-insensitive retrieval, not a semantic recommendation engine. Repeat `--tag` to require several exact structured tags. `show` returns complete data for one to three explicitly named records, preserving requested order. Output is bounded to 64 KiB; request fewer records if a full response exceeds it. Unknown kinds/IDs and invalid data fail clearly instead of guessing.

CLI JSON escapes non-ASCII characters losslessly so it also works through non-UTF-8 Windows pipes; parsed values retain the original text. There is no random dealing, score ranking, arbitrary input-path option, network access, download, CSS execution, generated configuration, or retrieval write. If Python is unavailable, read this index and the named JSON records directly; do not install an upstream runtime to obtain them.

## Record kinds

| Kind | Count | Contents and scope |
| --- | --- | --- |
| `directions` | 20 | Complete organizing ideas and visual grammar; fit/asset assumptions, typography, composition, media, pitfalls, and compatibility. Persuasive/showcase candidates; reading work may transfer the frame without replacing comprehension or navigation. |
| `types` | 44 | Display/text faces, character, weights, settings, role scales, source comparisons, and provider discovery links. No font files or executable provider markup. |
| `palettes` | 56 | Ground, surfaces, foregrounds, accent pairs, contrasting fields, and descriptions of their proportions/jobs. |
| `heroes` | 58 | Complete opening blueprints with content/asset assumptions and phone composition. For persuasive/showcase surfaces, not an automatic app header. |
| `sections` | 185 | Content-role blueprints, geometry and phone transformations, linked to compatible directions. |
| `sites` | 202 | Historical observations of source examples, URLs, and source-reported notes. Inspect the actual reference before claiming calibration. |
| `app-styles` | 7 | Working-product visual systems, type/color/density tokens, identity treatments and local pitfalls. |
| `app-shells` | 5 | Working-product shell geometry, navigation relationships and phone transformations. |
| `app-patterns` | 25 | Task/data arrangements, including 21 screen patterns and four source-authored signature patterns. |
| `app-kinds` | 13 | Source-reported product-kind/style compatibility and screen families. These are starting associations, not a category mandate. |

`--mode operate|persuade|read|experience` filters the dataset's declared scope; `any` is the default. Types, palettes and historical sites can serve any mode when their actual fit is justified. App kinds are scoped to Operate. Page blueprints are not working-product layout policy. In Read mode, expressive grammar can shape the frame while reading order, navigation and the text column remain usable.

### Compatibility and contrast

Each direction names `type_classes`, `palette_tags`, and `section_tags`. Retrieve those compatible classes/tags, then inspect a full type system and palette. Hero and section records carry `direction_ids`; `--tag <direction-id>` selects that relationship. Section roles such as `features` can be combined with the direction tag. App styles name their shell and alternatives; app kinds name styles. These links help construct a coherent system instead of choosing unrelated values one property at a time.

Directions also have a Factory-derived `factory_family` to make contrast visible:

| Family | Source direction IDs |
| --- | --- |
| `monumental-type` | `name-as-monument`, `sentence-as-layout`, `type-only-statement` |
| `poster-and-field` | `pinned-poster`, `colour-chapters`, `loud-flat-poster` |
| `image-and-place` | `place-carries-it`, `uneven-photographs`, `dark-room` |
| `object-and-material` | `page-is-the-object`, `hero-object` |
| `graphic-system` | `one-motif`, `borrowed-category` |
| `product-and-instrument` | `product-performs`, `quiet-instrument` |
| `catalogue-and-index` | `specimen-catalogue`, `contact-sheet`, `dense-tiles` |
| `editorial-and-split` | `editorial-report`, `split-stage` |

The families are a retrieval aid, not an upstream taxonomy or a quality ranking. Three records in one family do not necessarily establish three distinct foundations. Compare what their organizing structure, type character, material, hierarchy, and continuation actually do with the same content. For working interfaces, use task/platform logic for navigation and controls; visual character should support that logic rather than costume it.

## Authority and verification boundaries

Source grammar contains committed style choices and numerical recipes. They are useful because they are specific; they become an option to realize once chosen, not universal requirements for every task. User intent, authoritative design values, real content, accessibility, platform behavior and asset constraints still govern. Do not turn an upstream candidate's local pitfalls or historical house notes into global bans, mandatory geometry, image counts, animation quotas, or detector exceptions.

Site and font links are discovery pointers recorded in the pinned source, not proof that a page, font endpoint, license, or visual treatment is current. Inspect the actual selected reference. Load and inspect the intended faces/weights and verify availability and usage rights before claiming fidelity. Do not substitute a familiar font or palette silently and still claim to have realized the chosen grammar. The source's site scores are named `source_reported_score`, omitted from default summaries, and never used to rank or approve work.

Motion labels and names such as the upstream `Charts` helpers describe source examples. This package does not provide those APIs. Use the project's real components/positioning/data layer and Factory's interaction/motion guidance. No linked website imagery, fonts, example sites, executables, installer or runtime code is redistributed.

## Provenance and integrity

The data is adapted from seven source JSON files in Taste Skill under the [MIT license](../../../third-party/taste-LICENSE.txt), copyright 2026 Leonxlnx. [manifest.json](manifest.json) records the pinned original file paths and raw SHA256 values, normalized record counts, distribution-byte hashes, canonical-content hashes, changes made by this adaptation, and unresolved references. [Factory sources](../sources.md) records the broader integration.

Changes: typed envelopes and normalized field names/roles; provider CSS `<link>` markup reduced to metadata and discovery URLs; detector `allow` lists omitted; site scores, historical notes and source house patterns explicitly labeled; derived family grouping added. Source IDs, concrete positive grammar and compatibility relationships remain intact. The thirteen app-kind mappings are retained rather than invented.

Six directions refer to source site IDs for which the pinned `sites.json` has no record: `opl-gunes-atakan-peksen`, `opl-boaxt`, `opl-kontu`, `opl-bueno-fyi`, `opl-devonshire`, and `opl-statements`. These are declared source limitations and surfaced with relevant retrievals; no URLs or observations were fabricated to fill them.

```sh
python3 "<factory-root>/scripts/design_catalog.py" validate
```

Validation checks schema, IDs, canonical data integrity, counts, compatibility values, and the exact declared unresolved-reference set. Canonical hashes use parsed JSON serialized as UTF-8 with sorted keys, compact separators, and `ensure_ascii=False`, so formatting and Windows checkout line endings do not create false drift. Original raw source hashes and authored distribution hashes remain provenance; original upstream files are not needed at runtime. The package-local `.gitattributes` also keeps committed JSON on LF.
