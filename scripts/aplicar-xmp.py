"""Grava XMP/IPTC em cada imagem de conteúdo e nas variantes (fase F). Rode DEPOIS de optimize-images.mjs.
uso: python3 scripts/aplicar-xmp.py <caminho do exiftool>"""
import json,os,re,sys,subprocess
ET=sys.argv[1]; B=json.load(open('scripts/alts.json'))
TELA=set(json.load(open('scripts/telas-reais.json'))) if os.path.exists('scripts/telas-reais.json') else set()
# fotos de câmera (com ou sem retoque por IA): arquivo -> código IPTC (digitalCapture ou algorithmicallyEnhanced)
FOTO=json.load(open('scripts/fotos-camera.json')) if os.path.exists('scripts/fotos-camera.json') else {}
args=[]
fs=sorted(os.listdir('public/img'))
for f in fs:
    m=re.match(r'^(.*?)(-\d+w)?(\.webp)$',f)
    if not m: continue
    base=m.group(1)+'.webp'
    if base not in B: continue
    dst=FOTO.get(base) or ('screenCapture' if base in TELA else 'compositeWithTrainedAlgorithmicMedia')
    args+=['-all=','-XMP-dc:Creator=Roque Business Evolution',
      '-XMP-dc:Rights=© 2026 Roque Business Evolution Serviços Ltda. Todos os direitos reservados.',
      '-XMP-photoshop:Credit=Aurora Premium','-XMP-dc:Description='+B[base],
      '-XMP-iptcExt:DigitalSourceType=http://cv.iptc.org/newscodes/digitalsourcetype/'+dst,
      '-overwrite_original','public/img/'+f,'-execute']
open('/tmp/xmp-args.txt','w').write('\n'.join(args)+'\n')
r=subprocess.run([ET,'-charset','utf8','-@','/tmp/xmp-args.txt'],capture_output=True,text=True)
print(r.stdout[-300:],r.stderr[-500:])
