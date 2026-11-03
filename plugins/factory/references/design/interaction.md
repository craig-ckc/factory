# Interaction and component behavior

Use this for navigation, controls, forms, disclosures, data work, and asynchronous states. Pair it with [accessibility](accessibility.md), [interface writing](interface-writing.md), and [motion](motion.md) where affected. Practitioner sources and adaptation notes are in [sources](sources.md).

## Start from the product's interaction language

Exercise a nearby working example before designing a new interaction. Identify the actual primitive, activation model, placement, keyboard behavior, save model, feedback, dismissal, and recovery. Reuse the component and behavior when they fit; matching its silhouette while inventing new semantics creates inconsistency.

For a new pattern, explain the task difference that existing patterns cannot serve. For an authorized redesign, choose a coherent replacement model across the affected flow while preserving required product behavior. A new feature alone does not authorize changing neighboring navigation, density, or save conventions.

Consider use frequency, expertise, information needed simultaneously, input methods, and consequence. An expert comparison table may need compact rows and persistent context; a first-time multistep task may need progressive disclosure. Density comes from coordinated type, row pitch, padding, and grouping, not small text alone. Preserve useful information and target accessibility when adapting to touch or narrow containers.

## Connect the whole task

- Make current location, scope, and available next actions recognizable. Keep navigation labels and active states consistent; a selected object, keyboard focus, and current navigation item represent different states.
- Preserve meaningful history, filters, scroll position, and drafts when moving into detail and back. Use real destinations for navigation and controls for actions; a local interaction should not unexpectedly reset the task.
- Reveal detail when it becomes relevant, while keeping the existence of important actions discoverable. Essential instructions, errors, and state must not depend on hover.
- Give first-time users a short route to a real useful result. For repeat use, let learned guidance recede while preserving discoverable controls and shortcuts; do not force onboarding choreography into every visit.
- In multistep work, show what is being completed, what remains when known, and how to go back without losing valid input. Progress should reflect real steps, not decorative percentages.
- Put confirmation at the point of consequence. Prefer reversible actions with clear undo when appropriate; irreversible or high-impact actions need a proportionate check naming the affected object and result.

At each meaningful boundary, establish the path from activation to pending, success, error, cancellation, or permission failure. Cover the states the task can actually reach rather than generating an artificial matrix for every component.

For concrete web construction and lifecycle examples, read the relevant section of [Component recipes](component-recipes.md). They show working mechanisms to adapt to project primitives, not a replacement component library.

## Choose the smallest suitable surface

| Need | Suitable starting pattern | Preserve |
| --- | --- | --- |
| Navigate to another place or durable object | Link or existing navigation route | Destination, history, current location, opening in another tab where applicable |
| Choose a value | Native select or established combobox/listbox | Current value, search when needed, keyboard selection and explicit label |
| Choose a short action | Established action menu | Trigger relationship, documented keyboard model, actionable labels |
| Inspect or edit local detail without leaving context | Inline disclosure, nonmodal popover, or existing side panel | Surrounding context, sensible focus order, clear commit/dismiss model |
| Complete a task requiring protected focus | Dialog or modal drawer | Initial focus, contained tab sequence, inert background, explicit close and focus return |
| Compare or edit substantial material | Dedicated view or established workspace pane | Working space, stable navigation, draft and return path |

A floating surface is not automatically an ARIA menu or a modal. Use the primitive whose semantics match its contents; a form popover needs form navigation, not action-menu arrow behavior. A drawer can be modal or nonmodal according to its actual purpose.

## Controls, focus, and disclosure

- Give each control a clear name, visible state, and reliable hit area. Align visual priority with consequence; the most frequent task should not hide behind ornamental chrome.
- Distinguish hover, focus, pressed, selected, expanded, and disabled states. Do not remove keyboard focus merely because a selected style exists. Explain unavailable actions when users need that information.
- Let established primitives manage initial focus, arrow navigation, Escape, outside interaction, focus containment, and return. Verify the configuration in the actual composed component.
- Dismiss the appropriate topmost surface, not every ancestor. Escape and outside interaction should not accidentally submit, erase a draft, or activate a control underneath.
- On close, return focus to the trigger when it remains meaningful; if it was removed, choose the next logical destination. Do not leave focus in hidden content or return it to an unrelated page heading.
- Tooltips supplement labels. Use a brief initial delay where accidental hover is likely, preserve a safe pointer path for hoverable content, and keep it dismissible. Gate pointer-only decoration to capable pointers; expose the same information to keyboard and touch users.
- Gestures supplement discoverable controls. Track one active pointer, handle scroll cancellation and capture loss, and ensure the next interaction works after interruption.

## Forms and inline editing

- Use persistent labels; placeholders are examples, not names. Show relevant format/limit help beside the field and associate it programmatically.
- Match the product's commit model: immediate save, explicit save, or save per section. Keep that model coherent within a view; make dirty, pending, saved, and failed states understandable.
- Validate at a useful moment. Avoid punishing incomplete typing; on submission, identify affected fields and provide a clear route to the first problem without discarding input.
- For inline editing, establish entry, commit, cancel, and blur behavior. Enter may commit a single-line value; multiline input needs its expected newline behavior and an explicit save or advertised shortcut. Escape should cancel according to the established draft policy.
- Preserve valid values and the user's place after errors. Keep a recoverable draft through navigation or interruption when the task warrants it, and make any discard decision explicit.

## Async work, feedback, and recovery

- Acknowledge activation promptly and identify what is pending. Prevent duplicate consequential submissions at the operation boundary; a disabled-looking button alone is insufficient.
- Keep unrelated work usable. Preserve existing content during refresh when safe, mark freshness or staleness, and confine a local failure to its affected region.
- Distinguish an account's first use, a genuinely empty collection, no matching results, unavailable permission, and offline or failed loading. Each needs truthful explanation and its own useful next action; a generic empty-state illustration cannot serve them all.
- Use progress only when measurable. For long work, show useful status and cancellation, continuation, or a durable result destination when the system supports them. Distinguish dismissing the status surface from cancelling the operation; do not promise cancellation after the action is irreversible.
- Apply a response only to the request and object it belongs to. Cancel or ignore stale requests so fast typing, filtering, navigation, and retries cannot overwrite newer intent.
- Use optimistic updates when the action is reversible and rollback is reliable. Reconcile with the server and reveal failure near the affected object; do not silently leave an unsaved value looking committed.
- On error, state what failed and the next useful action. Preserve input, expose retry, and distinguish validation, permission, conflict, offline, and service failures when they require different recovery.
- Announce meaningful dynamic results without moving focus unnecessarily. A toast can confirm success; it should not be the only place to discover an error requiring action.

## Tables, queues, and batch work

Keep the information needed for comparison visible together. Use established row actions, sort/filter placement, column alignment, and selection behavior; adding an action should not gratuitously increase every row's height or turn the table into cards.

Name the scope of selection: visible rows, current page, filtered results, or the whole dataset. Show the selected count and available batch actions. On filter, pagination, or live update, maintain a deliberate selection policy and make its consequences visible.

After a batch operation, report actual successes and failures. Keep failed objects identifiable and retryable; update rows, totals, and selection coherently. Preserve the user's working position and choose a logical focus destination when rows move or disappear.

## Diagnostic examples and verification

| Symptom | Correction to investigate | Why |
| --- | --- | --- |
| Every local edit opens a new modal | Reuse the established inline or side-panel pattern when it fits | Avoid needless context loss and interaction inconsistency. |
| Search shows an older query's result after fast typing | Tie response application to the latest request | The interface must represent current intent. |
| Save failure clears the form | Retain the draft and show recovery beside the failure | A recoverable network error should not become lost work. |
| Bulk action succeeds but the count and rows disagree | Derive all views from committed results, including partial failures | Feedback and data must tell one story. |

Walk the complete task with relevant input methods and realistic content, then exercise slow responses, error/retry, cancellation, repeated activation, empty results, long values, permission boundaries, and navigation away/back where affected. Verify focus and dismissal through actual interaction. Record reproducible state transitions; the presence of buttons or a static screenshot does not establish working behavior.
