"""V16 structural conservation, PDF extraction and external resource scheme.
Pass V15 ZIP as argument. No outbound traffic or browser."""
from pathlib import Path
from zipfile import ZipFile
from lxml import html
import fitz
import sys
import re
root=Path(__file__).resolve().parents[1]
with ZipFile(sys.argv[1]) as z:
    assert z.testzip() is None
    original=[n for n in z.namelist() if not n.endswith('/')]
    assert all((root/n).is_file() for n in original)
    protected=[n for n in original if n.startswith(('assets/','demos/engine/','en/')) or n.endswith('.css')]
    # V16.1: allow only the observed Chromium 83 shell-centering fallback.
    # All other protected bytes must match the source, including every engine and CV.
    identical=0
    for n in protected:
        before=z.read(n); after=(root/n).read_bytes()
        if before==after:
            identical+=1
            continue
        assert n=='src/css/style.css', n
        old=b'width: min(calc(100% - 64px), var(--shell)); margin-inline: auto;'
        new=b'width: min(calc(100% - 64px), var(--shell)); margin-left: auto; margin-right: auto; margin-inline: auto;'
        assert before.count(old)==1 and after==before.replace(old,new), n
    print(f'PASS conservation: {len(original)} initial files, {identical}/{len(protected)} protected files identical; only precise shell fallback allowed')
pairs=sorted((root/'en').rglob('*.html'))
assert len(pairs)==18
for p in pairs:
    fr=root.joinpath(*p.relative_to(root).parts[1:])
    for path in (fr,p):
        d=html.parse(str(path))
        assert d.xpath('//main//h1')
        assert len(' '.join(d.xpath('//main//text()')).split())>50
for p in root.rglob('*.html'):
    d=html.parse(str(p))
    for node in d.xpath('//script[@src]|//img[@src]|//iframe[@src]|//link[@href]'):
        u=node.get('src') or node.get('href')
        assert not u.startswith(('http://','//')), (p,u)
    for a in d.xpath('//a[@target="_blank"]'):
        assert 'noopener' in a.get('rel','').split(),p
for lang in ('fr','en'):
    page=root/('index.html' if lang=='fr' else 'en/index.html')
    links=html.parse(str(page)).xpath('//main//a/@href')
    for target in ('cpp-linux','fullstack'):
        expected=f'cv-{target}'+('-en' if lang=='en' else '')+'.pdf'
        assert any(l.endswith('/'+expected) for l in links)
    assert any('github.com/P-Pix' in l for l in links)
    assert any('linkedin.com/' in l for l in links)
for p in sorted((root/'assets/pdf').glob('*.pdf')):
    with fitz.open(p) as d:
        assert not d.is_encrypted
        n=sum(len(page.get_text()) for page in d)
        assert n>1000
        print(f'PASS PDF {p.name}: {len(d)} p., {n} chars, {sum(len(page.get_links()) for page in d)} link annotations')
patterns=[re.compile(r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----'),re.compile(r'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b'),re.compile(r'\b(?:ghp_|github_pat_)[A-Za-z0-9_]{30,}\b'),re.compile(r'\bsk-(?:proj-)?[A-Za-z0-9_-]{30,}\b')]
count=0
for p in root.rglob('*'):
    if not p.is_file() or p.suffix not in ('.html','.js','.css','.json','.cpp','.sh','.mjs'):continue
    if 'tests' in p.parts:continue
    s=p.read_text(errors='replace'); count+=1
    assert not any(rx.search(s) for rx in patterns),p.relative_to(root)
print(f'PASS principal page/HTTPS/link structure and 4 secret signature patterns over {count} source files')
