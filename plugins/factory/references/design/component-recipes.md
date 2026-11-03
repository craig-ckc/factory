# Web component recipes

Use the relevant recipe when construction mechanics are unresolved. Prefer the product's existing accessible primitive and API layer; adapt these state and lifecycle boundaries rather than adding a second component system. Pair with [interaction](interaction.md), [motion](motion.md), and [accessibility](accessibility.md). [Sources](sources.md) records the practitioner adaptation.

These are small working fragments, not a universal library. IDs stand for component-local refs; give repeated instances unique IDs. Install handlers once and call the returned cleanup on unmount. API adapters below must reject failures and return committed data; a successful HTTP response alone is not necessarily a successful operation. Render untrusted values through text nodes.

## 1. Native dialog, retained draft, and guarded save

Use a modal only when the task needs protected focus. `showModal()` supplies native modal behavior; do not recreate a focus trap. This example makes its draft policy explicit: Close and Escape keep the draft, Discard resets it, and only a confirmed save changes the displayed value. Saving continues after dismissal; dismissal does not claim to cancel a server mutation. The input is read-only while pending so a response cannot overwrite a newly typed draft.

```html
<button type="button" id="edit-title">Edit title</button>
<p id="saved-title">Untitled</p>
<p id="title-result" role="status"></p>
<dialog id="title-editor" aria-labelledby="title-heading">
  <form id="title-form">
    <h2 id="title-heading">Edit title</h2>
    <label for="title-input">Title</label>
    <input id="title-input" name="title" value="Untitled" required
           maxlength="80" autofocus aria-describedby="title-help">
    <p id="title-help">Up to 80 characters. Closing keeps your draft.</p>
    <p id="title-status" role="status"></p>
    <button type="submit" id="save-title">Save</button>
    <button type="button" id="close-title">Close</button>
    <button type="button" id="discard-title">Discard changes</button>
  </form>
</dialog>
```

```js
function bindTitleEditor(saveTitle) {
  // Adapter: saveTitle(title) -> Promise<{title: string}> after commit.
  const get = id => document.getElementById(id);
  const dialog = get("title-editor"), form = get("title-form");
  const input = get("title-input"), save = get("save-title");
  const discard = get("discard-title"), status = get("title-status");
  const displayed = get("saved-title"), result = get("title-result");
  const life = new AbortController(), options = {signal: life.signal};
  let committed = displayed.textContent, pending = false, alive = true;
  let session = 0;
  const busy = value => {
    pending = value;
    form.setAttribute("aria-busy", String(value));
    save.setAttribute("aria-disabled", String(value));
    discard.disabled = value;
    input.readOnly = value;
    save.textContent = value ? "Saving…" : "Save";
  };
  get("edit-title").addEventListener("click", () => {
    if (dialog.open) return;
    session += 1;
    dialog.showModal();
  }, options);
  get("close-title").addEventListener("click", () => dialog.close(), options);
  dialog.addEventListener("close", () => { session += 1; }, options);
  input.addEventListener("input", () => input.setCustomValidity(""), options);
  discard.addEventListener("click", () => {
    if (pending) return;
    input.value = committed;
    input.setCustomValidity("");
    status.textContent = "";
    dialog.close();
  }, options);
  form.addEventListener("submit", async event => {
    event.preventDefault();
    if (pending) return; // Guard repeated clicks, Enter, and requestSubmit().
    const title = input.value.trim();
    input.setCustomValidity(title ? "" : "Enter a title, not only spaces.");
    if (!form.reportValidity()) return;
    const startedIn = session;
    busy(true);
    status.textContent = "Saving title…";
    result.textContent = "";
    try {
      const saved = await saveTitle(title);
      if (!alive) return;
      committed = saved.title;
      displayed.textContent = committed;
      input.value = committed;
      // A late result must not close a later visit to the editor.
      if (dialog.open && session === startedIn) dialog.close();
      status.textContent = dialog.open ? "Title saved." : "";
      result.textContent = dialog.open ? "" : "Title saved.";
    } catch {
      if (!alive) return;
      status.textContent = "Could not save. Your draft is kept. Try Save again.";
      result.textContent = dialog.open ? "" : "Title was not saved. Your draft is kept.";
    } finally {
      if (alive) busy(false);
    }
  }, options);
  return () => {
    alive = false;
    life.abort();
    if (dialog.open) dialog.close();
  };
}
```

Mount with `const dispose = bindTitleEditor(api.saveTitle)` after the markup exists; `api.saveTitle` is the application adapter. Style `:focus-visible`, `[aria-disabled="true"]`, and read-only inputs through existing tokens; an ARIA-disabled control remains focusable, so the operation guard is essential. Submit through normal form activation or `requestSubmit()`; `form.submit()` bypasses submit handlers and validation. This is a local view lifecycle: the application API/cache must still reconcile mutations that finish after unmount. Use server idempotency where repeated network submissions could have consequential effects. If the trigger disappears, the product's dialog primitive must supply the next logical focus destination.

## 2. Latest-intent reads with honest empty, error, and retry states

Use this for replaceable reads such as search. It is a different concurrency policy from a guarded mutation: a newer read supersedes the older one. The generation check matters even if an adapter ignores abort. This fragment clears previous results while loading; retaining them is also valid when they are clearly marked as belonging to the previous query.

```html
<form id="lookup-form" role="search">
  <label for="lookup-query">Find an item</label>
  <input id="lookup-query" type="search" autocomplete="off">
  <button type="submit">Search</button>
  <button type="button" id="lookup-retry" hidden>Try again</button>
</form>
<p id="lookup-status" role="status"></p>
<ul id="lookup-results"></ul>
```

```js
function bindLookup(findItems) {
  // Adapter: findItems(query, {signal}) -> Promise<Array<{label: string}>>.
  const get = id => document.getElementById(id);
  const form = get("lookup-form"), input = get("lookup-query");
  const list = get("lookup-results"), status = get("lookup-status");
  const retry = get("lookup-retry"), life = new AbortController();
  let generation = 0, request, alive = true;
  const search = async () => {
    const mine = ++generation, query = input.value.trim();
    request?.abort();
    const controller = request = new AbortController();
    // Hide a focused retry only after moving to a stable, meaningful control.
    if (document.activeElement === retry) input.focus({preventScroll: true});
    retry.hidden = true;
    list.replaceChildren();
    list.setAttribute("aria-busy", String(Boolean(query)));
    status.textContent = query ? "Searching…" : "Enter a name to search.";
    if (!query) return;
    try {
      const items = await findItems(query, {signal: controller.signal});
      if (!alive || mine !== generation) return;
      list.replaceChildren(...items.map(item => {
        const row = document.createElement("li");
        row.textContent = item.label;
        return row;
      }));
      const count = items.length;
      status.textContent = count ? `${count} ${count === 1 ? "result" : "results"}.` : "No matching items.";
    } catch {
      if (!alive || mine !== generation) return;
      status.textContent = "Could not search. Try again.";
      retry.hidden = false;
    } finally {
      if (alive && mine === generation) list.setAttribute("aria-busy", "false");
    }
  };
  const options = {signal: life.signal};
  input.addEventListener("input", search, options);
  form.addEventListener("submit", event => { event.preventDefault(); search(); }, options);
  retry.addEventListener("click", search, options);
  return () => { alive = false; generation += 1; request?.abort(); life.abort(); };
}
```

Mount with `const dispose = bindLookup(api.findItems)`. Add the product's debounce/cache policy when needed, preserving immediate input feedback. An API adapter should distinguish permission or authentication failures if they need a different recovery path. Localize result counts/plurals in production. Do not put a failed read into the same state as a successful zero-result response.

## 3. Attached native popover with reversible motion

Use a popover for nonmodal supporting content, not protected-focus work. The native invoker and `popover="auto"` supply toggling, light dismissal, Escape, and focus behavior without a custom document-click handler. The content below is a disclosure region, not an action menu. A menu or combobox needs its corresponding established primitive and keyboard model.

```html
<button type="button" id="details-trigger" popovertarget="details-panel">Details</button>
<section id="details-panel" popover="auto" aria-labelledby="details-heading">
  <h2 id="details-heading">Details</h2>
  <p>Supporting information belongs here.</p>
  <button type="button" popovertarget="details-panel"
          popovertargetaction="hide" autofocus>Close details</button>
</section>
```

```css
@supports selector(:popover-open) and (position-anchor: --details-trigger) {
#details-trigger { anchor-name: --details-trigger; }
#details-panel {
  position: fixed;
  position-anchor: --details-trigger;
  inset: auto;
  top: anchor(bottom);
  left: anchor(left);
  margin: 8px 0 0;
  box-sizing: border-box;
  inline-size: min(20rem, calc(100vw - 16px));
  max-block-size: min(24rem, calc(100vh - 32px));
  overflow: auto;
  transform-origin: top left;
  opacity: 0;
  transform: translateY(-3px) scale(0.98);
  transition: opacity 160ms ease-out, transform 160ms ease-out,
              display 160ms allow-discrete, overlay 160ms allow-discrete;
}
#details-panel:popover-open { opacity: 1; transform: none; }
#details-panel:not(:popover-open) { pointer-events: none; }
@starting-style {
  #details-panel:popover-open { opacity: 0; transform: translateY(-3px) scale(0.98); }
}
@media (prefers-reduced-motion: reduce) {
  #details-panel { transition: none; transform: none; }
}
}
```

The positioning shown is deliberately a **below-left placement with available space**. Use the product's positioning engine for collision handling, alternate placements, logical directions, scrollers, and virtual-keyboard constraints; take its resolved transform-origin with the resolved placement. Do not copy fixed `top left` origin onto an above/right placement. Keep existing color, border, radius, and elevation tokens.

Check support for native popovers, CSS anchors, and discrete transitions in supported browsers. The feature query keeps these positioning/motion rules away from an unsupported disclosure. Where native popovers are unavailable, replace the invoker/close controls with the existing accessible primitive or an ordinary in-flow disclosure. Motion can disappear without losing access. Native auto dismissal is not a draft-loss policy, so use the form recipe or product policy before putting unsaved work inside a light-dismiss surface.

For the CSS mechanics, see primary documentation for [native popovers](https://developer.mozilla.org/en-US/docs/Web/API/Popover_API/Using), [native dialog behavior](https://developer.mozilla.org/en-US/docs/Web/HTML/Reference/Elements/dialog), and [CSS anchor positioning](https://developer.mozilla.org/en-US/docs/Web/CSS/Guides/Anchor_positioning/Using).

## Verify the composed result

Exercise actual pointer and keyboard paths: open, Tab through, Escape/close, and return focus. Reject duplicate saves, force a save failure then retry, close/reopen during a pending save, supersede a slow read, clear the query while pending, and dispose before promises settle. Confirm that injected-looking labels remain literal text. Rapidly open/close the popover, check that closed content cannot receive clicks/focus, and exercise reduced motion. Repeat in the real product; passing an isolated fragment does not establish its integration, backend correctness, or all-browser support.
