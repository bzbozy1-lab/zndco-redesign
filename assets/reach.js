(() => {
  const map = document.querySelector('[data-reach-map]');
  const button = map?.querySelector('[data-map-open]');
  const view = map?.querySelector('[data-map-view]');
  if (!map || !button || !view) return;
  const base = new URL('./vendor/leaflet/',document.currentScript.src);
  const ar = document.documentElement.lang === 'ar';
  const label = button.textContent;
  const load = (type,file) => new Promise((resolve,reject)=>{
    const el = document.createElement(type);
    if (type === 'link') { el.rel = 'stylesheet'; el.href = new URL(file,base).href; }
    else el.src = new URL(file,base).href;
    el.addEventListener('load',resolve,{once:true});
    el.addEventListener('error',()=>{el.remove();reject(new Error(file))},{once:true});
    document.head.append(el);
  });
  let assets, instance;
  button.hidden = false;
  button.addEventListener('click', async () => {
    if (instance) return;
    button.disabled = true;
    button.textContent = ar ? 'جاري تحميل الخريطة…' : 'Loading map…';
    try {
      assets ??= Promise.all([load('link','leaflet.css'),load('script','leaflet.js')]);
      await assets;
      view.hidden = false;
      instance = window.L.map(view,{scrollWheelZoom:false,minZoom:10,maxZoom:16,zoomControl:false})
        .setView([24.1554,47.3346],12);
      window.L.control.zoom({position:'topleft',zoomInTitle:ar?'تكبير':'Zoom in',zoomOutTitle:ar?'تصغير':'Zoom out'}).addTo(instance);
      window.L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{
        attribution:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap contributors</a>',
        keepBuffer:1, updateWhenIdle:true
      }).addTo(instance);
      button.closest('.reach-map-placeholder').hidden = true;
      view.focus({preventScroll:true});
    } catch {
      instance?.remove(); instance = undefined;
      view.hidden = true; assets = undefined; button.disabled = false; button.textContent=label;
      map.querySelector('[data-map-status]').textContent = ar ?
        'تعذّر تحميل الخريطة هنا. استخدم الرابط أسفلها.' : 'The map could not load here. Use the link below.';
    }
  });
})();
