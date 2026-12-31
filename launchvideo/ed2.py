import re,subprocess
subprocess.run(['python3','ed.py'],check=True)
t=open('film.html',encoding='utf-8').read()
def rr(a,b,n=1):
    global t
    assert t.count(a)==n,(t.count(a),a);t=t.replace(a,b)
K=[(3,0),(5,6),(8,16),(10,20),(12,26),(14,32),(16,36),(18,44),(20,48),(22,54)]
def M(v):
    for (a,x),(b,y) in zip(K,K[1:]):
        if a<=v<=b: return round(x+(y-x)*(v-a)/(b-a),3)
i=t.index('const C=[');j=t.index('const N=C.length');s=t[i:j]
s=re.sub(r"\n(\[*)\[(\d+),(\d+),'#",lambda m:f"\n{m[1]}[{M(int(m[2])):g},{M(int(m[3])):g},'#",s);s=re.sub(r"\['(\w+)',([\d.]+)\]",lambda m:f"['{m[1]}',{M(float(m[2])):g}]",s);t=t[:i]+s+t[j:]
rr("CUT=[3,5,8,10,12,14,16,18,20,22,24,26,29,32,34]","CUT=[0,6,16,20,26,32,36,44,48,54,60,64,72,82,88]")
rr("c===26||c===32?1","c===64||c===82?1");rr("fc=i===0||c===26?","fc=i===0||c===64?")
rr("show(D0,b<3);if(b<3)","show(D0,b<0);if(b<0)");t=t.replace("3*BAR-.32","OFF-.32");rr("am=b<3?","am=b<0?");rr("b<3||b>=34?'block'","b<0||b>=88?'block'")
rr("show(D1,b>=22&&b<24);if(b>=22&&b<24)","show(D1,b>=54&&b<60);if(b>=54&&b<60)");rr("const u=(b-22)*BAR;const q=$('#q0'),w=b<23?","const u=(b-54)*BAR;const q=$('#q0'),w=b<57?");rr("gl(q,(b%1)*BAR)","gl(q,((b-54)%3)*BAR)");rr("(b-22-i*.25)*BAR","(b-54-i*.75)*BAR");rr("(b<23&&(i<2||i===3))||(b>=23&&i===2)","(b<57&&(i<2||i===3))||(b>=57&&i===2)")
rr("show(D2,b>=24&&b<26);if(b>=24&&b<26)","show(D2,b>=60&&b<64);if(b>=60&&b<64)");rr("const u=(b-24)*BAR,W","const u=(b-60)*BAR,W");rr("u<1.1?0:u<2.2?1:2","u<BAR?0:u<2*BAR?1:2");rr("[0,1.1,2.2][i]","[0,BAR,2*BAR][i]");rr("((26-b)*BAR)","((64-b)*BAR)");rr("Math.abs(4-j%9)*.03)/.6","Math.abs(4-j%9)*.02)/.4")
rr("show(D3,b>=26&&b<29);if(b>=26&&b<29)","show(D3,b>=64&&b<72);if(b>=64&&b<72)");rr("const u=(b-26)*BAR","const u=(b-64)*BAR");rr("((29-b)*BAR)","((72-b)*BAR)")
rr("show(DL,b>=29&&b<32);if(b>=29&&b<32)","show(DL,b>=72&&b<82);if(b>=72&&b<82)");rr("const u=(b-29)*BAR,st=BAR*.5","const u=(b-72)*BAR,st=BAR*2");rr("((32-b)*BAR)","((82-b)*BAR)")
rr("show(D4,b>=32&&b<34);if(b>=32&&b<34)","show(D4,b>=82&&b<88);if(b>=82&&b<88)");rr("(b-32)*BAR","(b-82)*BAR");rr("((34-b)*BAR)","((88-b)*BAR)")
rr("show(D5,b>=34);if(b>=34){const u=(b-34)*BAR","show(D5,b>=88);if(b>=88){const u=(b-88)*BAR");rr("if(b>=34){$('#lg').style.transform='none'","if(b>=88){$('#lg').style.transform=`scale(${1+.02*pu})`")
rr("(bt%1)*2.6),T=b*BAR","(bt%1)*2.6),T=b*BAR+20")
open('film.html','w',encoding='utf-8').write(t)
