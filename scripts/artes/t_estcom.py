import sys; sys.path.insert(0,'.')
from lib_troca import *
N='sistema-para-clinica-de-estetica-comissao-aurora-premium'
im=abrir(N); T=trocador(im); P=-1.7
T(1331.7,684.7,1400.3,695,'Ana Souza',P,fit=1.4,fs=11)
T(555.7,738,618.3,746.7,'Ana Souza',0,fit=1.4,fs=10)
T(1329,729.3,1397.3,740,'Carlos Lima',P,fit=1.4,fs=11)
T(555,775,618,783.7,'Carlos Lima',0,fit=1.4,fs=10)
T(1316,605,1377.3,617,'R$ 4.250,00',P,wg=700,fs=13,pad=1)
T(555,751,610,762.3,'R$ 1.450,00',0,wg=700,fs=12)
T(1328.3,743.7,1384.3,756.4,'R$ 1.120,00',P,wg=700,fs=13)
T(554,788,607.7,799.7,'R$ 1.120,00',0,wg=700,fs=12)
T(764.3,793.3,822.4,809,'R$ 4.250',0,wg=700,fs=17)
T(883.3,817.7,944.3,828.7,'Peeling Químico',0,fit=1.15,fs=11)
T(883,842,950.7,852,'Radiofrequência',0,fit=1.15,fs=11)
T(1317.5,589,1371,597.5,'Comissão total',P,wg=600,fs=9,pad=1,fit=1.05)
salvar(im,N,90)
c=im.convert('RGB'); m=Image.new('RGB',(1000,900),'white')
m.paste(c.crop((540,730,700,880)).resize((480,450)),(0,0)); m.paste(c.crop((1300,590,1420,760)).resize((360,510)),(500,0)); m.paste(c.crop((740,780,1000,860)).resize((520,160)),(0,460)); m.save('z.png')
