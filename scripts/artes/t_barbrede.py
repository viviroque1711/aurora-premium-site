import sys; sys.path.insert(0,'.')
from lib_rt import *
N='sistema-para-rede-de-barbearias-varias-unidades-aurora-premium'
im=abrir(N)
for dx in (0,138):
    x=962.5+dx
    rerase(im,x+24,748.5,52,13,0)
    f=F(800,10); t='Ferro & Navalha'; sx=min(1,46/f.getlength(t))
    rtext(im,x,753,t,f,(30,30,36),0,sx=sx)
salvar(im,N,90)
im.convert('RGB').crop((935,735,1180,770)).resize((980,140)).save('z.png')
