// owner 27-12-2026: the visitor's COUNTRY CODE only (Cloudflare header), so the app can offer the translation languages of that country.
// Nothing is stored or logged; no city, no location.
export async function onRequest({request}) {
  const c = (request.headers.get('CF-IPCountry') || '').toUpperCase();
  return new Response(JSON.stringify({c: /^[A-Z]{2}$/.test(c) ? c : ''}), {headers: {'content-type': 'application/json', 'cache-control': 'no-store'}});
}
