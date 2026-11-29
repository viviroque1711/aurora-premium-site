import sys; sys.path.insert(0,'.')
from lib_rt import *
G='sistema-de-agendamento-online-controle-financeiro-aurora-premium'
def fin(nome,titulo,card,receber,box):
    im=abrir(G)
    rinpaint(im,790,215,130,34,-1.5,thr=60,dil=4)
    rtext(im,733,226,titulo,F(800,26),(30,25,130),-1.5,sx=0.92)
    rinpaint(im,1353,350,100,18,-3.3,thr=60)
    rtext(im,1307,354,card,F(500,12),(60,50,150),-3.3)
    rinpaint(im,238,492,62,18,8,thr=60)
    rtext(im,211,498,receber,F(500,12),(40,40,150),8)
    im=recorte(im,box); im.save(f't_{nome}.png'); ver(im,nome); salvar(im,nome,86)
fin('sistema-para-barbearia-controle-financeiro-aurora-premium','Financeiro da barbearia','Comissão barbeiros','Cortes',(90,40,1536,1004))
fin('sistema-para-clinica-veterinaria-controle-financeiro-aurora-premium','Financeiro da clínica','Comissão equipe','Consultas',(0,60,1420,1007))
