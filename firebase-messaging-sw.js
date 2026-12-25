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
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
importScripts('https://www.gstatic.com/firebasejs/10.12.2/firebase-app-compat.js');
importScripts('https://www.gstatic.com/firebasejs/10.12.2/firebase-messaging-compat.js');
firebase.initializeApp({apiKey:"AIzaSyBvPQeo3vxTwKzwWMmqmVHBVKjoOgNoATo",authDomain:"wcg-efootball.firebaseapp.com",projectId:"wcg-efootball",storageBucket:"wcg-efootball.firebasestorage.app",messagingSenderId:"398906752016",appId:"1:398906752016:web:e0633388ccf76907175e95"});
firebase.messaging();
