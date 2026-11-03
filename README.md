# Factory

Shared agent plugin for building and shipping software: one orchestrator skill (`factory`), sixteen capability skills across Understand, Engineer, Design, Verify, and Deliver, eight task playbooks, and shared code/design references.

Factory **2.3.0** adds a substantial design and interaction craft layer to 2.2.0's verification and delivery framework: explicit design authority and context, concrete task-routed craft references, and a connected interface workflow. The existing seventeen skill names and marketplace identity remain compatible. Original specification: [Factory V2.1](https://craigchihururu.notion.site/Factory-V2-1-3f851dc3a8b481cf918ce864bb2741ea).

The [Interface playbook](plugins/factory/playbooks/interface.md) connects design, building, inspection, critique and repair. [Art direction](plugins/factory/references/design/art-direction.md) develops genuinely different rendered foundations for open identities, then uses a selected visual grammar as implementation authority. A [source-derived catalogue](plugins/factory/references/design/catalog/README.md) supplies concrete direction, type, palette, composition and app-pattern knowledge through a bounded read-only lookup tool. [Craft references](plugins/factory/skills/interface-design/SKILL.md#craft-references) cover construction, structure, writing, media, data, interaction, motion, responsiveness and accessibility.

[Source provenance and licenses](plugins/factory/references/design/sources.md) identify adapted guidance from Emil Kowalski, Impeccable and Taste Skill. The [shortfall audit](docs/design-shortfalls.md) connects specific baseline gaps to the changes and their remaining limits. [Design demonstrations](evaluations/design/README.md) and the [full-workflow comparison](evaluations/design/workflow-v2/README.md) maintain equal-brief examples; the [change record](docs/design-craft.md) records actual outcomes and the user's rejection of superficial design gains. These samples do not establish universal quality or replace human acceptance.

Each harness reads its own manifest over the same `plugins/factory` tree:

| Harness | Marketplace | Plugin manifest |
| --- | --- | --- |
| Claude Code | `.claude-plugin/marketplace.json` | `plugins/factory/.claude-plugin/plugin.json` |
| Codex | `.agents/plugins/marketplace.json` | `plugins/factory/plugin.json` |
| Cursor | `.cursor-plugin/marketplace.json` | `plugins/factory/.cursor-plugin/plugin.json` |

The marketplace identifier remains `factory-local` for compatibility with existing installations. Its name is independent of the GitHub repository name.

## Install from this repository

Clone the repository, then register the checkout with the agents you use:

```sh
gh repo clone craig-ckc/factory ~/Developer/Projects/factory
```

Claude Code:

```sh
claude plugin marketplace add ~/Developer/Projects/factory
claude plugin install factory@factory-local --scope user
```

Codex:

```sh
codex plugin marketplace add ~/Developer/Projects/factory
codex plugin add factory@factory-local
```

For Cursor, use `.cursor-plugin/marketplace.json` as the marketplace manifest for this checkout.

The Codex marketplace uses repository-relative plugin paths, as described in the [official plugin format documentation](https://learn.chatgpt.com/docs/enterprise/plugin-management#supported-formats).

## Develop and update

Make changes under `plugins/factory`. For a plugin release, keep `version` synchronized in all three manifests:

- `plugins/factory/plugin.json`
- `plugins/factory/.claude-plugin/plugin.json`
- `plugins/factory/.cursor-plugin/plugin.json`

Use this checkout as the shared authoring location and register it as the marketplace source in each harness that should receive updates. Harness-specific cache folders are generated installations. The visual and interface acceptance gate in `plugins/factory/skills/factory/SKILL.md` applies across every playbook.

After editing the registered source, refresh the installed copy:

```sh
claude plugin marketplace update factory-local
claude plugin update factory@factory-local
codex plugin add factory@factory-local
```

## Contents

- `plugins/factory/skills/`: Factory orchestration and sixteen capability skills.
- `plugins/factory/playbooks/`: feature, bug fix, refactor, migration, investigation, performance, shipping, and composable interface workflows.
- `plugins/factory/references/`: shared code quality and interface design guidance.
- `.agents/`, `.claude-plugin/`, `.cursor-plugin/`: marketplace manifests for the supported agents.
- `plugins/factory/scripts/`: standard-library Python helpers for project verification and read-only delivery checks.
- [evaluations](evaluations/README.md): repeatable behavioral requests, rubric and comparison evidence.
- [remaining tasks](docs/remaining-tasks.md): implementation and acceptance record for the six supplied tasks.

## Verify this repository

With Python 3.10+ and Git available:

```sh
python3 scripts/check.py
python3 -m unittest discover -s tests -v
python3 plugins/factory/scripts/verification.py run . --manifest .factory/verification.json --evidence work/verification
```

Choose a fresh evidence directory for each run. The local checks match the portable CI commands; CI also runs on Linux, macOS and Windows. See [project verification](plugins/factory/references/verification.md), [safe delivery](plugins/factory/references/delivery.md), and [learning](plugins/factory/references/learning.md) when using those capabilities. Generated project skills are optional and reuse inspected project commands.
