from lib_rt import *
def trocador(im):
    a=np.array(im.convert('RGB')).astype(int)
    def cor(x0,y0,x1,y1,lim=450):
        s=a[int(y0):int(y1),int(x0):int(x1)].reshape(-1,3); s2=s[s.sum(1)<lim]
        if len(s2)==0: s2=s
        return tuple(int(v) for v in np.median(s2,axis=0))
    def troca(x0,y0,x1,y1,txt,ang=0,wg=500,fs=None,col=None,thr=50,pad=2,fit=1.08,base_off=0):
        w=x1-x0; h=y1-y0
        c=col or cor(x0,y0,x1,y1)
        rinpaint(im,(x0+x1)/2,(y0+y1)/2,w+pad*2,h+pad*2,ang,thr=thr,dil=3)
        fs=fs or max(7,int(round(h*1.25)))
        f=F(wg,fs); sx=min(1,(w*fit)/f.getlength(txt))
        t=math.radians(ang)
        rtext(im,x0,y1-1+base_off,txt,f,c,ang,sx=sx)
    return troca
