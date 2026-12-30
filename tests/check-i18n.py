"""Static checks, no browser. Requires Python and lxml for HTML parsing."""
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit, unquote
from lxml import html
import json, sys

root=Path(__file__).resolve().parents[1]
pages=[p for p in root.rglob('*.html') if p.is_file()]
docs={p:html.parse(str(p)).getroot() for p in pages}
origin='https://p-pix.github.io'
issues=[]
checks=Counter()
def check(ok,p,detail):
    if not ok: issues.append((str(p.relative_to(root)),detail))
def canonical(p):
    rel=p.relative_to(root).as_posix()
    return origin+('/' if rel=='index.html' else '/en/' if rel=='en/index.html' else '/'+rel)
for p,d in docs.items():
    ids=[e.get('id') for e in d.xpath('//*[@id]')]
    duplicates=[v for v,n in Counter(ids).items() if n>1]
    check(not duplicates,p,f'duplicate IDs {duplicates}')
    for e in d.xpath('//*[@href or @src or @poster]'):
        for attr in ('href','src','poster'):
            value=e.get(attr)
            if not value:continue
            u=urlsplit(value)
            if u.scheme or u.netloc:continue
            dest=((root/unquote(u.path).lstrip('/')) if u.path.startswith('/') else (p.parent/unquote(u.path))).resolve() if u.path else p
            if dest.is_dir():dest=dest/'index.html'
            checks['local references']+=1
            if not dest.is_file():
                check(False,p,f'missing {attr} {value}');continue
            if u.fragment and dest in docs:
                checks['fragments']+=1
                check(bool(docs[dest].xpath('//*[@id=$id or @name=$id]',id=unquote(u.fragment))),p,f'missing fragment {value}')
en_pages=sorted(p for p in pages if p.relative_to(root).parts[0]=='en')
for en in en_pages:
    fr=root.joinpath(*en.relative_to(root).parts[1:])
    check(fr in docs,en,'missing French pair')
    if fr not in docs:continue
    for p,other,language in [(fr,en,'fr'),(en,fr,'en')]:
        d=docs[p];checks['paired pages']+=1
        check(d.get('lang')==language,p,'wrong root language')
        check(d.xpath('//link[@rel="canonical"]/@href')==[canonical(p)],p,'wrong canonical')
        check(set(d.xpath('//link[@rel="alternate"]/@href'))=={canonical(p),canonical(other)},p,'wrong alternate')
        check(d.xpath('//link[@rel="alternate" and @hreflang=$lang]/@href',lang=language)==[canonical(p)],p,'wrong hreflang')
        a=d.xpath('//a[@data-language-switch]')
        check(len(a)==1,p,'one native language switch link required')
        if a:
            check((p.parent/urlsplit(a[0].get('href')).path).resolve()==other,p,'wrong switch target')
        check(d.xpath('//span[@class="language-switch"]/span[@aria-current="true"]/@lang')==[language],p,'active language missing')
        check(bool(d.xpath('//title/text()')) and bool(d.xpath('//meta[@name="description"]/@content')),p,'missing metadata')
    check(set(docs[fr].xpath('//*[@id]/@id'))==set(docs[en].xpath('//*[@id]/@id')),en,'anchor parity')
    # Main structure preserved. Video captions added to explain original recording language.
    for tag in ['h1','h2','h3','figure','video','img','canvas','form','button','input','select']:
        count=lambda p:len(docs[p].xpath('//main//'+tag))
        check(count(fr)==count(en),en,f'{tag} count differs {count(fr)} vs {count(en)}')
    for tag,attr in [('input','value'),('select','id'),('button','data-command')]:
        check(docs[fr].xpath(f'//{tag}/@{attr}')==docs[en].xpath(f'//{tag}/@{attr}'),en,f'{tag}/{attr} differ')
print('HTML pages:',len(pages),'pairs:',len(en_pages),dict(checks))
for p,issue in issues: print('FAIL',p,issue)
print('Issues:',len(issues))
# Legacy issues are still surfaced; fail for every issue.
sys.exit(bool(issues))
