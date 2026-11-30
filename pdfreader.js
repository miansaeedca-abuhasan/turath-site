// In-app PDF reader for «متفرق pdf کتب» (owner 28-11-2026). Loaded only when a PDF is opened; pdf.js (pdfjs/) is loaded on demand.
// The file comes from /api/pdf?b=<n> (own function, Range requests). Pages are drawn only when near the screen; far pages are freed, so the phone stays light.
// Reading place (page + position inside the page + zoom) is kept per book in localStorage `pdfpos_<n>`.
(function () {
  const ST = k => { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } };
  const SV = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
  let PDFJS = null, cur = null;
  const loadLib = () => PDFJS || (PDFJS = import('./pdfjs/pdf.min.mjs').then(m => { m.GlobalWorkerOptions.workerSrc = 'pdfjs/pdf.worker.min.mjs'; return m; }));
  function close() {
    if (!cur) return; try { cur.stop(); } catch (e) {} cur = null;
  }
  async function open(n, box, T) {
    close();
    const key = 'pdfpos_' + n, saved = ST(key) || {p: 1, f: 0, z: 1};
    let zoom = Math.min(3, Math.max(1, +saved.z || 1)), pdf = null, pages = [], io = null, dead = false, total = 0, ratio = 1.414;
    const el = (t, a, ...c) => { const e = document.createElement(t); if (a) for (const k in a) { if (k === 'on') for (const ev in a.on) e.addEventListener(ev, a.on[ev]); else if (a[k] != null) e.setAttribute(k, a[k]); } c.forEach(x => e.append(x)); return e; };
    const rtl = T.dir === 'rtl';
    const info = el('span', {class: 'pdfi', dir: 'ltr'}, '…'), bz = (t, d, lab) => el('button', {class: 'pdfb', type: 'button', 'aria-label': lab, on: {click: () => setZoom(zoom + d)}}, t);
    let auto = 0, raf = 0, last = 0;
    const stopAuto = () => { auto = 0; cancelAnimationFrame(raf); ab.classList.remove('on'); ab.textContent = '▶'; };
    let acc = 0; const tick = t => { if (!auto || dead) return; if (last) { acc += Math.min(60, t - last) * 0.03; const k = Math.floor(acc); if (k >= 1) { window.scrollBy(0, k); acc -= k; } } last = t; raf = requestAnimationFrame(tick); };   // slow: about 30 px per second (the fractional part is kept by the browser on most screens)
    const ab = el('button', {class: 'pdfb pdfa', type: 'button', 'aria-label': T.auto, title: T.auto, on: {click: () => { if (auto) { stopAuto(); return; } auto = 1; last = 0; ab.classList.add('on'); ab.textContent = '❚❚'; raf = requestAnimationFrame(tick); }}}, '▶');
    ['wheel', 'touchstart', 'keydown'].forEach(ev => addEventListener(ev, e => { if (auto && !(e.target && e.target.closest && e.target.closest('.pdfa'))) stopAuto(); }, {passive: true}));
    const bar = el('div', {class: 'pdfbar', dir: 'ltr'}, bz('−', -0.25, T.zoomOut), info, bz('+', 0.25, T.zoomIn), ab, T.shareEl || '', el('a', {class: 'pdfb pdfx', href: T.direct, target: '_blank', rel: 'noopener', title: T.newWin, 'aria-label': T.newWin}, '↗'));
    const wrap = el('div', {class: 'pdfwrap'}), msg = el('p', {class: 'pdfmsg', dir: T.dir}, T.loading);
    box.replaceChildren(bar, msg, wrap);
    const cw = () => Math.max(200, Math.min(wrap.clientWidth || box.clientWidth || 360, 1400));
    const off = () => { const a = document.querySelector('.appbar'), h = a ? a.offsetHeight : 56; bar.style.top = h + 'px'; return h + 4; };
    const baseW = p => Math.max(120, Math.min(cw(), (innerHeight - off() - 8) / p.r));   // whole page fits the screen (width and height); portrait or landscape
    const fitW = p => baseW(p) * zoom;
    const topOf = p => { const r = p.d.getBoundingClientRect(); return r.top + scrollY; };
    const here = () => { // page at the top of the screen + position inside it
      const y = scrollY + off(); let lo = 0, hi = pages.length - 1;
      while (lo < hi) { const m = (lo + hi + 1) >> 1; if (topOf(pages[m]) <= y) lo = m; else hi = m - 1; }
      const p = pages[lo]; if (!p) return null; const t = topOf(p), h = p.d.offsetHeight || 1;
      return {p: lo + 1, f: Math.max(0, Math.min(1, (y - t) / h))};
    };
    let tmr = 0; const remember = () => { clearTimeout(tmr); tmr = setTimeout(() => { const h = here(); if (h) { SV(key, {p: h.p, f: +h.f.toFixed(3), z: zoom}); info.textContent = h.p + ' / ' + total; } }, 350); };
    const place = (pp, ff) => { const p = pages[pp - 1]; if (p) scrollTo(0, topOf(p) + ff * p.d.offsetHeight - off()); };
    const size = p => { const w = fitW(p); p.d.style.width = w + 'px'; p.d.style.height = Math.round(w * p.r) + 'px'; };
    const free = p => { if (p.c) { p.c.width = 0; p.c.height = 0; p.c.remove(); p.c = null; } p.on = false; };
    async function draw(p) {
      if (p.on || dead) return; p.on = true; const my = ++p.v;
      try {
        const pg = await pdf.getPage(p.i); if (dead || my !== p.v) return;
        const v1 = pg.getViewport({scale: 1}), r = v1.height / v1.width;
        if (Math.abs(r - p.r) > 0.002) { const a = here(); p.r = r; size(p); if (a && a.p > p.i) place(a.p, a.f); }
        const css = fitW(p), dpr = Math.min(window.devicePixelRatio || 1, 2), vp = pg.getViewport({scale: css * dpr / v1.width});
        const c = document.createElement('canvas'); c.width = Math.floor(vp.width); c.height = Math.floor(vp.height); c.style.width = '100%'; c.style.height = '100%';
        await pg.render({canvasContext: c.getContext('2d'), viewport: vp}).promise; if (dead || my !== p.v) return;
        if (p.c) p.c.remove(); p.c = c; p.d.replaceChildren(c); pg.cleanup();
      } catch (e) { if (!dead) p.on = false; }
    }
    function watch() {
      if (io) io.disconnect();
      io = new IntersectionObserver(es => { es.forEach(e => { const p = e.target.__p; if (e.isIntersecting) draw(p); else { p.v++; free(p); } }); }, {rootMargin: '120% 0px'});
      pages.forEach(p => io.observe(p.d));
    }
    function setZoom(z) {
      z = Math.min(3, Math.max(1, Math.round(z * 4) / 4)); if (z === zoom) return; const a = here(); zoom = z;
      pages.forEach(p => { p.v++; free(p); size(p); }); if (a) place(a.p, a.f); watch(); remember();
    }
    const onScroll = () => remember(); addEventListener('scroll', onScroll, {passive: true});
    const onHide = () => { const h = here(); if (h) SV(key, {p: h.p, f: +h.f.toFixed(3), z: zoom}); }; addEventListener('pagehide', onHide); document.addEventListener('visibilitychange', onHide);
    let rz = 0; const onRes = () => { clearTimeout(rz); rz = setTimeout(() => { const a = here(); pages.forEach(p => { p.v++; free(p); size(p); }); if (a) place(a.p, a.f); watch(); }, 250); }; addEventListener('resize', onRes);
    cur = {stop() { dead = true; stopAuto(); onHide(); removeEventListener('scroll', onScroll); removeEventListener('pagehide', onHide); document.removeEventListener('visibilitychange', onHide); removeEventListener('resize', onRes); if (io) io.disconnect(); pages.forEach(free); try { pdf && pdf.destroy(); } catch (e) {} }};
    try {
      const lib = await loadLib(); if (dead) return;
      const task = lib.getDocument({url: T.url, isEvalSupported: false, disableAutoFetch: true, wasmUrl: 'pdfjs/wasm/', useSystemFonts: false});
      pdf = await task.promise; if (dead) return;
      total = pdf.numPages; try { const f = await pdf.getPage(1); const v = f.getViewport({scale: 1}); ratio = v.height / v.width; } catch (e) {}
      msg.remove(); info.textContent = '1 / ' + total;
      for (let i = 1; i <= total; i++) { const d = el('div', {class: 'pdfp'}); const p = {i, d, r: ratio, c: null, on: false, v: 0}; d.__p = p; size(p); pages.push(p); wrap.append(d); }
      place(Math.min(total, Math.max(1, +saved.p || 1)), +saved.f || 0); watch(); remember();
    } catch (e) {
      if (dead) return; msg.textContent = T.fail; msg.append(el('br'), el('a', {class: 'pdfb pdfx', href: T.direct, target: '_blank', rel: 'noopener'}, T.newWin));
    }
  }
  window.PDFR = {open, close, _state: () => cur};
})();
