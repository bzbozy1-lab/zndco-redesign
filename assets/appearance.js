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
  // The theme reveals actual page pixels, not a colored curtain. A seeded contour
  // gives the edge uneven, heat-like lobes without filters or a perpetual render loop.
  const duration = 700;
  let active, fallbackTimer;
  const commitTheme = value => {
    chosen = value;
    try { localStorage.setItem(key, chosen); } catch {}
    apply();
  };
  const contour = (x, y, span, progression) => {
    const radius = 4 + span * progression;
    const grain = Math.min(1, radius / 55);
    const points = Array.from({length:64}, (_, i) => {
      const angle = i / 64 * 2 * Math.PI;
      const wobble = grain * (
        .076 * Math.sin(5 * angle + progression * 5) +
        .035 * Math.cos(13 * angle - progression * 9) +
        .015 * Math.sin(23 * angle + progression * 7)
      );
      const r = radius * (1 + wobble);
      return (x + Math.cos(angle) * r).toFixed(1) + 'px ' +
             (y + Math.sin(angle) * r).toFixed(1) + 'px';
    });
    return 'polygon(' + points.join(',') + ')';
  };
  const soften = value => {
    root.dataset.themeMotion = 'soften';
    clearTimeout(fallbackTimer);
    // Ensure the transitions exist before replacing the theme tokens.
    void getComputedStyle(document.body).transitionDuration;
    commitTheme(value);
    fallbackTimer = setTimeout(() => { delete root.dataset.themeMotion; }, 440);
  };
  const reveal = async (button, value) => {
    if (reduced.matches) { commitTheme(value); return; }
    if (active) return;
    if (typeof document.startViewTransition !== 'function' ||
        !window.KeyframeEffect || !('pseudoElement' in KeyframeEffect.prototype)) {
      soften(value);
      return;
    }
    delete root.dataset.motionIn; // A direct interaction wins over an unfinished entrance.
    const rect = button.getBoundingClientRect();
    const x = rect.left + rect.width / 2, y = rect.top + rect.height / 2;
    const extent = Math.hypot(Math.max(x, innerWidth - x), Math.max(y, innerHeight - y)) * 1.22;
    const firstShape = contour(x, y, extent, 0);
    root.style.setProperty('--theme-mask-start', firstShape);
    root.dataset.themeMotion = 'grain';
    let swap;
    try {
      swap = document.startViewTransition(() => commitTheme(value));
      active = swap;
      await swap.ready;
      const stages = [0, .08, .19, .35, .53, .73, .95, 1].map((step, i, steps) => ({
        clipPath: contour(x, y, extent, step),
        // Slight warmth at the growing front; the final palette stays exact.
        filter: i < 4 ? 'sepia(' + ((4 - i) * .033) + ')' : 'sepia(0)',
        offset: i / (steps.length - 1)
      }));
      root.animate(stages, {duration, easing:'cubic-bezier(.25,.7,.3,1)', fill:'both',
        pseudoElement:'::view-transition-new(root)'});
      await swap.finished;
    } catch {
      swap?.skipTransition();
      if (swap) await swap.updateCallbackDone.catch(() => {});
      if (chosen !== value) commitTheme(value);
    } finally {
      active = undefined;
      delete root.dataset.themeMotion;
      root.style.removeProperty('--theme-mask-start');
    }
  };
  reduced.addEventListener('change', event => {
    if (event.matches) active?.skipTransition();
  });
  document.addEventListener('DOMContentLoaded', () => {
    const button = document.querySelector('.theme-toggle');
    if (!button) return;
    apply();
    button.hidden = false;
    button.addEventListener('click', () => reveal(button, root.dataset.theme === 'dark' ? 'light' : 'dark'));
  }, {once:true});

})();

/* Stage short, unobscured multi-page navigation with real document links. */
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
    // Restore the current page if navigation is cancelled.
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
    const main = document.querySelector('main');
    main?.addEventListener('animationend', event => {
      if (event.target === main && event.animationName.startsWith('content-in-')) introDone();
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
      timer = setTimeout(go, kind === 'page' ? 145 : 165);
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
