// «متفرق pdf کتب» (owner 28-11-2026): the app reads these PDFs INSIDE the page. The browser may not fetch archive.org directly (site policy), so this small
// function passes ONLY the listed files through (GET /api/pdf?b=<number>), with Range support so the reader loads the pages it shows, not the whole file.
// Nothing is stored. The numbers are the order of MISC_PDF in index.html.
const FILES = [
  'dumbooks/IMAM_BUKHARI_K_JARH_O_TADIL_K_QAWAID.pdf',
  'dumbooks/AKHBAR_E_AHAAD_AUR_UNKI_ISTIDLALI_HAISIYAT.pdf',
  'BestUrduBooks1217/IJRA-E-USOOL_E_HADITH.pdf',
  'dumbooks/ULOOM_UL_HADITH.pdf'
];
const COPY = ['content-length', 'content-range', 'accept-ranges', 'etag', 'last-modified'];
export async function onRequest({request}) {
  if (request.method !== 'GET' && request.method !== 'HEAD') return new Response('method', {status: 405});
  const b = new URL(request.url).searchParams.get('b');
  const f = /^\d+$/.test(b || '') ? FILES[+b] : null;
  if (!f) return new Response('not found', {status: 404});
  const h = new Headers(), rg = request.headers.get('Range');
  if (rg && /^bytes=\d*-\d*$/.test(rg)) h.set('Range', rg);
  let r;
  try { r = await fetch('https://archive.org/download/' + f, {method: request.method, headers: h, redirect: 'follow'}); } catch (e) { return new Response('upstream', {status: 502}); }
  if (!r.ok && r.status !== 206) return new Response('upstream ' + r.status, {status: 502});
  const o = new Headers({'Content-Type': 'application/pdf', 'Cache-Control': 'public, max-age=86400', 'X-Content-Type-Options': 'nosniff', 'Accept-Ranges': 'bytes'});
  COPY.forEach(k => { const v = r.headers.get(k); if (v) o.set(k, v); });
  return new Response(r.body, {status: r.status, headers: o});
}
