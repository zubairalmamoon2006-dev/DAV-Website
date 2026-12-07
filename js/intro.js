// DAV intro (home page, once per browser session): the wordmark types itself in letter by letter over a
// filling ink line, then flies into its place in the hero while the black curtain lifts. Click or any key skips.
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
  // the name, set in the page's heading face (Newsreader), types in letter by letter
  const img = intro && intro.querySelector('.intro__word');
  const bar = intro && intro.querySelector('.intro__bar i');
  // where the wordmark lands: the hero's wordmark if the page has one, else "DAV Team" in the header
  const target = document.querySelector('.hero-mark img') || document.querySelector('.nav__dav span');
  if (!intro || !img) { done(); intro && intro.remove(); return; }

  // right edges of each letter, as a share of the wordmark's width: D, A, V, T, E, A, M
  // measured from the set text, so they follow the font: one stop per visible letter
  const measure = () => {
    const tn = img && img.firstChild, box = img && img.getBoundingClientRect(), out = [];
    if (!tn || !box || !box.width) return [12.5, 25, 37.5, 50, 62.5, 75, 87.5, 100];
    const r = document.createRange();
    for (let i = 0; i < tn.length; i++) {
      if (tn.data[i] === ' ') continue;
      r.setStart(tn, i); r.setEnd(tn, i + 1);
      out.push(Math.min(100, (r.getBoundingClientRect().right - box.left) / box.width * 100 + .5));
    }
    out[out.length - 1] = 100;
    return out;
  };
  // measured again once the web font is in, so the stops match the letters on screen
  let STOPS = measure();
  if (document.fonts) document.fonts.ready.then(() => { const m = measure(); if (m.length === STOPS.length) STOPS = m; });
  // the logo's strokes (ms each); the letters type in over the same span, so word and logo finish together
  const LOGO = [['arc', 1300], ['up1', 330], ['up2', 480], ['barb1', 190], ['barb2', 160]];
  const LOGO_START = 300, LOGO_END = LOGO_START + LOGO.reduce((n, s) => n + s[1], 0);
  const STEP = (LOGO_END - LOGO_START) / STOPS.length;
  let skipped = false, timers = [];
  const at = (ms, fn) => timers.push(setTimeout(fn, ms));

  function finish() {
    intro.classList.add('is-gone');
    if (target) target.style.opacity = '';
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
  STOPS.forEach((_, i) => {
    const p = () => STOPS[i];
    at(LOGO_START + i * STEP, () => { bar.style.transform = `scaleX(${p() / 100})`; });
    at(LOGO_START + (i + 1) * STEP, () => { img.style.clipPath = `inset(0 ${100 - p()}% 0 0)`; });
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
  at(LOGO_END + 80, () => intro.classList.add('is-typed'));
  at(typed + 500, () => {
    intro.classList.add('is-flying');
    const a = img.getBoundingClientRect(), b = target ? target.getBoundingClientRect() : { width: 0 };
    // no visible target (the header hides the name on phones): the mark shrinks away where it is
    if (b.width < 1) { img.style.transform = 'scale(.6)'; img.style.opacity = '0'; img.style.transition += ', opacity 600ms ease'; return; }
    const s = b.width / a.width;
    const dx = (b.left + b.width / 2) - (a.left + a.width / 2);
    const dy = (b.top + b.height / 2) - (a.top + a.height / 2);
    img.style.transform = `translate(${dx}px, ${dy}px) scale(${s})`;
  });
  at(typed + 500 + 820, finish);
  // a hard stop, whatever happens
  at(LOGO_END + 3000, skip);
})();
