// DAV intro (home page, once per browser session): the wordmark types itself in letter by letter over a
// filling cyan line, then flies into its place in the hero while the black curtain lifts. Click or any key skips.
// The head script decides whether it runs (html.intro-on) and adds html.intro-done when it should not.
(function () {
  const d = document.documentElement;
  const done = () => {
    if (d.classList.contains('intro-done')) return;
    d.classList.remove('intro-on'); d.classList.add('intro-done');
    try { sessionStorage.setItem('dav-intro', '1'); } catch (e) {}
    dispatchEvent(new Event('dav:introdone'));
  };
  if (!d.classList.contains('intro-on')) { if (d.classList.contains('intro-done')) dispatchEvent(new Event('dav:introdone')); return; }

  const intro = document.querySelector('.intro');
  const img = intro && intro.querySelector('.intro__mark img');
  const bar = intro && intro.querySelector('.intro__bar i');
  const target = document.querySelector('.hero-mark img');
  if (!intro || !img || !target) { done(); intro && intro.remove(); return; }

  // right edges of each letter, as a share of the wordmark's width: D, A, V, T, E, A, M
  const STOPS = [12.6, 27.5, 41.1, 57.7, 69.2, 84.3, 100];
  // the logo's strokes (ms each); the letters type in over the same span, so word and logo finish together
  const LOGO = [['arc', 1300], ['up1', 330], ['up2', 480], ['barb1', 190], ['barb2', 160]];
  const LOGO_START = 300, LOGO_END = LOGO_START + LOGO.reduce((n, s) => n + s[1], 0);
  const STEP = (LOGO_END - LOGO_START) / STOPS.length;
  let skipped = false, timers = [];
  const at = (ms, fn) => timers.push(setTimeout(fn, ms));

  function finish() {
    intro.classList.add('is-gone');
    target.style.opacity = '';
    done();
    setTimeout(() => intro.remove(), 400);
  }
  function skip() {
    if (skipped) return; skipped = true;
    timers.forEach(clearTimeout);
    finish();
  }
  addEventListener('keydown', skip, { once: true });
  intro.addEventListener('click', skip, { once: true });

  // 1. type the letters in, the line filling with them
  // the line glides toward each letter, and the letter appears as the line reaches it
  if (bar) bar.style.transition = `transform ${STEP}ms linear`;
  STOPS.forEach((p, i) => {
    at(LOGO_START + i * STEP, () => { bar.style.transform = `scaleX(${p / 100})`; });
    at(LOGO_START + (i + 1) * STEP, () => { img.style.clipPath = `inset(0 ${100 - p}% 0 0)`; });
  });
  // 0. the DAV logo is drawn like a pencil: the arc first, then the arrow, one stroke after another,
  //    with a glowing pencil point riding the end of the line. Driven here (not by CSS) so it starts
  //    when the intro is actually on screen.
  const logo = intro.querySelector('.intro__logo');
  if (logo) {
    const tip = logo.querySelector('.il-tip'), fill = logo.querySelector('.il-fill');
    const segs = LOGO.map(([k, ms]) => { const el = logo.querySelector('.il-' + k); return { el, ms, len: el.getTotalLength() }; });
    const ease = t => t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2;
    let t0 = null;
    const frame = now => {
      if (skipped) return;
      if (t0 === null) t0 = now + LOGO_START;
      let t = now - t0;
      if (t >= 0) {
        let done = true;
        for (const s of segs) {
          const p = Math.max(0, Math.min(1, t / s.ms)), e = s.ms > 400 ? ease(p) : p;
          s.el.style.strokeDashoffset = String(1 - e);
          if (p > 0 && p < 1) {
            const pt = s.el.getPointAtLength(e * s.len);
            tip.setAttribute('cx', pt.x); tip.setAttribute('cy', pt.y); tip.style.opacity = '1';
          }
          t -= s.ms;
          if (p < 1) { done = false; break; }
        }
        if (done) { tip.style.opacity = '0'; fill.style.opacity = '1'; return; }
      }
      requestAnimationFrame(frame);
    };
    requestAnimationFrame(frame);
  }
  const typed = LOGO_END + 450; // wait for the logo to finish drawing

  // 2. fly the mark into the hero's wordmark (FLIP) and lift the curtain
  at(typed, () => {
    intro.classList.add('is-flying');
    const a = img.getBoundingClientRect(), b = target.getBoundingClientRect();
    const s = b.width / a.width;
    const dx = (b.left + b.width / 2) - (a.left + a.width / 2);
    const dy = (b.top + b.height / 2) - (a.top + a.height / 2);
    img.style.transform = `translate(${dx}px, ${dy}px) scale(${s})`;
  });
  at(typed + 820, finish);
  // a hard stop, whatever happens
  at(LOGO_END + 2400, skip);
})();
