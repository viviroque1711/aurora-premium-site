"""Aplica os ALTs de scripts/alts.json (fase D). Páginas gerais usam scripts/alts-gerais.json quando houver."""
import json,re,os,html
B=json.load(open('scripts/alts.json')); G=json.load(open('scripts/alts-gerais.json'))
SEG=re.compile(r'salao-de-beleza|saloes-de-beleza|barbearia|clinica-de-estetica|odontologic|consultorio-medico|clinicas?-medicas?|esmalteria|designer-de-sobrancelhas|(^|-)spas?($|-)|veterinari|pet-shop')
bad=[(k,len(v)) for k,v in {**B,**G}.items() if not 90<=len(v)<=150]
assert not bad, bad
assert len(set(B.values())|set(G.values()))==len(B)+len(G), 'ALT repetido'
n=0
for d in os.listdir('src/content-pages'):
    f=f'src/content-pages/{d}/body.html'
    if not os.path.exists(f): continue
    s=open(f).read(); geral=not SEG.search(d)
    def rep(m):
        global n
        t=m.group(0); src=re.search(r'\ssrc="/img/([^"]+)"',t)
        if not src: return t
        k=src.group(1); a=(G.get(k) if geral else None) or B.get(k)
        if not a: return t
        n+=1; return re.sub(r'\salt="[^"]*"',' alt="'+html.escape(a,quote=True)+'"',t)
    s2=re.sub(r'<img\b[^>]*>',rep,s)
    if s2!=s: open(f,'w').write(s2)
print('alts aplicados',n)
