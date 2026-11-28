import sys; sys.path.insert(0,'.')
from lib_rt import *
N='sistema-para-salao-de-beleza-relatorios-ia-aurora-premium'
im=abrir(N)
NAV=(38,40,125); A=-2
for (x0,x1,yb,txt) in [(290,348,495,'Dashboard'),(288,336,605,'Financeiro'),(287,330,633,'Equipe'),(284,333,728,'Relatórios')]:
    rinpaint(im,(x0+x1)/2,yb-5,x1-x0+6,17,A,thr=70)
    rtext(im,x0+2,yb-1,txt,F(500,11),NAV,A)
# item selecionado (pílula roxa)
rinpaint(im,320,662,74,16,A,thr=90,dil=3)
rtext(im,286,667,'Inteligência IA',F(600,10),(255,255,255),A)
# marca do sistema
rinpaint(im,372,447,112,36,A,thr=70)
rtext(im,320,450,'Aurora',F(800,15),(40,40,140),A)
rtext(im,321,464,'Premium',F(500,9),(80,80,160),A)
im.save('t_ia.png'); ver(im,'ia',(250,420,440,780),3)
salvar(im,N,86)
