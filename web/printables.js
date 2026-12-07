// Topic filter on the printables pages: a button shows only the cards of one topic. Without script every card stays visible.
document.querySelectorAll('.fchips').forEach((bar) => {
  bar.hidden = false;
  bar.addEventListener('click', (e) => {
    const b = e.target.closest('button');
    if (!b) return;
    bar.querySelectorAll('button').forEach((x) => x.setAttribute('aria-pressed', String(x === b)));
    const t = b.dataset.topic;
    document.querySelectorAll('.pcard').forEach((c) => (c.hidden = !!t && c.dataset.topic !== t));
    document.querySelectorAll('[data-count]').forEach((n) => {
      const g = document.querySelector(n.dataset.count);
      n.textContent = g.querySelectorAll('.pcard:not([hidden])').length;
    });
  });
});
