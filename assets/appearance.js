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

/* Hand a visitor from the clicked element to the next page without a curtain. */
(() => {
  'use strict';
  const root = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)');
  const key = 'zndco-motion-v5';
  const roundTrip = value => {
    try {
      const url=new URL(value);
      return url.origin+url.pathname.replace(/\/index\.html$/, '/')+url.search+url.hash;
    } catch { return null; }
  };
  const pathLang = url => /\/en\/[^/]*$/.test(url.pathname) ? 'en' : 'ar';
  const current = new URL(location.href);
  const kinds = new Set(['page','language-ar','language-en']);
  let ready = false, destination, timer, arrival, cleanupBridge, source, departureCue, arrivalCue;
  try {
    const pending = JSON.parse(sessionStorage.getItem(key));
    sessionStorage.removeItem(key);
    const isArrival = roundTrip(pending?.to) === roundTrip(current.href) &&
      Date.now() - pending.time < 45000 && kinds.has(pending.kind);
    const nav = performance.getEntriesByType('navigation')[0];
    const firstView = !sessionStorage.getItem('zndco-welcome-seen-v2');
    sessionStorage.setItem('zndco-welcome-seen-v2', '1');
    let referredFromSite = false;
    try { referredFromSite = new URL(document.referrer).origin === current.origin; } catch {}
    if (!reduce.matches) {
      if (isArrival) {
        arrival = pending;
        root.dataset.motionIn = pending.kind;
      } else if (nav?.type !== 'back_forward' && !current.hash &&
        (firstView || !referredFromSite || nav?.type === 'reload') && /\/(?:index\.html)?$/.test(current.pathname)) {
        root.dataset.motionIn = 'entry';
      }
    }
    ready = true;
  } catch {}

  const clearOut = () => {
    source?.removeAttribute('data-motion-source');
    departureCue?.remove();
    departureCue = undefined;
    delete root.dataset.motionOut;
    root.style.removeProperty('--nav-exit-x');
  };
  const go = () => {
    if (!destination) return;
    const next = destination;
    destination = undefined;
    clearTimeout(timer);
    location.assign(next);
    setTimeout(clearOut, 1000);
  };

  const svgNode = name => document.createElementNS('http://www.w3.org/2000/svg', name);
  const bridge = (origin, heading) => {
    if (!origin || current.hash || !heading?.animate || reduce.matches) return;
    const {x,y,size,w,h,sector} = origin;
    if (![x,y,size,w,h].every(Number.isFinite) || x<0 || y<0 || x>w || y>h ||
        Math.abs(innerWidth-w)>56 || Math.abs(innerHeight-h)>110) return;
    const seal = sector ? document.querySelector('.sd-seal,.ct-seal') : null;
    const target = (seal ?? heading).getBoundingClientRect();
    const finalX = seal ? target.left + target.width / 2
      : root.dir === 'rtl' ? target.right - 8 : target.left + 8;
    const finalY = seal ? target.top + target.height / 2 : target.bottom + 3;
    if (finalY<0 || finalY>innerHeight-6) return;
    const bend = Math.round(x + (finalX-x)*.67);
    const ink = svgNode('svg');
    ink.classList.add('route-ink');
    ink.setAttribute('aria-hidden','true');
    ink.setAttribute('focusable','false');
    const path = svgNode('path');
    path.setAttribute('d','M'+x+','+y+' C'+bend+','+y+' '+bend+','+finalY+' '+finalX+','+finalY);
    path.setAttribute('pathLength','100');
    ink.append(path);
    document.body.append(ink);
    const travel = path.animate([
      {strokeDasharray:'1 100',strokeDashoffset:'0',opacity:.36},
      {strokeDasharray:'56 100',strokeDashoffset:'0',opacity:1,offset:.35},
      {strokeDasharray:'42 100',strokeDashoffset:'-54',opacity:.88,offset:.72},
      {strokeDasharray:'2 100',strokeDashoffset:'-98',opacity:0}
    ], {duration:785,easing:'cubic-bezier(.22,.62,.31,1)',fill:'both'});
    const spark=svgNode('circle');
    spark.setAttribute('r','4.5');
    spark.classList.add('route-spark');
    ink.append(spark);
    const length=path.getTotalLength();
    const trace=Array.from({length:19},(_,i)=>{
      const t=i/18, point=path.getPointAtLength(length*t);
      return {transform:'translate('+point.x+'px,'+point.y+'px)',opacity:i===18?0:1};
    });
    const sweep=spark.animate(trace,{duration:660,easing:'cubic-bezier(.22,.62,.31,1)',fill:'both'});
    let badge, flight;
    if (seal) {
      const mark = seal.querySelector('svg');
      if(mark) {
        const square = Math.max(25, Math.min(target.width, target.height));
        const scale = Math.max(.88,Math.min(1.42,size/square));
        const start = 'translate('+ (x-finalX)+'px,'+(y-finalY)+'px) scale('+scale+')';
        const mid = 'translate('+ ((x-finalX)*.24)+'px,'+((y-finalY)*.27-13)+'px) scale(1.03)';
        badge = document.createElement('span');
        badge.className='route-badge';
        badge.setAttribute('aria-hidden','true');
        Object.assign(badge.style,{left:(finalX-square/2)+'px',top:(finalY-square/2)+'px',width:square+'px',height:square+'px',
          background:getComputedStyle(seal).backgroundColor,color:getComputedStyle(seal).color});
        const icon = mark.cloneNode(true);
        const originalPaths = mark.querySelectorAll('path');
        icon.querySelectorAll('path').forEach((p,i)=>{p.style.fill=getComputedStyle(originalPaths[i]).fill});
        badge.append(icon);
        document.body.append(badge);
        seal.classList.add('route-target-hidden');
        flight=badge.animate([{transform:start,opacity:.94},{transform:mid,opacity:1,offset:.62},
          {transform:'translate(0,0) scale(1)',opacity:1,offset:.88},{transform:'none',opacity:0}],
          {duration:720,easing:'cubic-bezier(.22,.7,.3,1)',fill:'both'});
        flight.finished.then(()=>seal.classList.remove('route-target-hidden'),()=>{});
      }
    }
    const dispose = () => {
      seal?.classList.remove('route-target-hidden');
      flight?.cancel();
      travel.cancel();
      sweep.cancel();
      badge?.remove();
      ink.remove();
      cleanupBridge=undefined;
    };
    cleanupBridge=dispose;
    travel.finished.then(dispose,dispose);
  };

  // Keep the two route stops in the same place across the document handoff.
  const cleanLabel = value => String(value || '').replace(/\s+/g, ' ').trim();
  const routeNames = {
    'index': ['الرئيسية','Home'], 'about': ['من نحن','About'],
    'sectors': ['القطاعات','Sectors'], 'projects': ['المشاريع','Projects'],
    'catering': ['التموين الغذائي والإعاشة','Food catering'],
    'construction': ['المقاولات والبنية التحتية','Construction & infrastructure'],
    'logistics': ['الإمداد واللوجستيات','Supply & logistics'],
    'fleet': ['المركبات والمعدات','Vehicles & equipment'],
    'hospitality': ['الضيافة والتجزئة','Hospitality & retail'],
    'careers': ['التوظيف','Careers'], 'contact': ['تواصل معنا','Contact'],
    'brand': ['الهوية البصرية','Visual identity'], 'news': ['الأخبار','News'],
    'achievements': ['الإنجازات','Achievements']
  };
  const routeLabel = value => {
    const file = new URL(value).pathname.split('/').pop()?.replace(/\.html$/,'') || 'index';
    return routeNames[file]?.[root.lang === 'ar' ? 0 : 1];
  };
  const cue = (from, to, phase) => {
    const ar = root.lang === 'ar';
    const marker = document.createElement('div');
    marker.className = 'route-cue';
    marker.dataset.phase = phase;
    marker.setAttribute('aria-hidden','true'); // The document title remains the accessible announcement.
    const stop = (role, caption, value) => {
      const el = document.createElement('span');
      el.className = 'route-stop route-stop--' + role;
      const name = document.createElement('small');
      name.textContent = caption;
      const text = document.createElement('strong');
      text.textContent = value;
      el.append(name, text);
      return el;
    };
    const glyph = svgNode('svg');
    glyph.classList.add('route-cue__glyph');
    glyph.setAttribute('viewBox','0 0 28 28');
    glyph.setAttribute('focusable','false');
    for (const [part,d] of [
      ['frame','M3 10V5h6M19 23h6v-5'],
      ['arrow','M8 14h12m-4-4 4 4-4 4'],
      ['check','m8 14 4 4 8-9']
    ]) {
      const path=svgNode('path');
      path.classList.add('route-cue__'+part);
      path.setAttribute('d',d);
      glyph.append(path);
    }
    const track = document.createElement('span');
    track.className = 'route-cue__track';
    marker.append(stop('from',ar?'من':'From',from), glyph, stop('to',ar?'إلى':'To',to), track);
    document.body.append(marker);
    return marker;
  };

  const install = () => {
    const screen = document.querySelector('.motion-screen');
    if (!screen) return;
    let clearTimer;
    const clearIn = () => {
      clearTimeout(clearTimer);
      delete root.dataset.motionIn;
      cleanupBridge?.();
      arrivalCue?.remove();
      arrivalCue = undefined;
    };
    screen.addEventListener('animationend', event => {
      if (event.target === screen && event.animationName.startsWith('motion-clear')) clearIn();
    });
    const markTargets = () => {
      const hash=location.hash;
      const activeSection = hash && document.getElementById(hash.slice(1));
      const heading = (activeSection
        ? (activeSection.matches('h1,h2,h3') ? activeSection : activeSection.querySelector('h2,h3'))
        : null) ?? document.querySelector('main h1');
      if (!heading) return;
      document.querySelectorAll('[data-route-heading],[data-route-copy],[data-route-actions],[data-route-media]').forEach(el=>{
        ['data-route-heading','data-route-copy','data-route-actions','data-route-media'].forEach(name=>el.removeAttribute(name));
      });
      heading.dataset.routeHeading='';
      const copy=heading.nextElementSibling;
      const detail=copy?.matches('p') ? copy : null;
      if(detail) detail.dataset.routeCopy='';
      const extras=detail?.nextElementSibling ?? copy;
      if(extras?.matches('.actions,.sd-actions,.ct-actions')) extras.dataset.routeActions='';
      const hero=heading.closest('.hero,.sd-hero,.ct-hero,.company-hero');
      const media=hero?.querySelector('.stage,.sd-figure,.ct-photo,.company-hero__art');
      if(media) media.dataset.routeMedia='';
      return heading;
    };

    const heading=markTargets();
    addEventListener('hashchange',markTargets);
    if (arrival && heading) {
      if(arrival.kind==='page') {
        const from = cleanLabel(arrival.fromLabel);
        const label = routeLabel(current.href) || cleanLabel(heading.textContent);
        if (from && label) arrivalCue = cue(from,label,'arrive');
        requestAnimationFrame(()=>{
          if(root.dataset.motionIn==='page') bridge(arrival.origin,heading);
        });
        clearTimer = setTimeout(clearIn, 1420);
      } else clearTimer = setTimeout(clearIn, 1040);
    } else clearTimer = setTimeout(clearIn, 1550);

    document.addEventListener('click', event => {
      if (event.target.closest?.('.theme-toggle')) {
        if (root.dataset.motionIn === 'page') clearIn();
        else cleanupBridge?.();
        return;
      }
      if (!ready || reduce.matches || event.defaultPrevented || event.button !== 0 ||
          event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      const link = event.target.closest?.('a[href]');
      if (!link || (link.target && link.target !== '_self') || link.hasAttribute('download')) return;
      const to = new URL(link.href);
      if (!/^https?:$/.test(to.protocol) || to.origin !== current.origin ||
          to.pathname === location.pathname || !/\.html$/.test(to.pathname)) return;
      if (destination) { event.preventDefault(); return; }
      const kind = pathLang(current) === pathLang(to) ? 'page' : 'language-' + pathLang(to);
      let origin;
      if(kind==='page'){
        const icon=link.querySelector('[data-pictogram]');
        const r=(icon??link).getBoundingClientRect();
        origin={x:r.left+r.width/2,y:r.top+r.height/2,size:Math.min(r.width,r.height),
          w:innerWidth,h:innerHeight,sector:!!icon};
      }
      const fromLabel = kind==='page' ? routeLabel(current.href) : undefined;
      try { sessionStorage.setItem(key, JSON.stringify({to:to.href,kind,time:Date.now(),origin,fromLabel})); }
      catch { return; }
      event.preventDefault();
      clearIn();
      destination = to.href;
      root.dataset.motionOut = kind;
      if (kind.startsWith('language-')) {
        root.style.setProperty('--nav-exit-x',kind==='language-en'?'26px':'-26px');
      }
      source=kind==='page' ? link : null;
      if(source) {
        source.dataset.motionSource='';
        const label = routeLabel(to.href) || cleanLabel(source.getAttribute('aria-label') || source.textContent);
        if (fromLabel && label) departureCue = cue(fromLabel,label,'depart');
      }
      timer=setTimeout(go,kind==='page' ? 220 : 225);
    }, {capture:true});

    reduce.addEventListener('change', event => {
      if(event.matches){ clearIn(); clearOut(); go(); }
    });
    addEventListener('pagehide',()=>{ clearIn(); clearOut(); });
    addEventListener('pageshow',event=>{
      if(event.persisted){ clearIn(); clearOut(); }
    });
  };
  document.addEventListener('DOMContentLoaded', install, {once:true});
})();
