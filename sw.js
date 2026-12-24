// Service worker: guarda o app no celular para ele abrir sem internet e recebe o lembrete diário.
// Se você trocar ícones ou fontes, aumente o número da versão abaixo.
const CACHE = 'astrology-v1';
const ARQUIVOS = ['./', 'manifest.webmanifest', 'icons/icone-192.png', 'icons/icone-512.png', 'icons/apple-180.png', 'icons/selo-96.png',
  'fonts/cormorant.woff2', 'fonts/cormorant-italico.woff2', 'fonts/nunito.woff2', 'fonts/simbolos.woff2', 'fonts/simbolos2.woff2'];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(ARQUIVOS.map(u => new Request(u, { cache: 'reload' })))).then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(ks => Promise.all(ks.filter(k => k.startsWith('astrology-') && k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

// Busca a página nova na internet e guarda uma cópia.
async function paginaNova() {
  const r = await fetch('./', { cache: 'no-cache' });
  if (r.ok) await (await caches.open(CACHE)).put('./', r.clone());
  return r;
}

self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET' || url.origin !== location.origin) return;
  if (e.request.mode === 'navigate') {
    // Página: tenta a internet; se demorar mais de 4 segundos ou falhar, abre a cópia guardada.
    e.respondWith((async () => {
      const copia = await caches.match('./');
      const rede = paginaNova();
      if (!copia) return rede;
      const espera = new Promise(ok => setTimeout(() => ok(copia), 4000));
      return Promise.race([rede.then(r => (r.ok ? r : copia)).catch(() => copia), espera]);
    })());
    return;
  }
  // Ícones e fontes: usa a cópia guardada.
  e.respondWith(caches.match(e.request).then(r => r || fetch(e.request)));
});

self.addEventListener('push', e => {
  let d = {};
  try { d = e.data.json(); } catch (_) {}
  e.waitUntil(Promise.all([
    self.registration.showNotification(d.titulo || 'A dica de hoje chegou', {
      body: d.texto || 'Toque para ver o seu céu.', icon: 'icons/icone-192.png', badge: 'icons/selo-96.png', tag: 'dica-do-dia', lang: 'pt-BR'
    }),
    paginaNova().catch(() => {})
  ]));
});

self.addEventListener('notificationclick', e => {
  e.notification.close();
  e.waitUntil((async () => {
    const abertas = await self.clients.matchAll({ type: 'window', includeUncontrolled: true });
    if (abertas.length) { await abertas[0].navigate('./#horoscopo').catch(() => {}); return abertas[0].focus(); }
    return self.clients.openWindow('./#horoscopo');
  })());
});
