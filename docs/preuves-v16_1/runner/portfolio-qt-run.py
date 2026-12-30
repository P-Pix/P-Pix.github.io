import slicer,qt,json,os
from pathlib import Path
root=Path(os.environ['PORTFOLIO_ROOT']); out=Path(os.environ['PORTFOLIO_EVIDENCE'])
pairs=sorted(str(p.relative_to(root)) for p in (root/'en').rglob('*.html'))
paths=sorted(pairs+[p[3:] for p in pairs]); widths=[320,375,390,768,1024,1280,1440,1920]
tasks=[(p,w,844 if w<768 else 900,1,'page') for p in paths for w in widths]
tasks += [(p,844,390,1,'landscape') for p in ('index.html','en/index.html','demos/index.html','en/demos/index.html','demos/tetris/index.html','en/demos/tetris/index.html','demos/neural/index.html','en/demos/neural/index.html')]
tasks += [(p,1280,900,z,'zoom') for p in ('index.html','en/index.html','demos/index.html','en/demos/index.html','demos/tetris/index.html','en/demos/tetris/index.html','demos/neural/index.html','en/demos/neural/index.html') for z in (1.25,1.5,2)]
tasks += [(prefix+'demos/index.html?demo='+demo,390,844,1,'demo') for prefix in ('','en/') for demo in ('telemetry','mission','binary','bus','embedded','scangui')]
tasks += [(prefix+'demos/'+game+'/index.html',390,844,1,'demo') for prefix in ('','en/') for game in ('tetris','neural')]
w=slicer.qSlicerWebWidget(); w.show()
print('SIGNALS',[(str(w.metaObject().method(i).methodSignature())) for i in range(w.metaObject().methodCount()) if 'eval' in str(w.metaObject().method(i).methodSignature()).lower()],flush=True)
i=-1
def next_task():
 global i
 i+=1
 if i>=len(tasks): slicer.util.exit(); return
 p,width,height,z,kind=tasks[i]
 w.resize(width,height); w.webView().zoomFactor=z
 w.setUrl('http://127.0.0.1:8768/'+p)
def loaded(ok):
 if i<0:return
 qt.QTimer.singleShot(170 if tasks[i][-1]!='demo' else 500,lambda: inspect(ok))
def inspect(ok):
 p,width,height,z,kind=tasks[i]
 code=r"""(()=>{const d=document.documentElement,b=document.body; const es=[...document.querySelectorAll('body *')];let offenders=es.filter(e=>{let r=e.getBoundingClientRect();if(!r.width||!r.height||e.closest('[hidden],.sr-only,.skip-link'))return false;if(r.right<=d.clientWidth+1&&r.left>=-1)return false;for(let p=e.parentElement;p&&p!==b;p=p.parentElement){if(['auto','scroll','hidden','clip'].includes(getComputedStyle(p).overflowX))return false;}return true;}).slice(0,10).map(e=>e.id||e.className.baseVal||e.className||e.tagName);let r={ua:navigator.userAgent,viewport:d.clientWidth,inner:innerWidth,height:innerHeight,document:Math.max(d.scrollWidth,b.scrollWidth),offenders,lang:d.lang,title:document.title,cssMin:CSS.supports('width','min(100%, 300px)'),cssGap:CSS.supports('gap','12px'),engine:document.querySelector('#engine-led')?.className,tt:document.querySelector('#tt-reset')?.disabled,nn:document.querySelector('#nn-step')?.disabled,heading:document.querySelector('h1')?.innerText};return r})()"""
 # old engines may not support optional chaining, avoid it
 code=code.replace("document.querySelector('#engine-led')?.className","(document.querySelector('#engine-led')||{}).className").replace("document.querySelector('#tt-reset')?.disabled","(document.querySelector('#tt-reset')||{}).disabled").replace("document.querySelector('#nn-step')?.disabled","(document.querySelector('#nn-step')||{}).disabled").replace("document.querySelector('h1')?.innerText","(document.querySelector('h1')||{}).innerText")
 js="(function(){try{var r="+code+"; r.id="+str(i)+"; r.path="+json.dumps(p)+"; r.requested="+str(width)+"; r.zoom="+str(z)+"; r.kind="+json.dumps(kind)+"; new Image().src='/__result?data='+encodeURIComponent(JSON.stringify(r));}catch(e){new Image().src='/__result?data='+encodeURIComponent(JSON.stringify({id:"+str(i)+",error:String(e)}));}})()"
 w.evalJS(js)
 if (kind=='page' and width in (390,1440)) or kind=='demo':
  w.grab().save(str(out/('%03d-%s-%s.png'%(i,width,p.replace('/','_').replace('?','_').replace('=','_')))))
 print('PAGE',i,ok,p,width,z,kind,flush=True)
 qt.QTimer.singleShot(130,next_task)
w.connect('loadFinished(bool)',loaded)
qt.QTimer.singleShot(100,next_task)
qt.QTimer.singleShot(240000,lambda:slicer.util.exit())
