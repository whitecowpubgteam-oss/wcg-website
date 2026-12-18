/* WCG eFootball Club: background news alerts (Firebase Cloud Messaging) */
importScripts('https://www.gstatic.com/firebasejs/10.12.2/firebase-app-compat.js');
importScripts('https://www.gstatic.com/firebasejs/10.12.2/firebase-messaging-compat.js');
firebase.initializeApp({apiKey:"AIzaSyBvPQeo3vxTwKzwWMmqmVHBVKjoOgNoATo",authDomain:"wcg-efootball.firebaseapp.com",projectId:"wcg-efootball",storageBucket:"wcg-efootball.firebasestorage.app",messagingSenderId:"398906752016",appId:"1:398906752016:web:e0633388ccf76907175e95"});
const messaging=firebase.messaging();
/* Messages sent from the Firebase console include a "notification" block, which Firebase shows by itself.
   Data-only messages are shown here. */
messaging.onBackgroundMessage(p=>{
 if(p.notification)return;
 const d=p.data||{};
 self.registration.showNotification(d.title||'WCG eFootball Club',{body:d.body||'New in News',icon:'/icon-192.png',badge:'/badge-96.png',data:{url:d.link||'/#news'}});
});
self.addEventListener('notificationclick',e=>{
 e.notification.close();
 const url=(e.notification.data&&(e.notification.data.url||(e.notification.data.FCM_MSG&&e.notification.data.FCM_MSG.fcmOptions&&e.notification.data.FCM_MSG.fcmOptions.link)))||'/#news';
 e.waitUntil(clients.matchAll({type:'window',includeUncontrolled:true}).then(cs=>{for(const c of cs){if('focus' in c){c.navigate(url);return c.focus()}}return clients.openWindow(url)}));
});
