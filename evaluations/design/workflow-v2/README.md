# Workflow v2 design experiment

Four dependency-free synthetic tasks compare no Factory with one frozen candidate workflow. Two cases repeat the original prompts and fixture bytes for developmental continuity; two were independently authored and frozen before the candidate was supplied. This is a small demonstration, not customer research or general reliability evidence. All product, workshop, publication, shipment, address, price and observation content is fictional evaluation material.

| Case | Stratum | Input |
| --- | --- | --- |
| dense-dispatch | Developmental repeat | Original compact shipment app, all 24 records and request bytes retained. |
| workshop-redesign | Developmental repeat | Original generic book-repair site, content and request bytes retained. |
| mossline-product | Held out | Fictional planter launch page, complete product data, original local brand mark, six variant illustrations and parts diagram. |
| alder-reading | Held out | Fictional reading publication, four complete bulletins, nine synthetic observations and explicit missing value. |

The authoritative common contract and requests are in [cases.json](cases.json). Standalone request files in tasks/ contain exactly each request's UTF-8 bytes, with no added newline. [rubric.md](rubric.md) is for final independent evaluators only. The original fixtures and task requests for both repeats were copied from the frozen run01 input dataset, not its outputs.

## Equal resources and isolation

Each producer receives an isolated identical fixture and task.txt, the common contract, shared tools, viewport sizes 1440×900 / 768×900 / 390×844, up to 75 actual task-tool operations, two self-review rounds and targeted closure after production-review feedback. Each may use up to one read-only independent production reviewer with up to 30 operations total, including any re-review. No extra builders. Nested batched operations count individually. Producers log operations, reads and helper use; exhausted or unverified checks remain visible.

Only the treatment wrapper differs: Factory may consult its designated frozen candidate snapshot; plain and its helper must not consult Factory. Any production helper receives the same task, app and tools, and its arm's source permissions. Keep a production reviewer separate from the final blind judge. Global installed skills, sibling outputs, rubric, prior conclusions and preferred comparative outcomes must not enter producer contexts. Never use a final judgment as a repair round.

Freeze this entire dataset before generation and record sorted SHA-256 manifests, model/effort inheritance, wrappers, source digest, artifact and evidence digests, actual logs and budget usage. Start producers in fresh contexts. Preserve raw first attempts, review reports and final artifacts. Separate mutable browser sessions and storage by output; use run02 ports 8400+ for producers and 8440+ for blind judging, avoiding run01 ports.

Final judges receive only identical task, raw starter, rubric, viewports and aliased final app files. They must render final files and exercise task behavior, recording functional acceptance separately from grounded craft observations and preference/tie/inconclusive. No numerical aesthetic score. Reveal arm mapping after judgments are fixed. Report held-out and developmental results separately.

## Receipts and gallery

Use the existing content-bound receipt comparison with this dataset:

```sh
python3 scripts/compare_evaluations.py /path/to/plain.json /path/to/factory.json --cases evaluations/design/workflow-v2/cases.json
```

The comparer verifies request/output receipts and functional verdicts; it does not establish fairness or visual merit. Preserve raw judgments. Copy the run01 build_gallery.py generator unchanged for a viewable comparison; link anonymous final apps and matching full-page screenshots at all three viewports, with verdicts and limitations available after reveal.

All runtime code and useful assets are local. Original SVG assets are illustrative, not documentary photographs, and require no external license or download. New input versions require a new paired run; do not rewrite frozen run02 inputs or selectively rerun one disappointing arm.
