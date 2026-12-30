from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from urllib.parse import urlsplit,parse_qs
from pathlib import Path
import os,json
root=os.environ['PORTFOLIO_ROOT']; out=Path(os.environ['PORTFOLIO_EVIDENCE'])
class H(SimpleHTTPRequestHandler):
 def __init__(self,*a,**kw):super().__init__(*a,directory=root,**kw)
 def do_GET(self):
  if self.path.startswith('/__result?'):
   try:
    data=json.loads(parse_qs(urlsplit(self.path).query)['data'][0])
    with (out/'qt-functional.jsonl').open('a') as f:f.write(json.dumps(data,ensure_ascii=False)+'\n')
   except Exception as e: print(e,flush=True)
   self.send_response(204);self.end_headers();return
  super().do_GET()
 def end_headers(self):
  if '__csp=1' in self.path: self.send_header('Content-Security-Policy', "default-src 'self'; script-src 'self' 'wasm-unsafe-eval'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; media-src 'self'; connect-src 'self'; font-src 'self'; object-src 'none'; base-uri 'self'; form-action 'self'")
  super().end_headers()
 def log_message(self,*a):pass
ThreadingHTTPServer(('127.0.0.1',8769),H).serve_forever()
