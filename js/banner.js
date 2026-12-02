// Live DAV banner: the team banner (img/banner.jpg) rebuilt in code so it moves and answers the pointer.
// The globe turns slowly and tilts toward the pointer; hovering it makes it glow and lights the nodes near the
// pointer; the chart's bars grow and its line draws in when it comes on screen; the wordmark catches a light
// sweep. The static image stays underneath and is what people with reduced motion see.
(function () {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  const hosts = document.querySelectorAll('[data-live-banner]');
  if (!hosts.length) return;

  function rng(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }

  hosts.forEach(host => {
    host.classList.add('bn');
    host.insertAdjacentHTML('beforeend', `
      <div class="bn__stage" aria-hidden="true">
      <canvas class="bn__cv"></canvas>
      <div class="bn__copy">
        <span class="bn__meta">UGAC · IIT BOMBAY</span>
        <span class="bn__mark"><img src="img/dav-wordmark.svg" alt=""><i class="bn__shine"></i></span>
        <span class="bn__sub"><i></i>Data Analytics and Visualization</span>
        <span class="bn__tag">Transforming scattered data into <b>insights</b> that empower <b>every student</b>.</span>
      </div>
      </div>`);
    const stage = host.querySelector('.bn__stage'), cv = host.querySelector('.bn__cv'), x = cv.getContext('2d');
    const R = rng(11);

    // --- scene in a 1920 x 1080 space, scaled to the frame ---
    const N = 220, pts = [], ga = Math.PI * (3 - Math.sqrt(5));
    for (let i = 0; i < N; i++) {
      const y = 1 - (i / (N - 1)) * 2, r = Math.sqrt(1 - y * y), t = ga * i;
      pts.push({ p: [Math.cos(t) * r + (R() - .5) * .05, y + (R() - .5) * .05, Math.sin(t) * r + (R() - .5) * .05], big: i % 9 === 0, blue: i % 17 === 0, heat: 0 });
    }
    const edges = new Set();
    pts.forEach((a, i) => {
      pts.map((b, j) => [Math.hypot(a.p[0] - b.p[0], a.p[1] - b.p[1], a.p[2] - b.p[2]), j]).sort((m, n) => m[0] - n[0]).slice(1, 6)
        .forEach(([, j]) => edges.add(i < j ? i + '-' + j : j + '-' + i));
    });
    const E = [...edges].map(e => e.split('-').map(Number));
    const webs = [[40, -40, -60, 640, 250, '63,211,208', .26, 170], [30, 1150, 900, 820, 220, '111,140,255', .28, 160]].map(([n, x0, y0, w, h, col, a, D]) => {
      const q = []; for (let i = 0; i < n; i++) q.push({ x: x0 + R() * w, y: y0 + R() * h, s: R(), ph: R() * 6.28 });
      return { q, col, a, D };
    });
    const BARS = 34, bars = [], line = [];
    for (let i = 0; i < BARS; i++) { bars.push(.35 + .4 * (Math.sin(i / 3.1) * .5 + .5) + R() * .25); line.push(.45 + .25 * Math.sin(i / 2.3 + 1) + R() * .06); }

    const G = { cx: 1490, cy: 530, r: 450 };
    let W = 0, H = 0, k = 1, dpr = 1;
    let yaw = .6, pitch = .35, tYaw = 0, tPitch = 0, oYaw = 0, oPitch = 0;
    let px = -1e4, py = -1e4, inside = false, glow = 0, chartK = 0, chartStart = null, running = false, raf = 0, last = performance.now();

    function size() {
      const r = host.getBoundingClientRect();
      // cover the frame like the image does (object-fit: cover), centred
      dpr = Math.min(devicePixelRatio || 1, 2); k = Math.max(r.width / 1920, r.height / 1080); W = 1920 * k; H = 1080 * k;
      stage.style.width = W + 'px'; stage.style.height = H + 'px';
      stage.style.left = (r.width - W) / 2 + 'px'; stage.style.top = (r.height - H) / 2 + 'px';
      cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
      host.style.setProperty('--k', k);
    }

    host.addEventListener('pointermove', e => {
      const r = stage.getBoundingClientRect();
      px = (e.clientX - r.left) / k; py = (e.clientY - r.top) / k; inside = true;
      tYaw = ((px - G.cx) / G.r) * .35; tPitch = ((py - G.cy) / G.r) * -.25;
    });
    host.addEventListener('pointerleave', () => { inside = false; px = py = -1e4; tYaw = tPitch = 0; });

    function rot(p) {
      const a = yaw + oYaw, b = pitch + oPitch;
      const x1 = p[0] * Math.cos(a) + p[2] * Math.sin(a), z1 = -p[0] * Math.sin(a) + p[2] * Math.cos(a);
      return [x1, p[1] * Math.cos(b) - z1 * Math.sin(b), p[1] * Math.sin(b) + z1 * Math.cos(b)];
    }

    function frame(now) {
      const dt = Math.min(64, now - last) / 1000; last = now;
      yaw += dt * .08;                                   // a slow turn
      oYaw += (tYaw - oYaw) * .06; oPitch += (tPitch - oPitch) * .06;  // lean toward the pointer
      const onGlobe = inside && Math.hypot(px - G.cx, py - G.cy) < G.r * 1.08;
      glow += ((onGlobe ? 1 : 0) - glow) * .08;
      if (chartStart !== null) chartK = Math.min(1, (now - chartStart) / 1600);

      x.setTransform(dpr * k, 0, 0, dpr * k, 0, 0);
      x.clearRect(0, 0, 1920, 1080);
      // ground
      const bg = x.createLinearGradient(0, 0, 0, 1080); bg.addColorStop(0, '#06090a'); bg.addColorStop(1, '#030505');
      if (!host.hasAttribute('data-blend')) { x.fillStyle = bg; x.fillRect(0, 0, 1920, 1080); }
      const halo = x.createRadialGradient(G.cx, G.cy, 0, G.cx, G.cy, 700 + glow * 120);
      halo.addColorStop(0, `rgba(42,157,155,${.2 + glow * .25})`); halo.addColorStop(1, 'rgba(42,157,155,0)');
      x.fillStyle = halo; x.fillRect(0, 0, 1920, 1080);
      const tl = x.createRadialGradient(230, 80, 0, 230, 80, 700); tl.addColorStop(0, 'rgba(63,211,208,.10)'); tl.addColorStop(1, 'rgba(63,211,208,0)');
      x.fillStyle = tl; x.fillRect(0, 0, 1920, 1080);

      // loose webs, breathing
      const t = now / 1000;
      webs.forEach(w => {
        const q = w.q.map(p => ({ x: p.x + Math.sin(t * .4 + p.ph) * 8, y: p.y + Math.cos(t * .3 + p.ph) * 6, s: p.s }));
        x.lineWidth = 1;
        for (let i = 0; i < q.length; i++) for (let j = i + 1; j < q.length; j++) {
          const d = Math.hypot(q[i].x - q[j].x, q[i].y - q[j].y);
          if (d < w.D) { x.strokeStyle = `rgba(${w.col},${w.a * (1 - d / w.D)})`; x.beginPath(); x.moveTo(q[i].x, q[i].y); x.lineTo(q[j].x, q[j].y); x.stroke(); }
        }
        q.forEach(p => { x.fillStyle = `rgba(${w.col},${w.a * 1.6})`; x.beginPath(); x.arc(p.x, p.y, 1.5 + p.s * 3, 0, 7); x.fill(); });
      });

      // globe
      const P = pts.map(n => { const r3 = rot(n.p); return [G.cx + r3[0] * G.r, G.cy + r3[1] * G.r, r3[2]]; });
      pts.forEach((n, i) => {
        const near = onGlobe ? Math.max(0, 1 - Math.hypot(P[i][0] - px, P[i][1] - py) / 220) : 0;
        n.heat += (near - n.heat) * .15;
      });
      const depth = z => .18 + .82 * ((z + 1) / 2);
      x.lineWidth = 1.4 + glow * .6;
      E.slice().sort((a, b) => (P[a[0]][2] + P[a[1]][2]) - (P[b[0]][2] + P[b[1]][2])).forEach(([i, j]) => {
        const a = P[i], b = P[j], z = (a[2] + b[2]) / 2, h = Math.max(pts[i].heat, pts[j].heat);
        x.strokeStyle = h > .05 ? `rgba(143,240,237,${Math.min(1, (.55 + glow * .25) * depth(z) + h * .6)})` : `rgba(63,211,208,${(.55 + glow * .25) * depth(z)})`;
        x.beginPath(); x.moveTo(a[0], a[1]); x.lineTo(b[0], b[1]); x.stroke();
      });
      P.map((q, i) => [q, i]).sort((a, b) => a[0][2] - b[0][2]).forEach(([q, i]) => {
        const n = pts[i], A = depth(q[2]), h = n.heat;
        const r = (n.big ? 6 : 2.6) * (.6 + .6 * A) * (1 + h * .9 + glow * .15);
        if (n.big || h > .1) {
          const gg = x.createRadialGradient(q[0], q[1], 0, q[0], q[1], r * (5 + h * 4));
          gg.addColorStop(0, `rgba(95,227,224,${(.5 + glow * .3) * A + h * .4})`); gg.addColorStop(1, 'rgba(95,227,224,0)');
          x.fillStyle = gg; x.beginPath(); x.arc(q[0], q[1], r * (5 + h * 4), 0, 7); x.fill();
        }
        x.fillStyle = h > .2 ? `rgba(220,255,254,${Math.min(1, A + h)})` : n.blue ? `rgba(111,140,255,${A})` : `rgba(95,227,224,${A})`;
        x.beginPath(); x.arc(q[0], q[1], r, 0, 7); x.fill();
      });
      // the pointer joins the globe with its own lines
      if (onGlobe) P.forEach((q, i) => {
        const d = Math.hypot(q[0] - px, q[1] - py);
        if (d < 200 && q[2] > -.2) { x.strokeStyle = `rgba(143,240,237,${(1 - d / 200) * .8})`; x.lineWidth = 1.2; x.beginPath(); x.moveTo(px, py); x.lineTo(q[0], q[1]); x.stroke(); }
      });
      // an outer ring that brightens on hover
      x.strokeStyle = `rgba(95,227,224,${.06 + glow * .3})`; x.lineWidth = 2; x.beginPath(); x.arc(G.cx, G.cy, G.r + 18 + glow * 10, 0, 7); x.stroke();

      // chart: bars grow, line draws in
      const bw = 980, base = 1080, ctop = 820, cw = bw / BARS, ease = 1 - Math.pow(1 - chartK, 3);
      const hoverBar = inside && py > ctop - 40 && px < bw ? Math.floor(px / cw) : -1;
      bars.forEach((v, i) => {
        const local = Math.max(0, Math.min(1, ease * 1.6 - i / BARS * .6));
        const h = v * (base - ctop) * local, hot = i === hoverBar;
        const g = x.createLinearGradient(0, base - h, 0, base);
        g.addColorStop(0, hot ? 'rgba(95,227,224,.95)' : 'rgba(143,163,163,.55)'); g.addColorStop(1, hot ? 'rgba(63,211,208,.1)' : 'rgba(143,163,163,.02)');
        x.globalAlpha = hot ? 1 : Math.max(0, Math.min(1, (bw - i * cw) / (bw * .45))); x.fillStyle = g; x.beginPath(); x.roundRect(i * cw + cw * .2, base - h - (hot ? 8 : 0), cw * .6, h + (hot ? 8 : 0), [4, 4, 0, 0]); x.fill(); x.globalAlpha = 1;
      });
      const pts2 = line.map((v, i) => [i * cw + cw / 2, base - v * (base - ctop)]);
      const upto = Math.max(1, Math.floor(ease * (pts2.length - 1)) + 1);
      x.save(); x.strokeStyle = '#3fd3d0'; x.lineWidth = 3.5; x.shadowColor = '#3fd3d0'; x.shadowBlur = 12; x.beginPath();
      pts2.slice(0, upto).forEach((p, i, arr) => { if (!i) x.moveTo(p[0], p[1]); else { const q = arr[i - 1]; x.quadraticCurveTo(q[0], q[1], (q[0] + p[0]) / 2, (q[1] + p[1]) / 2); } });
      x.stroke(); x.restore();
      const head = pts2[upto - 1];
      if (chartK > 0 && chartK < 1) { x.fillStyle = '#dffcfb'; x.beginPath(); x.arc(head[0], head[1], 6, 0, 7); x.fill(); }
      if (chartK >= 1) pts2.filter((_, i) => i % 6 === 2).forEach(p => { x.fillStyle = '#5fe3e0'; x.beginPath(); x.arc(p[0], p[1], 5 + Math.sin(t * 2 + p[0]) * 1.2, 0, 7); x.fill(); });
      x.setLineDash([3, 10]); x.lineWidth = 2.5; x.strokeStyle = `rgba(95,227,224,${.8 * ease})`; x.beginPath(); x.moveTo(0, base - 40); x.bezierCurveTo(300, base - 80, 560, base - 120, 820, ctop - 10); x.stroke(); x.setLineDash([]);

      // vignette
      const v = x.createRadialGradient(960, 540, 500, 960, 540, 1150); v.addColorStop(0, 'rgba(0,0,0,0)'); v.addColorStop(1, 'rgba(0,0,0,.55)');
      if (!host.hasAttribute('data-blend')) { x.fillStyle = v; x.fillRect(0, 0, 1920, 1080); }

      host.classList.add('is-live');
      if (running) raf = requestAnimationFrame(frame);
    }

    size();
    new ResizeObserver(size).observe(host);
    new IntersectionObserver(([e]) => {
      running = e.isIntersecting && !document.hidden;
      if (running && chartStart === null) chartStart = performance.now() + 300;
      cancelAnimationFrame(raf);
      if (running) { last = performance.now(); raf = requestAnimationFrame(frame); }
    }, { threshold: .15 }).observe(host);
    requestAnimationFrame(frame);
  });
})();
