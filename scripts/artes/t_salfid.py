import sys; sys.path.insert(0,'.')
from lib_rt import *
N='sistema-para-salao-de-beleza-fidelizacao-de-clientes-aurora-premium'
im=abrir(N); A=-2.5
a=np.array(im.convert('RGB')).astype(int)
def cor(x0,y0,x1,y1):
    s=a[y0:y1,x0:x1].reshape(-1,3); s=s[s.sum(1)<450]; return tuple(int(v) for v in np.median(s,axis=0))
cs=cor(250,660,295,672); ct=cor(402,660,450,672); print(cs,ct)
rinpaint(im,272.5,666,56,14,A,thr=60,dil=3)
rtext(im,248,670.5,'Profissionais',F(700,9),cs,A)
fins=['4321','3210','5432','1098','5678','7890','8901']
bases=[667.5,692.5,717.5,741,767,792.5,819]
xs=[403,402,401,400,399,398,397]
for f,b,x in zip(fins,bases,xs):
    rinpaint(im,x+27,b-3.5,60,13,A,thr=60,dil=3)
    rtext(im,x,b,f'(11) 9****-{f}',F(600,8),ct,A)
salvar(im,N,90)
im.convert('RGB').crop((225,630,465,830)).resize((960,800)).save('z.png')
