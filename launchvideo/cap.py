"""Real app screens for the launch film: s/<name>_<k>.jpg, k = scroll steps"""
import sys,json,os;sys.path.insert(0,'/home/claude/wcg-website/tools/appstyle')
from ap import *
N=26
def ease(x): return x*x*(3-2*x)
def grab(g,name,dist,sel="#wapp .sc",n=N,x=False):
    g.wait_for_timeout(1500);n=n if dist else 1;mx=0
    if dist: mx=g.evaluate("([s,x])=>{const e=document.querySelector(s);e.style.scrollBehavior='auto';e.style.scrollSnapType='none';return x?e.scrollWidth-e.clientWidth:e.scrollHeight-e.clientHeight}",[sel,x])
    d=min(dist,mx)
    for k in range(n):
        if dist: g.evaluate("([s,y,x])=>{const e=document.querySelector(s);x?e.scrollLeft=y:e.scrollTop=y}",[sel,d*ease(k/max(1,n-1)),x])
        if dist and k%5==0: g.wait_for_timeout(120)
        g.screenshot(path=f's/{name}_{k}.jpg',type='jpeg',quality=88)
    if dist: g.evaluate("([s,x])=>{const e=document.querySelector(s);x?e.scrollLeft=0:e.scrollTop=0}",[sel,x])
    print(name,n,d)
W=dict(w=411,h=862)
only=sys.argv[1:]
with sync_playwright() as p:
    b,g=op(p,me='Protham Sarker',**W)
    go=lambda *a:[(tap(g,x),g.wait_for_timeout(600)) for x in a]
    go('tab:home');grab(g,'home',620)
    go('tab:matches');grab(g,'mt',420);go('mt:res');grab(g,'res',420);go('mt:sc');grab(g,'sc',420)
    go('tab:awards','aw:tro');grab(g,'tro',0);go('aw:rank');grab(g,'rank',460);go('rk:cl');grab(g,'club',0)
    go('aw:mile');grab(g,'mile',420);go('aw:star');grab(g,'star',560);go('aw:card');g.wait_for_timeout(1500);grab(g,'card',0)
    go('tab:news');grab(g,'news',640);go('nw:Milestones');grab(g,'nmile',0);go('nw:Posters');grab(g,'post',900)
    go('tab:more');grab(g,'more',0)
    go('player:Protham Sarker') if g.query_selector('#wapp [data-a="player:Protham Sarker"]') else None
    b.close()
    b,g=op(p,me='Protham Sarker',**W);go('tab:more');go('votes');grab(g,'vote',0);b.close()
    b,g=op(p,me='Protham Sarker',**W);go('tab:home','find');grab(g,'find',0);b.close()
    b,g=op(p,me='Protham Sarker',light=True,**W);go('tab:home');grab(g,'lhome',0);go('tab:news');grab(g,'lnews',0);b.close()
    b,g=op(p,me='Protham Sarker',bn=True,**W);go('tab:home');grab(g,'bhome',0);go('tab:awards','aw:mile');grab(g,'bmile',0);b.close()
    b,g=op(p,me='Protham Sarker',**W);go('tab:awards','aw:rank','player:Protham Sarker');grab(g,'player',0);b.close()
