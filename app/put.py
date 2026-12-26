import re
p='/home/claude/wcg-website/index.html';s=open(p,encoding='utf8').read();a=open('/home/claude/appbuild/app.html',encoding='utf8').read()
if 'WCG-APP-UI-START' in s:
    s=re.sub(r'<!--WCG-APP-UI-START.*?<!--WCG-APP-UI-END-->\n',lambda m:a,s,flags=re.S)
else:
    def r(o,n,c=1):
        global s
        assert s.count(o)==c,(o,s.count(o));s=s.replace(o,n)
    r("window.wcgInApp=1;\n","window.wcgInApp=1;\nwindow.WCG_APP_UI=1; /* 1 = the app's own look, 0 = back to the old look (the website inside the app) */\nif(window.WCG_APP_UI)document.documentElement.classList.add(sessionStorage.getItem('wcgAppWeb')==='1'?'aweb':'aui');\n")
    r("const LD=[[\"Most wins\"","window.wcgR=R;\nconst LD=[[\"Most wins\"")
    r("{const cl=N.map(([src,alt,d,tag,t,p])","window.wcgNews=N;\n{const cl=N.map(([src,alt,d,tag,t,p])")
    r("function openVote(m){","window.wcgVote=m=>openVote(m);window.wcgVoteOpen=m=>!!(m[6]&&m[7]&&Date.now()<closeAt(m));\nfunction openVote(m){")
    r("const ORIG=new WeakMap();let L='en';","window.wcgBN=BN;window.wcgPAT=PAT;\nconst ORIG=new WeakMap();let L='en';")
    r("if(window.wcgInApp&&(window.wcgSplashOn||!window.wcgPopDone||document.getElementById('wpu')))","if(window.wcgInApp&&(window.wcgSplashOn||!window.wcgPopDone||document.getElementById('wpu')||(document.documentElement.classList.contains('aui')&&!window.wcgChatWant)))")
    r("if(g){close();setTimeout(()=>{","if(g){close();setTimeout(()=>{if(window.wcgAppGo&&wcgAppGo(g.dataset.go))return;")
    # app screens go right before the pop-up code
    i=s.index('<!--WCG-APP-POPUP');s=s[:i]+a+s[i:]
open(p,'w',encoding='utf8').write(s)
