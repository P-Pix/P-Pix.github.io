import slicer,qt,json,os
from pathlib import Path
out=Path(os.environ['PORTFOLIO_EVIDENCE'])
w=slicer.qSlicerWebWidget();w.resize(390,844);w.show()
tasks=[]
for lang in ('fr','en'):
 prefix='en/' if lang=='en' else ''
 for d in ('telemetry','mission','binary','bus','embedded','scangui','tetris','neural'):
  path=prefix+('demos/'+d+'/index.html' if d in ('neural','tetris') else 'demos/index.html?demo='+d)
  tasks.append((lang,d,path))
 for d in ('telemetry','tetris','neural'):
  path=prefix+('demos/'+d+'/index.html?__csp=1' if d!='telemetry' else 'demos/index.html?demo=telemetry&__csp=1')
  tasks.append((lang,'csp-'+d,path))
 tasks.append((lang,'navigation',prefix+'demos/index.html?demo=bus#lab-content'))
 tasks.append((lang,'contrast',prefix+'index.html'))
i=-1
def nxt():
 global i
 i+=1
 if i==len(tasks): slicer.util.exit();return
 w.setUrl('http://127.0.0.1:8769/'+tasks[i][2])
def loaded(ok):
 qt.QTimer.singleShot(900,lambda:inspect(ok))
def inspect(ok):
 lang,kind,path=tasks[i]
 tests={
 'telemetry':"var before=t('stgs-result');c('stgs-corrupt');a(t('stgs-result')!==before,'corrupt');c('stgs-restore');a(t('stgs-result')===before,'restore');",
 'mission':"var el=g('mcps-input');el.value='CONNECT';el.form.dispatchEvent(new Event('submit',{bubbles:true,cancelable:true}));a(t('mcps-lines').includes('CONNECT'),'CONNECT');c('mcps-clear');a(g('mcps-lines').children.length===0,'clear');",
 'binary':"var before=t('queue-fill');c('queue-produce');a(t('queue-fill')!==before,'produce');c('queue-consume');",
 'bus':"var before=t('bus-result');c('bus-corrupt');a(t('bus-result')!==before,'corrupt');",
 'embedded':"var before=t('edds-result');c('edds-corrupt');a(t('edds-result')!==before,'corrupt');",
 'scangui':"var e=g('scan-query');e.value='qqqq_nonexistent_zzzz';e.dispatchEvent(new Event('input',{bubbles:true}));a(t('scan-counter').includes('0'),'search');",
 'tetris':"a(!g('tt-reset').disabled,'ready');var n=Number(t('tt-pieces'));var board=g('tt-board');board.focus();board.dispatchEvent(new KeyboardEvent('keydown',{code:'Space',bubbles:true,cancelable:true}));a(Number(t('tt-pieces'))>n,'keyboard event');c('tt-pause');a(['Reprendre','Resume'].includes(t('tt-pause')),'pause');",
 'neural':"a(!g('nn-step').disabled,'ready');c('nn-step');a(Number(t('nn-epoch'))===10,'step');c('nn-add');var r=g('nn-canvas').getBoundingClientRect();a(Math.abs(r.width-r.height)<2,'square');",
 'csp-telemetry':"a(g('engine-led').classList.contains('is-ready'),'WASM ready with CSP');",
 'csp-tetris':"a(!g('tt-reset').disabled && g('tt-fallback').hidden,'WASM ready with CSP');",
 'csp-neural':"a(!g('nn-step').disabled,'WASM ready with CSP');",
 'navigation':"var b=document.querySelector('.menu-toggle'),s=document.querySelector('[data-language-switch]');a(s.href.includes('?demo=bus#lab-content'),'query and fragment');b.focus();b.click();a(b.getAttribute('aria-expanded')==='true','open');s.focus();s.dispatchEvent(new KeyboardEvent('keydown',{key:'Escape',bubbles:true}));a(b.getAttribute('aria-expanded')==='false'&&document.activeElement===b,'escape restores focus');",
 'contrast':"var els=['.hero h1','.hero-lead','.hero-actions .button-primary','.primary-nav a','.hero-context a'];r.colors=els.map(x=>{var e=document.querySelector(x),s=getComputedStyle(e),b=e;while(b&&getComputedStyle(b).backgroundColor==='rgba(0, 0, 0, 0)')b=b.parentElement;return {selector:x,fg:s.color,bg:b?getComputedStyle(b).backgroundColor:'none',size:s.fontSize,weight:s.fontWeight}});"
 }
 js="(function(){var r={id:"+str(i)+",lang:"+json.dumps(lang)+",kind:"+json.dumps(kind)+",loaded:"+str(bool(ok)).lower()+",checks:[]};function g(id){return document.getElementById(id)}function t(id){return g(id).textContent}function c(id){g(id).click()}function a(v,m){r.checks.push({check:m,pass:!!v});if(!v)throw Error(m)}try{"+tests[kind]+";r.pass=true}catch(e){r.pass=false;r.error=String(e)};new Image().src='/__result?data='+encodeURIComponent(JSON.stringify(r));})()"
 w.evalJS(js)
 qt.QTimer.singleShot(250,lambda:finish(lang,kind))
def finish(lang,kind):
 w.grab().save(str(out/('after-%s-%s.png'%(lang,kind))))
 print('TEST',lang,kind,flush=True)
 nxt()
w.connect('loadFinished(bool)',loaded)
qt.QTimer.singleShot(100,nxt)
qt.QTimer.singleShot(90000,lambda:slicer.util.exit())
