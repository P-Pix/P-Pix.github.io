import sys,json,time,os
from pathlib import Path
import importlib.util
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]).resolve()
spec=importlib.util.spec_from_file_location('rr',root/'tests/verify-responsive.py');rr=importlib.util.module_from_spec(spec);spec.loader.exec_module(rr)
def emit(r):
 with (out/'firefox-results.jsonl').open('a') as f:f.write(json.dumps(r,ensure_ascii=False)+'\n')
 print(json.dumps(r,ensure_ascii=False),flush=True)
def record(rows,mode):
 for r in rows:emit(dict(mode=mode,**r))
with sync_playwright() as pw:
 b=pw.firefox.launch(headless=True);emit({'browser':b.version})
 for csp in [True,False]:
  with rr.serve(root,csp) as base:
   ctx=b.new_context(viewport={'width':390,'height':844},has_touch=True)
   page=ctx.new_page();page.set_default_timeout(5000)
   for lang in ['fr','en']:
    rows=[];rr.labs(page,base,lang,rows,False);record(rows,'csp' if csp else 'normal')
    rows=[];rr.nav(page,base,'en/' if lang=='en' else '',rows);record(rows,'csp' if csp else 'normal')
    # real browser input, touch emulation with trusted DOM event
    prefix='en/' if lang=='en' else ''
    try:
     page.goto(base+prefix+'index.html');page.evaluate("window.touches=[];document.addEventListener('touchstart',e=>touches.push(e.isTrusted),true)")
     page.locator('.menu-toggle').tap();assert page.locator('.menu-toggle').get_attribute('aria-expanded')=='true';assert page.evaluate('touches.includes(true)')
     page.locator('[data-language-switch]').tap();emit({'mode':'csp' if csp else 'normal','check':'touch menu '+lang,'passed':True,'trusted_touchstart':True})
    except Exception as e:emit({'mode':'csp' if csp else 'normal','check':'touch menu '+lang,'passed':False,'error':str(e)})
    for demo,selector,read in [('tetris','[data-tetris-action="5"]','#tt-pieces'),('neural','#nn-step','#nn-epoch')]:
     try:
      page.goto(base+prefix+'demos/'+demo+'/index.html');page.locator(selector).first.wait_for();page.wait_for_function("(s)=>!document.querySelector(s).disabled",arg=selector)
      page.evaluate("window.touches=[];document.addEventListener('touchstart',e=>touches.push(e.isTrusted),true)")
      before=page.locator(read).inner_text();page.locator(selector).first.tap();page.wait_for_function("([s,b])=>document.querySelector(s).textContent.trim()!==b",arg=[read,before]);assert page.evaluate('touches.includes(true)')
      emit({'mode':'csp' if csp else 'normal','check':'touch '+demo+' '+lang,'passed':True,'trusted_touchstart':True})
     except Exception as e:emit({'mode':'csp' if csp else 'normal','check':'touch '+demo+' '+lang,'passed':False,'error':str(e)})
   ctx.close()
   if csp:continue
   paths=sorted(p.relative_to(root/'en').as_posix() for p in (root/'en').rglob('*.html'))
   for width in rr.WIDTHS:
    ctx=b.new_context(viewport={'width':width,'height':844 if width<768 else 900});page=ctx.new_page();page.set_default_timeout(5000)
    for prefix in ['','en/']:
     for path in paths:
      rows=[];cap=out/f'ff-{prefix.strip("/") or "fr"}-{width}-{path.replace("/","_")}.png' if width in (390,1440) and path in ('index.html','demos/index.html','src/html/orchestration-ia.html') else None
      rr.inspect(page,base+prefix+path,rows,'layout',cap);record(rows,'normal')
    ctx.close()
 b.close()
