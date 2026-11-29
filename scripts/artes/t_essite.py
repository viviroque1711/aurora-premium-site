import sys; sys.path.insert(0,'.')
from lib_rt import *
SRC='sistema-para-clinica-de-estetica-site-com-agendamento-aurora-premium'
W=(255,255,255); PK=(240,150,220)
def make(nome,l1,l2,crop=None,fs=17):
    im=abrir(SRC)
    rinpaint(im,712,346,126,36,-1,thr=45,dil=3)
    rtext(im,651,348,l1,GEL(500,fs),W,-1,wght=500,sx=0.86)
    rtext(im,652,362,l2,F(500,10),PK,-1)
    rinpaint(im,1412,466,100,30,0,thr=45,dil=3)
    rtext(im,1368,466,l1,GEL(500,12 if fs>15 else 10),W,0,wght=500,sx=0.88)
    rtext(im,1369,477,l2,F(500,7),PK,0)
    if crop: im=recorte(im,crop)
    ver(im,nome[:22]); salvar(im,nome,86)
    return im
a=make(SRC,'ESTÉTICA PELE VIVA','C L Í N I C A   D E   E S T É T I C A',crop=(60,40,1536,1024-0),fs=14)
b=make('sistema-para-spa-site-com-agendamento-aurora-premium','SPA ÁGUA CLARA','D A Y   S P A')
