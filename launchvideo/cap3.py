import sys;sys.path.insert(0,'/home/claude/wcg-website/tools/appstyle')
from ap import *
with sync_playwright() as p:
    b,g=op(p,411,862,me='Protham Sarker');tap(g,'tab:home');g.wait_for_timeout(400);tap(g,'find');g.wait_for_timeout(700)
    g.locator('#wapp input:visible').first.fill('raju');g.wait_for_timeout(1500);g.screenshot(path='s/find_0.jpg',type='jpeg',quality=88);b.close()
