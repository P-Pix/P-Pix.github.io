from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlsplit
import os
root=Path(os.environ['PORTFOLIO_ROOT'])
vendors={'/__vendor/plotly.js':('/tmp/v162-plotly-dist.js','text/javascript'),'/__vendor/leaflet.js':('/tmp/v162-get-leaflet-js','text/javascript'),'/__vendor/leaflet.css':('/tmp/v162-get-leaflet-css','text/css')}
class Handler(SimpleHTTPRequestHandler):
 def __init__(self,*a,**kw):super().__init__(*a,directory=root,**kw)
 def do_GET(self):
  path=urlsplit(self.path).path
  if path in vendors:
   if path=='/__vendor/plotly.js' and 'missing=1' in self.headers.get('Referer',''):
    self.send_error(404);return
   f,t=vendors[path];b=Path(f).read_bytes();self.send_response(200);self.send_header('Content-Type',t);self.send_header('Content-Length',str(len(b)));self.end_headers();self.wfile.write(b);return
  if path=='/src/html/budget-cuclm.html':
   b=(root/path.lstrip('/')).read_bytes()
   for orig,repl in [(b'https://cdn.plot.ly/plotly-2.35.3.min.js',b'/__vendor/plotly.js'),(b'https://unpkg.com/leaflet@1.9.4/dist/leaflet.js',b'/__vendor/leaflet.js'),(b'https://unpkg.com/leaflet@1.9.4/dist/leaflet.css',b'/__vendor/leaflet.css')]:b=b.replace(orig,repl)
   if 'missing=1' in self.path:b=b.replace(b'/__vendor/plotly.js',b'/__vendor/missing.js')
   self.send_response(200);self.send_header('Content-Type','text/html; charset=utf-8');self.send_header('Content-Length',str(len(b)))
   # Test-only isolation: block remote tiles and remote connections, not the site CSP candidate.
   self.send_header('Content-Security-Policy',"img-src 'self' data: blob:; connect-src 'self'; font-src 'self' data:")
   self.end_headers();self.wfile.write(b);return
  super().do_GET()
ThreadingHTTPServer(('127.0.0.1',8783),Handler).serve_forever()
