import sys; sys.path.insert(0,'.')
from lib_rt import *
N='sistema-para-clinica-odontologica-confirmacao-whatsapp-aurora-premium'
im=abrir(N); A=7.5
rinpaint(im,320,452,255,30,A,thr=60,dil=3)
rtext(im,200,466,'Odonto Sorriso Leve',F(600,21),(255,255,255),A)
rerase(im,355,868,165,24,11)
rinpaint(im,488,992,360,92,A,thr=30,dil=3)
rtext(im,316,992,'Odonto Sorriso Leve – Unidade Centro',F(700,15),(25,30,110),A)
rtext(im,322,1016,'Centro – São Paulo – SP',F(500,14),(110,115,150),A)
im.save('t_odl.png'); ver(im,'odl',(170,400,660,1060),1)
salvar(im,N,86)
