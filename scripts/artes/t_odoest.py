import sys; sys.path.insert(0,'.')
from lib_troca import *
N='sistema-para-clinica-odontologica-controle-de-estoque-aurora-premium'
im=Image.open(f'/home/claude/aurora-premium-site/public/img/{N}.webp').convert('RGBA'); T=trocador(im)
X,Y=640,480
T(X+305,Y+46,X+366,Y+58,'Cidade',wg=600,fs=12,fit=1.3)
rows=[84,124,162,199,237]
nomes=['Dental Alfa','Insumos Leve','Oral Clean','Anest Sul','Implantes Leste']
cid=['São Paulo/SP','Guarulhos/SP','Osasco/SP','Santo André/SP','Barueri/SP']
fones=['(11) 9****-4321','(11) 9****-3210','(11) 9****-5432','(11) 9****-1098','(11) 9****-5678']
xn=[237,237,238,238,238]
for r,n,c,f,x in zip(rows,nomes,cid,fones,xn):
    T(X+x,Y+r-7,X+293,Y+r+6,n,fs=11,fit=1.0)
    T(X+308,Y+r-6,X+397,Y+r+6,c,fs=11,fit=1.0)
    T(X+492,Y+r-6,X+569,Y+r+6,f,fs=11,fit=1.0)
im.save(f'final/{N}.webp','WEBP',quality=90,method=6)
im.convert('RGB').crop((640,480,1312,800)).save('z.png')
