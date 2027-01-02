/* DeepKids service worker
   1. /_blob/<id> serves a photo or file from the family's private Supabase storage, adding their sign-in token.
   2. The app shell is cached so DeepKids opens on a weak connection (network first, cache as fallback). */
<<<<<<< origin/claude/peaceful-newton-t24buk
<<<<<<< origin/claude/peaceful-newton-t24buk
<<<<<<< origin/claude/peaceful-newton-t24buk
<<<<<<< origin/claude/peaceful-newton-t24buk
<<<<<<< origin/claude/peaceful-newton-t24buk
<<<<<<< origin/claude/peaceful-newton-t24buk
const SHELL="dk-shell-839086b280cb35c94c";
const PICS="dk-pics-839086b280cb35c94c";
=======
const SHELL="dk-shell-08679572d6cb35c94c";
const PICS="dk-pics-08679572d6cb35c94c";
>>>>>>> HEAD
=======
const SHELL="dk-shell-9a39ba616f3faec94c";
const PICS="dk-pics-9a39ba616f3faec94c";
>>>>>>> HEAD
=======
const SHELL="dk-shell-9a39ba616f059bc94c";
const PICS="dk-pics-9a39ba616f059bc94c";
>>>>>>> HEAD
=======
const SHELL="dk-shell-b09b3c1656483ec94c";
const PICS="dk-pics-b09b3c1656483ec94c";
>>>>>>> HEAD
=======
const SHELL="dk-shell-b09b3c1656e4e6c94c";
const PICS="dk-pics-b09b3c1656e4e6c94c";
>>>>>>> HEAD
=======
const SHELL="dk-shell-b09b3c1656cf38c94c";
const PICS="dk-pics-b09b3c1656cf38c94c";
>>>>>>> HEAD
const FILES="dk-files"; // kept from one version of the app to the next: each file in it is replaced only when it changes
const PIDX={};
let AUTH={token:"",base:"",key:""};
self.addEventListener("install",e=>{self.skipWaiting();e.waitUntil(caches.open(SHELL).then(c=>c.addAll(["/","/index.html","/config.js","/platform.js","/vendor/supabase-2.118.0.js","/manifest.webmanifest"]).catch(()=>{})))});
self.addEventListener("activate",e=>{e.waitUntil((async()=>{for(const k of await caches.keys())if((k.startsWith("dk-shell-")&&k!==SHELL)||(k.startsWith("dk-pics-")&&k!==PICS))await caches.delete(k);await self.clients.claim()})())});
self.addEventListener("message",e=>{if(e.data?.type==="token")AUTH={token:e.data.token||"",base:e.data.base||"",key:e.data.key||""}});
async function askToken(clientId){const cs=clientId?[await self.clients.get(clientId)]:await self.clients.matchAll({type:"window"});for(const c of cs){if(!c)continue;const ch=new MessageChannel();const p=new Promise(r=>{ch.port1.onmessage=e=>r(e.data);setTimeout(()=>r(null),2000)});c.postMessage({type:"token?"},[ch.port2]);const d=await p;if(d?.token){AUTH={token:d.token,base:d.base,key:d.key};return}}}
async function blob(req,clientId){const id=decodeURIComponent(new URL(req.url).pathname.slice("/_blob/".length));if(!AUTH.token)await askToken(clientId);
  const get=()=>fetch(`${AUTH.base}/storage/v1/object/authenticated/uploads/${id.split("/").map(encodeURIComponent).join("/")}`,{headers:{authorization:"Bearer "+AUTH.token,apikey:AUTH.key}});
  let r=await get();if(r.status===400||r.status===401||r.status===403){await askToken(clientId);r=await get()}
  if(!r.ok)return new Response("Not found",{status:404});const h=new Headers(r.headers);h.set("cache-control","private, max-age=3600");return new Response(r.body,{status:200,headers:h})}
/* 3. A unit picture, /media/img/<unit>/<name>, is read out of that unit's pack (media/pack/<unit>.bin) by its start and length
   in the pack's index (media/pack/<unit>.json). The host allows 20,000 files, so the pictures are not stored one by one. */
async function pic(path){const [,,,unit,name]=path.split("/").map(decodeURIComponent);const kept=await weekPic(unit,name);if(kept)return kept;const cache=await caches.open(PICS);const hit=await cache.match(path);if(hit)return hit;
  try{let idx=PIDX[unit];if(!idx){const r=await fetch("/media/pack/"+encodeURIComponent(unit)+".json");if(!r.ok)throw 0;idx=PIDX[unit]=await r.json()}
    const at=idx[name];if(!at)return new Response("Not found",{status:404});
    const r=await fetch("/media/pack/"+encodeURIComponent(unit)+".bin",{headers:{Range:"bytes="+at[0]+"-"+(at[0]+at[1]-1)}});
    if(!r.ok)throw 0;let buf=await r.arrayBuffer();if(r.status===200)buf=buf.slice(at[0],at[0]+at[1]);
    const res=picOf(buf,name);cache.put(path,res.clone());return res}
  catch(err){delete PIDX[unit];return new Response("Not found",{status:404})}}
const picOf=(body,name)=>new Response(body,{status:200,headers:{"content-type":name.endsWith(".svg")?"image/svg+xml":name.endsWith(".webp")?"image/webp":"image/jpeg","cache-control":"public, max-age=86400"}});
/* The coming week's lessons are kept whole on the device (app/src/js/18-week-keep.js fills and empties this cache): the unit, its pack
   of pictures with the index, and its card pictures. What is there is used first; the rest comes from the network */
const WEEK="dk-week";
async function weekPic(unit,name){const c=await caches.open(WEEK),at="/media/pack/"+encodeURIComponent(unit),idx=await c.match(at+".json"),bin=idx&&await c.match(at+".bin");if(!bin)return null;
  const p=(await idx.json())[name];return p?picOf((await bin.blob()).slice(p[0],p[0]+p[1]),name):null}
async function week(req){const c=await caches.open(WEEK),hit=await c.match(req);if(hit)return hit;
  try{return await fetch(req)}catch(err){return await c.match(req,{ignoreSearch:true})||new Response("Offline",{status:503})}}
/* 4. A file whose address carries its version (app.js?v=…, data.json?v=…) never changes, and nor does a font, so it comes from the phone when it is there */
async function versioned(req){const c=await caches.open(FILES),hit=await c.match(req);if(hit)return hit;
  let r;try{r=await fetch(req)}catch(err){return await (await caches.open(SHELL)).match(req,{ignoreSearch:true})||new Response("Offline",{status:503})} // the copy kept when this version was installed
  if(r.ok){const u=new URL(req.url);for(const k of await c.keys())if(new URL(k.url).pathname===u.pathname)await c.delete(k);c.put(req,r.clone())}return r}
self.addEventListener("fetch",e=>{const u=new URL(e.request.url);if(u.origin!==location.origin||e.request.method!=="GET")return;
  if(u.pathname.startsWith("/_blob/")){e.respondWith(blob(e.request,e.clientId));return}
  if(u.pathname.startsWith("/media/img/")){e.respondWith(pic(u.pathname));return}
  if(/^\/(units|media\/cards|media\/models)\//.test(u.pathname)){e.respondWith(week(e.request));return}
  if((u.search.includes("v=")&&/\.js$|^\/data.*\.json$/.test(u.pathname))||u.pathname.startsWith("/media/fonts/")){e.respondWith(versioned(e.request));return}
  if(e.request.mode==="navigate"||/\.(js|webmanifest|css|png|svg)$|^\/media\/ui\/.+\.(jpg|webp)$/.test(u.pathname)){e.respondWith((async()=>{try{const r=await fetch(e.request);if(r.ok){const c=await caches.open(SHELL);c.put(e.request,r.clone())}return r}catch(err){const page=e.request.mode==="navigate",m=await caches.match(e.request,{ignoreSearch:page})||page&&await caches.match("/index.html");return m||new Response("Offline",{status:503})}})())}});
