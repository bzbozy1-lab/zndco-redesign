/* Progressive enhancement: no scroll interception and no content hidden before JS. */
(() => {
  const page = document.querySelector('.ab');
  if (!page || !('IntersectionObserver' in window)) return;
  const links = [...page.querySelectorAll('.ab-toc a')];
  const sections = links.map(link => document.getElementById(link.hash.slice(1)));
  const story = page.querySelector('.ab-story');
  const chapters = [...page.querySelectorAll('[data-ab-chapter]')];
  const frames = [...page.querySelectorAll('[data-ab-frame]')];
  const meter = page.querySelector('[data-ab-index]');
  const reduced = matchMedia('(prefers-reduced-motion:reduce)');
  let currentSection = -1, currentChapter = -1, queued = false;
  const clamp = n => Math.max(0, Math.min(1, n));
  const atGuide = (items, guide) => {
    let result = 0;
    items.forEach((item, i) => {
      if (item.getBoundingClientRect().top <= guide) result = i;
    });
    return result;
  };

  const update = () => {
    queued = false;
    // Read first, then write to avoid forced recalculations while scrolling.
    const guide = innerHeight * .43;
    const root = document.documentElement;
    const extent = Math.max(1, root.scrollHeight - innerHeight);
    const pageProgress = clamp(scrollY / extent);
    const storyRect = story.getBoundingClientRect();
    const storyProgress = clamp((guide - storyRect.top) / storyRect.height);
    let section = atGuide(sections, guide);
    if (pageProgress > .995) section = sections.length - 1;
    const chapter = atGuide(chapters, guide);
    if (!reduced.matches) {
      page.style.setProperty('--ab-page-progress', pageProgress.toFixed(3));
      story.style.setProperty('--ab-story-progress', storyProgress.toFixed(3));
    }
    if (currentSection !== section) {
      if (currentSection >= 0) links[currentSection].removeAttribute('aria-current');
      links[section].setAttribute('aria-current', 'location');
      currentSection = section;
    }
    if (currentChapter !== chapter) {
      if (currentChapter >= 0) {
        frames[currentChapter].removeAttribute('data-ab-current');
        frames[currentChapter].removeAttribute('data-ab-enter');
        chapters[currentChapter].removeAttribute('data-ab-current');
      }
      chapters[chapter].setAttribute('data-ab-current', '');
      frames[chapter].setAttribute('data-ab-current', '');
      if (currentChapter >= 0 && !reduced.matches) frames[chapter].setAttribute('data-ab-enter', '');
      meter.textContent = String(chapter + 1).padStart(2, '0') + ' / ' + String(chapters.length).padStart(2, '0');
      currentChapter = chapter;
    }
  };

  const schedule = () => {
    if (!queued) { queued = true; requestAnimationFrame(update); }
  };
  const reveal = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) continue;
      if (!reduced.matches && !entry.target.matches(':focus-within')) entry.target.setAttribute('data-ab-play', '');
      reveal.unobserve(entry.target);
    }
  }, {threshold:.2});

  page.setAttribute('data-ab-enhanced', '');
  page.querySelectorAll('[data-ab-reveal]').forEach(el => reveal.observe(el));
  addEventListener('scroll', schedule, {passive:true});
  addEventListener('resize', schedule, {passive:true});
  addEventListener('hashchange', schedule);
  addEventListener('pageshow', schedule);
  reduced.addEventListener('change', schedule);
  document.fonts?.ready.then(schedule);
  schedule();
})();
