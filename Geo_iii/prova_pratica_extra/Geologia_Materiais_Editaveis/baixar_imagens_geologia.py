# -*- coding: utf-8 -*-
"""Baixa a galeria sedimentar do IGc-USP, com origem, legenda e créditos.

Windows / PowerShell; Python 3.10+; somente biblioteca padrão.
Sem comando de inicialização Linux. Exemplos:
  python baixar_imagens_geologia.py
  python baixar_imagens_geologia.py --listar
  python baixar_imagens_geologia.py --temas "arenito,calcário,coquina"
  python baixar_imagens_geologia.py --destino "D:\\Geologia\\fotos_usp"

O script consulta uma galeria conhecida; não usa Google nem inventa URLs.
Reexecuções preservam downloads idênticos. Não ignora erros TLS ou bloqueios.
"""
from __future__ import annotations
import argparse, csv, hashlib, html, json, re, sys, time, unicodedata
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, urlunsplit, quote, unquote
from urllib.request import Request, urlopen

PAGE = 'https://didatico.igc.usp.br/rochas/sedimentares/'
RIGHTS = 'https://didatico.igc.usp.br/direitos-autorais/'
CREDIT = ('Seção de Materiais Didáticos do IGc-USP. Fotos de rochas: '
          'Larissa Garbelini e Philippe Luiz Lima Moreira Pinto.')
TERMS = 'Uso didático não comercial, com créditos à Seção e aos autores; ver página de direitos.'
HEADERS = {'User-Agent': 'GeologiaStudyDownloader/1.0 (educational; public gallery)',
           'Accept': 'text/html,image/*;q=0.9,*/*;q=0.5'}

def ascii_key(s):
    return ''.join(c for c in unicodedata.normalize('NFKD',s) if not unicodedata.combining(c)).lower()

def safe_url(u):
    p=urlsplit(u)
    if p.scheme!='https' or p.hostname!='didatico.igc.usp.br':
        raise ValueError('URL fora da fonte HTTPS autorizada: '+u)
    return urlunsplit((p.scheme,p.netloc,quote(unquote(p.path),safe='/~:@!$&\'()*+,;=-._'),p.query,''))

def fetch(u, is_image=False):
    last=None
    for attempt in range(3):
        try:
            with urlopen(Request(safe_url(u),headers=HEADERS),timeout=25) as response:
                safe_url(response.geturl())
                mime=response.headers.get_content_type()
                if is_image and not mime.startswith('image/'):
                    raise ValueError('A resposta não é imagem: '+mime)
                data=response.read(25*1024*1024+1)
                if len(data)>25*1024*1024:raise ValueError('Arquivo excede 25 MiB')
                return data,mime
        except Exception as error:
            last=error
            if attempt<2:time.sleep(.5*(attempt+1))
    raise RuntimeError(str(last))

class GalleryParser(HTMLParser):
    """Lê figuras e legendas WordPress; usa o link integral da foto quando existe."""
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.items=[];self.figures=[];self.caption=False
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if tag=='figure':
            self.figures.append({'url_imagem':'','miniatura':'','legenda':''})
        if not self.figures:return
        figure=self.figures[-1]
        if tag=='a' and '/wp-content/uploads/' in d.get('href',''):
            figure['url_imagem']=urljoin(PAGE,d['href'])
        if tag=='img' and '/wp-content/uploads/' in d.get('src',''):
            figure['miniatura']=urljoin(PAGE,d['src'])
            figure['alt']=d.get('alt','')
        if tag=='figcaption':self.caption=True
    def handle_data(self,data):
        if self.figures and self.caption:self.figures[-1]['legenda']+=data
    def handle_endtag(self,tag):
        if tag=='figcaption':self.caption=False
        if tag=='figure' and self.figures:
            row=self.figures.pop()
            row['url_imagem']=row['url_imagem'] or row['miniatura']
            row['legenda']=' '.join(row['legenda'].split()) or row.get('alt','')
            if row['url_imagem']:
                row['pagina_fonte']=PAGE;row['credito']=CREDIT
                row['direitos_url']=RIGHTS;row['condicoes']=TERMS
                self.items.append(row)

def parse_gallery(markup):
    p=GalleryParser();p.feed(markup)
    rows=[];seen=set()
    for row in p.items:
        if row['url_imagem'] in seen:continue
        seen.add(row['url_imagem']);rows.append(row)
    for i,row in enumerate(rows,1):
        slug=re.sub('[^a-z0-9]+','_',ascii_key(row['legenda'])).strip('_')
        ext=Path(urlsplit(row['url_imagem']).path).suffix.lower()
        if ext not in ('.jpg','.jpeg','.png','.webp','.gif'):ext='.jpg'
        row['arquivo']=f'usp_{i:02d}_{slug}{ext}'
        row['indice']=i
    return rows

def download_one(row,root):
    row=dict(row);dest=root/row['arquivo'];row['consultado_em']=datetime.now(timezone.utc).isoformat()
    try:
        if dest.is_file() and dest.stat().st_size>0:
            data=dest.read_bytes();row['status']='existente'
        else:
            data,mime=fetch(row['url_imagem'],is_image=True)
            row['mime_type']=mime
            if not data:raise ValueError('Imagem vazia')
            part=dest.with_suffix(dest.suffix+'.part');part.write_bytes(data);part.replace(dest)
            row['status']='baixado'
        row['bytes']=len(data);row['sha256']=hashlib.sha256(data).hexdigest()
    except Exception as error:
        row['status']='erro';row['erro']=str(error)
    return row

def write_reports(rows,root):
    (root/'catalogo_imagens.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding='utf-8')
    fields=['indice','legenda','arquivo','status','url_imagem','pagina_fonte','credito','direitos_url','sha256','erro']
    with (root/'catalogo_imagens.csv').open('w',encoding='utf-8-sig',newline='') as out:
        writer=csv.DictWriter(out,fieldnames=fields,extrasaction='ignore');writer.writeheader();writer.writerows(rows)
    cards=[]
    for r in rows:
        pic=f'<img loading="lazy" src="{html.escape(r["arquivo"],quote=True)}" alt="{html.escape(r["legenda"],quote=True)}">' if r['status']!='erro' else '<p>Download indisponível; consulte a fonte.</p>'
        cards.append(f'<article>{pic}<h2>{html.escape(r["legenda"])}</h2><p>{html.escape(CREDIT)}</p><a href="{html.escape(r["url_imagem"],quote=True)}">Imagem original</a> · <a href="{PAGE}">Página de origem</a></article>')
    markup='<!doctype html><html lang="pt-BR"><meta charset="utf-8"><title>Catálogo IGc-USP</title><style>body{font:16px Arial;margin:2rem;background:#f3f5f4}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(320px,1fr));gap:20px}article{background:white;padding:16px}img{width:100%;height:260px;object-fit:contain}h2{font-size:20px}p{font-size:13px}</style><h1>Rochas sedimentares - IGc-USP</h1><p>'+html.escape(TERMS)+' <a href="'+RIGHTS+'">Condições de uso</a>.</p><main>'+''.join(cards)+'</main></html>'
    (root/'catalogo_visual.html').write_text(markup,encoding='utf-8')

def main(argv=None):
    ap=argparse.ArgumentParser(description=__doc__,formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--destino',type=Path,default=Path(__file__).resolve().parent/'fotos_usp')
    ap.add_argument('--temas',default='folhelho,argilito,siltito,ritmito,arenito,grauvaque,conglomerado,calcario,dolomito,coquina')
    ap.add_argument('--listar',action='store_true',help='Mostra as legendas sem baixar fotos')
    ap.add_argument('--html-local',type=Path,help='Usa uma cópia HTML previamente obtida da mesma galeria')
    args=ap.parse_args(argv)
    try:
        markup=args.html_local.read_text(encoding='utf-8') if args.html_local else fetch(PAGE)[0].decode('utf-8')
        rows=parse_gallery(markup)
        if not rows:raise ValueError('Nenhuma foto encontrada. A estrutura da página pode ter mudado; consulte a fonte.')
        terms=[ascii_key(v.strip()) for v in args.temas.split(',') if v.strip()]
        rows=[r for r in rows if not terms or any(t in ascii_key(r['legenda']) for t in terms)]
        if not rows:raise ValueError('Nenhuma legenda corresponde aos temas solicitados.')
        if args.listar:
            for r in rows:print(f'{r["indice"]:02d}: {r["legenda"]}\n  {r["url_imagem"]}')
            return 0
        args.destino.mkdir(parents=True,exist_ok=True)
        with ThreadPoolExecutor(max_workers=3) as pool:
            results=list(pool.map(lambda r:download_one(r,args.destino),rows))
        write_reports(results,args.destino)
        for r in results:print(f'{r["status"]}: {r["legenda"]}'+(' - '+r['erro'] if r.get('erro') else ''))
        failed=sum(r['status']=='erro' for r in results)
        print(f'\n{len(results)-failed}/{len(results)} imagens disponíveis. Catálogo: {args.destino.resolve()/"catalogo_visual.html"}')
        return 1 if failed else 0
    except Exception as error:
        print('Não foi possível consultar a galeria:',error,file=sys.stderr);return 2

if __name__=='__main__':raise SystemExit(main())
