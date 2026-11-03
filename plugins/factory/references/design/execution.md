# From direction to a finished interface

Use this when building a new surface, carrying out a redesign, or turning an open design direction into production UI. For a local refinement, enter at the affected component and keep the established system. The steps below produce concrete construction decisions; record them in the existing task notes rather than creating a separate ceremony.

## 1. Turn the brief into material and jobs

Inventory the actual nouns, values, constraints, assets, and actions before choosing components. Include the most difficult realistic record or paragraph. For an existing product, inspect the real shell, matching components, tokens, and interaction paths first. [Direction](direction.md) establishes which source wins and what may change.

- A working screen starts with its main question, the data that answers it, and the next job. Write the remaining blocks as answers to supporting questions. Render totals from the same data as their rows.
- A persuasive page starts with a short argument: claim → evidence → practical detail → action. Inventory what belongs to this subject: its output, place, materials, process, constraints, or real artifacts. Use those facts to choose the page's organizing idea.
- A reading surface starts with the reader's question, prerequisites, answer, and next reference. Its outline becomes the navigation and heading hierarchy.

Make a small construction map before markup:

| Region | Content and proof | Form and priority | Action or next step |
| --- | --- | --- | --- |
| Lead | The answer or claim people came for | Largest meaningful element, not an automatic hero | The primary job |
| Supporting regions | Evidence, comparisons, choices, explanations | Table, image, sequence, form, prose, or chart chosen for the content | Local actions beside their evidence |
| Close or continuation | Terms, consequences, next reference | A deliberate ending, not leftover template blocks | Clear continuation or completion |

Delete regions that have no job. Build the number of sections, choices, or records the content actually has. See [writing](interface-writing.md), [media](media.md), and [data visualization](data-visualization.md) for the detail behind the material.

## 2. Commit to a composition and its geometry

Write a buildable sentence: “The available appointments occupy the main column; a smaller summary keeps the chosen person and time visible.” Then choose the topology, anchor lines, focal point, and reading order. For an expressive page, name the subject-derived device and where it shapes the composition. A color adjective is insufficient.

Calculate the layout at the intended working size. For example, at 1280px with 32px outer gutters, 744px and 448px columns plus a 24px gap fill the content width: `1280 − 64 = 744 + 24 + 448 = 1216`. If that split does not fit the content, change it before filling the screen. Set minimum content widths, not just percentages. Inspect the phone composition alongside this calculation.

Choose one positive starting recipe when no authoritative system supplies the values:

| Surface | Starting geometry and roles | What should lead |
| --- | --- | --- |
| Repeated desktop work | 13–14px data/body, 12px metadata, 24px title; 32–40px single-line rows; 32px controls; 16–24px region gaps. Keep comparison columns aligned. | The current decision, relevant records, and frequent action. |
| Touch appointment or transaction | 16px body, 14px supporting text, 32px title; 44–48px control targets; 16–24px gutters; one-column progression when choices no longer fit. | The next meaningful choice and its consequence. |
| Reading/reference | 18px body, 1.6 leading, about 65ch measure; 36px title, 24px section headings; distinct paragraph and section rhythm. | The answer, then navigable explanation and examples. |
| Expressive exhibition or product story | 16–18px body, display type `clamp(3rem, 7vw, 7rem)`; a committed image/object/type focal point; 12-column frame with 20–48px gutters. | The actual work and the fact that makes it worth examining. |

These are useful construction starts, not values to impose on a supplied system. Once chosen, use them consistently and adjust from the actual render. Do not dilute an intentional direction into the same middle-sized headings, pale cards, and evenly weighted regions on every project.

## 3. Build role tokens before repeating components

Choose actual values for the face and weights, primary/supporting type, spacing, colors, surfaces, edges, and controls. Avoid both a collection of raw values and a large speculative token system. A compact base can look like this:

```css
/* Recipe foundation; examples below deliberately supply different compositions. */
* { box-sizing: border-box; }
:root {
  --ground: #f4f6f5; --surface: #fff; --ink: #202c28; --muted: #53625b;
  --accent: #145a43; --on-accent: #fff; --line: #c9d3cc;
  --font-text: system-ui, sans-serif; --font-display: var(--font-text);
  --text: 1rem; --small: .875rem; --title: 2rem; --leading: 1.5;
  --space-1: .5rem; --space-2: 1rem; --space-3: 1.5rem; --space-4: 2rem;
  --edge: 1.5rem; --radius: .5rem; --control: 2.75rem;
}
body { margin: 0; background: var(--ground); color: var(--ink); font: var(--text)/var(--leading) var(--font-text); }
h1, h2, p { margin: 0; }
h1 { font: 600 var(--title)/1.08 var(--font-display); letter-spacing: -.025em; }
h2 { font-size: 1.125rem; line-height: 1.3; }
p { max-width: 65ch; }
button, input, select { font: inherit; }
input[type="radio"] { accent-color: var(--accent); }
button, .action { min-height: var(--control); border: 1px solid var(--accent); border-radius: var(--radius); background: var(--accent); color: var(--on-accent); padding: .5rem 1rem; cursor: pointer; }
button:disabled { cursor: default; opacity: .55; }
a { color: inherit; text-underline-offset: .2em; }
:focus-visible { outline: 3px solid var(--accent); outline-offset: 3px; }
.frame { max-width: 80rem; margin-inline: auto; padding: var(--space-4) var(--edge); }
.stack { display: grid; gap: var(--space-2); }
.support { color: var(--muted); font-size: var(--small); }
.panel { padding: var(--space-3); background: var(--surface); border: 1px solid var(--line); border-radius: var(--radius); }
[hidden] { display: none !important; }
```

The color roles make state and emphasis coherent; the type roles make hierarchy repeatable. Define supporting-ink pairs for every colored surface. Load and inspect the chosen font files and weights. Use tabular numerals where values align. See [typography](typography.md) and [color](color.md).

## 4. Finish one real slice, then propagate the system

Build the shell, primary content, hardest representative row or section, and its working control. Use the actual text, units, labels, assets, and destination. For a page, compose its lead at desktop and phone width; for an app, place its real navigation, work areas, and first useful records. Render this slice before copying the pattern across the rest of the surface.

Inspect the large relationships first: focal element, relative type scale, content width, edges, gaps, asset crop, and action position. If the lead is weak, make the intended main thing appropriately strong or remove competition. If a region looks empty, fix its size or composition before adding decorative content. Then build the remaining regions to the same standard; an authored lead followed by default blocks is unfinished work.

Use the existing component API where it expresses the intended behavior. Use the companion [component recipes](component-recipes.md) for construction details; [interaction](interaction.md) and [motion](motion.md) establish states, focus, timing, continuity, and interruption.

## 5. Construct states and adaptation with the content

Model loading, empty, no matches, denied access, error, success, selection, focus, and unavailable choices where the path can reach them. Decide what persists during a request, what is reversible, and where recovery appears. Preserve working input and keep feedback attached to the action it explains.

Change composition at the width where a relationship stops working: move a summary under the choice list, transform navigation, shorten optional metadata, or provide explicit table scrolling. Keep identities and actions findable. Test a long label and the smallest useful viewport, then intermediate widths, keyboard operation, zoom, and supported localization. [Responsive behavior](responsive.md) and [accessibility](accessibility.md) supply the checks.

## 6. Write the critique, make the repair, look again

After the first complete render, name the strongest actual weaknesses in writing. Use “visible result → consequence → concrete repair,” with a screenshot or interaction observation. For example: “The appointment summary is wider than the choices, so the first open time is visually subordinate; change the grid from equal columns to a 2:1 relationship.” Do not record a checklist of intentions as a critique.

Repair in order: wrong task/content or structure; weak composition and hierarchy; inconsistent type/color/material system; control/state detail. Re-render after the repair and check nearby states for regressions. A mechanical pass establishes defects addressed; the rendered critique establishes whether the intended experience is actually present. Stop when the requested result is complete and the relevant review gate passes, not when a quota of iterations is exhausted.

## Worked example: community tutor appointments

This and the next example use fictional teaching briefs. Their content, geometry, and identity are examples to construct and inspect, not defaults for unrelated products.

**Brief:** Northside Study Desk offers free, 20-minute after-school appointments. A parent chooses one of four Tuesday slots with a named tutor and subject; three are available and one is full. The immediate job is choosing a useful time, then supplying contact details. No booking backend is present in this slice.

**Construction map:** “What help is available?” → dated list with tutor, subject, time, and availability. “What have I chosen?” → adjacent summary. “What happens next?” → continue to contact details, with the chosen time retained. The summary supports the choice; it does not become the screen's largest feature.

| Decision | Committed choice |
| --- | --- |
| Structure | At wide sizes, choices occupy two shares and the summary one; a single column below 720px. |
| Type | 32px title, 16px slot identity, 14px subject; tabular times. Familiar system sans suits a transactional service. |
| Palette/material | A pale green ground, white working surfaces, dark green action and selection; a line separates choices without making each a heavy card. |
| Interaction | Native radio selection; unavailable slot is disabled and labeled; continue is enabled after selection; contact step preserves the selection; change returns to it. |
| Adaptation | Labels wrap within the slot; time keeps its column; summary follows choices on a phone. Targets remain at least 44px high. |

```css
.appointments { --title: 2rem; }
.appointment-grid { display: grid; grid-template-columns: minmax(0, 2fr) minmax(17rem, 1fr); gap: var(--space-3); align-items: start; }
.appointments header { margin-bottom: var(--space-4); }
.slot-list { border: 0; padding: 0; margin: 0; min-width: 0; }
.slot-list legend { font-weight: 600; margin-bottom: var(--space-2); }
.slot { display: grid; grid-template-columns: auto 4rem minmax(0, 1fr); align-items: center; gap: .75rem; padding: 1rem .5rem; min-height: 4.5rem; border-bottom: 1px solid var(--line); }
.slot:has(input:checked) { background: #e0eee5; }
.slot:has(input:disabled) { color: var(--muted); }
.slot time { font-variant-numeric: tabular-nums; }
.slot small { display: block; color: var(--muted); font-size: var(--small); }
.summary { position: sticky; top: var(--space-3); }
.summary button { width: 100%; }
.contact label { display: grid; gap: .375rem; }
.contact input { min-width: 0; width: 100%; min-height: var(--control); padding: .625rem; border: 1px solid var(--line); border-radius: var(--radius); }
.contact .error { display: block; color: #9b2f24; font-size: var(--small); }
.secondary { background: transparent; color: var(--accent); }
@media (max-width: 45rem) {
  .appointments { --edge: 1rem; --title: 1.75rem; }
  .appointment-grid { grid-template-columns: minmax(0, 1fr); }
  .summary { position: static; }
}
```

```html
<main class="frame appointments stack">
  <header class="stack"><p class="support">Northside Study Desk · Free 20-minute appointments</p><h1>Choose a time for a little help.</h1><p>Tuesday 17 November. Pick a tutor and subject, then add your contact details.</p></header>
  <div class="appointment-grid" id="choose-step">
    <fieldset class="slot-list"><legend>Tuesday appointments</legend>
      <label class="slot"><input type="radio" name="slot" value="16:00 · Sana · Algebra"><time>16:00</time><span>Sana<small>Algebra · Available</small></span></label>
      <label class="slot"><input type="radio" name="slot" value="16:20 · Joel · Reading"><time>16:20</time><span>Joel<small>Reading · Available</small></span></label>
      <label class="slot"><input type="radio" name="slot" disabled><time>16:40</time><span>Amira<small>Science · Full</small></span></label>
      <label class="slot"><input type="radio" name="slot" value="17:00 · Sana · Study planning"><time>17:00</time><span>Sana<small>Study planning · Available</small></span></label>
    </fieldset>
    <aside class="panel stack summary"><h2>Your appointment</h2><p id="selection" role="status">Choose an available time.</p><p class="support">The next step asks for your name and email.</p><button id="continue" disabled>Continue with this time</button></aside>
  </div>
  <section class="panel stack contact" id="contact-step" hidden aria-labelledby="contact-title">
    <h2 id="contact-title" tabindex="-1">Add your contact details</h2><p id="chosen-time"></p>
    <form class="stack" id="contact-form"><div><label>Your name<input name="name" autocomplete="name" aria-describedby="name-error" required></label><span class="error" id="name-error"></span></div><label>Email<input name="email" type="email" autocomplete="email" required></label><button>Prepare appointment request</button></form>
    <button class="secondary" id="change">Change time</button><p id="request-status" role="status"></p>
  </section>
</main>
<script>
  const choose = document.querySelector('#choose-step'), contact = document.querySelector('#contact-step');
  const next = document.querySelector('#continue'), selection = document.querySelector('#selection');
  const form = document.querySelector('#contact-form'), nameField = form.elements.name;
  const nameError = document.querySelector('#name-error'), status = document.querySelector('#request-status');
  document.querySelectorAll('[name="slot"]').forEach(radio => radio.addEventListener('change', () => { selection.textContent = radio.value; next.disabled = false; document.querySelector('#request-status').textContent = ''; }));
  next.addEventListener('click', () => { document.querySelector('#chosen-time').textContent = selection.textContent; choose.hidden = true; contact.hidden = false; document.querySelector('#contact-title').focus(); });
  document.querySelector('#change').addEventListener('click', () => { contact.hidden = true; choose.hidden = false; document.querySelector('[name="slot"]:checked').focus(); });
  form.addEventListener('input', () => { status.textContent = ''; });
  nameField.addEventListener('input', () => { if (nameField.value.trim()) { nameError.textContent = ''; nameField.removeAttribute('aria-invalid'); } });
  form.addEventListener('submit', event => {
    event.preventDefault(); status.textContent = '';
    if (!nameField.value.trim()) { nameError.textContent = 'Enter your name so the tutor knows who to expect.'; nameField.setAttribute('aria-invalid', 'true'); nameField.focus(); return; }
    status.textContent = 'Request prepared for ' + selection.textContent + '. This demonstration has not sent a booking.';
  });
</script>
```

**Proof of fit:** At desktop width, the choices lead and all four slots can be compared. At 390px, each time, tutor, subject, and availability remains readable without horizontal scrolling. Keyboard users can select, continue, and change the time with focus restored. Test long subjects and validation errors, including an all-space name: preserve that input, show associated recovery guidance, and produce no prepared-request status until valid. Production completion additionally needs server-side reservation, conflict recovery, and a truthful confirmation; this executable slice deliberately does not pretend to reserve a place.

## Worked example: a ceramics maker's exhibition

**Brief:** Morrow Clay's exhibition is one firing of 37 vessels, shown at its studio on 21–22 November, 10:00–17:00. The supplied material is a set of three catalogue profile drawings: Narrow neck, Open bowl, and Broad shoulder. The page must show the work, convey the shared iron-glaze palette, state visiting details, and use the supplied email destination for access questions.

**Argument and concept:** One firing produces related but different forms → let three profiles share a baseline. The opening is the exhibition catalogue itself: type names the firing, drawings lead, short labels identify the forms. Visiting information closes the composition on a dark clay-colored field. There is no invented testimonial, feature grid, or stock photograph.

| Decision | Committed choice |
| --- | --- |
| Structure | Exhibition title and date on one opening row; three profile specimens beneath; a contrasting visit strip closes the page. |
| Type | Georgia display at `clamp(3rem, 7vw, 6rem)` against 16px sans labels; a clear distinction between expressive title and practical details. |
| Palette/material | Chalk `#f0ece3`, deep green-black `#24352e`, iron glaze `#8b412d`; the drawings use the same iron color as the key accent. |
| Interaction | Plain email link names its purpose; no animation is required to see or understand the work. |
| Adaptation | Title/date stack; the specimens retain their relative forms while becoming a vertical catalogue below 560px; visit details reflow in reading order. |

```css
.exhibition { --ground: #f0ece3; --ink: #24352e; --muted: #526057; --accent: #8b412d; --line: #c5c6ba; --radius: 0; --edge: clamp(1.25rem, 4vw, 3rem); min-height: 100svh; background: var(--ground); color: var(--ink); }
.exhibition .opening { display: grid; grid-template-columns: minmax(0, 2fr) minmax(12rem, 1fr); gap: 2rem; align-items: end; padding-bottom: 3rem; }
.exhibition h1 { max-width: 11ch; font: 400 clamp(3rem, 7vw, 6rem)/.96 Georgia, serif; letter-spacing: -.04em; }
.exhibition .maker { margin-bottom: 2rem; }
.specimens { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 1.5rem; }
.specimens figure { margin: 0; display: grid; grid-template-rows: 16rem auto; gap: 1rem; border-top: 1px solid var(--line); padding-top: 1rem; }
.specimens svg { width: 100%; height: 100%; color: var(--accent); }
.specimens figcaption { display: flex; justify-content: space-between; gap: 1rem; font-size: .875rem; }
.visit { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 2rem; margin-top: 3rem; padding: 2rem; color: #f0ece3; background: #24352e; }
.visit p { max-width: 26ch; }
.exhibition :focus-visible { outline-color: currentColor; }
@media (max-width: 45rem) { .exhibition .opening { grid-template-columns: 1fr; padding-bottom: 2rem; } }
@media (max-width: 35rem) { .specimens { grid-template-columns: 1fr; gap: 2rem; } .specimens figure { grid-template-rows: 14rem auto; } .visit { padding: 1.5rem; } }
```

```html
<main class="exhibition"><div class="frame">
  <p class="maker">Morrow Clay · Studio exhibition</p>
  <header class="opening"><h1>Forms from one firing.</h1><div class="stack"><p>37 vessels. One shared iron glaze. Each form holds the firing differently.</p><p>21–22 November<br>10:00–17:00</p></div></header>
  <section class="specimens" aria-label="Three vessel profiles from the catalogue">
    <figure><svg viewBox="0 0 240 260" role="img" aria-label="Narrow-neck vessel profile"><path d="M99 26h42v42c0 23 44 46 44 105 0 29-13 54-20 61H75c-7-7-20-32-20-61 0-59 44-82 44-105Z" fill="currentColor"/><ellipse cx="120" cy="26" rx="21" ry="6" fill="#24352e"/></svg><figcaption><span>Narrow neck</span><span>01</span></figcaption></figure>
    <figure><svg viewBox="0 0 240 260" role="img" aria-label="Open-bowl profile"><path d="M24 144h192c-9 58-37 84-63 90H87c-26-6-54-32-63-90Z" fill="currentColor"/><ellipse cx="120" cy="144" rx="96" ry="14" fill="#24352e"/></svg><figcaption><span>Open bowl</span><span>02</span></figcaption></figure>
    <figure><svg viewBox="0 0 240 260" role="img" aria-label="Broad-shoulder vessel profile"><path d="M85 63h70v25c35 13 51 34 51 73 0 32-17 64-29 73H63c-12-9-29-41-29-73 0-39 16-60 51-73Z" fill="currentColor"/><ellipse cx="120" cy="63" rx="35" ry="8" fill="#24352e"/></svg><figcaption><span>Broad shoulder</span><span>03</span></figcaption></figure>
  </section>
  <footer class="visit"><div class="stack"><h2>Visit the studio</h2><p>21–22 November · 10:00–17:00<br>18 Rowan Yard</p></div><div class="stack"><p>Step-free access is through the courtyard entrance.</p><a href="mailto:studio@example.com?subject=Exhibition%20access">Ask about your visit</a></div></footer>
</div></main>
```

**Proof of fit:** At thumbnail size the vessel profiles and exhibition title lead; practical dates and visit information remain easy to find. At narrow widths no caption, drawing, or link clips, and all content stays visible without animation. Inspect the actual supplied drawings and replace only the fictional teaching assets/content when applying this process to real work. A different maker's work should change the material and composition, not just the name.

These construction mechanics adapt [Taste's brief/content/direction/build/look sequence and Impeccable's spatial/type decisions](sources.md). The supporting references explain how to diagnose and tune the result; the finished rendered experience remains the proof.
