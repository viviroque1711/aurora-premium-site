import sys; sys.path.insert(0,'.')
from lib_rt import *
N='sistema-para-designer-de-sobrancelhas-gestao-de-clientes-aurora-premium'
im=abrir(N); a=np.array(im.convert('RGB')).astype(int)
tops=[822,857,893.25,929.5,966.5,1002.75,1039.75]; fins=['4321','3210','5432','1098','2876','7890','8901']
for t,f in zip(tops,fins):
    s=a[int(t):int(t+10),610:680].reshape(-1,3); col=tuple(int(v) for v in np.median(s[s.sum(1)<450],axis=0))
    rinpaint(im,645,t+5,78,14,0,thr=50,dil=3)
    fo=F(500,10); sx=min(1,72/fo.getlength(f'(11) 9****-{f}'))
    rtext(im,609,t+8.5,f'(11) 9****-{f}',fo,col,0,sx=sx)
salvar(im,N,90)
im.convert('RGB').crop((480,800,780,1060)).resize((900,780)).save('z.png')
