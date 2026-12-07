/* Inline first-paint settings. Interactive behavior is loaded with defer. */
(() => {
  const root = document.documentElement;
  let theme;
  try { theme = localStorage.getItem('zndco-theme'); } catch {}
  root.dataset.theme = (theme === 'light' || theme === 'dark') ? theme :
    matchMedia('(prefers-color-scheme: dark)').matches ? 'dark' : 'light';
  const themeColor = document.querySelector('meta[name="theme-color"]');
  if (themeColor) themeColor.content = root.dataset.theme === 'dark' ? '#0b1017' : '#f8faf9';

  const normalize = value => {
    try {
      const url = new URL(value);
      return url.origin + url.pathname.replace(/\/index\.html$/, '/') + url.search + url.hash;
    } catch { return null; }
  };
  const current = new URL(location.href);
  const state = {ready:false, arrival:null};
  try {
    const pending = JSON.parse(sessionStorage.getItem('zndco-motion-v5'));
    sessionStorage.removeItem('zndco-motion-v5');
    const first = !sessionStorage.getItem('zndco-welcome-seen-v2');
    sessionStorage.setItem('zndco-welcome-seen-v2','1');
    let internal = false;
    try { internal = new URL(document.referrer).origin === current.origin; } catch {}
    const nav = performance.getEntriesByType('navigation')[0]?.type;
    if (!matchMedia('(prefers-reduced-motion: reduce)').matches) {
      if (normalize(pending?.to) === normalize(current.href) &&
          Date.now() - pending.time < 45000 &&
          ['page','language-ar','language-en'].includes(pending.kind)) {
        state.arrival = pending;
        root.dataset.motionIn = pending.kind;
      } else if (nav !== 'back_forward' && !current.hash &&
                 (first || !internal || nav === 'reload') && /\/(?:index\.html)?$/.test(current.pathname)) {
        root.dataset.motionIn = 'entry';
      }
    }
    state.ready = true;
  } catch {}
  window.zndcoFirstPaint = state;
})();
