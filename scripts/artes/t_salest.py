import sys; sys.path.insert(0,'.')
from lib_rt import *
N='sistema-para-salao-de-beleza-controle-de-estoque-aurora-premium'
im=abrir(N); NV=(40,40,160); A=-3
rinpaint(im,1024,365,64,18,A,thr=30,dil=3); rinpaint(im,935,357,74,16,A,thr=30,dil=3); rtext(im,912,362,'Fornecedor',F(700,8),NV,A); rtext(im,1004,370,'Itens',F(700,9),NV,A)
rows=[(395,'Lírio Insumos','18 itens'),(431,'Casa da Tinta','12 itens'),(461,'Fio Nobre','9 itens'),(495,'Unha & Cia','14 itens'),(527,'Bela Dist.','7 itens')]
for y,n,t in rows:
    rinpaint(im,950,y-4,98,30,A,thr=35,dil=3)
    rinpaint(im,1030,y+1,92,20,A,thr=25,dil=4)
    rtext(im,940,y+1,n,F(500,9),NV,A,sx=0.85)
    rtext(im,1002,y+3,t,F(500,9),NV,A)
ver(im,'se',(890,350,1100,550),2); salvar(im,N,86)
