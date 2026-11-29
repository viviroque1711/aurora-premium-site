import sys; sys.path.insert(0,'.')
from lib_rt import *
N='sistema-para-salao-de-beleza-gestao-de-equipe-aurora-premium'
im=abrir(N); C=(98,22,128)
# (x esquerda, topo linha1, base linha1, base linha2, largura apagada)
for x,t1,b1,b2,w in [(65,393,400,410,52),(586,414,423,434,52),(53,784,790,801,46)]:
    rerase(im,x+w/2,(t1+b2)/2+0.5,w+2,b2-t1+3,0)
    h=b1-t1+1; fs=int(h*1.5)
    rtext(im,x,b1,'Salão',F(800,fs),C,0)
    rtext(im,x,b2,'Lírio',F(800,fs),C,0)
salvar(im,N,90)
c=im.convert('RGB')
m=Image.new('RGB',(600,600),'white')
for i,b in enumerate([(25,380,145,420),(545,404,665,444),(15,775,135,815)]): m.paste(c.crop(b).resize((600,200)),(0,i*200))
m.save('z.png')
