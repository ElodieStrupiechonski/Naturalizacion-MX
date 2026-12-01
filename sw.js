// Service worker: guarda los archivos para que el repaso funcione sin internet.
// Al cambiar cualquier archivo, cambiar también VERSION para que los teléfonos bajen la versión nueva.
const VERSION='naturalizacion-v1-2-0';
const ARCHIVOS=["./","index.html","privacidad.html","manifest.webmanifest","icons/favicon-32.png","icons/apple-touch-icon.png","icons/icon-192.png","icons/icon-512.png","icons/icon-maskable-512.png"];
self.addEventListener('install',e=>{e.waitUntil(caches.open(VERSION).then(c=>c.addAll(ARCHIVOS)).then(()=>self.skipWaiting()));});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==VERSION).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));});
self.addEventListener('fetch',e=>{if(e.request.method!=='GET')return;
  e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(r=>r||fetch(e.request)));});
