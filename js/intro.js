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
  const STOPS = [11.5, 25.5, 38.2, 57.9, 69.3, 83.8, 100];
  const STEP = 140;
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
  STOPS.forEach((p, i) => at(250 + i * STEP, () => {
    img.style.clipPath = `inset(0 ${100 - p}% 0 0)`;
    bar.style.transform = `scaleX(${p / 100})`;
  }));
  const typed = 250 + STOPS.length * STEP + 260;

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
  at(4200, skip);
})();
