from playwright.sync_api import sync_playwright
from pathlib import Path
import sys,json,time
out=Path(sys.argv[1])
with sync_playwright() as p:
 b=p.firefox.launch(headless=True); pg=b.new_page(viewport={'width':1440,'height':1000});pg.set_default_timeout(10000)
 def charts():return pg.evaluate("""()=>['chart-budget-communes','chart-budget-fonctions','chart-sunburst','chart-recettes-depenses'].map(id=>{const e=document.getElementById(id);return {id,plot:e.classList.contains('js-plotly-plot'),traces:e.data?e.data.map(v=>v.type):[],svg:!!e.querySelector('svg.main-svg'),visible:!!e.getBoundingClientRect().height}})""")
 for scenario in ['real','missing']:
  try:
   pg.goto('http://127.0.0.1:8783/src/html/budget-cuclm.html'+('?missing=1' if scenario=='missing' else ''),wait_until='load')
   if scenario=='real':
    pg.wait_for_function("typeof Plotly!=='undefined' && document.querySelectorAll('.js-plotly-plot').length===4")
    assert pg.evaluate("Plotly.version==='2.35.3' && L.version==='1.9.4'")
    initial=charts();assert all(x['plot'] and x['svg'] and x['visible'] for x in initial),initial
    pg.locator('#chart-budget-communes').scroll_into_view_if_needed();pg.screenshot(path=str(out/'ff-budget-graphs.png'))
    pg.locator('#type-filter').select_option('recettes');pg.wait_for_timeout(700);filtered=charts();assert all(x['plot'] and x['svg'] for x in filtered),filtered
    pg.locator('#fonction-filter').select_option(index=1);pg.wait_for_timeout(700);combined=charts();assert all(x['plot'] and x['svg'] for x in combined),combined
    pg.locator('#reset-filters').click();pg.wait_for_timeout(700);reset=charts();assert all(x['plot'] and x['svg'] for x in reset),reset
    assert pg.locator('#type-filter').input_value()==pg.locator('#fonction-filter').input_value()=='all'
    markers=pg.locator('.leaflet-overlay-pane svg path,.leaflet-marker-icon').count();assert markers>0,markers
    result=dict(initial=initial,filtered=filtered,combined=combined,reset=reset,markers=markers,versions=pg.evaluate("({plotly:Plotly.version,leaflet:L.version})"))
   else:
    pg.wait_for_function("document.getElementById('chart-budget-communes').textContent.includes('Graphique indisponible')")
    assert pg.evaluate("['chart-budget-communes','chart-budget-fonctions','chart-sunburst','chart-recettes-depenses'].every(id=>document.getElementById(id).textContent.includes('Graphique indisponible'))")
    pg.locator('#chart-budget-communes').scroll_into_view_if_needed();pg.screenshot(path=str(out/'ff-budget-fallback.png'))
    result={'four_fallbacks':True,'leaflet':pg.locator('.leaflet-container').count()}
   print(json.dumps({'scenario':scenario,'passed':True,'result':result}),flush=True)
  except Exception as e: print(json.dumps({'scenario':scenario,'passed':False,'error':str(e)}),flush=True)
 b.close()
