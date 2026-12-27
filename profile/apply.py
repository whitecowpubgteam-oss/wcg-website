import re
s=open('index.html',encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:110]);s=s.replace(a,b)
def cut(a,z,b):
    global s
    i=s.index(a);assert s.count(a)==1,a[:80];j=s.index(z,i);s=s[:i]+b+s[j:]
# ---- lists + shared form builder
cut("const POS=['GK'","const PCOL=","""const DEVEX={Mobile:'e.g. iPhone 13',Console:'e.g. PS5'},PLATS=['Mobile','Console'],FORMS=['4-2-1-3','4-3-3','4-1-2-3','4-2-2-2','4-3-1-2','3-2-3-2','5-2-1-2','Custom'],TSTY=['Quick Counter','Long Ball Counter','Possession Game','Out Wide','Long Ball'],DIVS=['Division 1','Division 2','Division 3','Casual/Unranked'],TIMES=['Morning','Afternoon','Evening','Late Night','Flexible'],ROLES=['Admin','Captain','Vice-Captain','Main Squad','Member','Trial'],PSTAT=[['approved','Approved'],['pending','Pending'],['inactive','Inactive'],['suspended','Suspended']];
const LINKRE=/^https:\\/\\/([a-z0-9-]+\\.)?(youtube\\.com|youtu\\.be|tiktok\\.com)\\//i,FBRE=/^https:\\/\\/([a-z0-9-]+\\.)?(facebook\\.com|fb\\.com|fb\\.me)\\//i;
const platOf=x=>/^(playstation|xbox|pc|console)$/i.test(x||'')?'Console':x||'';
const contentOf=p=>p.link!==undefined?p.link:LINKRE.test(p.yt||'')?p.yt:LINKRE.test(p.tiktok||'')?p.tiktok:'';/* players who saved before 27 Dec 2026 had separate links */
const OLDK=['pos','favClub','favPlayer','tiktok','yt','ig'];/* old answers are taken off a profile the next time it is saved */
const url1=v=>{v=String(v||'').trim();return v&&!/^[a-z]+:\\/\\//i.test(v)?'https://'+v:v.replace(/^http:/i,'https:')};
/* One form for the player (ids) and the admin edit view (names only). Sections: Basic Info, In-Game Profile, Contact & Bio */
function pfForm(p,o){const ID={name:'pN',ign:'pIgn',efId:'pE',platform:'pPl',device:'pD',theme:'pTh',color:'pCol',div:'pDiv',style:'pSt',form:'pFm',avail:'pAvl',fb:'pFb',link:'pLk',bio:'pB'};
 const at=k=>`name="${k}"`+(o.adm?'':` id="${ID[k]}"`);
 const sel=(k,l,L,v,em)=>{const O=L.map(x=>Array.isArray(x)?x:[x,x]);if(v&&!O.some(x=>x[0]===v))O.push([v,v]);return `<label>${l}<select ${at(k)}>${em?`<option value="">${em}</option>`:''}${O.map(([a,b])=>`<option value="${esc(a)}"${a===(v||'')?' selected':''}>${esc(b)}</option>`).join('')}</select></label>`};
 const T=String(p.availTimes||''),on=TIMES.filter(t=>T.split(', ').includes(t)),old=T&&!on.length?T:'';
 return `<fieldset class="pfx"><legend>Basic Info</legend>${o.photo}
 <label>Name (as in the club)<input ${at('name')} required maxlength="60" value="${esc(p.name)}"${o.adm?'':' list="sqNames"'} autocomplete="off"></label>
 <label>In-Game Name (IGN / Team Name)<input ${at('ign')} maxlength="40" value="${esc(p.ign||'')}" placeholder="e.g. WCG Raju" autocomplete="off"></label>
 <label>eFootball ID<input ${at('efId')} maxlength="40" value="${esc(p.efId)}" placeholder="e.g. ASAA-123-456-789" autocomplete="off"></label>
 <div class="pg2">${sel('platform','Platform',PLATS,platOf(p.platform)||'Mobile')}<label>Device<input ${at('device')} maxlength="60" value="${esc(p.device)}" placeholder="${DEVEX[platOf(p.platform)]||DEVEX.Mobile}"></label></div>
 ${o.adm?'':`<div class="pg2">${sel('theme','Profile style',[['','Default'],['dark','Dark esports'],['gold','Gold']],p.theme||'')}${sel('color','Profile colour',Object.entries(PCOL).map(([k,[c,l]])=>[k,l]),p.color||'red')}</div>`}
 </fieldset>
 <fieldset class="pfx"><legend>In-Game Profile</legend>
 ${sel('div','Highest Division',DIVS,p.div,'Choose')}
 ${sel('style','Playing style',TSTY,p.style,'Choose')}
 ${sel('form','Favourite formation',FORMS,p.form,'Choose')}
 <label class="psw"><input type="checkbox" role="switch" ${at('avail')}${p.avail?' checked':''}><i aria-hidden="true"></i><span>Available for club matches</span></label>
 <div class="ptm" role="group" aria-label="Available times"><span class="phl">Available times</span><div>${TIMES.map(t=>`<button type="button" class="ppl" data-tm="${t}" aria-pressed="${on.includes(t)}">${t}</button>`).join('')}</div>${old?`<small>Written before: <q>${esc(old)}</q>. Tap the times that fit.</small>`:''}</div>
 </fieldset>
 <fieldset class="pfx"><legend>Contact &amp; Bio</legend>
 <label>Facebook profile link (optional)<input ${at('fb')} maxlength="200" inputmode="url" autocapitalize="none" value="${esc(p.fb)}" placeholder="https://facebook.com/…"></label>
 <label>Content / Stream Link (YouTube or TikTok, optional)<input ${at('link')} maxlength="200" inputmode="url" autocapitalize="none" value="${esc(contentOf(p))}" placeholder="https://youtube.com/@…"></label>
 <label>${o.adm?'Bio (optional)':'About you (optional)'}<textarea ${at('bio')} rows="3" maxlength="300">${esc(p.bio)}</textarea></label>
 </fieldset>`}
function pfPills(fm){const pl=fm.elements.platform;pl.addEventListener('change',()=>{fm.elements.device.placeholder=DEVEX[pl.value]||DEVEX.Mobile});fm.querySelectorAll('[data-tm]').forEach(b=>b.onclick=()=>b.setAttribute('aria-pressed',b.getAttribute('aria-pressed')!=='true'))}
/* reads the form: returns {err} or {d} */
function pfRead(fm,p){const v=k=>fm.elements[k].value.trim(),d={name:v('name'),ign:v('ign'),efId:v('efId'),platform:v('platform'),device:v('device'),div:v('div'),style:v('style'),form:v('form'),avail:fm.elements.avail.checked,fb:url1(v('fb')),link:url1(v('link')),bio:v('bio')};
 const t=[...fm.querySelectorAll('[data-tm][aria-pressed=true]')].map(b=>b.dataset.tm);const was=String(p.availTimes||'');d.availTimes=t.length||!was||TIMES.some(x=>was.split(', ').includes(x))?t.join(', '):was;
 if(!d.name)return {err:'Name is needed.'};if(d.fb&&!/^https:\\/\\/\\S+$/.test(d.fb))return {err:'Please check the Facebook link.'};if(d.link&&!LINKRE.test(d.link))return {err:'The content link must be a YouTube or TikTok link.'};
 return {d}}
const pfOld=p=>Object.fromEntries(OLDK.filter(k=>p&&p[k]!==undefined).map(k=>[k,F.deleteField()]));
""")
r("const XK=['theme','avail','availTimes','pos','form','style','favClub','favPlayer','color','tiktok','yt','ig','pin'];\n","")
# ---- what visitors see
cut(" const ch=[p.pos&&['Position'"," if(ch.length)"," const ch=[p.ign&&['In-game name',p.ign],p.div&&['Highest division',p.div],p.style&&['Playing style',p.style],p.form&&['Formation',p.form]].filter(Boolean);\n")
i=s.index(" const so=[[p.fb,'Facebook'");j=s.index("\n",i)
s=s[:i]+" const cl=contentOf(p),so=[[p.fb,'Facebook',FBRE],[cl,/tiktok\\.com/i.test(cl)?'TikTok':'YouTube',LINKRE]].filter(x=>okU(x[0],x[2]));"+s[j:]
s=s.replace("p.efId&&('ID: '+p.efId),p.platform,p.device]","p.efId&&('ID: '+p.efId),platOf(p.platform),p.device]")
# ---- player form
r("rejected:'NOT APPROVED'}","rejected:'NOT APPROVED',inactive:'INACTIVE',suspended:'SUSPENDED'}")
r(":'Your profile was not approved. Contact a WCG admin in the Facebook group.';",":st==='inactive'?'Your profile is set to inactive, so it is hidden on the website. Contact a WCG admin to come back.':st==='suspended'?'Your profile is suspended and hidden on the website. Contact a WCG admin.':'Your profile was not approved. Contact a WCG admin in the Facebook group.';")
r(" const plats=['Mobile','PlayStation','Xbox','PC'];\n","")
r("if(mine&&st!=='approved'&&st!=='rejected')rec=","if(mine&&st==='pending')rec=")
cut(""" <label>Name (as in the club)<input id="pN" ""","""\n ${user.email===ADMIN&&!user.emailVerified?""",""" <datalist id="sqNames">${sqOpts}</datalist>
 ${pfForm(p,{photo:`<div class="phup"><span class="phl">Profile photo</span><div class="adph"><span id="pPv"></span><div class="phbt"><button class="btn sm" type="button" id="pPhB">📷 Upload photo</button><button class="btn sm" type="button" id="pPhX" hidden>Remove photo</button></div></div><input id="pPhF" type="file" accept="image/*" hidden><small style="color:var(--soft)">Pick a clear photo of your face. It's cropped to a square and made small.</small></div>`})}
 <div class="row"><button class="btn fill" type="submit">Save</button></div>""")
r("$('pPhX').hidden=!phNew};",'''$('pPhX').hidden=!phNew;pv()};
 const pv=()=>{$('pPv').innerHTML=phNew?`<img src="${esc(phNew)}" alt="Your profile photo">`:'<i class="nopv">No photo yet</i>';$('pPhX').hidden=!phNew};pv();''')
r(" $('pF').onsubmit=async e=>{e.preventDefault();msg('Saving…');"," pfPills($('pF'));\n $('pF').onsubmit=async e=>{e.preventDefault();msg('Saving…');")
cut("  const fb=$('pFb').value.trim(),ph=phNew;","  const ref=F.doc(DB,'players',user.uid);","""  const ph=phNew,q=pfRead($('pF'),p);
  if(q.err){msg(q.err,'err');return}
  if(ph&&!okPh(ph)){msg('Please upload the photo again.','err');return}
  const {name,efId,platform,device,fb,bio,...rest}=q.d;
  const base={name,efId,platform,device,fb,bio,photo:ph,updatedAt:F.serverTimestamp()};
  const ext={...rest,color:$('pCol').value,theme:$('pTh').value,pin:p.pin||'',...(mine?pfOld(mine):{})};
""")
r("if(live){if(!base.name){msg('Name is needed.','err');return}\n   ","if(live){")
r("The playing profile and social links can be saved after a WCG admin finishes a site update.","Your in-game profile and content link can be saved after a WCG admin finishes a site update.")
# ---- admin
r("${esc(p.efId||'–')} · ${esc(p.platform||'')} · ${esc(p.device||'')}","${p.role?`<b class=\"rolb\">${esc(p.role)}</b> `:''}${p.ign?esc(p.ign)+' · ':''}${esc(p.efId||'–')} · ${esc(platOf(p.platform))} · ${esc(p.device||'')}")
r("${p.status!=='rejected'?`<button class=\"btn sm\" data-a=\"rejected\" data-id=\"${esc(p.id)}\">${p.status==='approved'?'Hide':'Reject'}</button>`:''}","${p.status==='approved'?`<button class=\"btn sm\" data-a=\"inactive\" data-id=\"${esc(p.id)}\">Hide</button>`:p.status==='pending'?`<button class=\"btn sm\" data-a=\"rejected\" data-id=\"${esc(p.id)}\">Reject</button>`:''}")
r("${p.pos?' · '+esc(p.pos):''}${p.platform?' · '+esc(p.platform):''}","${p.role?' · '+esc(p.role):''}${p.div?' · '+esc(p.div):''}${p.platform?' · '+esc(platOf(p.platform)):''}")
r("(p.pos?' ('+p.pos+')':'')","(p.ign?' ('+p.ign+')':'')")
cut("   const f=[['name','Name',60],","    if(d.photo===undefined){const ph","""   const psel=(k,l,L,v,em)=>`<label>${l}<select name="${k}">${em?`<option value="">${em}</option>`:''}${L.map(([a,b])=>`<option value="${a}"${a===(v||'')?' selected':''}>${b}</option>`).join('')}</select></label>`;
   const stL=PSTAT.some(x=>x[0]===p.status)?PSTAT:[...PSTAT,[esc(p.status),p.status==='rejected'?'Not approved':esc(p.status)]];
   c.innerHTML=`<form class="admed"><div class="adah"><b>${esc(p.name)}</b><small>${p.createdAt&&p.createdAt.seconds?'Joined '+new Date(p.createdAt.seconds*1000).toLocaleDateString('en-GB'):''}</small></div>
   <div class="adon"><span>🔒 Admin only</span><div class="pg2">${psel('role','Club Role',ROLES.map(x=>[x,x]),p.role,'Not set')}${psel('status','Player Status',stL,p.status)}</div></div>
   ${pfForm(p,{adm:1,photo:p.photo?`<div class="adph"><img loading="lazy" decoding="async" src="${esc(p.photo)}" alt=""><label class="pck"><input type="checkbox" name="rmph"><span>Remove photo</span></label></div>`:'<p class="mbempty" style="margin:0 0 10px">No photo yet.</p>'})}
   <div class="row"><button class="btn fill sm" type="submit">Save changes</button><button class="btn sm" type="button" data-x>Cancel</button></div></form>`;
   const fm=c.querySelector('form');pfPills(fm);fm.querySelector('[data-x]').onclick=()=>renderAdmin();fm.scrollIntoView({block:'start'});
   fm.onsubmit=async e=>{e.preventDefault();const q=pfRead(fm,p);if(q.err){alert(q.err);return}const d=q.d;d.role=fm.elements.role.value;d.status=fm.elements.status.value;Object.assign(d,pfOld(p));if(fm.elements.rmph&&fm.elements.rmph.checked)d.photo='';
""")
# ---- look + space for the floating buttons
r('<style id="h1b">','''<style id="pform">/* profile form, 27 Dec 2026 */
.acct .acbody{padding-bottom:calc(160px + env(safe-area-inset-bottom))}@media(max-width:760px){html body>footer{padding-bottom:calc(112px + env(safe-area-inset-bottom))}}
.acct .pfx{padding:14px 14px 6px;margin:0 0 14px;min-width:0}.acct .pfx legend{float:left;width:100%;font:800 20px/1.25 "Barlow Condensed",Impact,sans-serif;padding:0 0 9px;margin:0 0 12px;border-bottom:1px solid var(--line)}.acct .pfx legend+*{clear:both}
.acct .pfx label,.adon label{display:grid;gap:5px;margin:0 0 12px;font-size:14px;font-weight:600;min-width:0}.acct .pfx input:not([type=checkbox]),.acct .pfx select,.acct .pfx textarea,.adon select{width:100%;min-width:0;min-height:46px;margin:0;font-size:16px;font-weight:400}
.acct .pfx label.psw{display:flex;align-items:center;gap:12px;min-height:46px;cursor:pointer;margin:2px 0 10px;position:relative}.psw input{position:absolute;opacity:0;width:50px;height:46px;margin:0;left:0}.psw i{flex:none;width:50px;height:30px;border-radius:99px;background:#9aa0a9;position:relative;transition:background .15s}.psw i::after{content:"";position:absolute;left:3px;top:3px;width:24px;height:24px;border-radius:50%;background:#fff;box-shadow:0 1px 3px #0005;transition:transform .15s}.psw input:checked+i{background:#16a34a}.psw input:checked+i::after{transform:translateX(20px)}.psw input:focus-visible+i{outline:3px solid #ffcf3d;outline-offset:2px}
.ptm>div{display:flex;flex-wrap:wrap;gap:8px;margin-top:7px}.ptm .phl{font-weight:600;font-size:14px}.ptm small{display:block;margin-top:8px;color:var(--soft);font-size:13px}.ppl{font:600 14.5px Inter,sans-serif;min-height:42px;padding:0 16px;border-radius:99px;border:1.5px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer}.ppl[aria-pressed=true]{background:#d71920;border-color:#d71920;color:#fff}.ppl[aria-pressed=true]::before{content:"✓ "}
.admed{display:block;scroll-margin-top:84px}.adah{display:flex;justify-content:space-between;gap:10px;align-items:baseline;margin:2px 0 10px}.adah b{font-size:18px}.adah small{color:var(--soft)}.adon{border:1.5px solid #c99a1e;border-radius:12px;padding:10px 14px 0;margin:0 0 16px}.adon>span{display:block;font-weight:800;font-size:13.5px;margin-bottom:8px}
.adph{display:flex;align-items:center;gap:14px;margin:0 0 12px}.adph img{width:84px;height:84px;object-fit:cover;border-radius:12px}.acct .pfx label.pck{display:inline-flex;align-items:center;gap:10px;margin:0;min-height:44px;cursor:pointer}.pck input{flex:none;width:22px;height:22px;margin:0;accent-color:#d71920}
#pPv{flex:none;width:84px;height:84px}#pPv img{display:block;max-width:none}.adph img{flex:none}.ptm{margin-bottom:12px}.phbt{display:flex;flex-wrap:wrap;gap:8px;min-width:0}.phbt [hidden]{display:none!important}.nopv{display:grid;place-items:center;width:84px;height:84px;box-sizing:border-box;border:1.5px dashed #9aa0a9;border-radius:12px;font:600 12.5px/1.3 Inter,sans-serif;color:var(--soft);text-align:center;padding:6px}.admed{padding-bottom:10px}.st-inactive{background:#33373e;color:#d3d6db}.st-suspended{background:#3a1416;color:#ff9b9b}.rolb{display:inline-block;font-size:12px!important;background:#ffcf3d;color:#1b1d21;border-radius:6px;padding:1px 7px}
html.pfed #langB,html.pfed #wback,html.pfed #toTop,html.pfed .ntoast,html.pfed #wappBar{display:none!important}@media(max-width:350px){.acct .pg2{grid-template-columns:1fr}}</style><style id="h1b">''')
# floating buttons step aside while a form is open
r("function pfPills(fm){","""/* while a profile form is open the chat, language and back buttons step aside, so nothing covers a field */
setInterval(()=>{const on=!acct.hidden&&!!body.querySelector('.myedit[open] #pF,.admed'),T=window.Tawk_API;if(on===document.documentElement.classList.contains('pfed')&&(!on||window.wcgTkH||!T||!T.hideWidget))return;document.documentElement.classList.toggle('pfed',on);try{if(on&&T&&T.hideWidget&&!(T.isChatHidden&&T.isChatHidden())){T.hideWidget();window.wcgTkH=1}else if(!on&&window.wcgTkH){window.wcgTkH=0;T.showWidget()}}catch(e){}},400);
function pfPills(fm){""")
# ---- Bangla
r('const BN={"Saved! Your new name','const BN={'+'''"Basic Info":"সাধারণ তথ্য","In-Game Profile":"গেমের প্রোফাইল","Contact & Bio":"যোগাযোগ ও পরিচিতি","Profile photo":"প্রোফাইল ছবি","No photo yet":"এখনো ছবি নেই","Bio (optional)":"পরিচিতি (ঐচ্ছিক)","In-Game Name (IGN / Team Name)":"গেমের নাম (IGN / টিমের নাম)","eFootball ID":"eFootball আইডি","Highest Division":"সর্বোচ্চ ডিভিশন","Playing style":"খেলার ধরন","Favourite formation":"প্রিয় ফরমেশন","Available for club matches":"ক্লাব ম্যাচের জন্য প্রস্তুত","Available times":"কখন খেলতে পারেন","Morning":"সকাল","Afternoon":"দুপুর","Evening":"সন্ধ্যা","Late Night":"গভীর রাত","Flexible":"যেকোনো সময়","Content / Stream Link (YouTube or TikTok, optional)":"কনটেন্ট / স্ট্রিম লিংক (YouTube বা TikTok, ঐচ্ছিক)","The content link must be a YouTube or TikTok link.":"কনটেন্ট লিংকটি YouTube বা TikTok-এর হতে হবে।","Please check the Facebook link.":"ফেসবুক লিংকটি আবার দেখুন।","Name is needed.":"নাম দিতে হবে।",'''+'"Saved! Your new name')
open('index.html','w',encoding='utf-8').write(s)
v=open('privacy.html',encoding='utf-8').read();a="eFootball game ID, team strength, device, favourite player or club, availability and social media links"
assert v.count(a)==1;open('privacy.html','w',encoding='utf-8').write(v.replace(a,"in-game name, eFootball game ID, platform, device, division, playing style, formation, availability, Facebook link and one YouTube or TikTok link"))
