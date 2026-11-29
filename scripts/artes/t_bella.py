import sys; sys.path.insert(0,'.')
from lib_rt import *
NV=(30,25,80)
N='sistema-para-designer-de-sobrancelhas-lembrete-whatsapp-aurora-premium'
im=abrir(N); A=2.5
rinpaint(im,550,566,190,26,A,thr=60,dil=3); rtext(im,461,577,'Studio Arco Sobrancelhas',F(700,17),NV,A,sx=0.9)
d=ImageDraw.Draw(im); d.ellipse((390,544,444,598),fill=(236,64,150,255)); rtext(im,417,571,'S',F(800,26),(255,255,255),0,anchor='mm')
rinpaint(im,618,912,280,24,A,thr=45,dil=3); rinpaint(im,612,938,270,24,A,thr=45,dil=3); rinpaint(im,722,948,80,24,A,thr=40,dil=3)
rtext(im,482,918,'Studio Arco – Unidade Centro',F(500,17),(45,35,110),A)
rtext(im,482,944,'Centro – São Paulo – SP',F(400,16),(90,80,130),A)
ver(im,'b1',(300,500,780,1000),1); salvar(im,N,86)
N='sistema-para-esmalteria-lembrete-whatsapp-aurora-premium'
im=abrir(N); A=2.5
rinpaint(im,530,577,230,44,A,thr=60,dil=3); rinpaint(im,470,610,90,22,A,thr=30,dil=3); d=ImageDraw.Draw(im); d.ellipse((364,555,412,603),fill=(236,64,150,255)); rtext(im,388,580,'M',F(800,24),(255,255,255),0,anchor='mm'); rtext(im,428,588,'Esmalteria Mãos de Seda',F(700,19),NV,A,sx=0.88); rtext(im,429,613,'online',F(400,16),(110,110,120),A)
rinpaint(im,590,906,320,24,A,thr=40,dil=3); rinpaint(im,580,933,300,24,A,thr=45,dil=3)
rtext(im,432,912,'Mãos de Seda – Unidade Centro',F(500,17),(45,35,110),A)
rtext(im,432,939,'Centro – São Paulo – SP',F(400,16),(90,80,130),A)
ver(im,'b2',(300,500,780,1000),1); salvar(im,N,86)
s=Image.new('RGB',(970,500),'white'); s.paste(Image.open('v_b1.png'),(0,0)); s.paste(Image.open('v_b2.png'),(490,0)); s.save('zv.png')
