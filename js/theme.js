// Light and dark themes. The head script applies a saved choice before the page paints;
// with no saved choice the page follows the visitor's system setting. The header switch flips it.
(function () {
  const root = document.documentElement;
  const mq = matchMedia('(prefers-color-scheme: dark)');
  const current = () => root.dataset.theme || (mq.matches ? 'dark' : 'light');

  function sync() {
    const t = current();
    root.dataset.tone = t;   // system.css keys the dark footer on this
    document.querySelectorAll('[data-theme-toggle]').forEach(b => {
      b.setAttribute('aria-label', t === 'dark' ? 'Switch to light theme' : 'Switch to dark theme');
      b.setAttribute('aria-pressed', String(t === 'dark'));
    });
    dispatchEvent(new CustomEvent('dav:theme', { detail: t }));
  }

  function set(t) {
    root.classList.add('theme-switching');
    root.dataset.theme = t;
    try { localStorage.setItem('dav-theme', t); } catch (e) {}
    sync();
    setTimeout(() => root.classList.remove('theme-switching'), 320);
  }

  document.addEventListener('click', e => {
    const b = e.target.closest('[data-theme-toggle]');
    if (b) set(current() === 'dark' ? 'light' : 'dark');
  });
  mq.addEventListener('change', () => { if (!root.dataset.theme) sync(); });
  sync();
})();
