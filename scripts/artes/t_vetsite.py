import sys; sys.path.insert(0,'.')
from lib_rt import *
N='sistema-para-clinica-veterinaria-site-com-agendamento-aurora-premium'
im=abrir(N); NV=(28,22,110)
f=GEL(700,30); f.set_variation_by_axes([700])
rinpaint(im,510,168,232,34,-1.3,thr=60,dil=4)
rtext(im,399,177,'Bicho Bom',f,NV,-1.3,sx=0.88,wght=700)
f2=GEL(700,21); f2.set_variation_by_axes([700])
rinpaint(im,1360,330,150,26,-3.5,thr=60,dil=3)
rtext(im,1290,338,'Bicho Bom',f2,NV,-3.5,sx=0.88,wght=700)
im.save('t_vetsite.png'); ver(im,'vs1',(380,130,660,215),3); ver(im,'vs2',(1270,300,1460,375),3)
salvar(im,N,86)
