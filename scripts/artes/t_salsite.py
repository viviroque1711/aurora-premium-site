import sys; sys.path.insert(0,'.')
from lib_rt import *
N='sistema-para-salao-de-beleza-site-com-agendamento-aurora-premium'
im=abrir(N); W=(255,255,255); PK=(230,150,210)
rinpaint(im,532,286,80,32,-1,thr=45,dil=3)
rtext(im,498,284,'SALÃO LÍRIO',GEL(500,14),W,-1,wght=500,sx=0.9)
rtext(im,499,297,'BELEZA E CUIDADO',F(500,6),PK,-1)
rinpaint(im,1160,366,88,30,-1,thr=45,dil=3)
rtext(im,1119,367,'SALÃO LÍRIO',GEL(500,14),W,-1,wght=500,sx=0.9)
rtext(im,1120,379,'BELEZA E CUIDADO',F(500,6),PK,-1)
ver(im,'ss1',(420,260,580,320),3); ver(im,'ss2',(1080,350,1220,410),3)
s=Image.new('RGB',(480,370),'white'); s.paste(Image.open('v_ss1.png'),(0,0)); s.paste(Image.open('v_ss2.png'),(0,185)); s.save('zv.png')
salvar(im,N,86)
