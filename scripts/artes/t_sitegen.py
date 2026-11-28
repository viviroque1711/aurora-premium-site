import sys; sys.path.insert(0,'.')
from lib_rt import *
N='sistema-de-agendamento-online-site-com-agendamento-aurora-premium'
im=abrir(N)
lap=Image.open('html/gen-lap.png'); ph=Image.open('html/gen-ph.png')
warp(im,lap,[(272,127),(1235,152),(1115,817),(215,767)],radius=34)
# o celular fica na frente do notebook: recoloca a moldura do celular do original por cima? -> encaixa a tela do celular por último
orig=abrir(N)
# máscara do corpo do celular (moldura) para repor por cima do notebook
m=Image.new('L',im.size,0); ImageDraw.Draw(m).polygon([(1222,244),(1520,262),(1532,300),(1455,1000),(1415,1012),(1100,975),(1102,930),(1145,620),(1196,262),(1206,250)],fill=255)
from PIL import ImageFilter
im.paste(orig,(0,0),Image.fromarray(np.minimum(np.array(m.filter(ImageFilter.GaussianBlur(1))),np.array(orig.split()[3]))))
warp(im,ph,[(1208,258),(1500,280),(1430,978),(1122,948)],radius=80)
im.save('t_sitegen.png'); ver(im,'sitegen')
salvar(im,N,86)
