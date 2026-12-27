import json
from playwright.sync_api import sync_playwright as P
FS='''const D=globalThis.__D,W=globalThis.__W=globalThis.__W||[];const ts=ms=>({seconds:ms/1000,toMillis:()=>ms});export const Timestamp={fromMillis:ts};
export const deleteField=()=>({__del:1});export class FieldPath{constructor(...a){this.a=a}}export const increment=n=>({__inc:n}),serverTimestamp=()=>ts(Date.now()),getFirestore=()=>({}),collection=(d,n)=>({c:n,w:[]}),where=(f,o,v)=>[f,v],query=(c,...w)=>({c:c.c,w}),doc=(d,c,i)=>({c,i});
const fix=o=>o&&Object.assign({},o,o.close&&!o.close.toMillis?{close:ts(o.close)}:{});
const snap=(i,o)=>({id:i,exists:()=>!!o,data:()=>fix(o)});
export const getDoc=async r=>snap(r.i,(D[r.c]||{})[r.i]);
export const getDocs=async q=>{const l=Object.entries(D[q.c]||{}).filter(([i,o])=>q.w.every(([f,v])=>o[f]===v)).map(([i,o])=>snap(i,o));return {forEach:f=>l.forEach(f)}};
export const setDoc=async(r,d)=>{W.push(['set',r.c,r.i,JSON.stringify(d).slice(0,300)]);(D[r.c]=D[r.c]||{})[r.i]=d};
export const updateDoc=async(r,...a)=>{W.push(['upd',r.c,r.i,JSON.stringify(a).slice(0,300)]);const o=D[r.c][r.i];if(a[0] instanceof FieldPath){const [x,y]=a[0].a;o[x][y]=(o[x][y]||0)+a[1].__inc}else{Object.assign(o,a[0]);for(const k in o)if(o[k]&&o[k].__del)delete o[k]}};
export const deleteDoc=async r=>{W.push(['del',r.c,r.i]);delete D[r.c][r.i]};export const addDoc=async()=>({});
export const writeBatch=()=>{const q=[];return {set:(...a)=>q.push(()=>setDoc(...a)),update:(...a)=>q.push(()=>updateDoc(...a)),delete:(...a)=>q.push(()=>deleteDoc(...a)),commit:async()=>{for(const f of q)await f()}}};'''
AU='''const A={};export const getAuth=()=>A,getRedirectResult=async()=>null,onAuthStateChanged=(a,f)=>{setTimeout(()=>f(globalThis.__U),300);return()=>{}},signOut=async()=>{};export class GoogleAuthProvider{}'''
AP='export const initializeApp=()=>({});'
IMG='data:image/jpeg;base64,/9j/AAAA'
import base64,io
from PIL import Image
_i=Image.open('/home/claude/wcg-website/lead/nazmul.jpg').convert('RGB').resize((160,160));_b=io.BytesIO();_i.save(_b,'JPEG');PH='data:image/jpeg;base64,'+base64.b64encode(_b.getvalue()).decode()
def data(): return {'players':{'u1':{'name':'Nazmul Nayem','status':'approved','photo':PH,'efId':'ASAA-1','platform':'PlayStation','device':'iPhone 13','pos':'CF','form':'4-3-3','style':'Possession Game','favClub':'Barca','favPlayer':'Messi','availTimes':'Every night after 9 pm','avail':True,'yt':'https://www.youtube.com/@naz','tiktok':'https://www.tiktok.com/@naz','ig':'https://www.instagram.com/naz','fb':'https://facebook.com/naz','bio':'Hi','createdAt':1766000000000},'u2':{'name':'Raju Test','status':'pending','photo':'','efId':'2','platform':'Mobile','device':'Poco'},'adm':{'name':'Mir Romel','status':'approved','photo':''}},
 'fanvotes':{'redoan-md1-redaliens_z1':{'m':'redoan-md1-redaliens','u':'z1','p':'Redoan Al Aziz Rafy'},'nextgen-r15-elmadridista_z2':{'m':'nextgen-r15-elmadridista','u':'z2','p':'Ruhul Amin'}},'votes':{},'ballots':{},'changes':{},'contacts':{},'clips':{},'fixtures':{},'reactions':{}}
def page(b,u,d,w=390):
    c=b.new_context(viewport={'width':w,'height':800});g=c.new_page();g.errs=[];g.on('pageerror',lambda e:g.errs.append(str(e)))
    g.add_init_script('if(!window.__D){window.__D=%s;window.__U=%s}'%(json.dumps(d),json.dumps(u)))
    def rt(r):
        x=r.request.url
        if 'localhost' in x:return r.continue_()
        for k,v in (('firebase-app',AP),('firebase-auth',AU),('firebase-firestore',FS)):
            if k in x:return r.fulfill(body=v,content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'})
        r.abort()
    g.route('**/*',rt);g.goto('http://localhost:8765/index.html');g.wait_for_timeout(3500);return g


with P() as p:
    b=p.chromium.launch()
    adm={'uid':'adm','email':'whitecowpubgteam@gmail.com','emailVerified':True,'displayName':'x'};pl={'uid':'u1','email':'a@b.c','emailVerified':True,'displayName':'x'};nw={'uid':'u9','email':'n@b.c','emailVerified':True,'displayName':'New Guy'}
    op=lambda g:(g.evaluate("document.querySelector('[data-acct=open]').click()"),g.wait_for_timeout(700))
    vis="getComputedStyle(document.getElementById('pPhX')).display"
    end="(()=>{acct.scrollTop=1e9;const L=[...document.querySelectorAll('#acBody button')].filter(b=>b.offsetParent);const r=L[L.length-1].getBoundingClientRect();return L[L.length-1].textContent+': '+Math.round(innerHeight-r.bottom)+'px free below'})()"
    g=page(b,pl,data());op(g);g.click('.myedit summary');g.wait_for_timeout(500)
    print('player: preview',g.locator('#pPv img').count(),'remove',g.evaluate(vis),'|',g.evaluate(end),'| old text',g.locator('.ptm small').count(),'| console hint',g.get_attribute('#pD','placeholder'))
    g.set_viewport_size({'width':390,'height':1900});g.evaluate("document.querySelector('.myedit').scrollIntoView()");g.wait_for_timeout(400);g.evaluate("document.querySelector('.acbar').style.visibility='hidden'");g.screenshot(path='/tmp/c/q1.png');g.evaluate("document.querySelector('.acbar').style.visibility=''")
    print('platform fields',g.locator('[name=platform]').count(),'in page text',g.locator('#acBody').inner_text().count('Console'))
    g.click('#pPhX');g.wait_for_timeout(200);print('after remove:',g.locator('#pPv').inner_text(),g.evaluate(vis))
    g.click('[data-tm=Evening]');g.click('#pF [type=submit]');g.wait_for_timeout(700);g.click('.myedit summary');g.wait_for_timeout(300);print('saved; old text now',g.locator('.ptm small').count(),g.locator('.ppl[aria-pressed=true]').all_inner_texts(),g.locator('#acMsg').inner_text(),g.errs)
    g=page(b,nw,data());op(g);print('new player: remove',g.evaluate(vis),g.locator('#pPv').inner_text(),g.evaluate(end),g.errs);g.locator('.pfx').first.screenshot(path='/tmp/c/q3.png')
    g=page(b,adm,data());op(g);g.click('#toAdm');g.wait_for_timeout(700);g.click('[data-ed=u1]');g.wait_for_timeout(600);print('admin bio label',g.locator('.admed label:has(textarea)').inner_text().split(chr(10))[0],'|',g.evaluate(end),'overflow',g.evaluate("acct.scrollWidth-acct.clientWidth"),g.errs)
    g.set_viewport_size({'width':390,'height':1900});g.evaluate("document.querySelector('.admed').scrollIntoView()");g.wait_for_timeout(400);g.screenshot(path='/tmp/c/q2.png')
    for t in ('dark',):
        d=data();d['players']['u1']['theme']=t;g=page(b,pl,d,320);op(g);g.click('.myedit summary');g.wait_for_timeout(400);print('320 overflow',g.evaluate("acct.scrollWidth-acct.clientWidth"));g.set_viewport_size({'width':320,'height':1400});g.wait_for_timeout(300);g.evaluate("document.querySelector('.acbar').style.visibility='hidden'");print('button heights',g.evaluate("['pPhB','pPhX'].map(i=>{const b=document.getElementById(i),r=document.createRange();r.selectNodeContents(b);return [b.offsetHeight,Math.round(r.getBoundingClientRect().height),b.getBoundingClientRect().right<=b.closest('.pfx').getBoundingClientRect().right-12]})"));r=g.evaluate("[pPv.getBoundingClientRect().right,document.querySelector('.phbt').getBoundingClientRect().left]");print('photo right / buttons left',r);g.locator('.pfx').first.screenshot(path='/tmp/c/q4.png')
