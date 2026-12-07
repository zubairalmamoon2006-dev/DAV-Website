// DAV network mesh: the node web from the team's own banner, drawn on a canvas in the theme's ink (--mesh-rgb).
// One canvas per [data-mesh] element. Drifts slowly; holds still under reduced motion and when off screen.
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
// the ink comes from the page's theme, read again whenever the theme changes
let INK = '28 25 23';
function readInk() { INK = getComputedStyle(document.documentElement).getPropertyValue('--mesh-rgb').trim() || INK; }
readInk();

function rng(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }

function mount(host) {
  const cv = document.createElement('canvas');
  cv.className = 'mesh__cv';
  cv.setAttribute('aria-hidden', 'true');
  host.prepend(cv);
  const ctx = cv.getContext('2d');
  const density = parseFloat(host.dataset.mesh || '1');
  const bias = host.dataset.meshBias || 'right';
  let W = 0, H = 0, nodes = [], running = false, raf = 0, t0 = performance.now();
  // light-up: the web switches on node by node, spreading out from one point, once.
  // Hero meshes wait for the intro (dav:introdone); the rest start the first time they are on screen.
  const inHero = !!host.closest('.hero');
  let litAt = reduce ? -1e9 : null;           // ms timestamp the spread starts; null = not yet
  const SPREAD = 1500, FADE = 450;
  function startLight() { if (litAt === null) { litAt = performance.now(); kick(); } }
  if (inHero && !reduce) {
    if (document.documentElement.classList.contains('intro-done')) startLight();
    else addEventListener('dav:introdone', startLight, { once: true });
  }

  function build() {
    const dpr = Math.min(devicePixelRatio || 1, 2);
    const r = cv.getBoundingClientRect();
    W = Math.max(1, r.width); H = Math.max(1, r.height);
    cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    const rand = rng(7 + Math.round(W));
    const n = Math.max(18, Math.round(Math.min(160, (W * H) / 9000) * density));
    nodes = [];
    for (let i = 0; i < n; i++) {
      let x = rand();
      if (bias === 'right') x = 1 - Math.pow(rand(), 1.6);       // denser toward the right, as on the banner
      if (bias === 'edges') x = rand() < .5 ? Math.pow(rand(), 1.8) * .45 : 1 - Math.pow(rand(), 1.8) * .45;
      nodes.push({
        x: x * W, y: rand() * H, bx: 0, by: 0,
        r: rand() < .12 ? 3.2 + rand() * 2.4 : 1.2 + rand() * 1.6,
        a: .55 + rand() * .45,
        p: rand() * Math.PI * 2, s: .25 + rand() * .5,
      });
    }
    nodes.forEach(nd => { nd.bx = nd.x; nd.by = nd.y; });
    // switch-on order: distance from the origin, with a little jitter
    const ox = inHero ? W * .5 : W * .5, oy = inHero ? H * .3 : H * .5;
    const maxD = Math.hypot(Math.max(ox, W - ox), Math.max(oy, H - oy)) || 1;
    nodes.forEach(nd => { nd.on = (Math.hypot(nd.bx - ox, nd.by - oy) / maxD) * SPREAD + rand() * 180; });
  }

  function lightOf(nd, now) {
    if (litAt === null) return 0;
    return Math.max(0, Math.min(1, (now - litAt - nd.on) / FADE));
  }
  function draw(now) {
    const t = (now - t0) / 1000;
    for (const nd of nodes) nd.L = lightOf(nd, now);
    ctx.clearRect(0, 0, W, H);
    const D = Math.min(170, Math.max(110, W / 9));
    for (const nd of nodes) {
      const k = reduce ? 0 : 1;
      nd.x = nd.bx + Math.sin(t * nd.s + nd.p) * 10 * k;
      nd.y = nd.by + Math.cos(t * nd.s * .8 + nd.p) * 8 * k;
    }
    // the pointer: nodes near it lean away, and it joins the web with its own lines
    const P = window.__davPointer, rc = P && cv.getBoundingClientRect();
    const px = P ? P.x - rc.left : -1e4, py = P ? P.y - rc.top : -1e4;
    const near = P && px > -40 && py > -40 && px < W + 40 && py < H + 40;
    if (near && !reduce) for (const nd of nodes) {
      const dx = nd.x - px, dy = nd.y - py, dd = Math.hypot(dx, dy);
      if (dd < 140 && dd > 0.1) { const f = (1 - dd / 140) * 22; nd.x += dx / dd * f; nd.y += dy / dd * f; }
    }
    ctx.lineWidth = 1;
    if (near && !reduce) for (const nd of nodes) {
      const dd = Math.hypot(nd.x - px, nd.y - py);
      if (dd < 200 && nd.L > 0) { ctx.strokeStyle = `rgb(${INK} / ${(1 - dd / 200) * .5 * nd.L})`; ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(nd.x, nd.y); ctx.stroke(); }
    }
    for (let i = 0; i < nodes.length; i++) {
      const a = nodes[i];
      for (let j = i + 1; j < nodes.length; j++) {
        const b = nodes[j];
        const dx = a.x - b.x, dy = a.y - b.y, d = Math.hypot(dx, dy);
        if (d < D) {
          const L = Math.min(a.L, b.L); if (L <= 0) continue;
          ctx.strokeStyle = `rgb(${INK} / ${(1 - d / D) * .3 * L})`;
          ctx.beginPath(); ctx.moveTo(a.x, a.y); ctx.lineTo(b.x, b.y); ctx.stroke();
        }
      }
    }
    for (const nd of nodes) {
      if (nd.L <= 0) continue;
      ctx.fillStyle = `rgb(${INK} / ${nd.a})`;
      // the moment a big node switches on, a ring flashes out from it
      if (nd.L < 1 && nd.r > 3) { ctx.globalAlpha = (1 - nd.L) * .5; ctx.beginPath(); ctx.arc(nd.x, nd.y, nd.r * (2 + nd.L * 6), 0, Math.PI * 2); ctx.fill(); }
      ctx.globalAlpha = (nd.r > 3 ? .9 : .75) * nd.L;
      ctx.beginPath(); ctx.arc(nd.x, nd.y, nd.r, 0, Math.PI * 2); ctx.fill();
      if (nd.r > 3) { ctx.globalAlpha = .18 * nd.L; ctx.beginPath(); ctx.arc(nd.x, nd.y, nd.r * 2.6, 0, Math.PI * 2); ctx.fill(); }
    }
    ctx.globalAlpha = 1;
    if (running && !reduce) raf = requestAnimationFrame(draw);
  }
  function kick() { cancelAnimationFrame(raf); if (running) raf = requestAnimationFrame(draw); else draw(performance.now()); }

  build(); draw(performance.now());
  addEventListener('dav:theme', () => { readInk(); draw(performance.now()); });
  new ResizeObserver(() => { build(); draw(performance.now()); }).observe(host);
  new IntersectionObserver(([e]) => {
    running = e.isIntersecting && !document.hidden;
    if (running && !inHero) startLight();
    cancelAnimationFrame(raf);
    if (running && !reduce) raf = requestAnimationFrame(draw);
  }).observe(host);
}

document.querySelectorAll('[data-mesh]').forEach(mount);
