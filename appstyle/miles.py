"""Awards > Milestones, design B "Wins clubs" (31 Dec 2026). One-time patch, already in index.html."""
s=open('index.html',encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
i=s.index("  if(near.length)h+='<div class=\"cd\"><div class=\"hd\"><b>Almost there</b>");j=s.index("\n if(S.aw==='star')",i)
i0=s.rindex(" if(S.aw==='mile'){",0,i)
s=s[:i0]+''' if(S.aw==='mile')h+=wins();'''+s[j:]
r("function awards(){const seg=","""/* Milestones: wins clubs. Tap a badge: the top 5 with a cut-out stand on the stage, the rest below, then who joins next. All from CBALL. */
const wcCol=t=>({50:['#6d7d9c','#2c3648'],100:['#e8a06a','#8a4d22'],150:['#dfe5ef','#7d8798'],200:['#ff5a68','#8d1220'],250:['#c9a4ff','#5b3aa0']}[t]||['#ffd27a','#b8801f']);
const wcBadge=t=>{const c=wcCol(t);return '<svg viewBox="0 0 50 56" width="44" height="49" aria-hidden="true"><defs><linearGradient id="wcg'+t+'" x2="0" y2="1"><stop stop-color="'+c[0]+'"/><stop offset="1" stop-color="'+c[1]+'"/></linearGradient></defs><path d="M25 1 48 9v22c0 12-10 20-23 24C12 51 2 43 2 31V9z" fill="url(#wcg'+t+')"/><path d="M25 5 44 11.5v19.5c0 9.500-8 16-19 19.700C14 47 6 40.500 6 31V11.5z" fill="#0d0f15" fill-opacity=".8"/><text x="25" y="35" text-anchor="middle">'+t+'</text></svg>'};
function wins(){const L=(window.CBALL||[]).filter(r=>!left(r[0])).map(r=>[r[0],+r[3]]).sort((a,b)=>b[1]-a[1]),cut=n=>{const q=sq(n);return wcgCut[q]||wcgCut[Object.keys(wcgCut).find(k=>sq(k)===q)]},C=[];
 for(let t=50;t<=((L[0]||[0,0])[1]);t+=50){const G=L.filter(r=>r[1]>=t&&r[1]<t+50);if(G.length)C.push([t,G])}
 if(!C.length)return '<p class="nt">No players with 50 wins yet.</p>';
 const mine=C.find(c=>c[1].some(r=>isMe(r[0]))),big=[...C].reverse().find(c=>c[1].length>2),c=C.find(c=>c[0]===S.wc)||mine||big||C[C.length-1],t=c[0],G=c[1],pl=n=>n+' player'+(n>1?'s':'');
 let h='<div class="wcs">'+C.map(q=>B('wc:'+q[0],q===c?'on':'',wcBadge(q[0])+'<small>'+pl(q[1].length)+'</small>',' aria-pressed="'+(q===c)+'" aria-label="'+q[0]+' wins club, '+pl(q[1].length)+'"')).join('')+'</div>';
 const st=G.filter(r=>cut(r[0])).slice(0,5),N=st.length,O=[[],[0],[0,1],[1,0,2],[2,0,1,3],[3,1,0,2,4]][N].map(i=>st[i]),nm=n=>{const p=n.replace(/^(Md\\.? |MD |Muhammad |Mohammad |S M )/,'').split(' ');return /^(Al|NH|Fa)$/.test(p[0])&&p[1]?p[0]+' '+p[1]:p[0]};
 if(N)h+='<div class="wcb n'+N+'"><h2>'+t+' wins club</h2>'+O.map((r,i)=>{const k=st.indexOf(r);return '<img class="ok" src="cut/'+cut(r[0])+'.webp" alt="" style="left:'+((i+.5)/N*100)+'%;z-index:'+(5-k)+';--k:'+(k?1-.045*k:1)+'">'}).join('')+'<div>'+O.map(r=>B('player:'+r[0],isMe(r[0])?'yo':'','<b>'+r[1]+'</b><span>'+e(nm(r[0]))+'</span>',' aria-label="'+e(r[0])+', '+r[1]+' wins"')).join('')+'</div></div>';
 const rest=G.filter(r=>!st.includes(r));if(rest.length)h+='<div class="cd"><div class="hd"><b>'+(N?'Also in this club':t+' wins club')+'</b><span style="color:var(--wso)">'+pl(rest.length)+'</span></div><div class="mt">'+rest.map(r=>B('player:'+r[0],'',av(r[0])+'<u>'+r[1]+'</u><small>'+e(r[0])+'</small>')).join('')+'</div></div>';
 const under=L.filter(r=>r[1]<t),nx=under.filter(r=>r[1]>=t-50).slice(0,5),J=nx.length?nx:under.slice(0,3);
 if(J.length)h+='<div class="cd"><div class="hd"><b>Next to join</b><span style="color:var(--ngt)">COBEG wins</span></div>'+J.map(r=>B('player:'+r[0],'rk'+(isMe(r[0])?' me':''),av(r[0])+'<span class="d"><b>'+e(r[0])+'</b><span class="bar" style="display:block;margin-top:7px"><i style="width:'+Math.round(r[1]/t*100)+'%"></i></span></span><strong class="tg"><b>'+(t-r[1])+'</b><small>'+(t-r[1]>1?'wins to go':'win to go')+'</small></strong>',' style="padding:8px 2px;border-radius:12px"')).join('')+'</div>';
 return h}
function awards(){const seg=""")
r("case 'ms':S.ms=v;put(","case 'wc':S.wc=+v;return draw(1);case 'ms':S.ms=v;put(")
r("if(window.wcgPAT)wcgPAT.push([/^Kick-off in (.+)$/","if(window.wcgPAT)wcgPAT.push([/^(\\d+) wins club$/,(m,n)=>n+' জয় ক্লাব'],[/^(\\d+) players?$/,(m,n)=>n.replace(/\\d/g,x=>'০১২৩৪৫৬৭৮৯'[x])+' জন'],[/^Kick-off in (.+)$/")
r('"Almost there":"আর একটু বাকি"','"Almost there":"আর একটু বাকি","Next to join":"এরপর কে আসছে","Also in this club":"এই ক্লাবে আরও আছেন","wins to go":"জয় বাকি","win to go":"জয় বাকি"')
k=s.index('<style id="stad">');j=s.index('</style>',k)
s=s[:j]+'''#wapp .wcs{display:flex;gap:4px;overflow-x:auto;scrollbar-width:none;margin:0 -16px;padding:2px 14px}#wapp .wcs .aw{flex:1 0 54px;display:grid;justify-items:center;gap:4px;padding:8px 0 7px;border-radius:14px;color:var(--wtx);background:none;opacity:.7;transition:opacity .18s,background .18s}#wapp .wcs .on{opacity:1;background:var(--b2);box-shadow:inset 0 0 0 2px var(--on)}#wapp .wcs text{font:800 19px "Barlow Condensed",sans-serif;fill:#fff}#wapp .wcs small{font-size:11.5px;font-weight:600;white-space:nowrap}@media(max-width:350px){#wapp .wcs small{font-size:10.5px}}
#wapp .wcb{position:relative;isolation:isolate;overflow:hidden;height:356px;border-radius:18px;background:linear-gradient(#08090d00 62%,#12141b 84%),#12141b url(trophies/stage.webp) 50% 0/auto 420px no-repeat}#wapp .wcb h2{position:relative;z-index:9;margin:0;padding-top:14px;text-align:center;font:800 33px/1 var(--wbc)!important;color:#fff!important;text-transform:uppercase;letter-spacing:0;text-shadow:0 2px 12px #000}
#wapp .wcb img{position:absolute;bottom:52px;height:calc(228px*var(--k));width:calc(168px*var(--k));max-width:none;object-fit:contain;object-position:50% 100%;transform:translateX(-50%);animation:wcin .28s ease-out}@keyframes wcin{from{opacity:0;transform:translate(-50%,14px)}}#wapp .wcb.n5 img{width:calc(138px*var(--k));height:calc(214px*var(--k))}#wapp .wcb.n1 img{height:240px;width:300px}
#wapp .wcb:after{content:"";position:absolute;z-index:7;inset:auto 0 52px;height:78px;background:linear-gradient(#12141b00,#12141b)}#wapp .wcb>div{position:absolute;inset:0;z-index:8;display:flex}#wapp .wcb .aw{flex:1 1 0;min-width:0;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;gap:2px;padding:0 2px 14px;background:none;color:#fff}#wapp .wcb .aw b{font:800 28px/1 var(--wbc);color:#ffd27a}#wapp .wcb .aw span{font-weight:600;font-size:13px;white-space:nowrap}#wapp .wcb .yo span{background:#ffd27a;color:#17120a;border-radius:99px;padding:0 8px}#wapp .wcb.n5 .aw span{font-size:12px}
#wapp .rk.me .tg{padding-right:8px}#wapp .tg{display:grid;justify-items:end;line-height:1!important}#wapp .tg b{font:800 23px/1 var(--wbc)!important;color:var(--ngt)!important}#wapp .tg small{font-size:11.5px!important;color:var(--wso)}@media(prefers-reduced-motion:reduce){#wapp .wcb img{animation:none}}
'''+s[j:]
open('index.html','w',encoding='utf-8').write(s)
