import sys; sys.path.insert(0,'.')
from lib_rt import *
N='agenda-para-manicure-sistema-para-esmalteria-aurora-premium'
im=abrir(N); a=np.array(im.convert('RGB')).astype(int)
def cor(x0,y0,x1,y1):
    s=a[y0:y1,x0:x1].reshape(-1,3); s=s[s.sum(1)<450]; return tuple(int(v) for v in np.median(s,axis=0))
def troca(x,base,w,h,txt,fs,ang=0,wg=500,pad=4):
    col=cor(int(x),int(base-h),int(x+w),int(base+2))
    rinpaint(im,x+w/2,base-h/2+1,w+pad*2,h+5,ang,thr=50,dil=3)
    f=F(wg,fs); sx=min(1,(w+pad)/f.getlength(txt)); rtext(im,x,base,txt,f,col,ang,sx=sx)
troca(884.5,531,34,8,'Pedicure',9)
troca(872,674,79,9,'Blindagem de unhas',9,pad=2)
troca(1294,486,158,13,'Sua esmalteria em um só lugar.',16,-0.7,wg=500)
salvar(im,N,90)
c=im.convert('RGB'); m=Image.new('RGB',(720,600),'white'); m.paste(c.crop((870,500,1050,545)).resize((720,180)),(0,0)); m.paste(c.crop((1285,460,1465,495)).resize((720,140)),(0,200)); m.paste(c.crop((840,640,1000,690)).resize((640,200)),(0,380)); m.save('z.png')
