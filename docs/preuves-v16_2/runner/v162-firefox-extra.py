import sys,json
from pathlib import Path
import importlib.util
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]).resolve()
spec=importlib.util.spec_from_file_location('rr',root/'tests/verify-responsive.py');rr=importlib.util.module_from_spec(spec);spec.loader.exec_module(rr)
def emit(r):print(json.dumps(r,ensure_ascii=False),flush=True)
with sync_playwright() as pw:
 b=pw.firefox.launch(headless=True)
 for csp in [False,True]:
  with rr.serve(root,csp) as base:
   c=b.new_context(viewport={'width':390,'height':844},has_touch=True); p=c.new_page();p.set_default_timeout(4000)
   for prefix in ['','en/']:
    try:
     p.goto(base+prefix+'index.html');p.evaluate("window.keys=[];document.addEventListener('keydown',e=>keys.push({key:e.key,trusted:e.isTrusted}),true)")
     p.keyboard.press('Tab');assert p.locator('.skip-link').evaluate('(e)=>document.activeElement===e')
     p.keyboard.press('Enter');assert p.evaluate("document.activeElement.id==='contenu'")
     p.goto(base+prefix+'index.html');p.evaluate("window.keys=[];document.addEventListener('keydown',e=>keys.push({key:e.key,trusted:e.isTrusted}),true)")
     for i in range(20):
      if p.locator('.menu-toggle').evaluate('(e)=>document.activeElement===e'):break
      p.keyboard.press('Tab')
     assert p.locator('.menu-toggle').evaluate('(e)=>document.activeElement===e')
     p.keyboard.press('Enter');assert p.locator('.menu-toggle').get_attribute('aria-expanded')=='true'
     for i in range(20):
      if p.locator('[data-language-switch]').evaluate('(e)=>document.activeElement===e'):break
      p.keyboard.press('Tab')
     assert p.locator('[data-language-switch]').evaluate('(e)=>document.activeElement===e')
     p.keyboard.press('Escape');assert p.locator('.menu-toggle').evaluate('(e)=>document.activeElement===e')
     assert p.evaluate("keys.every(x=>x.trusted) && keys.length>4")
     emit(dict(check='trusted keyboard '+prefix,csp=csp,passed=True))
    except Exception as e:emit(dict(check='trusted keyboard '+prefix,csp=csp,passed=False,error=str(e)))
    try:
     p.goto(base+prefix+'src/html/contact.html');p.locator('.copy-email').click()
     p.wait_for_timeout(300)
     messages=p.locator('[role=status]').all_text_contents()
     emit(dict(check='clipboard feedback '+prefix,csp=csp,passed=any('Copié' in m or 'Copied' in m or 'indisponible' in m or 'unavailable' in m for m in messages),status=messages))
    except Exception as e:emit(dict(check='clipboard feedback '+prefix,csp=csp,passed=False,error=str(e)))
   for name in ['cv-cpp-linux.pdf','cv-fullstack.pdf','cv-cpp-linux-en.pdf','cv-fullstack-en.pdf']:
    response=c.request.get(base+'assets/pdf/'+name);emit(dict(check='PDF HTTP '+name,csp=csp,passed=response.ok and response.body().startswith(b'%PDF-')))
   c.close()
   if not csp:
    # Post-correction snapshots in current Firefox; layout on representative pages both languages.
    for width,height in [(390,844),(844,390),(1440,900)]:
     c=b.new_context(viewport={'width':width,'height':height});p=c.new_page()
     for prefix in ['','en/']:
      for path in ['index.html','src/html/contact.html','demos/index.html','demos/tetris/index.html','demos/neural/index.html']:
       rows=[];cap=out/f'post-{prefix.strip("/") or "fr"}-{width}-{path.replace("/","_")}.png' if path in ['src/html/contact.html','demos/index.html'] and width in [390,1440] else None
       rr.inspect(p,base+prefix+path,rows,'post-correction',cap)
       for r in rows:emit(r)
     c.close()
 b.close()
