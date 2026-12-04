// «متفرق pdf کتب» (owner 28-11-2026): the app reads these PDFs INSIDE the page. The browser may not fetch archive.org directly (site policy), so this small
// function passes ONLY the listed files through (GET /api/pdf?b=<number>), with Range support so the reader loads the pages it shows, not the whole file.
// Nothing is stored. The numbers are the order of MISC_PDF in index.html.
const FILES = [
  'dumbooks/IMAM_BUKHARI_K_JARH_O_TADIL_K_QAWAID.pdf',
  'dumbooks/AKHBAR_E_AHAAD_AUR_UNKI_ISTIDLALI_HAISIYAT.pdf',
  'BestUrduBooks1217/IJRA-E-USOOL_E_HADITH.pdf',
  'dumbooks/ULOOM_UL_HADITH.pdf',
  'nabi-e-rehmat-ke-mojazat-aur-pesheengoiya-n',   // item id (no «/»): the PDF file name is read from the item's metadata
  'bmar26/SHAH_E_KAONAIN_[SAW]_KI_SHAHZADIAN.pdf',
  '20260207_20260207_1007',   // item id: the PDF file name is read from the item's metadata
  'https://assunnah.live/wp-content/uploads/2021/05/Taqleed-Aaema-arbaa-ki-Nazr-Mein.pdf',
  '20260811_20260811_0920',
  '20260811_20260811_0501',
  '20260630_20260630_0942',
  '20260629_20260629_1153',
  'FadhayluRahmatIlilAalameen/AhkamESatrOHijaabByMuhammadIqbalKilani.pdf',
  'FadhayluRahmatIlilAalameen/Asaan Lughat Al Quraan.pdf',
  'FadhayluRahmatIlilAalameen/Dosti aur Dushmani-Alwala wal Bara By Muhammad Iqbal Kilani.pdf',
  'FadhayluRahmatIlilAalameen/Dosti-Aur-Dushmani-Ka-Islami-Mayar.pdf',
  'FadhayluRahmatIlilAalameen/Dua_Key_Masail.pdf',
  'FadhayluRahmatIlilAalameen/Durood_Sharif_ke_Masael.pdf',
  'FadhayluRahmatIlilAalameen/Fadhayl_us_Sahaba.pdf',
  'FadhayluRahmatIlilAalameen/Fadhaylu_Rahmat_ilil_Aalameen.pdf',
  'FadhayluRahmatIlilAalameen/Hajj_aur_Umra_Ke_Masayal.pdf',
  'FadhayluRahmatIlilAalameen/Huqooq_rahmatull_lil_aalameen.pdf',
  'FadhayluRahmatIlilAalameen/Jahannam_Ka_Bayaan.pdf',
  'FadhayluRahmatIlilAalameen/Jannat_Ka_Bayaan.pdf',
  'FadhayluRahmatIlilAalameen/Kitab_ul_Amri_bil_Maroofi_wan_Nahi_anil_Munkari.pdf',
  'FadhayluRahmatIlilAalameen/Kitab_ul_Kabayr_was_Saghayr.pdf',
  'FadhayluRahmatIlilAalameen/Kitab_ul_Libas.pdf',
  'FadhayluRahmatIlilAalameen/Kitab_ul_Masajid.pdf',
  'FadhayluRahmatIlilAalameen/Kitab_ul_Shafa.pdf',
  'FadhayluRahmatIlilAalameen/Kitab_un_Nikah.pdf',
  'FadhayluRahmatIlilAalameen/Kitab_uz_Zakat.pdf',
  'FadhayluRahmatIlilAalameen/Kitabu_Ahwal_il_Qabr.pdf',
  'FadhayluRahmatIlilAalameen/Kitabu_Ahwal_issaah.pdf',
  'FadhayluRahmatIlilAalameen/Kitabu_Ashrat_is_Saah.pdf',
  'FadhayluRahmatIlilAalameen/Kitabu_Ittiba_us_Sunnah.pdf',
  'FadhayluRahmatIlilAalameen/Kitabu_Taleemat_il_Quran_il_Majeed.pdf',
  'FadhayluRahmatIlilAalameen/Nimaz_K_Masail.pdf',
  'FadhayluRahmatIlilAalameen/Rozoun_K_Masail.pdf',
  'FadhayluRahmatIlilAalameen/Tahaarat_K_Masayal.pdf',
  'FadhayluRahmatIlilAalameen/Talaaq_Ke_Masail.pdf',
  'FadhayluRahmatIlilAalameen/Tauheed_K_Masail.pdf',
  'FadhayluRahmatIlilAalameen/fazele_quran_majeed.pdf',
  'FadhayluRahmatIlilAalameen/janaze_ke_masayel.pdf',
  'Besturdubooks217/MUHAMMAD-E-ARABI-ENCYCLOPEDIA.pdf',
  'QuranEHakeemEncyclopedia/Quran E Hakeem Encyclopedia By Dr. Zulfiqar Kazim.pdf',
  'Besturdubooks317/ANBIYA-KIRAM-ENCYCLOPEDIA.pdf',
  'Besturdubooks217/SAHABA-KIRAAM-ENCYCLOPEDIA.pdf',
  'Besturdubooks317/AZWAJ-E-MUTAHHARAT-O-SAHABIYAAT-ENCYCLOPEDIA.pdf',
  '8Watermark',
  '20220613_20220613_2145',
  '20220613_20220613_2150',
  '20220613_20220613_2136',
  '20220613_20220613_2130',
  '20220613_20220613_2133',
  'muahidaat-e-nabwi-ka-fiqhi-mutalia',
  'sahaabiyat-ki-muasharti-sargarmiyan',
  '20210411_20210411_1322',
  '20210301_20210301_2053',
  'mushtaqkhan_20190527_2354',
  'mushtaqkhan_20190527',
  'mushtaqkhan_20190120',
  'mushtaqkhan_201901'
];
const COPY = ['content-length', 'content-range', 'accept-ranges', 'etag', 'last-modified'];
export async function onRequest({request}) {
  if (request.method !== 'GET' && request.method !== 'HEAD') return new Response('method', {status: 405});
  const b = new URL(request.url).searchParams.get('b');
  const f = /^\d+$/.test(b || '') ? FILES[+b] : null;
  if (!f) return new Response('not found', {status: 404});
  const h = new Headers(), rg = request.headers.get('Range');
  if (rg && /^bytes=\d*-\d*$/.test(rg)) h.set('Range', rg);
  if (/^https:\/\//.test(f)) {
    let r2;
    try { r2 = await fetch(f, {method: request.method, headers: h, redirect: 'follow'}); } catch (e) { return new Response('upstream', {status: 502}); }
    if (!r2.ok && r2.status !== 206) return new Response('upstream ' + r2.status, {status: 502});
    const o2 = new Headers({'Content-Type': 'application/pdf', 'Cache-Control': 'public, max-age=86400', 'X-Content-Type-Options': 'nosniff', 'Accept-Ranges': 'bytes'});
    COPY.forEach(k => { const v = r2.headers.get(k); if (v) o2.set(k, v); });
    return new Response(r2.body, {status: r2.status, headers: o2});
  }
  let path = f;
  if (f.indexOf('/') < 0) {   // item id → find its PDF (the original upload, else the first .pdf)
    try {
      const m = await (await fetch('https://archive.org/metadata/' + f, {cf: {cacheTtl: 86400, cacheEverything: true}})).json();
      const ps = (m.files || []).filter(x => /\.pdf$/i.test(x.name || ''));
      const pick = ps.find(x => x.source === 'original') || ps[0];
      if (!pick) return new Response('no pdf', {status: 404});
      path = f + '/' + pick.name;
    } catch (e) { return new Response('upstream', {status: 502}); }
  }
  let r;
  try { r = await fetch('https://archive.org/download/' + path.split('/').map(encodeURIComponent).join('/'), {method: request.method, headers: h, redirect: 'follow'}); } catch (e) { return new Response('upstream', {status: 502}); }
  if (!r.ok && r.status !== 206) return new Response('upstream ' + r.status, {status: 502});
  const o = new Headers({'Content-Type': 'application/pdf', 'Cache-Control': 'public, max-age=86400', 'X-Content-Type-Options': 'nosniff', 'Accept-Ranges': 'bytes'});
  COPY.forEach(k => { const v = r.headers.get(k); if (v) o.set(k, v); });
  return new Response(r.body, {status: r.status, headers: o});
}
