import sys; sys.path.insert(0,'.')
from lib_rt import *
SRC='agenda-para-clinica-de-estetica-sistema-para-clinica-de-estetica-aurora-premium'
Q=[(82,168),(1040,245),(1098,878),(77,908)]
INK=(45,35,110)
def rep(f,box,txt,size,w=600,col=INK,sx=0.84,thr=45):
    size=int(round(size*1.22))
    x0,y0,x1,y1=box; rinpaint(f,(x0+x1)/2,(y0+y1)/2,x1-x0,y1-y0,0,thr=thr,dil=3)
    rtext(f,x0+1,y1-4,txt,F(w,size),col,0,sx=sx)
def build(nome,badge,reps):
    im=abrir(SRC); flat=unwarp(im,Q,(1500,1080)); f0=flat.copy()
    # selo do produto
    rinpaint(flat,275,111,186,26,0,thr=60,dil=3)
    d=ImageDraw.Draw(flat); d.rounded_rectangle((180,96,370,127),14,fill=(236,40,170,255))
    rtext(flat,275,118,badge,F(700,16),(255,255,255),0,anchor='ms')
    for r in reps: rep(flat,*r)
    rep(flat,(1312,1000,1415,1025),'Faltas',17)
    rewarp(im,flat,Q,f0); salvar(im,nome,86); ver(im,nome)
    flat.save(f'flat_{nome[:20]}.png')
build(SRC,'E S T É T I C A',[
 ((365,276,502,296),'Limpeza de Pele',15),((838,281,935,301),'Peeling Químico',15),((368,540,455,562),'Radiofrequência',15),
 ((604,549,692,570),'Lifting Facial',15),((834,420,947,440),'Drenagem Corporal',14),((880,560,1040,580),'Massagem Modeladora',15),
 ((1306,609,1445,628),'Limpeza de Pele',14),((1304,673,1445,692),'Peeling Químico',14),((1303,704,1445,724),'Radiofrequência',14),((1302,736,1440,756),'Depilação a Laser',14),
 ((590,853,742,873),'Limpeza de Pele',17),((590,917,712,937),'Peeling Químico',17),((590,949,705,969),'Radiofrequência',17),((590,980,712,1001),'Depilação a Laser',17),
 ((117,874,335,894),'Limpeza de Pele - Mariana',17),((117,1030,308,1050),'Peeling Químico - Leticia',17)])
build('agenda-para-spa-sistema-para-spa-aurora-premium','S P A',[
 ((1028,307,1108,327),'Ofurô',14),((608,428,700,448),'Aromaterapia',15),((368,438,508,462),'Pedras Quentes',15),
 ((1303,673,1445,692),'Pedras Quentes',14),((590,917,712,937),'Pedras Quentes',17),((606,295,718,315),'Reflexologia',15)])
