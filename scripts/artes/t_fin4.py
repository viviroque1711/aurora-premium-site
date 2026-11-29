import sys; sys.path.insert(0,'.')
from lib_troca import *
G='sistema-de-agendamento-online-controle-financeiro-aurora-premium'
def fin(nome,titulo,card,receber,box,v):
    im=abrir(G); T=trocador(im)
    rinpaint(im,790,215,130,34,-1.5,thr=60,dil=4); rtext(im,733,226,titulo,F(800,26),(30,25,130),-1.5,sx=0.92)
    rinpaint(im,1353,350,100,18,-3.3,thr=60); rtext(im,1307,354,card,F(500,12),(60,50,150),-3.3)
    rinpaint(im,238,492,62,18,8,thr=60); rtext(im,211,498,receber,F(500,12),(40,40,150),8)
    # notebook: valores (os 4 cards)
    for (x,y,w,h),val in zip([(793.8,345.5,76.5,18.5),(972.8,353.8,67.5,18.2),(1148,361.2,77.2,19.2),(1330.2,370,70.8,18.5)],v[:4]):
        T(x,y,x+w,y+h,val,-3.3,wg=700,fs=17,fit=1.0)
    # celular
    T(206,396,332,430,v[0],5,wg=800,fs=30,fit=1.0,col=(30,20,200))
    T(235,509,302,529,v[4],5,wg=700,fs=15,fit=1.0,col=(30,20,140))
    T(398,493,462,511,v[1],0,wg=700,fs=16,fit=1.0,col=(30,20,140))
    im=recorte(im,box); salvar(im,nome,86); return im
a=fin('sistema-para-barbearia-controle-financeiro-aurora-premium','Financeiro da barbearia','Comissão barbeiros','Cortes',(90,40,1536,1004),['32.640,00','8.910,00','23.730,00','9.790,00','18.420,00'])
b=fin('sistema-para-clinica-veterinaria-controle-financeiro-aurora-premium','Financeiro da clínica','Comissão equipe','Consultas',(0,60,1420,1007),['41.380,00','12.260,00','29.120,00','6.205,00','15.730,00'])
for im,n in [(a,'za.png'),(b,'zb.png')]: im.convert('RGB').resize((1000,int(1000*im.height/im.width))).save(n)
