from PIL import Image, ImageDraw, ImageFont
import numpy as np, math
FIG='/home/claude/video-salao/node_modules/@fontsource/figtree/files/figtree-latin-{}-normal.woff'
def F(w,s): return ImageFont.truetype(FIG.format(w),s)
def sample(im,pts):
    a=np.array(im.convert('RGB')); return tuple(int(v) for v in np.median(np.array([a[y,x] for x,y in pts]),axis=0))
def rquad(cx,cy,w,h,ang):
    t=math.radians(-ang); c,s=math.cos(t),math.sin(t)
    return [(cx+dx*c-dy*s, cy+dx*s+dy*c) for dx,dy in [(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)]]
def rfill(im,cx,cy,w,h,ang,color,r=0):
    lay=Image.new('RGBA',(int(w)+4,int(h)+4),(0,0,0,0)); d=ImageDraw.Draw(lay)
    d.rounded_rectangle((2,2,w+1,h+1),r,fill=tuple(color)+(255,)) if r else d.rectangle((2,2,w+1,h+1),fill=tuple(color)+(255,))
    lay=lay.rotate(ang,expand=True,resample=Image.BICUBIC); im.alpha_composite(lay,(int(cx-lay.width/2),int(cy-lay.height/2)))
def rtext(im,x,y,txt,font,color,ang,anchor='ls',ss=4,sx=1.0,wght=None):
    # desenha texto ancorado em (x,y), supersample 4x (evita espaçamento torto em corpo pequeno), gira em torno do ponto
    f=font.font_variant(size=font.size*ss)
    if wght: f.set_variation_by_axes([wght])
    bb=f.getbbox(txt,anchor=anchor); pad=8*ss
    w=bb[2]-bb[0]+2*pad; h=bb[3]-bb[1]+2*pad
    lay=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(lay)
    d.text((pad-bb[0],pad-bb[1]),txt,font=f,fill=tuple(color)+(255,) if len(color)==3 else color,anchor=anchor)
    lay=lay.resize((max(1,int(w*sx)//ss),max(1,h//ss)),Image.LANCZOS)
    ox,oy=(pad-bb[0])*sx/ss,(pad-bb[1])/ss  # posição da âncora dentro da camada
    big=Image.new('RGBA',im.size,(0,0,0,0)); big.alpha_composite(lay,(int(round(x-ox)),int(round(y-oy))))
    if ang: big=big.rotate(ang,center=(x,y),resample=Image.BICUBIC)
    im.alpha_composite(big)
def poly(im,pts,color):
    d=ImageDraw.Draw(im); d.polygon(pts,fill=tuple(color)+(255,))
import cv2
def rinpaint(im,cx,cy,w,h,ang,thr=40,dil=3,r=4):
    """apaga texto dentro do retângulo girado por inpaint: pixels que diferem do fundo mediano"""
    a=np.array(im); m=np.zeros(a.shape[:2],np.uint8)
    q=np.array(rquad(cx,cy,w,h,ang),np.int32); cv2.fillPoly(m,[q],255)
    rgb=a[...,:3].astype(int); med=np.median(rgb[m>0],axis=0)
    diff=np.abs(rgb-med).sum(-1); tm=((diff>thr)&(m>0)).astype(np.uint8)*255
    tm=cv2.dilate(tm,np.ones((dil,dil),np.uint8))
    bgr=cv2.cvtColor(np.ascontiguousarray(a[...,:3]).astype(np.uint8),cv2.COLOR_RGB2BGR)
    res=cv2.inpaint(bgr,tm,r,cv2.INPAINT_TELEA); a[...,:3]=cv2.cvtColor(res,cv2.COLOR_BGR2RGB)
    im.paste(Image.fromarray(a))
import os
def salvar(im,nome,q=90):
    p=f'final/{nome}.webp'; im.save(p,'WEBP',quality=q,method=6)
    o=os.path.getsize(f'orig/{nome}.webp'); print('salvo',nome,im.size,os.path.getsize(p)//1024,'KB (orig',o//1024,'KB)')
def abrir(nome): return Image.open(f'orig/{nome}.webp').convert('RGBA')
def ver(im,nome,box=None,z=2):
    bg=Image.new('RGBA',im.size,(235,235,240,255)); bg.alpha_composite(im); c=bg.convert('RGB')
    if box: c=c.crop(box); c=c.resize((c.width*z,c.height*z))
    c.save(f'v_{nome}.png')
def warp(im,src,quad,radius=0):
    """encaixa a imagem src (PIL) no quadrilátero quad=[TL,TR,BR,BL] de im, com cantos arredondados (raio na escala de src)"""
    s=src.convert('RGBA'); w,h=s.size
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle((0,0,w-1,h-1),radius,fill=255)
    s.putalpha(Image.fromarray(np.minimum(np.array(m),np.array(s.split()[3]))))
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(quad))
    W,H=im.size; out=cv2.warpPerspective(np.array(s),M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
    im.alpha_composite(Image.fromarray(out))

GEL=lambda w,s: ImageFont.truetype('/usr/share/fonts/truetype/google-fonts/ofl/gelasio/Gelasio[wght].ttf',s)
def recorte(im,box):
    """recorte diferente (zoom) devolvido no mesmo tamanho do original"""
    W,H=im.size; return im.crop(box).resize((W,H),Image.LANCZOS)
def unwarp(im,quad,size):
    w,h=size; M=cv2.getPerspectiveTransform(np.float32(quad),np.float32([[0,0],[w,0],[w,h],[0,h]]))
    a=cv2.warpPerspective(np.array(im.convert('RGBA')),M,(w,h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return Image.fromarray(a)
def rewarp(im,flat,quad,orig_flat=None,inset=0):
    """devolve só os pixels alterados da tela plana (diferença com orig_flat), para não reamostrar o resto"""
    w,h=flat.size
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32(quad))
    W,H=im.size
    if orig_flat is not None:
        d=np.abs(np.array(flat).astype(int)-np.array(orig_flat).astype(int)).sum(-1)>6
        d=cv2.dilate(d.astype(np.uint8)*255,np.ones((5,5),np.uint8))
        d=cv2.GaussianBlur(d,(5,5),0)
    else: d=np.full((h,w),255,np.uint8)
    f=np.array(flat.convert('RGBA')); f[...,3]=np.minimum(f[...,3],d)
    out=cv2.warpPerspective(f,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0))
    im.alpha_composite(Image.fromarray(out))
def gridimg(img,out,step=20,z=1,box=None):
    c=img.convert('RGB'); 
    if box: c=c.crop(box)
    d=ImageDraw.Draw(c); ox,oy=(box[0],box[1]) if box else (0,0)
    for x in range(0,c.width,step): d.line((x,0,x,c.height),fill=(0,220,0) if (x+ox)%100 else (255,0,0))
    for y in range(0,c.height,step): d.line((0,y,c.width,y),fill=(0,220,0) if (y+oy)%100 else (255,0,0))
    for x in range(0,c.width,100): d.text((x+2,2),str(x+ox),fill=(255,0,0))
    for y in range(0,c.height,100): d.text((2,y+2),str(y+oy),fill=(255,0,0))
    c=c.resize((c.width*z,c.height*z),Image.LANCZOS); c.save(out)
def rerase(im,cx,cy,w,h,ang,r=6):
    """apaga o retângulo girado inteiro por inpaint (preenche com o fundo em volta)"""
    a=np.array(im); m=np.zeros(a.shape[:2],np.uint8)
    cv2.fillPoly(m,[np.array(rquad(cx,cy,w,h,ang),np.int32)],255)
    bgr=cv2.cvtColor(np.ascontiguousarray(a[...,:3]),cv2.COLOR_RGB2BGR)
    res=cv2.inpaint(bgr,m,r,cv2.INPAINT_TELEA); a[...,:3]=cv2.cvtColor(res,cv2.COLOR_BGR2RGB); im.paste(Image.fromarray(a))
