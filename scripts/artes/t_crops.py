import sys; sys.path.insert(0,'.')
from lib_rt import *
def c(src,nome,box):
    im=recorte(abrir(src),box); ver(im,nome[:24]); salvar(im,nome,86)
c('sistema-para-clinica-de-estetica-visao-geral-aurora-premium','sistema-para-spa-relatorios-ia-aurora-premium',(0,150,1060,1119))
c('sistema-para-clinica-de-estetica-controle-financeiro-aurora-premium','sistema-para-spa-controle-financeiro-aurora-premium',(0,60,1420,1007))
c('sistema-para-clinica-de-estetica-varias-unidades-aurora-premium','sistema-para-rede-de-spas-varias-unidades-aurora-premium',(150,180,1312,1199))
