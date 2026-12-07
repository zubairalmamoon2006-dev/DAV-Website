// Grid glow: on the home hero's grid paper, points of light switch on at random grid intersections,
// run along the grid lines (now and then turning a corner at a node), and fade out. Drawn on one canvas
// in the theme's ink (--mesh-rgb), so it is a soft white glow on the dark theme and a soft graphite one on
// the light theme. Quieter in the middle, behind the headline. Off under reduced motion; pauses off screen.
(function () {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const host = document.querySelector('[data-grid-glow]');
  if (!host) return;
  const d = document.documentElement;
  const CELL = 32;                         // matches the hero's background-size
  const SPEED = 150;                       // px per second along the lines
  const TRAIL = 150;                       // length of the fading tail, px
  const cv = document.createElement('canvas');
  cv.className = 'grid-glow'; cv.setAttribute('aria-hidden', 'true');
  host.prepend(cv);
  const x = cv.getContext('2d');
  let W = 0, H = 0, dpr = 1, ink = '28 25 23', dark = false, pulses = [], flares = [], raf = 0, running = false, last = 0, nextSpawn = 0;

  function readInk() {
    const cs = getComputedStyle(d);
    ink = (cs.getPropertyValue('--mesh-rgb').trim() || ink).split(/[\s,]+/).join(',');
    dark = (cs.colorScheme || '').includes('dark');
  }
  function size() {
    dpr = Math.min(devicePixelRatio || 1, 2);
    const r = host.getBoundingClientRect();
    W = r.width; H = r.height;
    cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
  }
  const cols = () => Math.floor(W / CELL), rows = () => Math.floor(H / CELL);
  const rnd = (a, b) => a + Math.random() * (b - a);
  const DIRS = [[1, 0], [-1, 0], [0, 1], [0, -1]];

  // quieter behind the headline in the middle, full strength out at the sides
  const calm = px => { const k = Math.abs(px / W - .5) * 2; return .35 + .65 * Math.min(1, k * 1.4); };

  function spawn(now) {
    const c = cols(), r = rows(); if (c < 3 || r < 3) return;
    const gx = 1 + Math.floor(Math.random() * (c - 1)), gy = 1 + Math.floor(Math.random() * (r - 1));
    pulses.push({ nodes: [[gx * CELL + .5, gy * CELL + .5]], dir: DIRS[Math.floor(Math.random() * 4)], p: 0,
      steps: 3 + Math.floor(Math.random() * 7), born: now, dead: 0, a: rnd(.55, 1) });
    flares.push({ x: gx * CELL + .5, y: gy * CELL + .5, t: now, big: true });
  }

  function step(pl, now, dt) {
    if (pl.dead) return;
    if (now - pl.born < 380) return;                     // the node glows up first, then the light sets off
    pl.p += SPEED * dt;
    while (pl.p >= CELL) {
      pl.p -= CELL;
      const [lx, ly] = pl.nodes[pl.nodes.length - 1];
      const nx = lx + pl.dir[0] * CELL, ny = ly + pl.dir[1] * CELL;
      pl.nodes.push([nx, ny]);
      if (pl.nodes.length > 12) pl.nodes.shift();
      if (Math.random() < .35) flares.push({ x: nx, y: ny, t: now });
      pl.steps--;
      // at a node: sometimes turn a corner; never run off the canvas
      if (Math.random() < .3) { const turn = pl.dir[0] ? [0, Math.random() < .5 ? 1 : -1] : [Math.random() < .5 ? 1 : -1, 0]; pl.dir = turn; }
      const tx = nx + pl.dir[0] * CELL, ty = ny + pl.dir[1] * CELL;
      if (tx < 0 || ty < 0 || tx > W || ty > H) pl.dir = [-pl.dir[0], -pl.dir[1]];
      if (pl.steps <= 0) { pl.dead = now; pl.p = 0; break; }
    }
  }

  function draw(now) {
    x.setTransform(dpr, 0, 0, dpr, 0, 0);
    x.clearRect(0, 0, W, H);
    x.lineCap = 'round';
    const glowA = dark ? 1 : .7;
    // node flares: a soft halo that swells and fades
    flares = flares.filter(f => now - f.t < (f.big ? 900 : 650));
    for (const f of flares) {
      const k = (now - f.t) / (f.big ? 900 : 650), a = Math.sin(Math.PI * Math.min(1, k * 1.6)) * (f.big ? .55 : .3) * glowA * calm(f.x);
      if (a <= 0) continue;
      const R = f.big ? 16 : 9;
      const g = x.createRadialGradient(f.x, f.y, 0, f.x, f.y, R);
      g.addColorStop(0, `rgba(${ink},${a})`); g.addColorStop(1, `rgba(${ink},0)`);
      x.fillStyle = g; x.beginPath(); x.arc(f.x, f.y, R, 0, 7); x.fill();
      x.fillStyle = `rgba(${ink},${Math.min(1, a * 1.6)})`; x.beginPath(); x.arc(f.x, f.y, f.big ? 1.8 : 1.2, 0, 7); x.fill();
    }
    // the travelling lights and their fading tails
    pulses = pulses.filter(pl => !pl.dead || now - pl.dead < 700);
    for (const pl of pulses) {
      const fade = pl.dead ? 1 - (now - pl.dead) / 700 : Math.min(1, (now - pl.born) / 380);
      const n = pl.nodes, [lx, ly] = n[n.length - 1];
      const hx = lx + pl.dir[0] * (pl.dead ? 0 : pl.p), hy = ly + pl.dir[1] * (pl.dead ? 0 : pl.p);
      const A = pl.a * fade * glowA * calm(hx);
      // walk back from the head along the visited nodes, drawing each straight run with its own fade
      let px = hx, py = hy, dist = 0;
      for (let i = n.length - 1; i >= 0 && dist < TRAIL; i--) {
        const [qx, qy] = n[i], seg = Math.abs(qx - px) + Math.abs(qy - py);
        if (seg > 0) {
          const d2 = Math.min(TRAIL, dist + seg), ex = px + (qx - px) * ((d2 - dist) / seg), ey = py + (qy - py) * ((d2 - dist) / seg);
          const g = x.createLinearGradient(px, py, ex, ey);
          g.addColorStop(0, `rgba(${ink},${A * .8 * (1 - dist / TRAIL)})`); g.addColorStop(1, `rgba(${ink},${A * .8 * (1 - d2 / TRAIL)})`);
          x.strokeStyle = g; x.lineWidth = 1.6; x.beginPath(); x.moveTo(px, py); x.lineTo(ex, ey); x.stroke();
          dist = d2;
        }
        px = qx; py = qy;
      }
      // the head: a bright point in a soft halo
      const g = x.createRadialGradient(hx, hy, 0, hx, hy, 12);
      g.addColorStop(0, `rgba(${ink},${A * .6})`); g.addColorStop(1, `rgba(${ink},0)`);
      x.fillStyle = g; x.beginPath(); x.arc(hx, hy, 12, 0, 7); x.fill();
      x.fillStyle = `rgba(${ink},${A})`; x.beginPath(); x.arc(hx, hy, 1.9, 0, 7); x.fill();
    }
  }

  function frame(now) {
    if (!running) return;
    const dt = Math.min(.05, (now - (last || now)) / 1000); last = now;
    const max = W < 640 ? 7 : 18;
    if (now >= nextSpawn && pulses.length < max) { spawn(now); nextSpawn = now + rnd(110, 320); }
    for (const pl of pulses) step(pl, now, dt);
    draw(now);
    raf = requestAnimationFrame(frame);
  }
  function setRunning(on) {
    if (on === running) return;
    running = on; cancelAnimationFrame(raf); last = 0;
    if (on) raf = requestAnimationFrame(frame);
  }

  readInk(); size();
  addEventListener('dav:theme', readInk);
  new ResizeObserver(size).observe(host);
  let visible = false;
  const go = () => setRunning(visible && !document.hidden && d.classList.contains('intro-done'));
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; go(); }).observe(host);
  document.addEventListener('visibilitychange', go);
  addEventListener('dav:introdone', go);
})();
