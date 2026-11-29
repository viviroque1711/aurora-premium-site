import sys; sys.path.insert(0,'.')
from lib_rt import *
N='sistema-para-pet-shop-cadastro-de-clientes-e-pets-aurora-premium'
im=abrir(N)
rinpaint(im,525,1311,360,40,0,thr=50,dil=4)
rtext(im,525,1324,'Teste o Aurora Premium',F(700,32),(255,255,255),0,anchor='ms')
im.save('t_pc.png'); ver(im,'pc',(150,1250,800,1400),1)
PK=(236,40,170); BL=(40,40,200)
rerase(im,329,670,60,44,-2)
rtext(im,300,655,'Pet Shop',F(700,9),BL,-2); rtext(im,300,669,'Rabo',F(800,13),PK,-2); rtext(im,300,682,'Abanando',F(800,12),PK,-2,sx=0.85)
rerase(im,849,794,54,34,-2)
rtext(im,827,785,'Pet Shop',F(700,8),BL,-2); rtext(im,827,796,'Rabo',F(800,11),PK,-2); rtext(im,827,807,'Abanando',F(800,10),PK,-2,sx=0.85)
ver(im,'pc2',(260,630,900,820),2); salvar(im,N,86)
