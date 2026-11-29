import sys; sys.path.insert(0,'.')
from lib_troca import *
N='sistema-para-clinica-medica-controle-de-estoque-aurora-premium'
im=Image.open(f'/home/claude/aurora-premium-site/public/img/{N}.webp').convert('RGBA'); T=trocador(im)
T(968,553,1010,562,'Cidade',wg=700,fs=10,fit=1.2)
for y,c in zip([585.7,620.3,653.7,688.7,723],['São Paulo/SP','Guarulhos/SP','Osasco/SP','Santo André/SP','Barueri/SP']):
    T(971,y-4.5,1051,y+4.5,c,fs=10,fit=0.95)
im.save(f'final/{N}.webp','WEBP',quality=90,method=6)
im.convert('RGB').crop((850,540,1150,740)).resize((900,600)).save('z.png')
