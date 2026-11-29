import sys; sys.path.insert(0,'.')
from lib_rt import *
N='sistema-para-clinica-medica-confirmacao-whatsapp-aurora-premium'
im=abrir(N)
rinpaint(im,272,512,215,30,5,thr=50,dil=4)
rtext(im,180,522,'Consultório Bem-te-vi',F(600,18),(255,255,255),5)
rerase(im,338,889,130,22,9)
rerase(im,455,995,320,74,11)
rtext(im,312,1006,'Consultório Bem-te-vi – Unidade Centro',F(700,14),(25,30,110),11)
rtext(im,320,1030,'Centro – São Paulo – SP',F(500,13),(110,115,150),11)
im.save('t_mdl.png'); ver(im,'mdl',(150,420,700,1080),1)
salvar(im,N,86)
