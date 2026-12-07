(() => {
  const map = document.querySelector('[data-reach-map]');
  const button = map?.querySelector('[data-map-open]');
  const view = map?.querySelector('[data-map-view]');
  if (!map || !button || !view) return;
  button.hidden = false;
  button.addEventListener('click', () => {
    const source = new URL(map.dataset.mapSrc);
    if (source.origin !== 'https://www.openstreetmap.org' || source.pathname !== '/export/embed.html') return;
    const frame = document.createElement('iframe');
    frame.title = map.dataset.mapTitle;
    frame.referrerPolicy = 'no-referrer';
    frame.setAttribute('sandbox','allow-scripts allow-same-origin allow-popups');
    frame.src = source.href;
    view.append(frame);
    view.hidden = false;
    button.closest('.reach-map-placeholder').hidden = true;
    frame.focus({preventScroll:true});
  }, {once:true});
})();
