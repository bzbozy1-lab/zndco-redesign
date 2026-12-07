(() => {
  const menu = document.querySelector('.mobile-menu');
  if (!menu) return;
  const toggle = menu.querySelector('summary');
  const desktop = matchMedia('(min-width: 921px)');
  menu.addEventListener('keydown', event => {
    if (event.key !== 'Escape' || !menu.open) return;
    menu.open = false;
    toggle.focus();
  });
  menu.addEventListener('click', event => {
    if (event.target.closest('a')) menu.open = false;
  });
  document.addEventListener('click', event => {
    if (menu.open && !menu.contains(event.target)) menu.open = false;
  });
  desktop.addEventListener('change', () => {
    if (desktop.matches) menu.open = false;
  });
})();

(() => {
  // Keep a visitor at the same section when switching between paired pages.
  const link = document.querySelector('.nav-controls .lang');
  const destination = link?.getAttribute('href');
  if (!link || !destination) return;
  const sync = () => {
    const hash = window.location.hash;
    const valid = /^#[a-z][a-z0-9-]{0,47}$/.test(hash) && document.getElementById(hash.slice(1));
    link.setAttribute('href', destination + (valid ? hash : ''));
  };
  window.addEventListener('hashchange', sync);
  window.addEventListener('pageshow', sync);
  sync();
})();

(() => {
  const menu = document.querySelector('.media-menu');
  const trigger = menu?.querySelector('summary');
  if (!menu || !trigger) return;
  document.addEventListener('pointerdown', (event) => {
    if (menu.open && !menu.contains(event.target)) menu.open = false;
  });
  menu.addEventListener('focusout', (event) => {
    if (!menu.contains(event.relatedTarget)) menu.open = false;
  });
  menu.addEventListener('keydown', (event) => {
    if (!menu.open || event.key !== 'Escape') return;
    event.preventDefault();
    menu.open = false;
    trigger.focus();
  });
})();
