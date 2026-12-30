from pathlib import Path
from lxml import html
from urllib.parse import urlsplit
from collections import Counter
import sys
for root in map(Path,sys.argv[1:]):
 print(root)
 files=[p for p in root.rglob('*') if p.is_file()]
 print('files',len(files),'raw bytes',sum(p.stat().st_size for p in files))
 for rel in ['index.html','en/index.html','src/html/projets.html','src/html/projet-telemetrie.html','demos/index.html','demos/tetris/index.html','demos/neural/index.html']:
  p=root/rel;d=html.parse(str(p));refs=set()
  for e in d.xpath('//link[@rel="stylesheet"]|//script[@src]|//img[@src]|//video[@poster]'):
   v=e.get('href') or e.get('src') or e.get('poster')
   if not urlsplit(v).scheme:refs.add((p.parent/v).resolve())
  print(rel,'HTML + referenced CSS JS image poster bytes',p.stat().st_size+sum(f.stat().st_size for f in refs),'assets',len(refs))
