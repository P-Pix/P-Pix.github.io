import sys,json,hashlib
from pathlib import Path
import importlib.util
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]).resolve();axe=Path('/tmp/v162-axe.js')
spec=importlib.util.spec_from_file_location('rr',root/'tests/verify-responsive.py');rr=importlib.util.module_from_spec(spec);spec.loader.exec_module(rr)
print(json.dumps({'sha256':hashlib.sha256(axe.read_bytes()).hexdigest()}),flush=True)
with sync_playwright() as pw:
 b=pw.firefox.launch(headless=True)
 with rr.serve(root) as base:
  page=b.new_page(viewport={'width':1440,'height':900})
  page.set_default_timeout(10000)
  paths=sorted(p.relative_to(root/'en').as_posix() for p in (root/'en').rglob('*.html'))+['demos/index.html?demo='+demo for demo in rr.DEMOS[1:]]
  for prefix in ['','en/']:
   for path in paths:
    try:
     page.goto(base+prefix+path,wait_until='load')
     if 'demos/index.html' in path and 'scangui' not in path:page.locator('#engine-led.is-ready').wait_for()
     page.add_script_tag(path=str(axe))
     r=page.evaluate("""async()=>{const r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});return {version:axe.version,passes:r.passes.length,incomplete:r.incomplete.map(x=>({id:x.id,nodes:x.nodes.length})),violations:r.violations.map(x=>({id:x.id,impact:x.impact,nodes:x.nodes.map(n=>({target:n.target,summary:n.failureSummary}))}))}}""")
     print(json.dumps({'path':prefix+path,**r},ensure_ascii=False),flush=True)
    except Exception as e:print(json.dumps({'path':prefix+path,'error':str(e)}),flush=True)
 b.close()
