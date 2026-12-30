from pathlib import Path
from lxml import html
from urllib.parse import urlsplit
from concurrent.futures import ThreadPoolExecutor
import subprocess,json
root=Path('v16_2')
urls=set()
for p in (root/'en').rglob('*.html'):
 for a in html.parse(str(p)).xpath('//a/@href'):
  if a.startswith('https://'):urls.add(a)
urls.update(['https://cdn.plot.ly/plotly-2.35.3.min.js','https://unpkg.com/leaflet@1.9.4/dist/leaflet.js','https://unpkg.com/leaflet@1.9.4/dist/leaflet.css'])
def check(url):
 p=subprocess.run(['curl','-sS','-L','-I','--connect-timeout','4','--max-time','8','-o','/dev/null','-w','%{http_code} %{url_effective}',url],capture_output=True,text=True)
 return {'url':url,'exit':p.returncode,'response':p.stdout.strip(),'error':p.stderr.strip()}
with ThreadPoolExecutor(max_workers=4) as e:
 for r in e.map(check,sorted(urls)):print(json.dumps(r),flush=True)
