/* WCG website: light/dark look of the news, Bangla, privacy, account and 404 pages (the home page has its own copy). Loaded in <head>, before anything is drawn */
(function(){var H=document.documentElement,K='wcgTheme',t='dark';try{t=localStorage.getItem(K)==='light'?'light':'dark'}catch(e){}H.setAttribute('data-wt',t);
var S='<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">',SUN=S+'<circle cx="12" cy="12" r="4.200"/><path d="M12 2.500v2M12 19.500v2M2.500 12h2M19.500 12h2M5.300 5.300l1.400 1.400M17.300 17.300l1.400 1.400M18.700 5.300l-1.400 1.400M6.700 17.300l-1.400 1.400"/></svg>',MOON=S+'<path d="M20 14.500A8.200 8.200 0 0 1 9.500 4 8.200 8.200 0 1 0 20 14.500z"/></svg>';
addEventListener('DOMContentLoaded',function(){
document.querySelectorAll('[data-yr]').forEach(function(x){x.textContent=new Date().getFullYear()});
var b=document.createElement('button'),bn=H.lang==='bn',m=document.querySelector('meta[name=theme-color]');b.type='button';b.id='wtB';
function p(){var d=H.getAttribute('data-wt')==='dark';b.innerHTML=d?SUN:MOON;b.setAttribute('aria-label',bn?(d?'লাইট মোড':'ডার্ক মোড'):(d?'Switch to light mode':'Switch to dark mode'));if(m)m.content=d?'#090E18':'#1b1d21'}
b.onclick=function(){var d=H.getAttribute('data-wt')==='dark'?'light':'dark';H.setAttribute('data-wt',d);try{localStorage.setItem(K,d)}catch(e){}p()};p();
var h=document.querySelector('header nav')||document.querySelector('header .w');if(h)h.appendChild(b);else{b.className='fl';document.body.appendChild(b)}});
})();
