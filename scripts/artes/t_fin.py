import sys; sys.path.insert(0,'.')
from lib_rt import *
from PIL import ImageDraw
DJ=lambda s: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
N='sistema-para-salao-de-beleza-controle-financeiro-aurora-premium'
im=abrir(N); d=ImageDraw.Draw(im)
W=(255,255,255)
# celular: card "Consultas" -> "Serviços", ícone de pata -> tesoura
rinpaint(im,111,533,48,14,0,thr=60)
rtext(im,92,537,'Serviços',F(500,11),(40,60,170),0)
d=ImageDraw.Draw(im); d.rounded_rectangle((61,532,85,556),6,fill=(28,190,140,255))
rtext(im,73,545,'✂',DJ(15),W,0,anchor='mm')
# notebook: ícone do lucro (pata) -> cifrão
d.rounded_rectangle((675,428,700,453),6,fill=(225,246,236,255)); rtext(im,687,441,'$',F(800,17),(28,170,110),0,anchor='mm')
# top serviços: ícone de pata -> tesoura
d.rectangle((563,638,583,658),fill=(255,255,255,255)); rtext(im,573,649,'\u2702',DJ(15),(120,50,220),0,anchor='mm')
d.rounded_rectangle((55,450,80,478),6,fill=(240,60,90,255)); rtext(im,67,465,'$',F(800,17),W,0,anchor='mm')
d.ellipse((405,420,430,445),fill=(255,255,255,255)); d.ellipse((407,422,428,443),outline=(110,50,230,255),width=3); rtext(im,418,433,'$',F(800,13),(110,50,230),0,anchor='mm')
d.rounded_rectangle((545,423,573,451),6,fill=(250,225,230,255)); rtext(im,559,437,'\u2193',DJ(17),(225,40,70),0,anchor='mm')
# status "Reagendados" -> "Faltas"
rinpaint(im,914,720,40,10,0,thr=60)
rtext(im,897,724,'Faltas',F(500,9),(60,70,160),0)
im.save('t_fin.png'); ver(im,'fin')
for i,b in enumerate([(50,440,250,590),(400,410,720,490),(555,630,760,760),(760,690,940,750)]): ver(im,f'fin{i}',b,3)
salvar(im,N,86)
