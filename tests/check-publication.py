"""Private dry-run publication inventory. Never deploy/copy; no network.
Verify the proposed allowlist contains all local HTML resource and link targets.
Authorization for each retained item remains an explicit human decision.
"""
from pathlib import Path
from urllib.parse import urlsplit,unquote
from lxml import html
import hashlib,json,sys
root=Path(__file__).resolve().parents[1]
root_files={'.nojekyll','index.html','404.html','robots.txt','sitemap.xml','LICENSE','budget-cuclm-optimized-final.json'}
public_dirs={'en','src','assets','aaaa','demos'}
def eligible(p):
 rel=p.relative_to(root)
 if len(rel.parts)==1:return rel.name in root_files
 if rel.parts[0] not in public_dirs:return False
 if any(x in ('tests','docs','__pycache__') or x.startswith('.') for x in rel.parts):return False
 if rel.suffix.lower() in ('.md','.sh','.cpp','.py','.log','.mjs'):
  return rel.as_posix()=='demos/README.md' # explicitly linked by FR/EN lab
 return True
files={p.relative_to(root).as_posix():p for p in root.rglob('*') if p.is_file() and eligible(p)}
checks=0;bad=[]
for rel,p in sorted(files.items()):
 if p.suffix.lower()!='.html':continue
 d=html.parse(str(p))
 for node in d.xpath('//*[@href or @src or @poster]'):
  for attr in ('href','src','poster'):
   value=node.get(attr)
   if not value:continue
   u=urlsplit(value)
   if u.scheme or u.netloc:continue
   dest=(root/unquote(u.path).lstrip('/') if u.path.startswith('/') else p.parent/unquote(u.path)).resolve() if u.path else p
   if dest.is_dir():dest=dest/'index.html'
   checks+=1
   try:key=dest.relative_to(root).as_posix()
   except ValueError:key='outside'
   if key not in files:bad.append([rel,attr,value])
# Preserve neural notice even though .txt, public data, WASM and PDFs.
assert 'demos/engine/LICENSE-neural-source.txt' in files
assert all(f'demos/engine/{n}.wasm' in files for n in ('labs','tetris','neural'))
assert len([p for p in files if p.startswith('assets/pdf/')])==5
assert not any(p.startswith(('docs/','tests/')) or '/tests/' in p for p in files)
manifest={'public_candidate_files':len(files),'html_pages':sum(x.endswith('.html') for x in files),'local_references':checks,'unresolved':bad,'files':[{'path':n,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()} for n,p in sorted(files.items())]}
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(manifest,indent=2))
print(f'Candidate only: {len(files)} files, {manifest["html_pages"]} HTML, {checks} local references, {len(bad)} unresolved.')
for x in bad:print('UNRESOLVED',x)
sys.exit(bool(bad))
