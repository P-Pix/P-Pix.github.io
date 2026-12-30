"""V16.1 additional PDF destination and compatibility checks, no network."""
from pathlib import Path
from urllib.parse import urlsplit, unquote
import fitz
root=Path(__file__).resolve().parents[1]
local=external=contact=0
for pdf in sorted((root/'assets/pdf').glob('*.pdf')):
    with fitz.open(pdf) as doc:
        for page in doc:
            for link in page.get_links():
                url=urlsplit(link.get('uri',''))
                if url.hostname=='p-pix.github.io':
                    rel=unquote(url.path).lstrip('/')
                    target=root/rel
                    if not rel or rel.endswith('/'): target=target/'index.html'
                    assert target.is_file(), (pdf.name,rel)
                    local+=1
                elif url.scheme in ('mailto','tel'):
                    assert url.path
                    contact+=1
                else:
                    assert url.scheme=='https' and url.hostname, pdf.name
                    external+=1
print(f'PASS PDF link destinations: {local} local, {external} external HTTPS syntax, {contact} contact URI syntax (not contacted)')
for name in ('demos/assets/labs.js','demos/tetris/tetris.js'):
    s=(root/name).read_text()
    assert '.replaceChildren(' not in s and 'Object.hasOwn(' not in s
print('PASS targeted DOM compatibility: no observed unsupported methods in modified scripts')
