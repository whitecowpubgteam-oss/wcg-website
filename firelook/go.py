from bg import make
from multiprocessing import Pool
J=[('pf',(1620,2025,11),dict(stad=0,cy=.36,rx=.44,ry=.34)),('pr',(1620,2025,5),dict(stad=0,cy=.36,rx=.5,ry=.38,hot='red',cold='dark')),('wf',(1000,1000,11),dict(stad=0,cy=.38,rx=.42,ry=.36)),('wr',(1000,1000,5),dict(stad=0,cy=.4,rx=.5,ry=.4,hot='red',cold='dark')),('wb',(1000,1000,23),dict(stad=0,cy=.4,rx=.34,ry=.3))]
def f(j):make(*j[1],**j[2]).save(j[0]+'.jpg',quality=88)
Pool(3).map(f,J)
from PIL import Image
O=Image.new('RGB',(2100,520));x=0
for j in J:
    i=Image.open(j[0]+'.jpg');i.thumbnail((500,500));O.paste(i,(x,0));x+=i.width+6
O.save('bb.jpg')
