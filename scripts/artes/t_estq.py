import sys; sys.path.insert(0,'.')
from lib_rt import *
SRC='sistema-para-clinica-de-estetica-controle-de-estoque-aurora-premium'; A=-3; NV=(40,40,170)
NOMES=['Lótus Insumos','Casa Aroma','Toalhas Nuvem','Óleos do Vale','Bem-Estar Dist.']
ITENS=['18 itens','12 itens','9 itens','14 itens','7 itens']
def make(nome,crop=None):
    im=abrir(SRC)
    for i in range(5):
        y=480+i*37.4
        rinpaint(im,1175,y,72,30,A,thr=30,dil=3)
        rinpaint(im,1258,y+3,92,18,A,thr=30,dil=3)
    rinpaint(im,1227,450,44,18,A,thr=40)
    rinpaint(im,1125,440,104,26,A,thr=30); rtext(im,1110,447,'Fornecedores',F(700,10),NV,A)
    rtext(im,1212,455,'Itens',F(700,11),NV,A)
    for i,(n,t) in enumerate(zip(NOMES,ITENS)):
        y=486+i*37.4
        rtext(im,1144,y,n,F(500,10),NV,A,sx=0.9)
        rtext(im,1213,y+3,t,F(500,10),NV,A)
    if crop: im=recorte(im,crop)
    ver(im,nome[:22]); salvar(im,nome,86); return im
make('sistema-para-spa-controle-de-estoque-aurora-premium')
make(SRC,crop=(0,30,1480,1010))
