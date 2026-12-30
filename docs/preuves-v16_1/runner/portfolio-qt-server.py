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
    with (out/'qt-results.jsonl').open('a') as f:f.write(json.dumps(data,ensure_ascii=False)+'\n')
   except Exception as e: print(e,flush=True)
   self.send_response(204);self.end_headers();return
  super().do_GET()
 def log_message(self,*a):pass
ThreadingHTTPServer(('127.0.0.1',8768),H).serve_forever()
