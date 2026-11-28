import sys; sys.path.insert(0,'.')
from lib_rt import *
def fix(nome,cy,ini,txt,col,ay=0):
    im=abrir(nome)
    rinpaint(im,1277,cy-4,74,18,0,thr=45,dil=3)
    rtext(im,1242,cy+1,txt,F(600,12),(40,40,150),0,sx=0.92)
    d=ImageDraw.Draw(im); d.ellipse((1209,cy-17+ay,1237,cy+11+ay),fill=col+(255,))
    rtext(im,1223,cy-3+ay,ini,F(700,9),(255,255,255),0,anchor='mm')
    ver(im,nome[:14],(1180,500,1320,700),3); salvar(im,nome,86)
fix('sistema-para-designer-de-sobrancelhas-controle-de-estoque-aurora-premium',594,'PC','Prisma Cor',(236,30,140))
fix('sistema-para-esmalteria-controle-de-estoque-aurora-premium',599,'UV','Unha Viva',(240,150,190),ay=5)
s=Image.new('RGB',(850,600),'white'); s.paste(Image.open('v_sistema-para-d.png'),(0,0)); s.paste(Image.open('v_sistema-para-e.png'),(430,0)); s.save('zv.png')
