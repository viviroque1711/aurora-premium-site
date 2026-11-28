import sys; sys.path.insert(0,'.')
from lib_rt import *
from PIL import ImageDraw, ImageFilter
N='sistema-de-agendamento-online-lembrete-whatsapp-aurora-premium'
im=abrir(N)
NAVY=(24,28,78); W=(255,255,255)
# --- cabeçalho do WhatsApp
rinpaint(im,742,723,170,26,-10,thr=60); rinpaint(im,732,752,150,22,-10,thr=60)
rtext(im,677,724,'Agenda online',F(600,16),W,-10)
rtext(im,669,746,'Lembrete automático',F(400,13),W,-10)
d=ImageDraw.Draw(im); d.ellipse((598,702,662,764),fill=W+(255,))
lay=Image.new('RGBA',(64,64),(0,0,0,0)); dl=ImageDraw.Draw(lay); P=(98,52,235,255)
dl.rounded_rectangle((14,16,50,50),6,outline=P,width=4); dl.rectangle((14,16,50,26),fill=P)
dl.line((22,11,22,20),fill=P,width=4); dl.line((42,11,42,20),fill=P,width=4)
dl.line((22,37,29,44),fill=P,width=4); dl.line((29,44,43,31),fill=P,width=4)
lay=lay.rotate(10,resample=Image.BICUBIC); im.alpha_composite(lay,(598,701))
# --- mensagem
rinpaint(im,688,910,300,110,-9.7,thr=55,dil=5)
for (x,y,t,w) in [(571,853,'Lembramos que o seu',400),(565,879,'horário está agendado',400),(558,905,'amanhã, 10/08, às 15h.',800),(552,931,'Estamos te esperando!',400)]:
    rtext(im,x,y,t,F(w,22),NAVY,-9.7)
rtext(im,781,974,'♥',ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',28),(30,120,240),-9.7)
# --- detalhes
rinpaint(im,652,990,135,22,-13,thr=55)
rtext(im,592,996,'Atendimento agendado',F(500,14),NAVY,-13)
rinpaint(im,678,1088,232,44,-12,thr=55)
rtext(im,578,1063,'Unidade Centro',F(500,14),(20,25,60),-11.5)
rtext(im,571,1083,'São Paulo – SP',F(400,13),(120,120,140),-12)
im.save('t_gen_phone.png'); ver(im,'gen',(500,680,990,1100),1)
# --- composição nova: só o celular e o balão, sem animais e sem pessoa
Wd,Hd=im.size
out=Image.new('RGBA',(Wd,Hd),(0,0,0,0))
m=Image.new('L',(Wd,Hd),0); dm=ImageDraw.Draw(m)
dm.polygon([(605,659),(700,661),(915,688),(942,700),(958,722),(966,770),(842,1402),(800,1432),(430,1398),(383,1348),(378,1298),(550,712),(568,682),(588,664)],fill=255)
m=m.filter(ImageFilter.GaussianBlur(1.5))
out.paste(im,(0,0),Image.fromarray(np.minimum(np.array(m),np.array(im.split()[3])).astype('uint8')))
rim=Image.new('RGBA',(Wd,Hd),(0,0,0,0)); ImageDraw.Draw(rim).line([(552,712),(570,682),(590,665),(605,660),(700,662),(915,689),(942,701),(958,723),(966,770)],fill=(222,160,150,255),width=4,joint='curve')
out.alpha_composite(rim.filter(ImageFilter.GaussianBlur(0.8)))
mb=Image.new('L',(Wd,Hd),0); ImageDraw.Draw(mb).polygon([(215,35),(600,35),(624,60),(624,150),(560,175),(430,205),(215,205)],fill=255)
out.paste(im,(0,0),Image.fromarray(np.minimum(np.array(mb),np.array(im.split()[3])).astype('uint8')))
# chips com fatos reais do produto
def chip(img,x,y,w,h,icon,l1,l2):
    glow=Image.new('RGBA',img.size,(0,0,0,0)); dg=ImageDraw.Draw(glow)
    dg.rounded_rectangle((x-6,y-6,x+w+6,y+h+6),h//2,fill=(150,90,255,150)); glow=glow.filter(ImageFilter.GaussianBlur(14)); img.alpha_composite(glow)
    lay=Image.new('RGBA',img.size,(0,0,0,0)); dd=ImageDraw.Draw(lay)
    dd.rounded_rectangle((x,y,x+w,y+h),h//2,fill=(255,255,255,240),outline=(200,170,255,255),width=3)
    cx,cy=x+h//2+6,y+h//2; r=h//2-14
    dd.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(104,58,240,255))
    img.alpha_composite(lay)
    rtext(img,cx,cy+1,icon[0],icon[1],W,0,anchor='mm')
    rtext(img,x+h+20,y+h//2-4,l1,F(700,34),(40,26,110),0)
    rtext(img,x+h+20,y+h//2+30,l2,F(500,24),(96,84,150),0)
DJB=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',40)
chip(out,90,262,520,104,('⏰' if False else '24',F(800,34)),'24 h antes','1º lembrete no WhatsApp')
chip(out,90,392,520,104,('3',F(800,40)),'Cerca de 3 h antes','2º lembrete no WhatsApp')
chip(out,90,522,520,104,('✓',DJB),'Confirmar presença','a cliente confirma em 1 toque')
out.save('t_gen_final.png'); ver(out,'genf')
salvar(out,N,86)
