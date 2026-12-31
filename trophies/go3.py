import sys,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
W,S=int(sys.argv[1]),int(sys.argv[2])
F=lambda n:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',n)
for k,(a,b) in enumerate([('CHAMPIONS','BATTLE ARENA'),('CHAMPIONS','DES CUP 2025'),('CHAMPIONS','8-PLAYER TEAM'),('CHAMPIONS','OUR FIRST TITLE')]):
    if len(sys.argv)>3 and str(k) not in sys.argv[3]: continue
    p=Image.new('L',(512,160));d=ImageDraw.Draw(p);d.rectangle((10,10,501,149),outline=255,width=3)
    d.text((256,56),a,font=F(56),anchor='mm',fill=255);d.text((256,113),b,font=F(38),anchor='mm',fill=255);open(f'p{k}','wb').write(p.tobytes())
    subprocess.run(['./t3',str(k),str(W),str(S),f'p{k}',f's{sys.argv[4]}_{k}.raw',sys.argv[4]],check=True)
