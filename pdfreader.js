// In-app PDF reader for «متفرق pdf کتب» (owner 28-11-2026). Loaded only when a PDF is opened; pdf.js (pdfjs/) is loaded on demand.
// The file comes from /api/pdf?b=<n> (own function, Range requests). Pages are drawn only when near the screen; far pages are freed, so the phone stays light.
// Reading place (page + position inside the page + zoom) is kept per book in localStorage `pdfpos_<n>`.
(function () {
  const ST = k => { try { return JSON.parse(localStorage.getItem(k)); } catch (e) { return null; } };
  const SV = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} };
  let PDFJS = null, cur = null, LIB = null;
  const TL = {
    ur: {tools: 'نشان لگانے کے اوزار', none: 'پڑھنا / اسکرول', text: 'متن چن کر کاپی کریں', hl: 'ہائی لائٹ', box: 'باکس', arrow: 'تیر', line: 'سیدھی لکیر', pen: 'قلم', era: 'مٹانے والا', undo: 'پچھلا عمل واپس', clr: 'اس صفحے کے نشان مٹائیں', copyp: 'اس صفحے کا متن کاپی کریں', thin: 'باریک', mid: 'درمیانی', thick: 'موٹی', done: 'متن کاپی ہو گیا', none2: 'اس صفحے میں متن نہیں ملا (یہ اسکین ہے)', sure: 'پکا مٹائیں؟', c: ['زرد', 'سبز', 'گلابی', 'نیلا']},
    ar: {tools: 'أدوات التعليم', none: 'قراءة / تمرير', text: 'تحديد النص ونسخه', hl: 'تمييز', box: 'مربع', arrow: 'سهم', line: 'خط مستقيم', pen: 'قلم', era: 'ممحاة', undo: 'تراجع', clr: 'مسح علامات هذه الصفحة', copyp: 'نسخ نص هذه الصفحة', thin: 'رفيع', mid: 'متوسط', thick: 'عريض', done: 'تم نسخ النص', none2: 'لا يوجد نص في هذه الصفحة (صفحة ممسوحة)', sure: 'تأكيد المسح؟', c: ['أصفر', 'أخضر', 'وردي', 'أزرق']},
    en: {tools: 'Marking tools', none: 'Read / scroll', text: 'Select and copy text', hl: 'Highlight', box: 'Box', arrow: 'Arrow', line: 'Straight line', pen: 'Pen', era: 'Eraser', undo: 'Undo', clr: 'Clear marks of this page', copyp: 'Copy this page\'s text', thin: 'Thin', mid: 'Medium', thick: 'Thick', done: 'Text copied', none2: 'No text on this page (it is a scan)', sure: 'Clear for sure?', c: ['Yellow', 'Green', 'Pink', 'Blue']}
  };
  const HLC = ['#ffe14d', '#6fd36f', '#ff8fc0', '#6db8ff'], PC = ['#d62828', '#1d6fd1', '#1c8a3a', '#222222'];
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
    const tg = el('button', {class: 'pdfb', type: 'button', 'aria-label': (TL[T.ui] || TL[T.dir === 'rtl' ? 'ur' : 'en']).tools, title: (TL[T.ui] || TL[T.dir === 'rtl' ? 'ur' : 'en']).tools, on: {click: () => { if (!tools) { buildTools(); bar.after(tools); } tools.hidden = !tools.hidden; tg.classList.toggle('on', !tools.hidden); if (tools.hidden) setMode('none'); else setMode('none'); off(); }}}, '✎');
    const bar = el('div', {class: 'pdfbar', dir: 'ltr'}, bz('−', -0.25, T.zoomOut), info, bz('+', 0.25, T.zoomIn), ab, tg, T.shareEl || '', el('a', {class: 'pdfb pdfx', href: T.direct, target: '_blank', rel: 'noopener', title: T.newWin, 'aria-label': T.newWin}, '↗'));
    const wrap = el('div', {class: 'pdfwrap'}), msg = el('p', {class: 'pdfmsg', dir: T.dir}, T.loading);
    box.replaceChildren(bar, msg, wrap);
    const cw = () => Math.max(200, Math.min(wrap.clientWidth || box.clientWidth || 360, 1400));
    const off = () => { const a = document.querySelector('.appbar'), h = a ? a.offsetHeight : 56; bar.style.top = h + 'px'; if (tools) tools.style.top = (h + bar.offsetHeight + 4) + 'px'; return h + 4; };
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
    const size = p => { const w = fitW(p); p.d.style.width = w + 'px'; p.d.style.height = Math.round(w * p.r) + 'px'; if (p.s) paint(p); };
    const free = p => { if (p.c) { p.c.width = 0; p.c.height = 0; p.c.remove(); p.c = null; } if (p.t) { p.t.remove(); p.t = null; } p.on = false; };

    // ---- marking tools (owner 04-12-2026): highlight, box, arrow, line, pen, eraser; stored only on this device (pdfann_<n>); coordinates are fractions of the page so zoom never moves them
    const lab = TL[T.ui] || TL[T.dir === 'rtl' ? 'ur' : 'en'], akey = 'pdfann_' + n;
    let ann = ST(akey) || {}, mode = 'none', col = 0, wid = 1, undo = [], tools = null;
    const WID = [2, 4, 8];
    const saveAnn = () => SV(akey, ann);
    const S = (t, a) => { const e = document.createElementNS('http://www.w3.org/2000/svg', t); for (const k in a) e.setAttribute(k, a[k]); return e; };
    function itemEl(it, W, H) {
      const c = it.c, w = it.w || 2;
      if (it.t === 'h') { const r = S('rect', {x: Math.min(it.a, it.c2) * W, y: Math.min(it.b, it.d) * H, width: Math.abs(it.c2 - it.a) * W, height: Math.abs(it.d - it.b) * H, fill: c, 'fill-opacity': .38}); r.style.mixBlendMode = 'multiply'; return r; }
      if (it.t === 'b') return S('rect', {x: Math.min(it.a, it.c2) * W, y: Math.min(it.b, it.d) * H, width: Math.abs(it.c2 - it.a) * W, height: Math.abs(it.d - it.b) * H, fill: 'none', stroke: c, 'stroke-width': w});
      if (it.t === 'p') return S('polyline', {points: it.pts.map(q => q[0] * W + ',' + q[1] * H).join(' '), fill: 'none', stroke: c, 'stroke-width': w, 'stroke-linecap': 'round', 'stroke-linejoin': 'round'});
      const x1 = it.a * W, y1 = it.b * H, x2 = it.c2 * W, y2 = it.d * H, g = S('g', {stroke: c, 'stroke-width': w, 'stroke-linecap': 'round', fill: 'none'});
      g.append(S('line', {x1, y1, x2, y2}));
      if (it.t === 'a') { const an = Math.atan2(y2 - y1, x2 - x1), L = 8 + w * 2.2; g.append(S('polyline', {points: [x2 - L * Math.cos(an - .45), y2 - L * Math.sin(an - .45), x2, y2, x2 - L * Math.cos(an + .45), y2 - L * Math.sin(an + .45)].join(',')})); }
      return g;
    }
    function paint(p) {
      const W = p.d.offsetWidth || 1, H = p.d.offsetHeight || 1; p.s.setAttribute('width', W); p.s.setAttribute('height', H); p.s.setAttribute('viewBox', '0 0 ' + W + ' ' + H); p.s.replaceChildren();
      (ann[p.i] || []).forEach(it => p.s.append(itemEl(it, W, H)));
    }
    const dist2 = (px, py, x1, y1, x2, y2) => { const dx = x2 - x1, dy = y2 - y1, l = dx * dx + dy * dy; let t = l ? ((px - x1) * dx + (py - y1) * dy) / l : 0; t = Math.max(0, Math.min(1, t)); const qx = x1 + t * dx, qy = y1 + t * dy; return Math.hypot(px - qx, py - qy); };
    function hit(it, x, y, W, H) { // x,y in px
      const tol = 10, a = it.a * W, b = it.b * H, c = (it.c2 || 0) * W, d = (it.d || 0) * H;
      if (it.t === 'h') return x >= Math.min(a, c) - 2 && x <= Math.max(a, c) + 2 && y >= Math.min(b, d) - 2 && y <= Math.max(b, d) + 2;
      if (it.t === 'b') { const x0 = Math.min(a, c), x1 = Math.max(a, c), y0 = Math.min(b, d), y1 = Math.max(b, d); return Math.min(dist2(x, y, x0, y0, x1, y0), dist2(x, y, x1, y0, x1, y1), dist2(x, y, x1, y1, x0, y1), dist2(x, y, x0, y1, x0, y0)) < tol; }
      if (it.t === 'p') { for (let i = 1; i < it.pts.length; i++) if (dist2(x, y, it.pts[i - 1][0] * W, it.pts[i - 1][1] * H, it.pts[i][0] * W, it.pts[i][1] * H) < tol) return true; return it.pts.length === 1 && Math.hypot(x - it.pts[0][0] * W, y - it.pts[0][1] * H) < tol; }
      return dist2(x, y, a, b, c, d) < tol;
    }
    function bindDraw(p) {
      let it = null, id = null, ers = false;
      const pos = e => { const r = p.d.getBoundingClientRect(); return [Math.max(0, Math.min(1, (e.clientX - r.left) / r.width)), Math.max(0, Math.min(1, (e.clientY - r.top) / r.height)), r]; };
      const erase = e => { const [fx, fy, r] = pos(e), L = ann[p.i] || []; for (let i = L.length - 1; i >= 0; i--) if (hit(L[i], fx * r.width, fy * r.height, r.width, r.height)) { undo.push({del: L[i], i: p.i, k: i}); L.splice(i, 1); paint(p); saveAnn(); return; } };
      p.d.addEventListener('pointerdown', e => {
        if (!{h: 1, b: 1, a: 1, l: 1, p: 1, e: 1}[mode] || (e.pointerType === 'mouse' && e.button !== 0)) return;
        e.preventDefault(); id = e.pointerId; try { p.d.setPointerCapture(id); } catch (x) {}
        if (mode === 'e') { ers = true; erase(e); return; }
        const [fx, fy] = pos(e); it = {t: mode, c: mode === 'h' ? HLC[col] : PC[col], w: WID[wid], a: fx, b: fy, c2: fx, d: fy}; if (mode === 'p') it.pts = [[fx, fy]];
        p.s.append(itemEl(it, p.d.offsetWidth, p.d.offsetHeight));
      });
      p.d.addEventListener('pointermove', e => {
        if (e.pointerId !== id) return; if (ers) { erase(e); return; } if (!it) return;
        const [fx, fy] = pos(e); if (it.t === 'p') it.pts.push([fx, fy]); else { it.c2 = fx; it.d = fy; }
        if (p.s.lastChild) p.s.lastChild.remove(); p.s.append(itemEl(it, p.d.offsetWidth, p.d.offsetHeight));
      });
      const up = e => {
        if (e.pointerId !== id) return; id = null; if (ers) { ers = false; return; } if (!it) return;
        const W = p.d.offsetWidth, H = p.d.offsetHeight, tiny = it.t !== 'p' && Math.hypot((it.c2 - it.a) * W, (it.d - it.b) * H) < 4;
        if (!tiny && !(it.t === 'p' && it.pts.length < 2)) { (ann[p.i] = ann[p.i] || []).push(it); undo.push({add: it, i: p.i}); saveAnn(); }
        it = null; paint(p);
      };
      p.d.addEventListener('pointerup', up); p.d.addEventListener('pointercancel', up);
    }
    function undoLast() {
      const u = undo.pop(); if (!u) return; const L = ann[u.i] = ann[u.i] || [];
      if (u.add) { const k = L.indexOf(u.add); if (k >= 0) L.splice(k, 1); } else L.splice(Math.min(u.k, L.length), 0, u.del);
      const p = pages[u.i - 1]; if (p) paint(p); saveAnn();
    }
    async function addText(p, pg, vp) { // selectable text (only for PDFs that really contain text)
      try {
        const tc = await pg.getTextContent(); if (dead || !p.c || mode !== 'text') { pg.cleanup(); return; }
        if (!tc.items.length) { hintNoText(p); pg.cleanup(); return; }
        const t = document.createElement('div'); t.className = 'pdftl'; t.style.setProperty('--total-scale-factor', vp.scale); t.style.setProperty('--scale-factor', vp.scale); t.style.setProperty('--scale-round-x', '1px'); t.style.setProperty('--scale-round-y', '1px');
        p.d.append(t); p.t = t; await new LIB.TextLayer({textContentSource: tc, container: t, viewport: vp}).render();
      } catch (e) {}
      try { pg.cleanup(); } catch (e) {}
    }
    const hintNoText = p => { const h = document.createElement('div'); h.className = 'pdfnt'; h.textContent = lab.none2; p.d.append(h); p.t = h; setTimeout(() => { if (p.t === h) { h.remove(); p.t = null; } }, 3500); };
    async function copyPage() {
      const h = here(); if (!h) return; const pg = await pdf.getPage(h.p); let txt = '';
      try { const tc = await pg.getTextContent(); txt = tc.items.map(x => x.str + (x.hasEOL ? '\n' : '')).join('').replace(/[ \t]+\n/g, '\n').trim(); } catch (e) {}
      try { pg.cleanup(); } catch (e) {}
      if (!txt) { msg2(lab.none2); return; }
      let ok = false; try { await navigator.clipboard.writeText(txt); ok = true; } catch (e) { const ta = document.createElement('textarea'); ta.value = txt; ta.style.cssText = 'position:fixed;opacity:0'; document.body.append(ta); ta.select(); try { ok = document.execCommand('copy'); } catch (x) {} ta.remove(); }
      msg2(ok ? lab.done : lab.none2);
    }
    const msg2 = t => { const m = el('div', {class: 'pdftoast'}, t); document.body.append(m); setTimeout(() => m.remove(), 2200); };
    function setMode(m) {
      mode = m; wrap.classList.toggle('pdfdraw', {h: 1, b: 1, a: 1, l: 1, p: 1, e: 1}[m] === 1); wrap.classList.toggle('pdftext', m === 'text');
      if (tools) { tools.querySelectorAll('[data-m]').forEach(b => b.classList.toggle('on', b.dataset.m === m)); tools.querySelectorAll('.pdfsw').forEach(b => b.style.display = ({h: 1, b: 1, a: 1, l: 1, p: 1}[m]) ? '' : 'none'); tools.querySelectorAll('.pdfwd').forEach(b => b.style.display = ({b: 1, a: 1, l: 1, p: 1}[m]) ? '' : 'none'); paintSw(); }
      pages.forEach(q => { if (q.t) { q.t.remove(); q.t = null; } if (q.on) { q.on = false; q.v++; if (q.c) { q.c.remove(); q.c = null; } draw(q); } });
    }
    function paintSw() { if (!tools) return; const set = mode === 'h' ? HLC : PC; tools.querySelectorAll('.pdfsw').forEach((b, i) => { b.style.background = set[i]; b.classList.toggle('on', i === col); }); tools.querySelectorAll('.pdfwd').forEach((b, i) => b.classList.toggle('on', i === wid)); }
    function buildTools() {
      const tb = (m, t, txt) => el('button', {class: 'pdfb', type: 'button', 'data-m': m, title: t, 'aria-label': t, on: {click: () => setMode(mode === m ? 'none' : m)}}, txt);
      tools = el('div', {class: 'pdfbar pdftools', dir: 'ltr', hidden: ''},
        tb('text', lab.text, 'T'), tb('h', lab.hl, '▮'), tb('b', lab.box, '▭'), tb('a', lab.arrow, '➚'), tb('l', lab.line, '╱'), tb('p', lab.pen, '✎'), tb('e', lab.era, '⌫'),
        ...HLC.map((c, i) => el('button', {class: 'pdfb pdfsw', type: 'button', title: lab.c[i], 'aria-label': lab.c[i], on: {click: () => { col = i; paintSw(); }}})),
        ...[['thin', '·'], ['mid', '•'], ['thick', '●']].map((w, i) => el('button', {class: 'pdfb pdfwd', type: 'button', title: lab[w[0]], 'aria-label': lab[w[0]], on: {click: () => { wid = i; paintSw(); }}}, w[1])),
        el('button', {class: 'pdfb', type: 'button', title: lab.undo, 'aria-label': lab.undo, on: {click: undoLast}}, '↶'),
        el('button', {class: 'pdfb', type: 'button', title: lab.copyp, 'aria-label': lab.copyp, on: {click: copyPage}}, '⎘'),
        (() => { let t = 0; const b = el('button', {class: 'pdfb', type: 'button', title: lab.clr, 'aria-label': lab.clr, on: {click: () => { if (!t) { t = setTimeout(() => { t = 0; b.textContent = '🗑'; }, 3500); b.textContent = lab.sure; return; } clearTimeout(t); t = 0; b.textContent = '🗑'; const h = here(); if (h && (ann[h.p] || []).length) { (ann[h.p] || []).forEach(x => undo.push({del: x, i: h.p, k: 0})); ann[h.p] = []; paint(pages[h.p - 1]); saveAnn(); } }}}, '🗑'); return b; })());
      return tools;
    }
    async function draw(p) {
      if (p.on || dead) return; p.on = true; const my = ++p.v;
      try {
        const pg = await pdf.getPage(p.i); if (dead || my !== p.v) return;
        const v1 = pg.getViewport({scale: 1}), r = v1.height / v1.width;
        if (Math.abs(r - p.r) > 0.002) { const a = here(); p.r = r; size(p); if (a && a.p > p.i) place(a.p, a.f); }
        const css = fitW(p), dpr = Math.min(window.devicePixelRatio || 1, 2), vp = pg.getViewport({scale: css * dpr / v1.width});
        const c = document.createElement('canvas'); c.width = Math.floor(vp.width); c.height = Math.floor(vp.height); c.style.width = '100%'; c.style.height = '100%';
        await pg.render({canvasContext: c.getContext('2d'), viewport: vp}).promise; if (dead || my !== p.v) return;
        if (p.c) p.c.remove(); if (p.t) { p.t.remove(); p.t = null; } p.c = c; p.d.insertBefore(c, p.d.firstChild); paint(p); if (mode === 'text') addText(p, pg, vp); else pg.cleanup();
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
      const lib = await loadLib(); LIB = lib; if (dead) return;
      const task = lib.getDocument({url: T.url, isEvalSupported: false, disableAutoFetch: true, wasmUrl: 'pdfjs/wasm/', useSystemFonts: false});
      pdf = await task.promise; if (dead) return;
      total = pdf.numPages; try { const f = await pdf.getPage(1); const v = f.getViewport({scale: 1}); ratio = v.height / v.width; } catch (e) {}
      if (msg) msg.remove(); info.textContent = '1 / ' + total;
      for (let i = 1; i <= total; i++) { const d = el('div', {class: 'pdfp'}); const p = {i, d, r: ratio, c: null, on: false, v: 0, s: document.createElementNS('http://www.w3.org/2000/svg', 'svg'), t: null}; p.s.setAttribute('class', 'pdfann'); d.append(p.s); d.__p = p; size(p); bindDraw(p); pages.push(p); wrap.append(d); }
      place(Math.min(total, Math.max(1, +saved.p || 1)), +saved.f || 0); watch(); remember();
    } catch (e) {
      if (dead) return; msg.textContent = T.fail; msg.append(el('br'), el('a', {class: 'pdfb pdfx', href: T.direct, target: '_blank', rel: 'noopener'}, T.newWin));
    }
  }
  window.PDFR = {open, close, _state: () => cur};
})();
