/* Keep the whole portfolio available without JavaScript. */
(() => {
  const controls = document.querySelector('[data-proj-controls]');
  if (!controls) return;
  const cards = [...document.querySelectorAll('[data-proj-case]')];
  const buttons = [...controls.querySelectorAll('[data-proj-filter]')];
  const count = controls.querySelector('[data-proj-count]');
  const numbers = new Intl.NumberFormat(document.documentElement.lang || 'ar');
  function show(active) {
    const key = active.dataset.projFilter;
    buttons.forEach(btn => btn.setAttribute('aria-pressed', String(btn === active)));
    let shown = 0;
    for (const card of cards) {
      card.hidden = key !== 'all' && !card.dataset.projCase.split(' ').includes(key);
      if (!card.hidden) shown++;
    }
    count.textContent = numbers.format(shown);
  }
  controls.addEventListener('click', (event) => {
    const choice = event.target.closest('button[data-proj-filter]');
    if (choice) show(choice);
  });
  show(buttons[0]);
  controls.hidden = false;
})();
