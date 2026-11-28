import sys; sys.path.insert(0,'.')
from lib_rt import *
PK=(236,40,150); W=(255,255,255); NV=(40,30,110)
def logo(im,av,tx,ty,l1,s1,l2,s2,c1,c2,A,erase,lt=None):
    for e in erase: rinpaint(im,*e,thr=45,dil=3)
    d=ImageDraw.Draw(im); r=av[2]; d.ellipse((av[0]-r,av[1]-r,av[0]+r,av[1]+r),fill=PK+(255,))
    rtext(im,av[0],av[1]+1,av[3],F(800,int(r*1.2)),W,0,anchor='mm')
    rtext(im,tx,ty,l1,F(700,s1),c1,A,sx=0.92); rtext(im,tx+1,ty+s2+5,l2,F(600,s2),c2,A)
N='sistema-para-designer-de-sobrancelhas-site-com-agendamento-aurora-premium'
im=abrir(N)
logo(im,(532,382,14,'S'),556,385,'Studio Arco',18,'SOBRANCELHAS',8,W,(230,120,200),-1,[(588,376,70,26,-1),(605,397,100,12,-1)])
logo(im,(1293,402,13,'S'),1313,404,'Studio Arco',14,'SOBRANCELHAS',7,NV,PK,0,[(1342,398,66,24,0),(1357,414,86,12,0)])
ver(im,'s1',(500,340,700,420),3); ver(im,'s2',(1270,385,1420,440),3); salvar(im,N,86)
N='sistema-para-esmalteria-site-com-agendamento-aurora-premium'
im=abrir(N)
logo(im,(569,365,14,'M'),591,367,'Mãos de Seda',17,'ESMALTERIA',8,W,(230,120,200),-1,[(620,358,66,24,-1),(612,375,60,12,-1)])
logo(im,(1312,398,13,'M'),1333,393,'Mãos de Seda',15,'ESMALTERIA',7,NV,PK,0,[(1360,388,62,30,0),(1355,409,54,12,0)])
ver(im,'e1',(530,330,730,400),3); ver(im,'e2',(1290,370,1450,425),3); salvar(im,N,86)
ims=[Image.open(f'v_{k}.png') for k in ['s1','s2','e1','e2']]
s=Image.new('RGB',(max(i.width for i in ims),sum(i.height for i in ims)+40),'white'); y=0
for i in ims: s.paste(i,(0,y)); y+=i.height+10
s.save('zv.png')
