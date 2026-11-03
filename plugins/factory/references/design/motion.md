# Motion and perceived responsiveness

Use this when state changes over time, gestures, navigation transitions, or animation affect the experience. For control behavior and recovery, read [interaction](interaction.md). Adapted practitioner sources and licenses are recorded in [sources](sources.md).

## Decide what motion contributes

Inspect the real interaction and the product's existing motion tokens before choosing an effect. Name the state change, the relationship a user needs to perceive, and how often it occurs. Motion earns its cost through feedback, continuity, explanation, attention, or deliberately authored character.

For an attached disclosure's concrete transition, focus, and interruption lifecycle, use [Component recipes](component-recipes.md) alongside the existing accessible primitive.

| Context | Starting decision |
| --- | --- |
| Rapid navigation, typing, selection, repeated expert actions | Respond immediately; omit travel and staged entrances that make each repetition wait. Retain useful state feedback. |
| Menus, disclosures, drawers, object movement | A short transition can explain origin, destination, or continuity. Keep controls usable during it. |
| Loading, saving, success, failure | Show the actual state promptly. Animation must not imply progress the system cannot measure. |
| Reading, marketing, onboarding, expressive work | Let motion support comprehension or the chosen direction; repeated reveals are not a substitute for composition. |

The input device alone does not decide whether to animate. Keyboard users need immediate acknowledgment and stable focus; pointer users also repeat actions. If an effect adds no useful information after the first encounter, shorten, simplify, or remove it.

## Choose timing and easing by job

These are tuning starting points, not acceptance thresholds. Prefer established product values when they already work; adjust for distance, component size, device, and use frequency.

| Job | Useful initial range | What to inspect |
| --- | --- | --- |
| Press or selection feedback | Immediate state; roughly 80–150 ms transition | Does the control acknowledge activation without shrinking text or moving its target unnecessarily? |
| Small menu, tooltip, popover | Roughly 100–220 ms | Does it become readable promptly and feel attached to its trigger? |
| Dialog, drawer, disclosure | Roughly 180–350 ms | Is the relationship clear without delaying the task or focus? |
| Large continuity or explanatory sequence | Tune to distance and content | Can people follow the change, interrupt it, or skip repetition? |

- Arrivals usually benefit from early movement and deceleration; a custom ease-out such as `cubic-bezier(0.16, 1, 0.3, 1)` is a useful starting point. A slow initial ramp can feel like input latency.
- Movement between established positions may need acceleration and deceleration. Linear timing suits genuinely constant progress, not every state change.
- Exits can be shorter when no explanation is lost. Coordinated properties should settle together; arbitrary matching durations do not guarantee that.
- Springs suit direct manipulation and reversible gestures when they preserve continuity. Tune settling and overshoot; bounce is a character choice, not a universal quality signal.
- Keep total stagger short enough that the last item is usable when needed. Do not hide actionable content until its decorative entrance finishes.

## Preserve spatial and state relationships

- Anchor a popover's transform origin to its trigger or attachment edge. A centered dialog has a different relationship and may remain centered.
- A small scale or translation can reinforce an entrance; avoid making a menu grow from a point or traverse unrelated content unless that is the intended concept.
- Keep movement proportional to the component. Reuse the product's press feedback; a subtle tone or border change can serve dense controls better than scaling the whole row.
- Separate visual presence from interaction state. An exiting overlay must not intercept input after dismissal, and a removed control must not retain focus. Use the component primitive's presence and focus lifecycle.
- Coordinate insertion/removal with surrounding layout. A list item that fades while its slot collapses at a different rate can look detached; inspect the combined result.
- Reserve space for status text and indicators when practical. Saving and success should not make adjacent actions jump.

## Make interruption a first-class behavior

Open then close immediately; reverse a toggle mid-transition; add and remove several items; navigate away while work is pending. The result should follow the latest intent from its current visual state without snapping to a stale start frame.

Use transitions for simple retargetable state changes. Use the project's animation library or Web Animations API when explicit cancellation, sequencing, or gesture continuity is needed. Keyframes can work when their restart/cancel behavior is intentional; do not assume a library or technique makes interruption correct automatically.

| Weak behavior | Considered behavior | Reason |
| --- | --- | --- |
| Every hover restarts a full entrance | Retarget from the current state; skip redundant travel | Repeated use should feel responsive rather than queued. |
| A tooltip waits again for every adjacent toolbar item | Use the primitive's delayed first reveal and short subsequent reveal policy | Prevent accidental activation without slowing exploration. |
| A spinner persists after success so the animation can finish | Reveal the actual outcome promptly | Visual choreography must not falsify latency. |
| A disappearing panel leaves an invisible click shield | Finish dismissal and hit testing with the actual state | Appearance and control must agree. |

For drag, track the active pointer and capture it when appropriate. Handle cancellation, capture loss, and release outside the control; use the primitive's established distance/velocity thresholds and friction rather than copying an unrelated numeric recipe.

## Implement within the runtime

- Start with explicit transition properties. `transition: all` can animate layout, colors, or dimensions added later without intent.
- Transform and opacity are often economical choices, but smoothness depends on layer size, rasterization, surrounding work, and the runtime. Do not promise compositor execution from a property name alone.
- Layout, blur, filters, shadows, masks, and shared-element effects may be justified. Bound their area and duration and measure them under realistic load; prefer a simpler effect when the cost does not serve meaning.
- Avoid per-frame state updates that rerender an entire list. Check inherited CSS-variable invalidation, layout reads/writes, and animation work when profiling identifies them.
- Use the existing stack before adding a dependency. Check the installed library version and actual platform behavior when relying on acceleration or interruption support.
- Keep content visible and controls functional if enhancement fails. Pause nonessential loops when hidden or offscreen; clean up animation work on removal.

## Reduced motion and verification

Respect the platform's reduced-motion setting. Remove or substantially reduce nonessential spatial travel, zoom, parallax, and large continuous movement. Preserve understandable state feedback through a stable result, text, color, or a gentle transition when appropriate; fading is not automatically suitable for every user or effect.

Review in the real product at normal speed first, then slow or step through suspect transitions. Check origin, timing, coordination, clipping, focus, hit testing, rapid reversal, loading/error changes, and reduced motion. Measure demanding effects on representative devices and under content/loading work. A still image establishes none of these temporal properties.

Record the observed behavior and relevant interaction or time-based evidence. Fix the failed relationship or state lifecycle before merely retuning easing.
