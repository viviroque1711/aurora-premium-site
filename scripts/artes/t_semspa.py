import sys; sys.path.insert(0,'.')
from lib_troca import *
P='/home/claude/aurora-premium-site/public/img/'
def op(n): return Image.open(P+n+'-aurora-premium.webp').convert('RGBA')
def sv(im,n): im.save(f'final/{n}-aurora-premium.webp','WEBP',quality=90,method=6)
# 1 spa IA: selo só "SPA"
n='sistema-para-spa-relatorios-ia'; im=op(n)
rinpaint(im,587,450,112,14,0,thr=35,dil=3); rtext(im,587,454.5,'SPA',F(800,11),(255,255,255),0,anchor='ms'); sv(im,n)
c=im.convert('RGB').crop((480,390,720,460)).resize((960,280)); c.save('za.png')
# 2 estética estoque: selo só "ESTÉTICA"
n='sistema-para-clinica-de-estetica-controle-de-estoque'; im=op(n)
rinpaint(im,350,254,180,28,-2,thr=40,dil=3); rtext(im,355,259,'E S T É T I C A',F(700,15),(255,255,255),-2,anchor='ms'); sv(im,n)
im.convert('RGB').crop((240,220,520,290)).resize((840,210)).save('zb.png')
# 3 estética CRM "no seu spa"
n='sistema-para-clinica-de-estetica-crm-de-clientes'; im=op(n); T=trocador(im)
T(955,565,1032,579,'na sua clínica',col=(255,255,255),wg=500,fs=14,fit=1.2,thr=40); sv(im,n)
im.convert('RGB').crop((900,530,1092,600)).resize((576,210)).save('zc.png')
# 4 estética visão geral
n='sistema-para-clinica-de-estetica-visao-geral'; im=op(n); T=trocador(im)
col=trocador(im).__closure__ if False else None
rinpaint(im,231,597,172,17,-3.2,thr=45,dil=3); rtext(im,150,597.5,'Sua clínica ainda mais lucrativa',F(500,12),(70,80,190),-3.2,sx=min(1,160/F(500,12).getlength('Sua clínica ainda mais lucrativa')))
T(446.7,978,517,988,'Peeling Químico',fs=11,fit=1.05); sv(im,n)
im.convert('RGB').crop((120,560,330,610)).resize((630,150)).save('zd.png'); im.convert('RGB').crop((420,960,560,1000)).resize((420,120)).save('ze.png')
# 5 estética financeiro
n='sistema-para-clinica-de-estetica-controle-financeiro'; im=op(n); T=trocador(im)
T(497.3,780.7,562,790.7,'Peeling Químico',fs=10,fit=1.05)
T(695,779.3,755.3,789,'Peeling Químico',fs=10,fit=1.05); sv(im,n)
im.convert('RGB').crop((480,765,780,800)).resize((900,105)).save('zf.png')
ims=[Image.open(f'z{k}.png') for k in 'abcdef']; W=max(i.width for i in ims); m=Image.new('RGB',(W,sum(i.height+10 for i in ims)),'white'); y=0
for i in ims: m.paste(i,(0,y)); y+=i.height+10
m.save('z.png')
