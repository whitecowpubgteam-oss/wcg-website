import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
im=cv2.imread('/mnt/user-data/uploads/8cf6ee4f-image.jpg')
M=cv2.getPerspectiveTransform(np.float32([[678,1490],[966,1475],[985,1743],[680,1762]]),np.float32([[0,0],[512,0],[512,512],[0,512]]))
p=cv2.warpPerspective(im,M,(512,512),flags=cv2.INTER_CUBIC)[...,::-1];p.astype('u1').tofile('q0');Image.fromarray(p).save('q0.png')
import glob
B=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True)]
f=lambda n,b=1:ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf' if b else '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',n)
q=Image.new('RGB',(1024,560),(232,200,120));d=ImageDraw.Draw(q);d.rectangle((22,22,1001,537),outline=(196,40,34),width=5)
d.text((512,72),'DES CHAMPIONSHIP CUP CARNIVAL',font=f(45),fill=(25,20,15),anchor='mm')
b=Image.open('/mnt/user-data/uploads/8a47d329-image.jpg').convert('RGB').crop((388,48,524,184)).resize((200,200),3);m=Image.new('L',(800,800));ImageDraw.Draw(m).ellipse((16,16,784,784),fill=255);q.paste(b,(412,112),m.resize((200,200),1))
d.text((512,378),'CHAMPION',font=f(98),fill=(200,34,28),anchor='mm');d.text((512,476),'WCG Efootball Club',font=f(62),fill=(25,20,15),anchor='mm')
q.save('q1.png');np.asarray(q.resize((512,512),1)).astype('u1').tofile('q1')
