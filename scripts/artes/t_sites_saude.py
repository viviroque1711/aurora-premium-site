import sys; sys.path.insert(0,'.')
from lib_rt import *
NV=(48,48,190); PK=(200,40,170)
N='sistema-para-clinica-odontologica-site-com-agendamento-aurora-premium'
im=abrir(N)
rinpaint(im,620,296,130,26,0,thr=50,dil=3); rtext(im,556,305,'Sorriso Leve',F(700,22),NV,0,sx=0.95)
rinpaint(im,1377,430,80,18,0,thr=50,dil=3); rtext(im,1338,436,'Sorriso Leve',F(700,12),NV,0,sx=0.95)
im.save('t_os.png'); ver(im,'os1',(510,280,700,330),3); ver(im,'os2',(1290,410,1420,450),3); salvar(im,N,86)
N='sistema-para-clinica-medica-site-com-agendamento-aurora-premium'
im=abrir(N)
rinpaint(im,577,334,72,34,0,thr=50,dil=3)
rtext(im,547,337,'Consultório',F(700,17),NV,0,sx=0.9); rtext(im,548,348,'BEM-TE-VI',F(600,8),PK,0)
rinpaint(im,1370,463,60,32,0,thr=45,dil=3)
rtext(im,1345,467,'Consultório',F(700,11),NV,0,sx=0.88); rtext(im,1345,476,'BEM-TE-VI',F(600,6),PK,0)
ver(im,'ms1',(510,310,640,360),3); ver(im,'ms2',(1300,440,1420,480),3); salvar(im,N,86)
ims=[Image.open(f'v_{k}.png') for k in ['os1','os2','ms1','ms2']]
s=Image.new('RGB',(max(i.width for i in ims),sum(i.height for i in ims)+30),'white'); y=0
for i in ims: s.paste(i,(0,y)); y+=i.height+10
s.save('zm.png')
