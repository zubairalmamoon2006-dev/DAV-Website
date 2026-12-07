// DAV motion layer: scroll reveals that fade in and out, word-by-word headings, a scroll progress line,
// hero parallax, count-ups, a cursor glow and ring, magnetic buttons, card spotlights and soft page transitions.
// Everything rests under prefers-reduced-motion; cursor effects run only with a fine pointer.
(function () {
  const d = document.documentElement;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const fine = matchMedia('(hover: hover) and (pointer: fine)').matches;
  if (reduce) return;
  d.classList.add('fx');

  /* ---------- page transitions: fade in on load, fade out on internal navigation ---------- */
  requestAnimationFrame(() => d.classList.add('fx-ready'));
  addEventListener('pageshow', e => { if (e.persisted) d.classList.remove('fx-leaving'); });
  document.addEventListener('click', e => {
    const a = e.target.closest('a[href]');
    if (!a || e.defaultPrevented || e.metaKey || e.ctrlKey || e.shiftKey || a.target === '_blank') return;
    const url = new URL(a.href, location.href);
    if (url.origin !== location.origin || !/\.html$|\/$/.test(url.pathname) || (url.pathname === location.pathname && url.hash)) return;
    e.preventDefault();
    d.classList.add('fx-leaving');
    setTimeout(() => { location.href = url.href; }, 320);
  });

  /* ---------- headings: split into words that rise in turn ---------- */
  document.querySelectorAll('main section:not(.hero):not([data-moment]) h2, .closing__cta h2').forEach(h => {
    const walk = (node) => {
      [...node.childNodes].forEach(n => {
        if (n.nodeType === 3) {
          const frag = document.createDocumentFragment();
          n.textContent.split(/(\s+)/).forEach(w => {
            if (!w) return;
            if (/^\s+$/.test(w)) { frag.append(w); return; }
            const s = document.createElement('span'); s.className = 'fx-w'; s.innerHTML = '<span></span>'; s.firstChild.textContent = w; frag.append(s);
          });
          n.replaceWith(frag);
        } else if (n.nodeType === 1) walk(n);
      });
    };
    walk(h);
    h.querySelectorAll('.fx-w > span').forEach((s, i) => s.style.setProperty('--i', i));
    h.classList.add('fx-split', 'fx-r');
  });

  /* ---------- reveal targets, staggered within their group ---------- */
  const groups = [
    '.section-head p', '.grid > .card', '.people > .who', '.rows > li', '.domain-list > li', '.facts > div',
    '.proj .grid > div', '#how .grid > div', '#story .grid > div', '#domains .grid > *', '#reach .grid > div',
    '.mates > .mate', '.who-we > *',
    '.ed-years > .ed-year', '.ed-stats > div', '.ed-about__text > p', '.ed-head', '.guides > li', '.mates__label', '.empty', '.closing__links .grid > div', '.closing__cta .btn', '.closing__cta .t-lead', '.footer__legal',
  ];
  document.querySelectorAll(groups.join(',')).forEach(el => {
    if (el.closest('.hero') || el.closest('[data-moment]')) return;
    const sib = [...el.parentElement.children].filter(c => c.matches(groups.join(',')));
    el.style.setProperty('--d', Math.min(sib.indexOf(el), 8) * 80 + 'ms');
    el.classList.add('fx-r');
  });
  // in when it comes up from below, out again when it leaves below (scrolling back up), so it plays both ways
  const io = new IntersectionObserver(entries => {
    for (const e of entries) {
      if (e.isIntersecting) e.target.classList.add('is-in');
      else if (e.boundingClientRect.top > 0) e.target.classList.remove('is-in');
    }
  }, { rootMargin: '0px 0px -8% 0px', threshold: 0.12 });
  document.querySelectorAll('.fx-r').forEach(el => io.observe(el));

  /* ---------- count-ups on figures (1,000+ / 640 / 5,000+) ---------- */
  const nums = [...document.querySelectorAll('.facts dd, .hero__facts dd, .hero-facts dd')].filter(dd => /^\d[\d,]*\+?$/.test(dd.textContent.trim()));
  const cio = new IntersectionObserver(entries => entries.forEach(e => {
    if (!e.isIntersecting) return; cio.unobserve(e.target);
    const el = e.target, txt = el.textContent.trim(), end = parseInt(txt.replace(/\D/g, ''), 10), plus = txt.endsWith('+');
    if (end < 10 || end === 2018) return;
    const t0 = performance.now(), dur = 1300;
    const tick = now => {
      const k = Math.min(1, (now - t0) / dur), v = Math.round(end * (1 - Math.pow(1 - k, 3)));
      el.textContent = v.toLocaleString('en-IN') + (plus ? '+' : '');
      if (k < 1) requestAnimationFrame(tick); else el.textContent = txt;
    };
    requestAnimationFrame(tick);
  }), { threshold: .6 });
  nums.forEach(n => cio.observe(n));

  /* ---------- scroll: progress line, hero parallax and fade-out ---------- */
  const bar = document.createElement('div'); bar.className = 'fx-progress'; bar.setAttribute('aria-hidden', 'true'); document.body.append(bar);
  const hero = document.querySelector('.hero');
  const heroText = hero && hero.querySelector('.hero__c, .hero__in > div:first-child');
  const heroWin = hero && hero.querySelector('.hero__window, .hero__facts');
  let ticking = false;
  const onScroll = () => {
    ticking = false;
    const y = scrollY, max = document.documentElement.scrollHeight - innerHeight;
    bar.style.transform = `scaleX(${max > 0 ? y / max : 0})`;
    if (hero && y < innerHeight * 1.2) {
      const k = Math.min(1, y / (innerHeight * .8));
      if (heroText) { heroText.style.translate = `0 ${y * .35}px`; heroText.style.opacity = String(1 - k * 1.1); }
      if (heroWin) { heroWin.style.translate = `0 ${y * .12}px`; heroWin.style.scale = String(1 - k * .04); }
    }
  };
  addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(onScroll); } }, { passive: true });
  onScroll();

  if (!fine) return;

  /* ---------- cursor: a soft cyan glow that trails the pointer, and a ring that opens over links ---------- */
  const glow = document.createElement('div'); glow.className = 'fx-glow'; glow.setAttribute('aria-hidden', 'true');
  const ring = document.createElement('div'); ring.className = 'fx-ring'; ring.setAttribute('aria-hidden', 'true');
  const dot = document.createElement('div'); dot.className = 'fx-dot'; dot.setAttribute('aria-hidden', 'true');
  document.body.append(glow, ring, dot);
  let mx = innerWidth / 2, my = innerHeight / 2, gx = mx, gy = my, rx = mx, ry = my, shown = false;
  addEventListener('pointermove', e => {
    mx = e.clientX; my = e.clientY;
    if (!shown) { shown = true; d.classList.add('fx-cursor'); gx = rx = mx; gy = ry = my; }
    window.__davPointer = { x: mx, y: my };
  }, { passive: true });
  document.addEventListener('pointerleave', () => { d.classList.remove('fx-cursor'); shown = false; window.__davPointer = null; });
  const loop = () => {
    gx += (mx - gx) * .08; gy += (my - gy) * .08;
    rx += (mx - rx) * .22; ry += (my - ry) * .22;
    glow.style.transform = `translate3d(${gx}px, ${gy}px, 0)`;
    ring.style.transform = `translate3d(${rx}px, ${ry}px, 0)`;
    dot.style.transform = `translate3d(${mx}px, ${my}px, 0)`;
    requestAnimationFrame(loop);
  };
  requestAnimationFrame(loop);
  const hot = 'a, button, .card, .who, .mate, [role="button"]';
  document.addEventListener('pointerover', e => { if (e.target.closest(hot)) d.classList.add('fx-hot'); });
  document.addEventListener('pointerout', e => { if (e.target.closest(hot) && !(e.relatedTarget && e.relatedTarget.closest && e.relatedTarget.closest(hot))) d.classList.remove('fx-hot'); });
  document.addEventListener('pointerdown', () => d.classList.add('fx-press'));
  document.addEventListener('pointerup', () => d.classList.remove('fx-press'));

  /* ---------- magnetic buttons: they lean a few pixels toward the pointer ---------- */
  document.querySelectorAll('.btn').forEach(b => {
    b.addEventListener('pointermove', e => {
      const r = b.getBoundingClientRect();
      const x = (e.clientX - r.left - r.width / 2) / r.width, y = (e.clientY - r.top - r.height / 2) / r.height;
      b.style.translate = `${x * 10}px ${y * 8}px`;
    });
    b.addEventListener('pointerleave', () => { b.style.translate = ''; });
  });

  /* ---------- card spotlight: a cyan light follows the pointer across cards and people ---------- */
  document.querySelectorAll('.card, .who, .mate, .empty, .pane').forEach(c => {
    c.classList.add('fx-spot');
    c.addEventListener('pointermove', e => {
      const r = c.getBoundingClientRect();
      c.style.setProperty('--mx', (e.clientX - r.left) + 'px');
      c.style.setProperty('--my', (e.clientY - r.top) + 'px');
    });
  });
})();
