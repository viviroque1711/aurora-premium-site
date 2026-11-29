import sys; sys.path.insert(0,'.')
from lib_rt import *
N='sistema-para-pet-shop-relatorios-ia-aurora-premium'
im=abrir(N); NV=(30,30,170)
rinpaint(im,470,471,150,46,0,thr=60,dil=3)
rtext(im,395,463,'Pet Shop',F(800,17),NV,0)
rtext(im,395,484,'Rabo Abanando',F(800,17),NV,0,sx=0.95)
ver(im,'r1',(320,410,600,500),2); salvar(im,N,86)
