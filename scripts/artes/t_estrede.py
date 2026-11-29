import sys; sys.path.insert(0,'.')
from lib_rt import *
N='sistema-para-clinica-de-estetica-varias-unidades-aurora-premium'
im=abrir(N); a=np.array(im.convert('RGB')).astype(int)
def cor(x0,y0,x1,y1,lim=450):
    s=a[y0:y1,x0:x1].reshape(-1,3); s=s[s.sum(1)<lim]; return tuple(int(v) for v in np.median(s,axis=0))
def troca(x,base,w,h,txt,fs,ang=0,wg=500,pad=3,wmax=None):
    col=cor(int(x),int(base-h),int(x+w),int(base+2))
    cx=x+w/2; t=math.radians(ang); cy=base-h/2+1 - (w/2)*math.sin(t)
    rinpaint(im,cx,cy,w+pad*2,h+6,ang,thr=50,dil=3)
    f=F(wg,fs); sx=min(1,(wmax or (w+pad))/f.getlength(txt)); rtext(im,x,base,txt,f,col,ang,sx=sx)
troca(735,635,58,11,'da clínica',14,-3,pad=1)
troca(1003,1161,186,7,'Melhor clínica da região, super recomendo!',12,1.5,wmax=190)
troca(186,472,75,10,'Peeling Químico',13,0,wmax=80)
troca(630.5,1154,73,10,'Peeling Químico',13,2.5,wmax=78)
# selo
rinpaint(im,394,550.5,64,9,0,thr=60,dil=2)
rtext(im,394.5,553.5,'ESTÉTICA',F(800,8),(255,255,255),0,anchor='ms')
salvar(im,N,90)
c=im.convert('RGB'); m=Image.new('RGB',(900,700),'white')
m.paste(c.crop((660,605,810,645)).resize((600,160)),(0,0)); m.paste(c.crop((995,1140,1200,1165)).resize((820,100)),(0,170)); m.paste(c.crop((340,535,460,560)).resize((480,100)),(0,280)); m.paste(c.crop((175,450,280,480)).resize((420,120)),(0,390)); m.paste(c.crop((620,1130,720,1160)).resize((400,120)),(450,390)); m.save('z.png')
