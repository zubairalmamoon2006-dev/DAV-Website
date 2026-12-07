// DAV intro scenery (monochrome, in the theme's ink): small data visuals scattered round the wordmark while it types in. Two trend lines draw
// themselves, two neural networks fire pulses along their edges, two point clouds settle into clusters, and a
// bar chart grows. They sit in the screen's corners and edges, well clear of the wordmark, and leave with the curtain.
(function () {
  const d = document.documentElement;
  if (!d.classList.contains('intro-on')) return;
  const bg = document.querySelector('.intro__bg'), mark = document.querySelector('.intro__mark');
  if (!bg || !mark) return;
  const cv = document.createElement('canvas'); cv.className = 'intro__fx'; bg.append(cv);
  const x = cv.getContext('2d');
  // monochrome, from the theme: the page's ink for the lead marks, softer shades of it for the rest
  const cs = getComputedStyle(d), rgb = v => (cs.getPropertyValue(v).trim() || '28 25 23').split(/[\s,]+/).join(',');
  const INK = rgb('--mesh-rgb');
  const TEAL = INK, BLUE = INK, GREY = INK;
  const HI = `rgb(${INK})`, BG = cs.getPropertyValue('--p-bg').trim() || '#fafaf9';
  let s = 7; const R = () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
  let W, H, dpr, items = [];
  const t0 = performance.now();
  const ease = k => 1 - Math.pow(1 - Math.max(0, Math.min(1, k)), 3);

  function layout() {
    dpr = Math.min(devicePixelRatio || 1, 2); W = innerWidth; H = innerHeight;
    cv.width = W * dpr; cv.height = H * dpr;
    const m = mark.getBoundingClientRect();
    const pad = Math.max(56, Math.min(W, H) * .08);
    const keep = { l: m.left - pad, r: m.right + pad, t: m.top - pad, b: m.bottom + pad };
    const phone = W < 640;
    const bw = phone ? W * .4 : Math.min(300, W * .2), bh = phone ? H * .13 : Math.min(190, H * .2);
    // slots: [kind, centre x, centre y] as shares of the screen; one is dropped if it would reach the wordmark
    const slots = phone
      ? [['line', .27, .12], ['net', .74, .14], ['cluster', .26, .86], ['bars', .74, .87]]
      : [['line', .14, .2], ['net', .86, .22], ['cluster', .13, .79], ['area', .86, .8], ['bars', .5, .12], ['net2', .5, .88], ['cluster2', .9, .5], ['scatter', .1, .5]];
    items = [];
    slots.forEach(([kind, fx, fy], i) => {
      const w = kind === 'bars' || kind === 'net2' ? bw * .8 : bw, h = kind === 'bars' || kind === 'net2' ? bh * .7 : bh;
      const b = { x: fx * W - w / 2, y: fy * H - h / 2, w, h };
      if (b.x < 12 || b.y < 12 || b.x + w > W - 12 || b.y + h > H - 12) return;
      if (b.x < keep.r && b.x + w > keep.l && b.y < keep.b && b.y + h > keep.t) return;
      items.push(make(kind, b, i * 90));
    });
  }

  function make(kind, b, delay) {
    const it = { kind, b, delay };
    if (kind === 'line' || kind === 'area') {
      const n = 22; let v = .3 + R() * .2; it.pts = [];
      for (let i = 0; i < n; i++) { v += (R() - .38) * .12; v = Math.max(.08, Math.min(.92, v)); it.pts.push(v); }
      if (kind === 'area') it.pts2 = it.pts.map(p => Math.max(.05, p - .15 - R() * .1));
    } else if (kind === 'net' || kind === 'net2') {
      const layers = kind === 'net' ? [3, 5, 5, 2] : [4, 6, 3];
      it.nodes = layers.map((c, li) => Array.from({ length: c }, (_, ni) => ({ x: li / (layers.length - 1), y: (ni + .5) / c })));
      it.edges = []; for (let l = 0; l < layers.length - 1; l++) it.nodes[l].forEach((a, i) => it.nodes[l + 1].forEach((c, j) => it.edges.push([l, i, j])));
      it.pulses = Array.from({ length: 7 }, () => ({ e: Math.floor(R() * it.edges.length), p: R() }));
    } else if (kind === 'cluster' || kind === 'cluster2') {
      const centres = kind === 'cluster' ? [[.25, .35, INK], [.7, .3, INK], [.5, .75, INK]] : [[.3, .3, INK], [.7, .7, INK]];
      it.centres = centres; it.dots = [];
      centres.forEach(([cx, cy, col]) => { for (let i = 0; i < 16; i++) { const a = R() * 6.28, r = Math.sqrt(R()) * .16; it.dots.push({ sx: R(), sy: R(), tx: cx + Math.cos(a) * r, ty: cy + Math.sin(a) * r * 1.2, col }); } });
    } else if (kind === 'bars') {
      it.vals = Array.from({ length: 9 }, (_, i) => .25 + .6 * (i / 8) * (.7 + R() * .5));
    } else if (kind === 'scatter') {
      it.dots = Array.from({ length: 26 }, () => { const u = R(); return { u, v: Math.min(.95, Math.max(.05, .15 + u * .7 + (R() - .5) * .25)) }; });
    }
    return it;
  }

  function frame(now) {
    if (!cv.isConnected) return;
    const T = now - t0;
    x.setTransform(dpr, 0, 0, dpr, 0, 0); x.clearRect(0, 0, W, H);
    items.forEach(it => {
      const k = ease((T - 150 - it.delay) / 1300), b = it.b; if (k <= 0) return;
      x.save(); x.globalAlpha = Math.min(1, k * 1.6) * .8; x.translate(b.x, b.y);
      const X = u => u * b.w, Y = v => b.h - v * b.h;
      if (it.kind === 'line' || it.kind === 'area' || it.kind === 'bars' || it.kind === 'scatter') {
        // faint axes and grid
        x.strokeStyle = `rgba(${GREY},.22)`; x.lineWidth = 1; x.beginPath(); x.moveTo(0, 0); x.lineTo(0, b.h); x.lineTo(b.w, b.h); x.stroke();
        x.setLineDash([2, 5]); x.strokeStyle = `rgba(${GREY},.12)`; for (let g = 1; g < 4; g++) { x.beginPath(); x.moveTo(0, b.h * g / 4); x.lineTo(b.w, b.h * g / 4); x.stroke(); } x.setLineDash([]);
      }
      if (it.kind === 'line' || it.kind === 'area') {
        const n = it.pts.length, upto = k * (n - 1), last = Math.floor(upto);
        const path = (arr) => { x.beginPath(); for (let i = 0; i <= last; i++) { const px = X(i / (n - 1)), py = Y(arr[i]); i ? x.lineTo(px, py) : x.moveTo(px, py); } if (last < n - 1) { const f = upto - last; x.lineTo(X(upto / (n - 1)), Y(arr[last] + (arr[last + 1] - arr[last]) * f)); } };
        if (it.kind === 'area') {
          path(it.pts); x.lineTo(X(upto / (n - 1)), b.h); x.lineTo(0, b.h); x.closePath();
          const g = x.createLinearGradient(0, 0, 0, b.h); g.addColorStop(0, `rgba(${TEAL},.28)`); g.addColorStop(1, `rgba(${TEAL},0)`); x.fillStyle = g; x.fill();
          path(it.pts2); x.strokeStyle = `rgba(${BLUE},.35)`; x.lineWidth = 1.5; x.stroke();
        }
        path(it.pts); x.strokeStyle = `rgb(${TEAL})`; x.lineWidth = 2; x.shadowBlur = 0; x.stroke(); x.shadowBlur = 0;
        const hx = X(upto / (n - 1)), hy = Y(it.pts[last] + ((it.pts[last + 1] ?? it.pts[last]) - it.pts[last]) * (upto - last));
        x.fillStyle = HI; x.beginPath(); x.arc(hx, hy, 3.5, 0, 7); x.fill();
        for (let i = 4; i <= last; i += 6) { x.fillStyle = `rgb(${TEAL})`; x.beginPath(); x.arc(X(i / (n - 1)), Y(it.pts[i]), 2.5, 0, 7); x.fill(); }
      } else if (it.kind === 'bars') {
        const n = it.vals.length, cw = b.w / n;
        it.vals.forEach((v, i) => { const kk = ease((T - 150 - it.delay - i * 70) / 700), h = v * b.h * kk; x.fillStyle = i === n - 1 ? `rgba(${TEAL},.9)` : `rgba(${GREY},.22)`; x.fillRect(i * cw + cw * .22, b.h - h, cw * .56, h); });
      } else if (it.kind === 'scatter') {
        it.dots.forEach((p, i) => { if (i / it.dots.length > k) return; x.fillStyle = `rgba(${INK},${i % 3 ? .85 : .4})`; x.beginPath(); x.arc(X(p.u), Y(p.v), 2.6, 0, 7); x.fill(); });
        x.strokeStyle = `rgba(${TEAL},.8)`; x.lineWidth = 1.5; x.setLineDash([5, 5]); x.beginPath(); x.moveTo(0, Y(.15)); x.lineTo(X(k), Y(.15 + .7 * k)); x.stroke(); x.setLineDash([]);
      } else if (it.kind === 'net' || it.kind === 'net2') {
        const P = (l, i) => [X(it.nodes[l][i].x), it.nodes[l][i].y * b.h];
        x.lineWidth = 1;
        it.edges.forEach(([l, i, j], ei) => { if (ei / it.edges.length > k * 1.2) return; const a = P(l, i), c = P(l + 1, j); x.strokeStyle = `rgba(${TEAL},.16)`; x.beginPath(); x.moveTo(a[0], a[1]); x.lineTo(c[0], c[1]); x.stroke(); });
        if (k > .4) it.pulses.forEach(p => {
          p.p += .022; if (p.p > 1) { p.p = 0; p.e = Math.floor(R() * it.edges.length); }
          const [l, i, j] = it.edges[p.e], a = P(l, i), c = P(l + 1, j), px = a[0] + (c[0] - a[0]) * p.p, py = a[1] + (c[1] - a[1]) * p.p;
          x.strokeStyle = `rgba(${TEAL},.65)`; x.beginPath(); x.moveTo(a[0], a[1]); x.lineTo(c[0], c[1]); x.stroke();
          x.fillStyle = HI; x.beginPath(); x.arc(px, py, 2.4, 0, 7); x.fill();
        });
        it.nodes.forEach((layer, l) => layer.forEach((nd, i) => { const [px, py] = P(l, i), on = ((T / 180 + l * 2 + i) % 7) < 1.2; x.fillStyle = BG; x.strokeStyle = on ? `rgb(${TEAL})` : `rgba(${TEAL},.6)`; x.lineWidth = 1.5; x.beginPath(); x.arc(px, py, on ? 5 : 4, 0, 7); x.fill(); x.stroke(); if (on) { x.fillStyle = `rgba(${TEAL},.9)`; x.beginPath(); x.arc(px, py, 2, 0, 7); x.fill(); } }));
      } else if (it.kind === 'cluster' || it.kind === 'cluster2') {
        it.dots.forEach(p => { const px = X(p.sx + (p.tx - p.sx) * k), py = (p.sy + (p.ty - p.sy) * k) * b.h; x.fillStyle = `rgba(${p.col},.85)`; x.beginPath(); x.arc(px, py, 2.4, 0, 7); x.fill(); });
        if (k > .75) it.centres.forEach(([cx, cy, col]) => { x.strokeStyle = `rgba(${col},${(k - .75) * 2})`; x.lineWidth = 1; x.setLineDash([3, 4]); x.beginPath(); x.ellipse(X(cx), cy * b.h, b.w * .2, b.h * .24, 0, 0, 7); x.stroke(); x.setLineDash([]); x.fillStyle = `rgb(${col})`; x.beginPath(); x.moveTo(X(cx), cy * b.h - 4); x.lineTo(X(cx) + 4, cy * b.h); x.lineTo(X(cx), cy * b.h + 4); x.lineTo(X(cx) - 4, cy * b.h); x.fill(); });
      }
      x.restore();
    });
    requestAnimationFrame(frame);
  }
  layout(); addEventListener('resize', layout);
  requestAnimationFrame(frame);
})();
