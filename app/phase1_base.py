URL='http://localhost:8765/?src=app';TZ='Europe/London'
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
    c=b.new_context(viewport={'width':w,'height':860},timezone_id=TZ,device_scale_factor=2);g=c.new_page();g.errs=[];g.on('pageerror',lambda e:g.errs.append(str(e)))
    g.add_init_script('if(!window.__D){window.__D=%s;window.__U=%s}'%(json.dumps(d),json.dumps(u)))
    def rt(r):
        x=r.request.url
        if 'localhost' in x:return r.continue_()
        for k,v in (('firebase-app',AP),('firebase-auth',AU),('firebase-firestore',FS)):
            if k in x:return r.fulfill(body=v,content_type='text/javascript',headers={'Access-Control-Allow-Origin':'*'})
        r.abort()
    g.route('**/*',rt);g.goto(URL);g.wait_for_timeout(3500);return g

