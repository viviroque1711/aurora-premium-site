import sys; sys.path.insert(0,'.')
from lib_rt import *
SRC='sistema-para-clinica-de-estetica-lembrete-whatsapp-aurora-premium'; A=8
def make(nome,estab,servico,crop=None):
    im=abrir(SRC)
    rinpaint(im,415,555,210,34,A,thr=55,dil=4)
    rtext(im,318,567,estab,F(600,23),(255,255,255),A)
    if servico:
        rinpaint(im,562,731,285,30,A,thr=40,dil=4)
        rtext(im,432,750,servico,F(800,25),(222,40,170),A)
        rinpaint(im,520,890,225,32,A,thr=40,dil=3)
        rtext(im,422,900,servico,F(500,20),(60,40,150),A)
    rerase(im,597,990,338,72,A)
    rtext(im,442,1000,f'{estab} – Unidade Centro',F(600,19),(60,40,150),A)
    rtext(im,440,1028,'Centro – São Paulo – SP',F(500,17),(110,100,150),A)
    if crop: im=recorte(im,crop)
    ver(im,nome[:18]); salvar(im,nome,86)
make(SRC,'Estética Pele Viva','Limpeza de Pele',crop=(40,60,1092,1440-30))
make('sistema-para-spa-lembrete-whatsapp-aurora-premium','Spa Água Clara',None)
