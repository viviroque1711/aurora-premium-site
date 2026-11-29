import sys; sys.path.insert(0,'.')
from lib_rt import *
import lib_rt
P='/home/claude/aurora-premium-site/public/img/'
# (nome, x, y, w, h) da palavra (tesseract, escala real)
L=[('sistema-para-spa-controle-financeiro',1118,810.5,45.5,9),('sistema-para-clinica-de-estetica-controle-financeiro',1033.5,809,42.5,9.5),
   ('sistema-para-esmalteria-controle-financeiro',1112,801,52,10),('sistema-para-spa-relatorios-ia',1059,1048,64.5,13)]
for n,x,y,w,h in L:
    N=n+'-aurora-premium'; im=Image.open(P+N+'.webp').convert('RGBA')
    a=np.array(im.convert('RGB')).astype(int); s=a[int(y):int(y+h),int(x):int(x+w)].reshape(-1,3); col=tuple(int(v) for v in np.median(s[s.sum(1)<500],axis=0))
    rinpaint(im,x+w/2,y+h/2,w+6,h+4,0,thr=55,dil=3)
    fs=int(round(h*1.25)); f=F(500,fs)
    tw=f.getlength('Pendentes'); sx=min(1.0,(w+2)/tw)
    rtext(im,x,y+h*0.8,'Pendentes',f,col,0,sx=sx)
    im.save(f'final/{N}.webp','WEBP',quality=90,method=6)
    im.convert('RGB').crop((int(x-40),int(y-30),int(x+w+60),int(y+h+30))).resize((4*int(w+100),4*int(h+60))).save(f'zr_{n[-12:]}.png')
    print(N,col)
