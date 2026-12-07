// DAV scroll drawing: charts and sketches draw themselves in when they come into view,
// and figures marked [data-count] count up from zero. Everything stays still and fully drawn under
// prefers-reduced-motion or without script (the hidden states only apply under html.dr-on).
(function () {
  const d = document.documentElement;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  d.classList.add('dr-on');

  /* ---------- drawing: [data-draw] gets .is-drawn the first time it is on screen ---------- */
  // marks in the home hero wait for the loading intro to finish, so they draw where the eye already is
  const introDone = () => d.classList.contains('intro-done');
  const waiting = [];
  addEventListener('dav:introdone', () => waiting.splice(0).forEach(el => el.classList.add('is-drawn')));

  const io = new IntersectionObserver(entries => entries.forEach(e => {
    if (!e.isIntersecting) return;
    io.unobserve(e.target);
    const el = e.target;
    if (el.closest('.ed-hero') && !introDone()) waiting.push(el);
    else el.classList.add('is-drawn');
  }), { rootMargin: '0px 0px -10% 0px', threshold: 0.35 });
  document.querySelectorAll('[data-draw]').forEach(el => io.observe(el));

  /* ---------- count-ups: 1,000+ / 640 run up from zero with the same separators and suffix ---------- */
  const fmt = new Intl.NumberFormat('en-US');
  const cio = new IntersectionObserver(entries => entries.forEach(e => {
    if (!e.isIntersecting) return;
    cio.unobserve(e.target);
    const el = e.target, txt = el.dataset.final, end = parseInt(txt.replace(/\D/g, ''), 10), suffix = txt.replace(/^[\d,]+/, '');
    const t0 = performance.now(), dur = 1600;
    const tick = now => {
      const k = Math.min(1, (now - t0) / dur), v = Math.round(end * (1 - Math.pow(1 - k, 4)));
      el.textContent = fmt.format(v) + suffix;
      if (k < 1) requestAnimationFrame(tick); else el.textContent = txt;
    };
    requestAnimationFrame(tick);
  }), { threshold: 0.6 });
  document.querySelectorAll('[data-count]').forEach(el => {
    const txt = el.textContent.trim();
    if (!/^\d[\d,]*\D*$/.test(txt)) return;
    el.dataset.final = txt;
    // keep the box as wide as the final figure so nothing shifts while it counts
    el.style.minWidth = el.getBoundingClientRect().width + 'px';
    el.textContent = '0' + txt.replace(/^[\d,]+/, '');
    cio.observe(el);
  });
})();
