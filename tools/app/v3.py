"""app.html -> app3.html : the December 26 improvements (home, matches, more, colours, faster start)"""
import json,re
D='/home/claude/appbuild/';s=open(D+'app-before-26dec.html',encoding='utf-8').read()
def r(o,n,c=1):
    global s
    assert s.count(o)==c,(s.count(o),o[:90]);s=s.replace(o,n)
# faster: the hidden website is not drawn and does not load its pictures while the app is open
r("html.aui .mast,","html.aui .mast,")
# community colours
r("#wapp .mx{display:flex","#wapp em.c1{color:#ffcf3d;background:#ffcf3d1f}#wapp em.c2{color:#6bb6ff;background:#6bb6ff22}#wapp em.c3{color:#4fd98a;background:#4fd98a20}#wapp em.c4{color:#c9a4ff;background:#c9a4ff22}#wapp em.c5{color:#ff9a6b;background:#ff9a6b22}#wapp em.c6{color:#4fdcd6;background:#4fdcd620}#wapp em.c7{color:#ff8fc0;background:#ff8fc022}\n"
"#wapp .fm{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}#wapp .fm>span{text-align:center;min-width:0}#wapp .fm i{font:800 23px/1 var(--wbc);font-style:normal;height:46px;border-radius:12px;display:grid;place-items:center;color:#fff;background:#4a4f59}#wapp .fm i.w{background:#1f8a4c}#wapp .fm i.l{background:#8d2329}#wapp .fm small{display:block;font-size:12px;color:var(--wso);margin-top:5px}\n"
"#wapp .mx{display:flex")
r("const mRow=x=>","const CC={COBEG:1,eFCOB:2,EFOB:3,GKEC:4,ECOB:5,eKickHub:6,PESBD:7,TTSBD:7},cc=c=>CC[c]?' class=\"c'+CC[c]+'\"':'';\nconst mRow=x=>")
r("(x.live?' class=\"lv\">LIVE':'>'+e(x.c))","(x.live?' class=\"lv\">LIVE':cc(x.c)+'>'+e(x.c))")
r("(r[6]?'<em>'+e(r[6])+'</em>':'')","(r[6]?'<em'+(pl?'':cc(r[6]))+'>'+e(r[6])+'</em>':'')")
# home: "COBEG wins to go" is replaced by the player's last 4 matches (from the scorecards); nothing else changes
r("function home(){","const form=()=>(window.MC||[]).map(m=>[(m[6]||[]).find(q=>isMe(q[0])),m]).filter(x=>x[0]).slice(0,4).map(([q,m])=>[q[1]>q[2]?'w':q[1]<q[2]?'l':'d',q[1]+'–'+q[2],m[2]]);\nfunction home(){")
i=s.index("  const c=(window.CBALL||[]).find(q=>isMe(q[0]))");j=s.index(" const v=openVotes()[0]",i)
s=s[:i]+"""  const F=form();if(F.length)h+=B('mt:sc','cd','<span class="hd"><b>'+(F.length>1?'My last '+F.length+' matches':'My last match')+'</b><span>Scorecards ›</span></span><span class="fm">'+F.map(q=>'<span><i class="'+q[0]+'">'+q[1]+'</i><small>'+e(q[2])+'</small></span>').join('')+'</span>')}
"""+s[j:]
r("resRow(R);","resRow(R,1);");r("const resRow=r=>","const resRow=(r,pl)=>")
# matches: community filter, next 7 days first
r("mt:'up',","mt:'up',mc:'All',")
i=s.index("if(S.mt==='up'){const L=fx();");j=s.index("else if(S.mt==='res')",i)
s=s[:i]+"""if(S.mt==='up'){const L0=fx(),K=['All',...Object.keys(CC).filter(c=>L0.some(x=>x.c===c))];if(!K.includes(S.mc))S.mc='All';const L=L0.filter(x=>S.mc==='All'||x.c===S.mc),wk=new Date(Date.now()+6*36e5+6*864e5).toISOString().slice(0,10),W=S.all?L:L.filter(x=>x.live||x.day&&x.day<=wk),V=W.length?W:L.slice(0,5);let last='';
  if(K.length>2)h+='<div class="seg c2">'+K.map(c=>B('mc:'+c,S.mc===c?'on':'',c+' '+L0.filter(x=>c==='All'||x.c===c).length,' aria-pressed="'+(S.mc===c)+'"')).join('')+'</div>';
  V.forEach(x=>{const k=x.today?'TODAY':x.day?new Date(x.day+'T12:00:00+06:00').toLocaleDateString('en-GB',{weekday:'short',day:'numeric',month:'short',timeZone:TZ}).replace(',','').toUpperCase():'DATE TO BE CONFIRMED';if(k!==last){h+='<div class="dy">'+k+'</div>';last=k}h+=mRow(x)});
  if(L.length>V.length)h+=B('all','btn2','Show all '+L.length+' matches');
  if(L.length)h+=B('rem','cd gt','<span class="ic">'+ic('bell')+'</span><span class="d"><b>Get every match reminder</b><small>Alert 1 hour before, in your phone calendar</small></span><span class="ar">›</span>');
  h+=L.length?'<p class="nt">Tap a bell to save that match in your calendar.</p>':'<p class="nt">No WCG matches announced right now.</p>'}
 """+s[j:]
r("case 'mt':","case 'mc':S.mc=v;S.all=false;return draw(1);case 'mt':")
# more: no doubles (Website is on every screen, My cards and Club ranks are in Awards)
r(" +B('web','cd gt','<span class=\"ic\">'+ic('globe')+'</span><span class=\"d\"><b>WCG Website</b><small>Full site, one tap to come back</small></span><span class=\"ar\">›</span>')\n","")
r("+t('aw:card','cards','My cards','Download')","");r("+t('clubs','rank','Club ranks','Our places')","")
r("+t('lang','lang',bn?'English':'বাংলা','Language')+t('members','squad','Members','Who joined')+'</div></div>'}","+t('members','squad','Members','Who joined')+t('lang','lang',bn?'English':'বাংলা','Language')+t('thm','sun',lt()?'Dark look':'Light look','Colour')+'</div></div>'}")
# small pictures in lists
r("const nRow=(x,i)=>B('news:'+i,'cd nw','<img src=\"'+e(x[0])+'\" alt=\"\" loading=\"lazy\">","const TH=(s,x)=>'<img src=\"thumb/'+e(String(s).split('?')[0].replace(/[\\/]/g,'-').replace(/\\.\\w+$/,'.webp')+(String(s).includes('?')?'?'+String(s).split('?')[1]:''))+'\" onerror=\"this.onerror=null;this.src=this.dataset.o\" data-o=\"'+e(s)+'\" alt=\"\" loading=\"lazy\"'+(x||'')+'>';\nconst nRow=(x,i)=>B('news:'+i,'cd nw',TH(x[0])+'")
r("'<img src=\"'+e(v[0])+'\" alt=\"\" style=\"object-position:50% 0\">","TH(v[0],' style=\"object-position:50% 0\"')+'")
r("'<img src=\"'+e((window.LT||{})[pw.dataset.poster]||pw.dataset.poster)+'\" alt=\"\">","TH(pw.dataset.poster)+'")
r("'<img src=\"'+e(m[0])+'\" alt=\"\" style=\"object-position:50% 0\">","TH(m[0],' style=\"object-position:50% 0\"')+'")
r("B('news:'+i,'tl xl','<img src=\"'+e(x[0])+'\"","B('news:'+i,'tl xl','<img src=\"'+e((window.LT||{})[x[0]]||x[0])+'\"")
# light look
r("const P={sync:","const lt=()=>get('wcgAppLook')==='light';const look=()=>H.classList.toggle('alt',lt());look();\nconst P={sun:'<circle cx=\"12\" cy=\"12\" r=\"4\"/><path d=\"M12 2v2M12 20v2M2 12h2M20 12h2M5 5l1.400 1.400M17.600 17.600L19 19M19 5l-1.400 1.400M6.400 17.600L5 19\"/>',sync:")
r("case 'alerts':","case 'thm':put('wcgAppLook',lt()?'dark':'light');look();lastH='';return draw(1);case 'alerts':")
r("@keyframes apIn{","""html.aui.alt,html.aui.alt body{background:#f3f3f1}
html.alt #wapp{--wbg:#f3f3f1;--wcd:#fff;--wtx:#16181c;--wso:#5d636d;--wln:#dcdde0;--wtab:#fff;--wchip:#eceded}
html.alt #wapp .cd:not(.big),html.alt #wapp .tl,html.alt #wapp .btn2:not(.r),html.alt #wapp .ib,html.alt #wapp .wbt,html.alt #wapp .seg .aw:not(.on),html.alt #wapp .sw,html.alt #wapp .pod .aw:not(.g),html.alt #wapp .crd figure,html.alt #wapp .sqg .aw{box-shadow:0 1px 3px #0000001c}
html.alt #wapp .top h1,html.alt #wapp .ib,html.alt #wapp .wbt,html.alt #wapp .btn2:not(.r),html.alt #wapp .p2h h2,html.alt #wapp .p2 h2[style],html.alt #wapp .fnd,html.alt #wapp .crd b{color:#16181c!important}html.alt #wapp .tx,html.alt #wapp .mt small,html.alt #wapp .pod .aw:not(.g) small{color:#41464e}html.alt #wapp .big,html.alt #wapp .hero{color:#fff}html.alt #wapp .pod .g{color:#fff}
html.alt #wapp .hd span,html.alt #wapp .hd .aw,html.alt #wapp .kk,html.alt #wapp .gt .ic,html.alt #wapp .gt .ar,html.alt #wapp .wbt svg,html.alt #wapp .tab .on{color:#c4131a}html.alt #wapp .gt .ic{background:#d7192014}html.alt #wapp .hd span[style*="cf3d"],html.alt #wapp strong[style*="cf3d"],html.alt #wapp .mt u,html.alt #wapp div[style*="cf3d"]{color:#9a6500!important}html.alt #wapp .bl:not(.w):not(.l):not(.dr){color:#c4131a}
html.alt #wapp em{color:#33373e}html.alt #wapp em.lv{color:#fff}html.alt #wapp em.c1{color:#7d5200;background:#ffcf3d4d}html.alt #wapp em.c2{color:#0f5ea8;background:#6bb6ff3d}html.alt #wapp em.c3{color:#0f6d38;background:#4fd98a3d}html.alt #wapp em.c4{color:#6a37b5;background:#c9a4ff45}html.alt #wapp em.c5{color:#a2430f;background:#ff9a6b45}html.alt #wapp em.c6{color:#0b6b67;background:#4fdcd645}html.alt #wapp em.c7{color:#a82a66;background:#ff8fc045}
@keyframes apIn{""")
r("sc.addEventListener('touchstart',ev=>{py=","/* the phone may show the saved page on slow internet: say so when a newer one is online */\nsetTimeout(async()=>{try{const q=await fetch(location.pathname+'?u='+Date.now(),{method:'HEAD',cache:'no-store'}),n=Date.parse(q.headers.get('last-modified')||''),b=Date.parse(document.lastModified);if(n&&b&&n-b>60000&&H.classList.contains('aui'))toast('New update. Pull down to refresh.')}catch(x){}},9000);\nsc.addEventListener('touchstart',ev=>{py=")
r('"Website":"ওয়েবসাইট",','"Website":"ওয়েবসাইট","New update. Pull down to refresh.":"নতুন আপডেট এসেছে। নিচে টেনে রিফ্রেশ করুন।","My last 4 matches":"আমার শেষ ৪ ম্যাচ","My last 3 matches":"আমার শেষ ৩ ম্যাচ","My last 2 matches":"আমার শেষ ২ ম্যাচ","My last match":"আমার শেষ ম্যাচ","Scorecards ›":"স্কোরকার্ড ›","Light look":"সাদা লুক","Dark look":"কালো লুক","Colour":"রঙ",')
open(D+'app.html','w',encoding='utf-8').write(s)
# build the page
w=open('/home/claude/wcg-website/index.html',encoding='utf-8').read()
w=re.sub(r'<!--WCG-APP-UI-START.*?<!--WCG-APP-UI-END-->\n',lambda m:s,w,flags=re.S)
o='<button type="button" class="n" data-ps><img src="\'+e(T.s)+\'"';assert w.count(o)==1;w=w.replace(o,'<button type="button" class="n" data-ps><img src="\'+e((window.LT||{})[T.s]||T.s)+\'"')
o="classList.add(sessionStorage.getItem('wcgAppWeb')==='1'?'aweb':'aui');";assert w.count(o)==1;w=w.replace(o,o+"document.write('<style>html.aui body>section:not(#acct),html.aui .strip,html.aui body>footer{display:none!important}</style>');")
o="im.loading='eager'});upd();";assert w.count(o)==1;w=w.replace(o,"if(!document.documentElement.classList.contains('aui'))"+o)
open('/home/claude/wcg-website/index.html','w',encoding='utf-8').write(w);print('ok')

