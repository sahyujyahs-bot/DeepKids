/* Redrawing only what changed. Every screen is written as one piece of HTML; redraw() compares it with what is on the screen
   and touches only the parts that differ, so a tick doesn't rebuild the page: pictures don't blink, a playing video goes on,
   a bar glides to its new length, and the button just tapped keeps its place. */
// drawn on after they are put in the page, so these are kept whole or replaced whole
const REDRAW_WHOLE = "svg,canvas,video,audio,iframe,input,select,textarea,.mosim";
const fieldTouched = (e) =>
  e.type === "checkbox" || e.type === "radio"
    ? e.checked !== e.defaultChecked
    : e.tagName === "SELECT"
      ? [...e.options].some((o) => o.selected !== o.defaultSelected) && e.selectedIndex > 0
      : e.value !== e.defaultValue;
function redraw(root, html) {
  // a row of the day that changes size (ticked, so it folds; the next one, so it opens) has its full size at once, and the rows
  // under it slide to their new place: a busy phone may pause the slide, but never shows a card cut in half
  const rows = motionOff() ? [] : [...root.querySelectorAll(".tr[data-r]")].map((e) => [e, e.offsetHeight]);
  const touched = [...root.querySelectorAll("input,select,textarea")].filter(fieldTouched);
  redrawIn(root, htmlToEl(html), (a, b) => a.isEqualNode(b) && !touched.some((e) => a.contains(e)));
  let by = 0;
  for (const [e, was] of rows) {
    if (!e.isConnected) continue;
    if (by)
      e.animate([{ transform: `translateY(${by}px)` }, { transform: "none" }], {
        duration: 360,
        easing: "cubic-bezier(0.2, 0.8, 0.3, 1)",
      });
    by += was - e.offsetHeight;
  }
}
function redrawIn(old, neu, same) {
  const want = [...neu.childNodes];
  let at = old.firstChild;
  want.forEach((w, i) => {
    if (at && !same(at, w)) {
      // something was taken away before it: what is wanted here is a little further on
      let k = at.nextSibling;
      while (k && !same(k, w)) k = k.nextSibling;
      if (k && k.nodeType === 1 && !want.slice(i + 1, i + 12).some((x) => same(at, x)))
        while (at !== k) at = redrawDrop(at);
    }
    if (!at) return old.append(w);
    if (same(at, w)) return void (at = at.nextSibling);
    // something was added: what is on the screen here is wanted a little further on
    if (at.nodeType === 1 && want.slice(i + 1, i + 12).some((x) => same(at, x))) return at.before(w);
    const next = at.nextSibling;
    if (at.nodeType === 1 && at.nodeName === w.nodeName && at.id === w.id && !at.matches(REDRAW_WHOLE)) {
      for (const x of [...at.attributes]) if (!w.hasAttribute(x.name)) at.removeAttribute(x.name);
      for (const x of w.attributes) if (at.getAttribute(x.name) !== x.value) at.setAttribute(x.name, x.value);
      redrawIn(at, w, same);
    } else at.replaceWith(w);
    at = next;
  });
  while (at) at = redrawDrop(at);
}
function redrawDrop(e) {
  const next = e.nextSibling;
  e.remove();
  return next;
}
