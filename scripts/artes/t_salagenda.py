import sys; sys.path.insert(0,'.')
from lib_rt import *
N='agenda-online-para-salao-de-beleza-sistema-para-salao-de-beleza-aurora-premium'
im=abrir(N); a=np.array(im.convert('RGB')).astype(int)
def cor(x0,y0,x1,y1):
    s=a[y0:y1,x0:x1].reshape(-1,3); s=s[s.sum(1)<420]; return tuple(int(v) for v in np.median(s,axis=0))
c1=cor(482,486,518,497); c2=cor(809,673,851,685); c3=cor(1018,478,1048,499); print(c1,c2,c3)
rinpaint(im,500,491,40,15,-1,thr=50,dil=3); rtext(im,482.5,496,'Financeiro',F(600,11),c1,-1)
rinpaint(im,830,679,46,13,-1.5,thr=45,dil=3); rtext(im,809.5,683.5,'Maquiagem',F(600,9),c2,-1.5)
rinpaint(im,1033,488,36,24,0,thr=45,dil=3)
rtext(im,1018.5,487.5,'Rafaela',F(600,8),c3,0); rtext(im,1018.5,498,'Penteados',F(600,8),c3,0)
salvar(im,N,90)
c=im.convert('RGB'); m=Image.new('RGB',(800,700),'white')
m.paste(c.crop((450,455,570,505)).resize((480,200)),(0,0)); m.paste(c.crop((770,650,900,700)).resize((520,200)),(0,220)); m.paste(c.crop((990,450,1060,505)).resize((280,220)),(0,440)); m.save('z.png')
