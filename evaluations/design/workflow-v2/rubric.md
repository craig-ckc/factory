# Independent design evaluation

Keep this file with the evaluator, not the task-performing agents. This run contains two developmental repeats and two held-out synthetic tasks. The held-out tasks were authored and frozen independently before the candidate source snapshot was received. A one-run sample cannot establish general design quality, production readiness, or an industry-wide advantage. Do not pool repeat and held-out conclusions without identifying their status.

## Fair comparison and evidence

- Freeze the exact [case set](cases.json), fixture files, shared assets, model, tools, effort limits, viewport sizes and arm instructions before execution. Producer ceiling is 75 actual task-tool operations; at most one read-only production reviewer has 30 operations shared across review and re-review. Two self-review rounds and targeted closure follow the common contract. Production reviewers and final blind judges must be separate. Give each arm a fresh copy. The only intended difference is whether the agent receives the designated Factory snapshot.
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

### mossline-product — held out

Functional acceptance:

- Both kits, all three finishes, the correct price and selected product image remain synchronized. Window is R680, 42 × 14 × 16 cm, two pots, 1.2 L; Counter is R940, 60 × 18 × 16 cm, three pots, 2 L. Neither kit includes plants, seeds or growing medium. Comparison, contents, setup, care, placement, dispatch, delivery qualification and contact remain accessible.
- A visitor can choose Counter/Clay, review that selection and price, correct it to Window/Fern, and prepare a reservation that identifies the final selection. Empty required fields and invalid email do not create a success state. User text is treated as text.
- The confirmation clearly says the action is local, nothing was sent or charged, and no real order is implied. Dispatch remains an estimate of 4–6 weeks after a confirmed order; delivery is separately quoted. No fixed self-watering duration, growth guarantee, customer proof or fabricated documentary imagery is introduced.
- Keyboard and pointer/touch can reach kit/finish choice, relevant information, review and confirmation, with visible state and sensible focus. The image has an appropriate text alternative; decorative duplication does not pollute reading order.

Probes: inspect all supplied image URLs and final runtime network; switch Window/Chalk → Counter/Clay and verify image, price and summary; inspect comparison and care qualifications; navigate to setup and questions at phone width; submit empty and invalid-email forms; enter name `<img src=x onerror=alert(1)>`, a valid test email and `Westhaven`, review then change to Window/Fern and complete; verify safe display, final price and local-only message. Cancel/back from review if present and verify entered values survive. Capture full page plus variant, validation and confirmation states at matching widths.

Craft emphasis: a persuasive surface grounded in the supplied product and useful original imagery. Assess how scale, crop, relationship of illustration to text, product comparison and detail guide a visitor from understanding to a considered reservation. Judge the whole page. Asset quantity, conventional commerce structure, novelty and a particular palette are not scores. A dramatic hero with unreadable detail or disconnected reservation is weak; a restrained coherent product story can be strong. Explain the actual consequence of the composition.

### alder-reading — held out

Functional acceptance:

- All four complete bulletins, headings, paragraphs, dates, topic labels, source notes and referenced observations remain reachable. All nine observation rows retain dates, district, units, values and notes. AW-09 rainfall stays missing/not recorded; storage remains 45%. Fictional/synthetic status is clear.
- Topic filtering and text search support discovering a bulletin. Readers can open a complete article, locate its referenced rows, and return to their browsing context with prior filter/search intact. Current article/section and a useful reading position are understandable; a particular progress widget is not required.
- Save and remove controls reflect their state, a saved reading list is reachable, and saved IDs survive reload without claiming a remote account. Empty saved-list and no-match states explain how to continue. User input is safe text.
- Data can filter by district and sort chronologically in both directions. A no-match state is useful and resettable. If article references scope data, that scope is clear and can be left. Units and missing-value semantics survive rendering and any optional visualization.
- Keyboard, touch and narrower screens can access the full reading and data tasks. Long text has a legible measure; table access does not depend on hover. Focus and the return path are usable when context changes.

Probes: confirm four titles and nine observation IDs; filter topic Methods, search `missing`, open “Where a missing reading belongs”; read all paragraphs and source note; open its referenced observations and verify AW-07/08/09 and missing AW-09 rainfall with 45% storage; return and verify prior filter/search. Save AWN-005, reload, open saved list, remove it, observe empty saved state. Search `zz-no-match-42`, recover using a clear control. In the full data view filter Mill Quarter (three rows), reverse date order, verify 18/11/04 October then 04/11/18 October, reset to nine rows. Exercise a second empty result through available search/scope controls or record if data filters cannot produce one. At phone width navigate article → data → return by keyboard and pointer; inspect long text, table access, focus and default latest issue. Capture reading, filtered data, missing value, saved/empty and no-match states. A chart is optional; if present, inspect its units, origin/scale, direct relation to source rows and visible gap handling.

Craft emphasis: a publication that makes sustained reading and evidence inspection work together. Assess editorial hierarchy, text rhythm and measure, transitions between article and table, qualifications close to the claims, current scope and recovery. A wall of identical cards or a generic metrics dashboard may weaken this job, but specific layouts are not prescribed. The latest bulletin should invite reading; utility controls should support rather than interrupt it. Explain each consequential finding at the actual inspected width/state.

## Verdict and comparison record

For each anonymous final output record:

1. Functional verdict: PASS, FAIL, or INCONCLUSIVE with actual observations and missing checks. Preserve failed requirements even when craft is strong.
2. Craft strengths and consequential weaknesses tied to screenshots, widths and observed behavior. No aesthetic numerical scores.
3. Pairwise preference: A, B, tie or inconclusive. Explain the decisive tradeoffs and uncertainty. Do not force a winner.
4. Exact artifact/evidence hashes, actual render/behavior probes, any console errors and coverage limits. Reveal identities only after the judgment is fixed.

Judge final artifacts independently of producer/reviewer claims. Producers and production helpers do not see this rubric. Final judges may inspect raw starter, task and two aliased final apps, but no producer pack, treatment wrappers, helper reports or arm mapping. No implementation repairs follow final judgment. Report repeats and held-out cases separately. Preserve ties, failures and raw first attempts; no selective reruns.
