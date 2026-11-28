import sys; sys.path.insert(0,'.')
from lib_rt import *
N='sistema-para-clinica-veterinaria-lembrete-whatsapp-aurora-premium'
im=abrir(N)
hdr=sample(im,[(700,745),(760,735),(820,760),(690,715)])
rinpaint(im,742,723,170,26,-10,thr=60)
rtext(im,677,727,'Bicho Bom',F(600,16),(255,255,255),-10)
rinpaint(im,678,1088,232,44,-12,thr=55)
rtext(im,578,1063,'Bicho Bom – Unidade Centro',F(500,14),(20,25,60),-11.5)
rtext(im,571,1083,'Centro – São Paulo – SP',F(400,13),(120,120,140),-12)
white=sample(im,[(600,1250),(700,1270),(520,1225),(740,1285)])
poly(im,[(468,1138),(802,1225),(800,1290),(466,1204)],white)
im.save('t_vetl.png'); ver(im,'vetl',(440,690,960,1300),1)
salvar(im,N,86)
