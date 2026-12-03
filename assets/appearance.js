/* Before CSS: resolve the saved theme without a flash and classify native navigations. */
(() => {
  'use strict';
  const root = document.documentElement;
  const scheme = matchMedia('(prefers-color-scheme: dark)');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  const key = 'zndco-theme';
  let chosen;
  try { chosen = localStorage.getItem(key); } catch {}
  const explicit = () => chosen === 'dark' || chosen === 'light';
  const apply = () => {
    root.dataset.theme = explicit() ? chosen : scheme.matches ? 'dark' : 'light';
    document.querySelector('meta[name="theme-color"]').content = root.dataset.theme === 'dark' ? '#0b1017' : '#f8faf9';
    document.querySelector('.theme-toggle')?.setAttribute('aria-pressed', String(root.dataset.theme === 'dark'));
  };
  apply();
  scheme.addEventListener('change', apply);
  window.addEventListener('storage', event => {
    if (event.key === key || event.key === null) {
      chosen = event.newValue;
      apply();
    }
  });
  window.addEventListener('pageshow', () => {
    try { chosen = localStorage.getItem(key) ?? chosen; } catch {}
    apply();
  });
  document.addEventListener('DOMContentLoaded', () => {
    const button = document.querySelector('.theme-toggle');
    if (!button) return;
    apply();
    button.hidden = false;
    button.addEventListener('click', () => {
      chosen = root.dataset.theme === 'dark' ? 'light' : 'dark';
      try { localStorage.setItem(key, chosen); } catch {}
      apply();
    });
  }, {once:true});

  const native = 'onpageswap' in window && 'onpagereveal' in window;
  const language = url => /\/en\/[^/]*$/.test(url.pathname) ? 'en' : 'ar';
  const classify = (from, to) => language(from) === language(to)
    ? 'page' : language(to) === 'ar' ? 'language-ar' : 'language-en';
  const mode = 'zndco-navigation';
  let arrival;
  try {
    const pending = JSON.parse(sessionStorage.getItem(mode));
    sessionStorage.removeItem(mode);
    if (pending?.to === location.href && Date.now() - pending.time < 15000 &&
        ['page','language-ar','language-en'].includes(pending.kind)) arrival = pending.kind;
    if (!sessionStorage.getItem('zndco-entry-seen')) {
      sessionStorage.setItem('zndco-entry-seen', '1');
      if (!location.hash && !arrival) root.dataset.arrival = 'entry';
    }
  } catch {}
  if (reduced.matches) delete root.dataset.arrival;
  else if (arrival) root.dataset.arrival = arrival;
  if (native) {
    const setStyle = (event, activation) => {
      delete root.dataset.native;
      if (!event.viewTransition) return;
      if (reduced.matches) { event.viewTransition.skipTransition(); return; }
      const from = activation?.from?.url;
      const to = activation?.entry?.url;
      if (from && to) {
        const kind = classify(new URL(from), new URL(to));
        root.dataset.native = kind;
        delete root.dataset.arrival; // Don't double-animate a native transition.
      }
    };
    addEventListener('pageswap', event => setStyle(event, event.activation));
    addEventListener('pagereveal', event => setStyle(event, window.navigation?.activation));
  }
  // Preserve real links, anchors, history, modifier clicks and the browser's loading behavior.
  document.addEventListener('click', event => {
    if (event.defaultPrevented || event.button !== 0 || event.ctrlKey || event.metaKey ||
        event.altKey || event.shiftKey || reduced.matches) return;
    const link = event.target.closest?.('a[href]');
    if (!link || (link.target && link.target !== '_self') || link.hasAttribute('download')) return;
    const from = new URL(location.href), to = new URL(link.href);
    if (!['https:', 'http:', 'file:'].includes(to.protocol) || from.origin !== to.origin ||
        from.protocol !== to.protocol || (to.pathname === from.pathname && to.search === from.search)) return;
    try { sessionStorage.setItem(mode, JSON.stringify({to:to.href,kind:classify(from,to),time:Date.now()})); } catch {}
  });
  addEventListener('pagehide', () => { delete root.dataset.arrival; });
})();
