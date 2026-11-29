import sys; sys.path.insert(0,'.')
from lib_rt import *
N='sistema-para-pet-shop-gestao-de-equipe-aurora-premium'
PK=(236,40,170); BL=(40,40,200); A=17
im=abrir(N)
rinpaint(im,335,98,175,95,A,thr=60,dil=4)
rtext(im,258,84,'Pet Shop',F(800,20),BL,A)
rtext(im,262,124,'Rabo',F(800,36),PK,A)
rtext(im,272,160,'Abanando',F(800,30),PK,A,sx=0.9)
ver(im,'g1',(100,0,560,260),1); im.save('t_pg.png')
salvar(im,N,86)
NV=(40,30,130)
for (x,y,s) in [(76,376,1.0),(682,395,1.0),(56,977,0.8)]:
    w,h=int(48*s),int(24*s)
    rerase(im,x+w/2+1,y+h/2,w+4,h+2,0)
    rtext(im,x+1,y+int(10*s),'Rabo',F(800,int(11*s)),NV,0)
    rtext(im,x+1,y+int(21*s),'Abanando',F(800,int(10*s)),NV,0,sx=0.85)
rinpaint(im,627,328,80,34,0,thr=70,dil=3)
rtext(im,612,326,'Rabo',F(800,13),(255,255,255),0)
rtext(im,603,340,'Abanando',F(800,12),(255,255,255),0,sx=0.85)
ver(im,'g2',(20,300,720,420),2); ver(im,'g3',(20,960,140,1010),4)
salvar(im,N,86)
