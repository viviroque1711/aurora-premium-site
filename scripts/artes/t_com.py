import sys; sys.path.insert(0,'.')
from lib_rt import *
N='sistema-para-salao-de-beleza-comissao-de-cabeleireiro-aurora-premium'
im=abrir(N); C=(70,60,160)
for yb,t in [(661,'R$ 1.450,00'),(691,'R$ 1.120,00')]:
    rinpaint(im,456,yb-4,62,12,0,thr=70); rtext(im,429,yb,t,F(700,11),(35,35,190),0)
for yb,t in [(648,'Ana Souza'),(679,'Carlos Lima')]:
    rinpaint(im,462,yb-4,68,13,0,thr=70); rtext(im,430,yb,t,F(500,10),C,0)
for yb,t in [(580,'Ana Souza'),(618,'Carlos Lima')]:
    rinpaint(im,1144,yb-5,74,15,-4,thr=70); rtext(im,1111,yb-2,t,F(500,10),C,-4)
im.save('t_com.png'); ver(im,'com1',(420,630,500,690),5); ver(im,'com2',(1090,560,1190,630),5)
salvar(im,N,86)
