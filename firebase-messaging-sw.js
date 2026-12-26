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
self.addEventListener('activate',e=>e.waitUntil((async()=>{for(const k of await caches.keys())if(k.startsWith('wcg-')&&k!==PIX&&k!==PAGE)await caches.delete(k);await self.clients.claim()})()));
/* Faster app: pictures are kept on the phone (shown at once, renewed in the background). The app page comes from the internet;
   if that takes longer than 3 seconds or there is no internet, the last saved page opens instead. The normal website is not touched. */
const PIX='wcg-pix-1',PAGE='wcg-page-1';
const trim=async(c,n)=>{const k=await c.keys();for(let i=0;i<k.length-n;i++)await c.delete(k[i])};
self.addEventListener('fetch',e=>{
 const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==self.location.origin||r.headers.has('range'))return;
 if(r.mode==='navigate'){
  if((u.pathname!=='/'&&u.pathname!=='/index.html')||u.searchParams.get('src')!=='app')return;
  e.respondWith((async()=>{const c=await caches.open(PAGE).catch(()=>null),net=fetch(r).then(x=>{if(x.ok&&c)e.waitUntil(c.put('/app-page',x.clone()).catch(()=>{}));return x});
   const old=c&&await c.match('/app-page').catch(()=>null);if(!old)return net;
   if(r.cache==='reload'||r.cache==='no-cache')return net.catch(()=>old);
   net.catch(()=>{});return Promise.race([net.catch(()=>old),new Promise(z=>setTimeout(()=>z(old),3000))])})());return}
 if(r.destination==='image'&&/\.(webp|png|jpe?g)$/.test(u.pathname)&&/^\/(p|lead|thumb|light|sm|c)\/|^\/w[a-z]+\.(webp|png)$/.test(u.pathname))
  e.respondWith((async()=>{const c=await caches.open(PIX).catch(()=>null);if(!c)return fetch(r);const old=await c.match(r);
   const net=fetch(r).then(x=>{if(x.ok&&x.status===200)e.waitUntil(c.put(r,x.clone()).then(()=>trim(c,160)).catch(()=>{}));return x});
   if(old){e.waitUntil(net.catch(()=>{}));return old}return net})())
});
importScripts('https://www.gstatic.com/firebasejs/10.12.2/firebase-app-compat.js');
importScripts('https://www.gstatic.com/firebasejs/10.12.2/firebase-messaging-compat.js');
firebase.initializeApp({apiKey:"AIzaSyBvPQeo3vxTwKzwWMmqmVHBVKjoOgNoATo",authDomain:"wcg-efootball.firebaseapp.com",projectId:"wcg-efootball",storageBucket:"wcg-efootball.firebasestorage.app",messagingSenderId:"398906752016",appId:"1:398906752016:web:e0633388ccf76907175e95"});
firebase.messaging();
