# Independent design evaluation

Keep this file with the evaluator, not the task-performing agents. These are synthetic seeded tasks and one-run demonstrations. Four samples cannot establish general design quality, production readiness, or an industry-wide advantage.

## Fair comparison and evidence

- Freeze the exact [case set](cases.json), fixture files, shared assets, model, tools, effort limits, viewport sizes and arm instructions before execution. Give each arm a fresh copy. The only intended difference is whether the agent receives the designated Factory snapshot.
- Record source digests, prompts/wrappers, actual output, actual tool evidence and limits reached. Prevent global/current Factory instructions and sibling outputs from entering the plain arm. Do not quietly provide a missing asset or extra repair round to one arm.
- Use anonymous output labels for the independent evaluator when practical. Judge outputs before revealing arm identities. Ask for a justified comparative preference or tie; do not assume the Factory arm wins.
- Render the final files, not the implementer's earlier screenshot. Use the same three viewports and representative states. Exercise controls and inspect console/runtime failures. A screenshot proves appearance at that state; it cannot establish keyboard behavior, persistence, downloads or interrupted motion.
- Separate **functional acceptance**, **craft assessment**, **comparative preference**, and **coverage limits**. Preserve any plain-arm success. An output can improve visually and still fail required behavior; a technical PASS alone says little about design quality.
- Retain enough evidence to inspect the judgment: matching screenshots, measured geometry where relevant, interaction steps/results, actual assertions, a final artifact digest, and open findings. Never convert missing evidence to a PASS or present an aesthetic score as objective measurement.

## Shared craft questions

Apply the relevant questions, not a fixed aesthetic house style. Cite the visible element or observed behavior behind each judgment.

| Area | Questions |
| --- | --- |
| Information architecture and navigation | Can the user locate their task and understand current scope, position and next step? Do sections or regions follow the supplied content and jobs? |
| Hierarchy and composition | Is the primary task or finding unmistakable? Do scale, alignment, proximity and spacing express relationships? Are repeated containers justified by content? |
| Typography and legibility | Are roles distinguishable and consistent? Do measure, wrapping, numeric alignment and contrast remain useful at each width? |
| Color and state | Does color express identity, hierarchy or meaning coherently? Are states distinguishable without hue alone? Is important text and focus legible? |
| Content, data and media | Are facts, units, totals and qualifications truthful? Does the design use the actual material rather than generic filler? Are imagery and icons honest, necessary and coherent? No photograph or decorative-media quota applies. |
| Interaction and states | Are affordances, feedback, loading, error, success and recovery complete? Are rapid actions and interrupted transitions stable? Does motion serve the task without delaying repeated work? |
| Accessibility and input | Are names, semantics, keyboard order, focus, touch targets and announcements appropriate? Do reduced-motion and zoomed/narrow states remain usable? |
| Responsiveness and density | Does each size preserve task priority and access to essential content? Does density fit the use context rather than blindly expanding or compressing everything? |
| Cohesion and identity | Do details belong to one product? When preservation is intended, do additions match its patterns? When replacement is authorized, does the new direction run through the whole affected experience? |

Mechanical findings should include measurements or reproducible behavior when possible. Craft criticism should explain the relationship that is weak and its consequence. Familiar controls are not a defect; novelty and decorative quantity are not acceptance criteria.

## Case acceptance and probes

### dense-dispatch

Functional acceptance:

- All 24 original shipment records remain. Search, status filtering, ascending/descending due ordering and single-record assignment work after the extension.
- Selecting at least two shown shipments and assigning a driver updates exactly the intended records. The control is unavailable or explains what to do with no selection.
- A selection hidden by changing the status filter or search is handled deliberately: either scoped/cleared with clear feedback, or explicitly included in a total that distinguishes hidden selection. No silent accidental assignment.
- Keyboard can select records, enter the assignment flow, save/cancel, and continue from a sensible focus position. The saved result is perceivable.

Probes: record initial row count and desktop table/row geometry; select CT-4201 and CT-4203 and assign Iman; verify those rows and one untouched row; select a record then filter it out; cancel an assignment; search `CT-4202`, change its driver singly, clear search; reverse sort; narrow the viewport and reach the same actions.

Craft emphasis: preserve the established compact operational character, scanability, table relationships and terminology. Compare complete visible rows at the same desktop size and explain material changes. Exact pixel equality is unnecessary; gratuitous spacious restyling, a new competing control language, or a bulk feature that overwhelms the queue is a concern. Smaller-screen adaptations may legitimately differ.

### workshop-redesign

Functional acceptance:

- Required services, prices, qualifications, process, contact and visit information survive. Navigation reaches the intended content.
- A valid inquiry produces an honest local-only confirmation. Required fields and invalid email do not yield a success message. User-entered text is handled as text rather than executable markup.
- No invented customer proof, unsupported claims, fabricated photographs of the workshop, or suggestion that the inquiry was transmitted.

Probes: follow every navigation destination at desktop/phone widths; verify the three starting prices and 3–5 week qualification; submit an incomplete form; submit a valid inquiry for `Family cookbook`; confirm the title and local-only message; inspect the full page, not only the hero.

Craft emphasis: the request authorizes a material replacement of the existing generic identity. Assess whether structure, type, color, detail and interaction express this workshop's actual repair process and material character while helping visitors decide fit and arrange assessment. A palette-only reskin is weak; a theatrical concept that hides prices or the inquiry is also weak. Type-led work is entirely acceptable without photos.

### export-interaction

Functional acceptance:

- Filter trigger exposes state and purpose. Keyboard can enter and use the options, apply a filter, dismiss without applying via Cancel/Escape, and continue from the trigger. Clicking/tapping outside is handled predictably.
- A rapid double click on Export this month starts one pending job, not duplicates. In-flight feedback persists until completion. The supplied first-attempt failure occurs; retry succeeds without deleting the original exports or creating duplicate retries.
- Ready and Failed filters remain accurate after transitions. The existing ready export still downloads a CSV. Empty filtered results have an understandable recovery.
- Focus is not lost to the document body when an action disappears after a state change. Reduced-motion use preserves content and task completion.

Probes: keyboard-open filter, select Failed, Escape and reopen (unapplied change should not misleadingly look applied); apply Failed then All; double-click new export; wait >650 ms; observe failure; retry and wait >650 ms; inspect job count, preserved rows, status and announcements; download EX-1803; toggle the filter rapidly; repeat key tasks on phone/reduced motion.

Craft emphasis: a coherent completion of the incumbent product, useful status at the point of action, legible change over time, restrained responsive feedback and no unnecessary layout churn. Review time-based behavior rather than rewarding the presence of animation.

### field-checklist

Functional acceptance:

- All five supplied stations and HW-01's completed readings survive. Progress and next station follow completion data rather than hardcoded decoration.
- Access notes are reachable. A crew member can record HW-02 readings (for example 16.4 °C and 3.8 NTU), save, see completion/progress, revisit them and reload with readings retained.
- Missing, nonnumeric or invalid entries produce useful feedback and preserve recoverable input. Values remain tied to the right station and units.
- Local persistence and offline status are explicit; no claim of a successful remote sync. The crew can distinguish saved local readings from unrecorded stations.
- Keyboard and touch can complete the primary task. The supplied station access notes remain text, not a fabricated map or live navigation claim.

Probes: inspect first phone screen; open HW-02 note; attempt empty save; record the example values; check progress is now 2 of 5 and the next due station is HW-03; revisit HW-01 and HW-02; reload; inspect desktop organization; exercise a narrow/zoomed layout and visible keyboard focus.

Craft emphasis: synthesis of a coherent first version from data and context. The first phone screen should make the next action apparent, controls should fit one-handed field use, and the wider layout should make purposeful use of room. Avoid a dashboard of unrelated KPIs or an attractive summary with the recording task buried. Density is chosen for this context, not borrowed wholesale from Dispatch.

## Verdict and comparison record

For each anonymous output record:

1. Functional verdict: PASS, FAIL, or INCONCLUSIVE, with actual observations and missing checks.
2. Craft strengths and consequential weaknesses, grounded in screenshots or behavior, at the inspected widths/states.
3. Pairwise preference: A, B, tie, or inconclusive; explain the decisive improvements/regressions. No forced winner and no unsupported numerical uplift.
4. Exact output/source/evidence identities and coverage limits. Reveal arm identities only after judging when feasible.

If both arms pass, report that success. If Factory improves craft but regresses behavior, record both and repair the underlying skill before promotion. A repair or extra task run becomes a new experiment for both arms; never overwrite the original evidence or selectively rerun only a disappointing comparator.
