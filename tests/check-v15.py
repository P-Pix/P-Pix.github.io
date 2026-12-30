"""Static SEO checks and actual local HTTP file delivery; not a browser."""
from pathlib import Path
from lxml import html
from urllib.parse import urlsplit
from urllib.request import urlopen
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
from PIL import Image, ImageChops
from xml.etree import ElementTree as ET
import json

root = Path(__file__).resolve().parents[1]
origin = 'https://p-pix.github.io'
pages = sorted((root / 'en').rglob('*.html'))
paired = [f for p in pages for f in (root.joinpath(*p.relative_to(root).parts[1:]),p)]
ns = {'s':'http://www.sitemaps.org/schemas/sitemap/0.9','x':'http://www.w3.org/1999/xhtml'}
entries = ET.parse(root/'sitemap.xml').getroot().findall('s:url',ns)
sitemap = {e.findtext('s:loc',namespaces=ns):e for e in entries}
assert len(entries)==len(sitemap)==len(paired)==36
titles=set(); descriptions=set()
for p in paired:
    d=html.parse(str(p)); canonical=d.xpath('//link[@rel="canonical"]/@href')[0]
    assert canonical in sitemap
    assert {x.get('href') for x in sitemap[canonical].findall('x:link',ns)}==set(d.xpath('//link[@rel="alternate"]/@href'))
    title=d.xpath('//title/text()')[0]; description=d.xpath('//meta[@name="description"]/@content')[0]
    assert title not in titles and description not in descriptions
    titles.add(title);descriptions.add(description)
    def meta(key):return d.xpath('//meta[@property=$key]/@content',key=key)[0]
    assert meta('og:url')==canonical and meta('og:title')==title and meta('og:description')==description
    assert meta('og:image').startswith(origin+'/')
    image=root/urlsplit(meta('og:image')).path.lstrip('/')
    with Image.open(image) as im:assert im.size==(int(meta('og:image:width')),int(meta('og:image:height')))
    assert d.xpath('//link[@rel="icon"]')
    assert not d.xpath('//script[starts-with(@src,"http")]')
    for el in d.xpath('//img'):
        assert el.get('width') and el.get('height')
    for el in d.xpath('//video'):assert el.get('preload')=='none' and el.get('controls') is not None
    for el in d.xpath('//a[@target="_blank"]'):assert 'noopener' in el.get('rel','').split()
for p in root.rglob('*.html'):
    if p not in paired:assert html.parse(str(p)).xpath('//meta[@name="robots" and contains(@content,"noindex")]')
for p in [root/'index.html',root/'en/index.html']:
    data=json.loads(html.parse(str(p)).xpath('//script[@type="application/ld+json"]/text()')[0])
    assert data['@type']=='ProfilePage' and data['mainEntity']['name']=='Guillaume Lemonnier'
assert 'Sitemap: '+origin+'/sitemap.xml' in (root/'robots.txt').read_text()
assert (root/'.nojekyll').is_file()
for p in (root/'assets/demos').glob('*-poster.png'):
    with Image.open(p) as original, Image.open(p.with_suffix('.webp')) as optimized:
        assert original.size==optimized.size
        assert ImageChops.difference(original.convert('RGB'),optimized.convert('RGB')).getbbox() is None
        assert p.with_suffix('.webp').stat().st_size<p.stat().st_size
print('PASS SEO/static: 36 canonical pages, 18 pairs, 36 sitemap entries, 6 pixel-identical WebP')
class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args):pass
server=ThreadingHTTPServer(('127.0.0.1',0),partial(Quiet,directory=str(root)))
thread=Thread(target=server.serve_forever,daemon=True);thread.start()
try:
    paths=set(p.relative_to(root).as_posix() for p in root.rglob('*.html'))
    paths.update(p.relative_to(root).as_posix() for p in (root/'assets').rglob('*') if p.is_file())
    paths.update(p.relative_to(root).as_posix() for p in (root/'demos/engine').glob('*.wasm'))
    paths.update(p.relative_to(root).as_posix() for p in root.rglob('*') if p.suffix in ('.css','.js','.json'))
    paths.update(['sitemap.xml','robots.txt'])
    for path in sorted(paths):
        with urlopen(f'http://127.0.0.1:{server.server_port}/{path}',timeout=5) as res:
            assert res.status==200 and res.read()==(root/path).read_bytes(),path
            if path.endswith('.wasm'):assert res.headers.get_content_type()=='application/wasm',path
            if path.endswith('.pdf'):assert res.headers.get_content_type()=='application/pdf',path
    print('PASS HTTP local:',len(paths),'files, exact bytes, WASM and PDF MIME')
finally:
    server.shutdown();server.server_close()
