/* WCG eFootball Club: background news alerts (Firebase Cloud Messaging) */
/* Our own handlers come first, so every alert shows the club logo and a tap opens the news. */
self.addEventListener('push',e=>{
 let p={};try{p=e.data.json()}catch(x){return}
 const n=p.notification||{},d=p.data||{},t=n.title||d.title;if(!t)return;
 e.stopImmediatePropagation();
 const o={body:n.body||d.body||'New in News',icon:'/icon-192.png',badge:'/badge-w.png',tag:p.fcmMessageId||t,data:{url:d.link||(p.fcmOptions&&p.fcmOptions.link)||'/#news'}};
 if(n.image)o.image=n.image;
 e.waitUntil(self.registration.showNotification(t,o));
});
self.addEventListener('notificationclick',e=>{
 e.stopImmediatePropagation();e.notification.close();
 const url=new URL((e.notification.data&&e.notification.data.url)||'/#news',self.location.origin).href;
 e.waitUntil(clients.matchAll({type:'window',includeUncontrolled:true}).then(async cs=>{for(const c of cs){if('focus' in c){try{await c.focus();await c.navigate(url);return}catch(x){}}}return clients.openWindow(url)}));
});
self.addEventListener('install',()=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const k of await caches.keys())if(k.startsWith('wcg-')&&k!==PIX&&k!==BIG&&k!==PAGE)await caches.delete(k);await self.clients.claim()})()));
/* Faster app (27 Dec 2026). The app page opens from the phone at once and is renewed in the background; the open app then changes to the new one by itself.
   Pictures and fonts are kept on the phone: no second download. After one day a saved picture is still shown at once, and checked in the background.
   The normal website page itself always comes from the internet. */
const PIX='wcg-pix-2',BIG='wcg-big-1',PAGE='wcg-page-1',DAY=864e5;
/* shown on the website when there is no internet */
const OFF='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>You are offline | WCG eFootball Club</title><style>body{margin:0;min-height:100vh;display:grid;place-items:center;text-align:center;padding:24px;box-sizing:border-box;background:radial-gradient(60% 50% at 50% 0,rgba(214,28,42,.25),transparent),#070B12;color:#B0B8C5;font:17px/1.6 system-ui,sans-serif}h1{color:#fff;margin:14px 0 6px}b{color:#fff;letter-spacing:.04em}button{margin-top:16px;background:#D61C2A;color:#fff;border:0;border-radius:9px;padding:14px 26px;font:700 16px system-ui}</style><main><img src="/wmark.png" alt="" width="62" height="80"><br><b>WHITECOW GAMING</b><br>WCG eFOOTBALL CLUB<h1>You are offline</h1><p>Check your internet, then try again.</p><p lang="bn">ইন্টারনেট সংযোগ দেখে আবার চেষ্টা করুন।</p><button onclick="location.reload()">Try again</button></main></html>';
const age=x=>Date.now()-(Date.parse(x.headers.get('date')||'')||0);
const trim=async(c,n)=>{const k=await c.keys();for(let i=0;i<k.length-n;i++)await c.delete(k[i])};
const savePage=async(c,x)=>{if(c&&x.ok&&/text\/html/.test(x.headers.get('content-type')||''))await c.put('/app-page',x)};
self.addEventListener('message',e=>{if(e.data==='wcg-save')e.waitUntil((async()=>{const c=await caches.open(PAGE);if(!await c.match('/app-page'))await savePage(c,await fetch('/?src=app'))})().catch(()=>{}))});
self.addEventListener('fetch',e=>{
 const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==self.location.origin||r.headers.has('range'))return;
 if(r.mode==='navigate'){
  if((u.pathname!=='/'&&u.pathname!=='/index.html')||u.searchParams.get('src')!=='app'){e.respondWith(fetch(r).catch(()=>new Response(OFF,{status:503,headers:{'content-type':'text/html; charset=utf-8'}})));return} /* website without internet: a clear message instead of the browser's error page */
  e.respondWith((async()=>{const c=await caches.open(PAGE).catch(()=>null),old=c&&await c.match('/app-page').catch(()=>null);
   const again=r.cache==='reload'||r.cache==='no-cache';
   const net=fetch(r).then(x=>{const y=x.clone();e.waitUntil(savePage(c,y).catch(()=>{}));return x});
   if(!old)return net;
   if(again)return net.catch(()=>old); /* reload and pull to refresh: the newest page */
   if(age(old)>7*DAY){net.catch(()=>{});return Promise.race([net.catch(()=>old),new Promise(z=>setTimeout(()=>z(old),3000))])}
   e.waitUntil(net.catch(()=>{}));return old})());return}
 const small=/^\/(p|lead|thumb|light|sm|c|a|cut|feed|fonts|milestones\/s)\/|^\/(w[a-z]+|icon-\d+)\.(webp|png)$/.test(u.pathname),big=!small&&/^\/(mc|potw|stars|rank|milestones|records|community|bestxi|allstars|bigwins|news)[\/-]/.test(u.pathname);
 if((r.destination==='image'&&/\.(webp|png|jpe?g)$/.test(u.pathname)||r.destination==='font')&&(small||big))
  e.respondWith((async()=>{const c=await caches.open(big?BIG:PIX).catch(()=>null);if(!c)return fetch(r);const old=await c.match(r);
   if(old&&age(old)<DAY)return old;
   const net=fetch(r).then(x=>{if(x.ok&&x.status===200){const y=x.clone();e.waitUntil(c.put(r,y).then(()=>trim(c,big?30:320)).catch(()=>{}))}return x});
   if(old){e.waitUntil(net.catch(()=>{}));return old}return net})())
});
importScripts('https://www.gstatic.com/firebasejs/10.12.2/firebase-app-compat.js');
importScripts('https://www.gstatic.com/firebasejs/10.12.2/firebase-messaging-compat.js');
firebase.initializeApp({apiKey:"AIzaSyBvPQeo3vxTwKzwWMmqmVHBVKjoOgNoATo",authDomain:"wcg-efootball.firebaseapp.com",projectId:"wcg-efootball",storageBucket:"wcg-efootball.firebasestorage.app",messagingSenderId:"398906752016",appId:"1:398906752016:web:e0633388ccf76907175e95"});
firebase.messaging();
