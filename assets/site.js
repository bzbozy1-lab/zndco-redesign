(() => {
  'use strict';
  const stage = document.querySelector('[data-entrance]');
  if (!stage || typeof window.matchMedia !== 'function') return;
  const media = matchMedia('(prefers-reduced-motion: reduce)');
  const pieces = ['.a','.b','.slit','.axis'].map(selector => stage.querySelector(selector));
  if (media.matches || pieces.some(piece => !piece?.animate)) return;
  try {
    if (sessionStorage.getItem('zndco-entrance-v1')) return;
    sessionStorage.setItem('zndco-entrance-v1', '1');
  } catch { return; } // The authored final frame stays visible.
  const [a,b,slit,axis] = pieces;
  const ease = 'cubic-bezier(.16,1,.3,1)';
  const tracks = [
    a.animate([{transform:'translate(42px,-42px)',opacity:0},{transform:'translate(0,0)',opacity:1}],{duration:710,easing:ease}),
    b.animate([{transform:'translate(-42px,42px)',opacity:0},{transform:'translate(0,0)',opacity:1}],{duration:690,delay:80,fill:'backwards',easing:ease}),
    slit.animate([{transform:'translate(34%,34%)',opacity:0},{transform:'translate(12%,12%)',opacity:.8,offset:.24},{transform:'translate(-34%,-34%)',opacity:0}],{duration:730,delay:25,easing:ease}),
    axis.animate([{opacity:.20},{opacity:.65}],{duration:770,easing:'ease-out'})
  ];
  const stop = () => tracks.forEach(track => track.cancel());
  const preference = () => { if (media.matches) stop(); };
  media.addEventListener('change', preference);
  window.addEventListener('pagehide', stop, {once:true});
  Promise.allSettled(tracks.map(track => track.finished)).then(() => media.removeEventListener('change', preference));
})();

(() => {
  const menu = document.querySelector('.mobile-menu');
  if (!menu) return;
  const toggle = menu.querySelector('summary');
  const desktop = matchMedia('(min-width: 761px)');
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
