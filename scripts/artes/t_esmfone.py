import sys; sys.path.insert(0,'.')
from lib_rt import *
N='sistema-para-esmalteria-gestao-de-clientes-aurora-premium'
im=abrir(N); a=np.array(im.convert('RGB')).astype(int)
tops=[817.75,851.75,887,922.75,958.75,994.75,1032.25]; fins=['4321','3210','5432','1098','2876','7890','8901']
for t,f in zip(tops,fins):
    s=a[int(t):int(t+10),609:674].reshape(-1,3); col=tuple(int(v) for v in np.median(s[s.sum(1)<450],axis=0))
    rinpaint(im,642,t+5,74,14,0,thr=50,dil=3)
    fo=F(500,10); sx=min(1,66/fo.getlength(f'(11) 9****-{f}'))
    rtext(im,607.5,t+8.5,f'(11) 9****-{f}',fo,col,0,sx=sx)
salvar(im,N,90)
im.convert('RGB').crop((480,800,780,1060)).resize((900,780)).save('z.png')
a=np.array(im.convert('RGB')).astype(int); s=a[737:747,1062:1188].reshape(-1,3); col=tuple(int(v) for v in np.median(s[s.sum(1)<450],axis=0))
rinpaint(im,1125.5,742.5,130,14,0,thr=50,dil=3)
fo=F(500,10); t='Sua esmalteria em um só lugar.'; sx=min(1,128/fo.getlength(t))
rtext(im,1061.5,746,t,fo,col,0,sx=sx)
salvar(im,N,90); im.convert('RGB').crop((1040,700,1210,770)).resize((680,280)).save('z.png')
