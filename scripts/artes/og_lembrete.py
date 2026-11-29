"""Troca a arte da direita das imagens de compartilhamento que mostravam o lembrete antigo (cães e 'Reagendar')."""
import cv2, numpy as np
from PIL import Image
P='public/'
J=[('og-faq-aurora-premium.jpg','sistema-de-agendamento-online'),('og-lembrete-de-agendamento-whatsapp.jpg','sistema-de-agendamento-online'),
   ('og-blog-reduzir-faltas-no-show-agenda-online.jpg','sistema-de-agendamento-online'),('og-sistema-para-clinica-veterinaria.jpg','sistema-para-clinica-veterinaria')]
for og,art in J:
    im=np.array(Image.open(P+og).convert('RGB')); H,W=im.shape[:2]
    x0=600 if 'veterinaria' not in og else 610
    m=np.zeros((H,W),np.uint8); m[:,x0:]=255
    s=8; small=cv2.resize(im,(W//s,H//s),interpolation=cv2.INTER_AREA); ms=cv2.resize(m,(W//s,H//s),interpolation=cv2.INTER_NEAREST)
    fill=cv2.inpaint(small,ms,10,cv2.INPAINT_TELEA); fill=cv2.GaussianBlur(cv2.resize(fill,(W,H),interpolation=cv2.INTER_CUBIC),(31,31),0)
    out=im.copy(); a=(cv2.GaussianBlur(m,(41,41),0)/255.0)[...,None]; out=(im*(1-a)+fill*a).astype(np.uint8)
    base=Image.fromarray(out).convert('RGBA')
    A=Image.open(f'public/img/{art}-lembrete-whatsapp-aurora-premium.webp').convert('RGBA'); A=A.crop(A.getbbox())
    h=590; w=int(A.width*h/A.height); A=A.resize((w,h),Image.LANCZOS)
    base.alpha_composite(A,(W-w-50,(H-h)//2))
    base.convert('RGB').save(P+og,quality=88)
    print(og)
