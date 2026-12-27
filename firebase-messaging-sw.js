/* WCG eFootball Club: background news alerts (Firebase Cloud Messaging) */
/* Our own handlers come first, so every alert shows the club logo and a tap opens the news. */
self.addEventListener('push',e=>{
 let p={};try{p=e.data.json()}catch(x){return}
 const n=p.notification||{},d=p.data||{},t=n.title||d.title;if(!t)return;
 e.stopImmediatePropagation();
 const o={body:n.body||d.body||'New in News',icon:'/icon-192.png',badge:'/badge-96.png',tag:p.fcmMessageId||t,data:{url:d.link||(p.fcmOptions&&p.fcmOptions.link)||'/#news'}};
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
const age=x=>Date.now()-(Date.parse(x.headers.get('date')||'')||0);
const trim=async(c,n)=>{const k=await c.keys();for(let i=0;i<k.length-n;i++)await c.delete(k[i])};
const savePage=async(c,x)=>{if(c&&x.ok&&/text\/html/.test(x.headers.get('content-type')||''))await c.put('/app-page',x)};
self.addEventListener('message',e=>{if(e.data==='wcg-save')e.waitUntil((async()=>{const c=await caches.open(PAGE);if(!await c.match('/app-page'))await savePage(c,await fetch('/?src=app'))})().catch(()=>{}))});
self.addEventListener('fetch',e=>{
 const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==self.location.origin||r.headers.has('range'))return;
 if(r.mode==='navigate'){
  if((u.pathname!=='/'&&u.pathname!=='/index.html')||u.searchParams.get('src')!=='app')return;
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
