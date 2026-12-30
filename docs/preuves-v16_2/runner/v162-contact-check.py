import importlib.util,sys,json
from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(sys.argv[1]).resolve();out=Path(sys.argv[2]).resolve()
spec=importlib.util.spec_from_file_location('rr',root/'tests/verify-responsive.py');rr=importlib.util.module_from_spec(spec);spec.loader.exec_module(rr)
with sync_playwright() as pw:
 b=pw.firefox.launch(headless=True)
 with rr.serve(root) as base:
  for prefix in ['','en/']:
   for width in [390,1440]:
    page=b.new_page(viewport={'width':width,'height':844})
    path=prefix+'src/html/contact.html';page.goto(base+path)
    if width==390: page.locator('.menu-toggle').click()
    nav=page.locator('.nav-cta[aria-current=page]');nav.wait_for()
    vals=nav.evaluate("(e)=>({fg:getComputedStyle(e).color,bg:getComputedStyle(e).backgroundColor,indicator:getComputedStyle(e,'::after').backgroundColor})")
    page.screenshot(path=str(out/f'contact-nav-{prefix.strip("/") or "fr"}-{width}.png'))
    page.add_script_tag(path='/tmp/v162-axe.js');v=page.evaluate("async()=>{const r=await axe.run(document,{runOnly:{type:'tag',values:['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});return r.violations.map(v=>({id:v.id,nodes:v.nodes.map(n=>n.target)}))}")
    print(json.dumps({'path':path,'width':width,'passed':vals['fg']=='rgb(255, 255, 255)' and vals['indicator']=='rgb(255, 255, 255)' and not v,'style':vals,'violations':v}),flush=True)
    page.close()
 b.close()
