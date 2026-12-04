/* Fluid AIO: service worker. Semua file disimpan di HP saat pertama dibuka, lalu dipakai tanpa sinyal. */
const VER='fluid-aio-d15fe88939';
const FILES=["./", "fonts/ibm-plex-sans-latin-400-italic.woff2", "fonts/ibm-plex-sans-latin-400-normal.woff2", "fonts/ibm-plex-sans-latin-500-normal.woff2", "fonts/ibm-plex-sans-latin-600-normal.woff2", "fonts/ibm-plex-sans-latin-700-normal.woff2", "fonts/plex.css", "icons/icon-180.png", "icons/icon-192.png", "icons/icon-512.png", "icons/icon-maskable-512.png", "index.html", "manifest.webmanifest", "teori-index-2.json", "teori-index-3.json", "teori-index-4.json", "teori-index-5.json", "teori-index.json", "teori-en.json", "teori.html"];
self.addEventListener('install',e=>{e.waitUntil(caches.open(VER).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith('fluid-aio-')&&k!==VER).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener('fetch',e=>{
  const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);if(u.origin!==location.origin)return;
  if(u.pathname.includes('/v1/'))return; /* alamat lama /v1/: dialihkan ke versi utama */
  if(r.mode==='navigate'){
    /* halaman: pakai salinan di HP dulu supaya cepat dan jalan offline */
    const page=u.pathname.endsWith('teori.html')?'teori.html':'index.html';
    e.respondWith(caches.open(VER).then(c=>c.match(page).then(hit=>hit||fetch(r))).catch(()=>fetch(r)));return}
  e.respondWith(caches.match(r,{ignoreSearch:true}).then(hit=>hit||fetch(r).then(res=>{if(res.ok){const cp=res.clone();caches.open(VER).then(c=>c.put(r,cp))}return res})));
});
