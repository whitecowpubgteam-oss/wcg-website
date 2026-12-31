"""App > Home top: club name + "Players of the Week" in big letters behind the three players (31 Dec 2026, design A). One-time patch, already in index.html."""
s=open('index.html',encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]);s=s.replace(a,b)
r("'<b>WHITECOW GAMING</b><small>'","'<b>WCG eFOOTBALL CLUB</b><small>'")
r("h+='<div class=\"sth\">'+Z.map(","const zw=Z.length&&Z.every(k=>W.some(n=>K(n)===k)),ps=slide(/^potw\\//);h+='<div class=\"sth'+(zw?' pk':'')+'\">'+(zw?B(ps?'poster:'+ps.dataset.poster:'aw:star','wkt','<small>'+e(String(per[1]).replace(/ \\d{4}$/,''))+'</small><b>Players of</b><b>the week</b>',' aria-label=\"Players of the Week, '+e(per[1])+': open the poster\"'):'')+Z.map(")
r('"The chase":"পেছনের দৌড়"','"The chase":"পেছনের দৌড়","Players of":"সপ্তাহের","the week":"সেরা প্লেয়ার"')
r("'<img class=\"p p'+i+' ok\" src=\"cut/'+k+'.webp\" alt=\"\">'","'<img class=\"p p'+i+' ok\" src=\"cut/'+k+'.webp\"'+(zw?' data-a=\"player:'+e(W.find(n=>K(n)===k))+'\"':'')+' alt=\"\">'")
k=s.index('<style id="stad">');j=s.index('</style>',k)
s=s[:j]+'''#wapp .sth .top .nm b{font-size:18.5px!important}#wapp .sth.pk .hero,html:not(.alt) #wapp .sth.pk .hero,html.alt #wapp .sth.pk .hero{margin-top:240px}#wapp .sth.pk .p0{top:124px;height:258px}#wapp .sth.pk .p1,#wapp .sth.pk .p2{top:140px;height:226px}
#wapp .sth .wkt{position:absolute;z-index:-3;left:0;right:0;top:58px;width:100%;height:190px;padding:0;background:none;text-align:center;color:#ffffff1f}#wapp .sth .wkt small{display:block;font:700 12.5px/1 Inter,sans-serif;color:#ffd27a;margin-bottom:6px}#wapp .sth .wkt b{display:block;font:800 66px/.88 var(--wbc);text-transform:uppercase;-webkit-text-stroke:1.5px #ffffffb8;letter-spacing:.5px}#wapp .sth .wkt b+b{word-spacing:.12em}
@media(max-width:350px){#wapp .sth .wkt b{font-size:55px}#wapp .sth.pk .p0{top:112px}#wapp .sth.pk .p1,#wapp .sth.pk .p2{top:128px}#wapp .sth.pk .hero,html:not(.alt) #wapp .sth.pk .hero,html.alt #wapp .sth.pk .hero{margin-top:226px}#wapp .sth .top .nm b{width:92px}}
'''+s[j:]
open('index.html','w',encoding='utf-8').write(s)
