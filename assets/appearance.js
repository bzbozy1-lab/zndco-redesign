/* Before CSS: resolve the saved theme without a flash and apply the saved color scheme. */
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

})();

/* Stage real multi-page navigation, rather than relying on an optional snapshot API. */
(() => {
  'use strict';
  const root = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const key = 'zndco-motion-v2';
  const pathLang = url => /\/en\/[^/]*$/.test(url.pathname) ? 'en' : 'ar';
  const current = new URL(location.href);
  const kinds = new Set(['page', 'language-ar', 'language-en']);
  let ready = false, destination, timer;
  try {
    const pending = JSON.parse(sessionStorage.getItem(key));
    sessionStorage.removeItem(key);
    const isArrival = pending?.to === current.href &&
      Date.now() - pending.time < 45000 && kinds.has(pending.kind);
    const nav = performance.getEntriesByType('navigation')[0];
    const firstView = !sessionStorage.getItem('zndco-welcome-seen-v2');
    sessionStorage.setItem('zndco-welcome-seen-v2', '1');
    let referredFromSite = false;
    try { referredFromSite = new URL(document.referrer).origin === current.origin; } catch {}
    if (!reduce.matches) {
      if (isArrival) root.dataset.motionIn = pending.kind;
      else if (nav?.type !== 'back_forward' && !current.hash &&
        (firstView || !referredFromSite || nav?.type === 'reload') && /\/(?:index\.html)?$/.test(current.pathname)) {
        root.dataset.motionIn = 'entry';
      }
    }
    ready = true;
  } catch {
    // Keep regular link behavior when browser storage is unavailable.
  }

  const go = () => {
    if (!destination) return;
    const next = destination;
    destination = undefined;
    clearTimeout(timer);
    location.assign(next);
    // Clear the old overlay if leaving is cancelled (e.g. browser dialog).
    setTimeout(() => { delete root.dataset.motionOut; }, 1050);
  };

  const install = () => {
    const screen = document.querySelector('.motion-screen');
    if (!screen) return;
    const introDone = () => { delete root.dataset.motionIn; };
    // CSS also hides the overlay at the last frame; this removes stale state.
    screen.addEventListener('animationend', event => {
      if (event.target === screen && event.animationName.startsWith('motion-clear')) introDone();
    });
    setTimeout(introDone, 1550);

    document.addEventListener('click', event => {
      if (!ready || reduce.matches || event.defaultPrevented || event.button !== 0 ||
          event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      const link = event.target.closest?.('a[href]');
      if (!link || (link.target && link.target !== '_self') || link.hasAttribute('download')) return;
      const to = new URL(link.href);
      if (!/^https?:$/.test(to.protocol) || to.origin !== current.origin ||
          to.pathname === location.pathname || !/\.html$/.test(to.pathname)) return;
      if (destination) { event.preventDefault(); return; }

      const kind = pathLang(current) === pathLang(to) ? 'page' : 'language-' + pathLang(to);
      try {
        sessionStorage.setItem(key, JSON.stringify({to:to.href,kind,time:Date.now()}));
      } catch { return; }
      event.preventDefault();
      introDone();
      destination = to.href;
      root.dataset.motionOut = kind;
      timer = setTimeout(go, kind === 'page' ? 295 : 350);
    });

    reduce.addEventListener('change', event => {
      if (event.matches) {
        introDone();
        delete root.dataset.motionOut;
        go();
      }
    });
    addEventListener('pageshow', event => {
      if (!event.persisted) return;
      introDone();
      delete root.dataset.motionOut;
    });
  };
  document.addEventListener('DOMContentLoaded', install, {once:true});
})();
