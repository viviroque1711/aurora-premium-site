import sys; sys.path.insert(0,'.')
from lib_troca import *
for n,x,y,w,h in [('sistema-para-spa-controle-financeiro',125.7,622.3,43,8),('sistema-para-clinica-de-estetica-controle-financeiro',116,635,40,8)]:
    N=n+'-aurora-premium'; im=Image.open(f'final/{N}.webp').convert('RGBA'); T=trocador(im)
    T(x,y,x+w,y+h+1,'Serviços',0,wg=500,fs=11,fit=1.1,pad=2)
    im.save(f'final/{N}.webp','WEBP',quality=90,method=6)
