import re,glob
s=open('index.html',encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
r('  <label>Platform<select id="jPlat"><option>Mobile</option><option>Console (PlayStation)</option><option>Console (Xbox)</option><option>PC</option></select></label>\n','  <label>Device<input id="jDev" placeholder="e.g. iPhone 13, iQOO Neo 9"></label>\n')
r("\\nPlatform: ${$('jPlat').value}","\\nDevice: ${$('jDev').value||'-'}")
s=s.replace("mobile and console player rankings","player rankings").replace("eFootball on mobile and console","eFootball Mobile").replace("An eFootball club for mobile and console players.","An eFootball club for mobile players.")
s=s.replace("মোবাইল ও কনসোলে eFootball","মোবাইলে eFootball").replace("মোবাইল ও কনসোল প্লেয়ারদের","মোবাইল প্লেয়ারদের")
open('index.html','w',encoding='utf-8').write(s)
