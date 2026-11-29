from PIL import Image, ImageDraw, ImageFilter, ImageFont
import numpy as np, cv2
im=Image.open('orig/sistema-para-salao-de-beleza-lembrete-whatsapp-aurora-premium.webp').convert('RGBA')
W,H=im.size
# 1) ícone de pata (esquerda): apaga a pata branca e desenha tesoura
a=np.array(im); reg=a[512:602,26:110]; m=((reg[...,0]>230)&(reg[...,1]>210)&(reg[...,2]>230)).astype(np.uint8)*255
m=cv2.dilate(m,np.ones((5,5),np.uint8))
rgb=cv2.cvtColor(np.ascontiguousarray(reg[...,:3]),cv2.COLOR_RGB2BGR); rgb=cv2.inpaint(rgb,m,7,cv2.INPAINT_TELEA)
a[512:602,26:110,:3]=cv2.cvtColor(rgb,cv2.COLOR_BGR2RGB); im=Image.fromarray(a)
d=ImageDraw.Draw(im); f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',58)
d.text((67,565),'✂',font=f,fill=(255,255,255,255),anchor='mm')
# 2) camada espelhada
src=im.crop((0,0,W//2,H)).transpose(Image.FLIP_LEFT_RIGHT)
layer=Image.new('RGBA',im.size,(0,0,0,0)); layer.paste(src,(W-W//2,0))
# preenchimento de cabelo atrás do celular
hair=im.crop((640,120,760,290)); hl=Image.new('RGBA',im.size,(42,20,14,255))
k=0
for yy in range(430,780,150):
  for xx in range(470,780,100):
    h=hair.transpose(Image.FLIP_LEFT_RIGHT) if k%2 else hair; k+=1
    hl.paste(h,(xx+(yy//150%2)*40,yy),h)
hl=hl.filter(ImageFilter.GaussianBlur(0.6))
mask=Image.new('L',im.size,0); d=ImageDraw.Draw(mask)
d.polygon([(425,470),(440,320),(520,300),(600,290),(690,285),(760,320),(800,400),(815,470),(800,570),(760,605),(700,600),(700,470)],fill=255)
mask=mask.filter(ImageFilter.GaussianBlur(4))
hm=Image.new('L',im.size,0); dh=ImageDraw.Draw(hm)
dh.polygon([(500,455),(705,455),(705,600),(640,598),(660,715),(600,725),(560,700),(530,560)],fill=255)
ph=Image.new('L',im.size,0); dp=ImageDraw.Draw(ph); dp.polygon([(140,468),(498,472),(528,520),(620,760),(700,1080),(0,1080),(0,468)],fill=255)
ph=ph.filter(ImageFilter.GaussianBlur(1.2))
hm=Image.fromarray(np.minimum(np.array(hm.filter(ImageFilter.GaussianBlur(3))),255-np.array(ph)).astype('uint8'))
out=im.copy()
out.paste(hl,(0,0),Image.fromarray(np.minimum(np.array(hm),np.array(hl.split()[3])).astype('uint8')))
lm=np.minimum(np.array(mask),255-np.array(ph))
out.paste(layer,(0,0),Image.fromarray(np.minimum(lm,np.array(layer.split()[3])).astype('uint8')))
a=np.array(out); la=np.array(layer.split()[3]); a[(lm>128)&(la<20),3]=0; out=Image.fromarray(a)
out.save('t_salao_step1.png')
bg=Image.new('RGBA',im.size,(235,235,240,255)); bg.alpha_composite(out); bg.convert('RGB').save('t1.png')
import sys; sys.path.insert(0,'.')
from lib_rt import *
im=out
hdr=sample(im,[(290,532),(330,528),(380,535),(300,566),(370,560)])
rfill(im,326,543,158,25,6,hdr)
rtext(im,250,556,'Salão Lírio',F(700,21),(255,255,255),6)
rinpaint(im,455,807,215,44,8.7,thr=60)
rtext(im,356,813,'Salão Lírio – Unidade Centro',F(600,16),(32,42,140),8.7)
rtext(im,358,836,'Centro – São Paulo – SP',F(500,14),(110,110,130),8.7)
white=sample(im,[(470,958),(560,950),(340,968),(600,940)])
poly(im,[(324,917),(620,863),(642,866),(668,952),(338,974)],white)
rtext(im,652,936,'09:15',F(500,13),(140,150,160),8.7,anchor='rs')
im.save('t_salao_final.png')
bgc=Image.new('RGBA',im.size,(235,235,240,255)); bgc.alpha_composite(im); bgc.convert('RGB').save('t1.png')
salvar(im,'sistema-para-salao-de-beleza-lembrete-whatsapp-aurora-premium')
