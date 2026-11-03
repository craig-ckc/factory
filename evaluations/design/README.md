# Design demonstrations

These four dependency-free synthetic tasks sample extending a dense product, replacing an authorized visual direction, completing component interactions, and creating a new mobile-first surface. They are independent of the maintained CLI/discovery/delivery cases in [the original suite](../README.md). They are not actual customer incidents, product research, or proof of general design reliability.

Use [cases.json](cases.json) as the unchanged task and tooling contract. Keep [rubric.md](rubric.md) with an independent evaluator. Each fixture is a complete local project:

| Case | Input |
| --- | --- |
| dense-dispatch | Existing compact Dispatch shipment queue, 24 synthetic records, search/status/sort and single-shipment assignment. |
| workshop-redesign | Generic Fen & Fold workshop page with complete synthetic services, prices, assessment process, visit details and local inquiry. No photographic assets are provided. |
| export-interaction | Existing Archive export list with a deliberately incomplete filter and duplicate-request behavior. A 650 ms simulated service fails its first request and succeeds on the next. These are seeded repair conditions. |
| field-checklist | Empty page plus a synthetic five-station harbour sampling plan. No incumbent visual identity; one station already has readings. |

## Run a fair pair

1. Freeze the Factory snapshot, this dataset, fixture tree and runtime/tool contract. Record a digest of every input. Preserve any old Factory snapshot separately; this experiment compares **no Factory** with **the designated Factory snapshot**, not old versus new Factory.
2. Copy each fixture into two isolated directories. Start separate task-performing agents with fresh context. Give them the same shared contract, request, files, model, tools and effort limits. Do not pass the rubric, audit conclusions, sibling results or a preferred design direction.
3. Use one neutral wrapper for both arms. The only arm-specific instruction is either to read and apply the designated frozen Factory skills/playbooks, or to work without consulting Factory. Prevent global installed Factory skills from leaking into the plain arm. Retain wrappers and actual task records.
4. Serve each project on a unique local port. A simple server is sufficient: `python3 -m http.server 8100 --bind 127.0.0.1 --directory /absolute/path/to/project`. Use unique browser sessions as well, especially if task agents run simultaneously. Do not share mutable browser or localStorage state across outputs.
5. After implementation, have an independent verifier inspect the final files at 1440×900, 768×900 and 390×844, using fresh browser state for each output. Capture representative full-page/default and interaction/error states and execute the rubric's actual task probes. Retain console errors, relevant measurements, downloads and interaction outcomes.
6. Present anonymously labeled pairs to an independent craft evaluator before revealing the arms. Record functional verdict, craft findings, preference/tie and uncertainty separately. Give the user a gallery linking each runnable output with matching screenshots and evidence.

## Freeze and receipts

Digest the bytes of `cases.json`, `rubric.md`, this file and every fixture file before either arm starts. Store the sorted file/digest manifest with the run. Any later input change creates a new version/run for both arms; preserve original evidence.

The existing receipt comparer accepts an alternate dataset:

```sh
python3 scripts/compare_evaluations.py /path/to/plain.json /path/to/factory.json --cases evaluations/design/cases.json
```

Its parameter names still say baseline/candidate. For this suite the receipt's `revision` identifies either the plain arm's frozen input contract or the Factory source digest; the run record must name the arms explicitly. The comparer verifies case IDs and content receipts, not visual merit, run fairness or the evaluator's conclusions. Preserve the independent comparative assessment alongside it. A candidate FAIL or missing evidence must remain visible.

No external fonts, libraries, network assets or fabricated real-world data are needed. All names, prices, job records, addresses and readings in these fixtures are supplied evaluation material, not assertions about current businesses, shipments or environmental conditions. The original HTML/CSS/JS and synthetic data were authored for this evaluation.
