import sys,re,os,glob
# Нужны модули typst, pypdf, Pillow (pip install --target <папка> …; папку — в PYTHONPATH).
# Запуск: cd book && python3 build/gen.py && python3 build/measure.py ch01 ch02 ch03
import tempfile
T=tempfile.mkdtemp(); os.makedirs(T+'/m')
import typst, pypdf
from PIL import Image
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
for n in sys.argv[1:]:
    typst.compile(n+'.typ',f'{T}/m/q_{n}.pdf')
    for f in glob.glob(f'{T}/m/q_{n}_*.png'): os.remove(f)
    typst.compile(n+'.typ',f'{T}/m/q_{n}_{{n}}.png',format='png',ppi=50)
    fs=sorted(glob.glob(f'{T}/m/q_{n}_*.png'))
    fill=[]
    for f in fs:
        im=Image.open(f).convert('L'); w,h=im.size; px=im.load(); last=0
        for y in range(h-1,-1,-1):
            if min(px[x,y] for x in range(w))<200: last=y;break
        fill.append(round(last/h*100))
    r=pypdf.PdfReader(f'{T}/m/q_{n}.pdf')
    titles=re.findall(r'#sec\("([^"]+)"\)',open(n+'.typ',encoding='utf8').read())
    norm=lambda x: re.sub(r'[\s·]','',x).upper()
    pages=[[norm(l) for l in p.extract_text().split('\n')] for p in r.pages]
    heads=[]; cur=0
    for t in titles:
        nt=norm(t)
        for pg in range(cur,len(pages)):
            if nt in pages[pg]: heads.append((pg,t[:26])); cur=pg; break
        else: heads.append((cur,t[:26]+'?'))
    heads.append((len(fill),'END'))
    print(n,len(fill),'стр.')
    for k,(pg,t) in enumerate(heads[:-1]):
        end=heads[k+1][0]; end=end-1 if heads[k+1][1]!='END' and heads[k+1][0]>pg else end-1 if heads[k+1][1]=='END' else pg
        end=max(end,pg)
        mark='' if 70<=fill[end]<=80 else ('  <<< мало' if fill[end]<70 else '  <<< много')
        print(f'  {t:26s} стр {pg+1}-{end+1}  последняя {fill[end]}%{mark}  все {fill[pg:end+1]}')
