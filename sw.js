// Seite und Wörter: zuerst Netz, sonst Speicher. Aufnahmen (mit ?v=) und Schriften: zuerst Speicher.
const C='khmer-1',SHELL=['./','words.js','manifest.webmanifest','icons/icon-192.png'];
self.addEventListener('install',e=>e.waitUntil(caches.open(C).then(c=>c.addAll(SHELL)).then(()=>skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(clients.claim()));
self.addEventListener('fetch',e=>{
 const u=new URL(e.request.url),own=u.origin==location.origin,font=/^fonts\.(googleapis|gstatic)\.com$/.test(u.hostname);
 if(e.request.method!='GET'||!own&&!font)return;
 const audio=own&&u.pathname.endsWith('/audio.mp3');
 e.respondWith((async()=>{
  const c=await caches.open(C),net=async()=>{const r=await fetch(e.request);
   if(r.ok||r.type=='opaque'){if(audio)for(const k of await c.keys())if(new URL(k.url).pathname==u.pathname)await c.delete(k);await c.put(e.request,r.clone())}return r};
  if(audio||font)return await c.match(e.request)||net();
  try{return await net()}catch(x){const m=await c.match(e.request,{ignoreSearch:true});if(m)return m;throw x}
 })())});
