import sys;sys.path.insert(0,'/home/claude/wcg-website/tools/firelook')
from skin import fix
from PIL import Image
J={'tanin':((.3,0,.78,.55),dict(soft=.4,target=(15,18),k=.95,hl=72,neck=.432)),'ramim':((0,0,1,1),dict(soft=.15,target=(14.5,19.5),k=.8,hl=72,neck=.36)),'sabid':((.25,0,.8,.63),dict(soft=.1,target=(15.5,17.5),k=.9,hl=74,neck=.45))}
O=Image.new('RGB',(3*980,620),(110,16,26))
for i,(k,(z,o)) in enumerate(J.items()):
    fix(f'/tmp/fx/r_{k}.webp',f'/tmp/fx/f_{k}.webp',z,**o)
    for j,f in enumerate((f'/tmp/fx/r_{k}.webp',f'/tmp/fx/f_{k}.webp')):
        m=Image.open(f);m=m.crop((210,0,700,620));O.paste(m,(i*980+j*490,0),m)
O.save('/tmp/fx/s.jpg',quality=94)
