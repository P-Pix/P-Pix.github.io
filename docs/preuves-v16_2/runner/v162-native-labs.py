import urllib.request,time,json,sys
from pathlib import Path
from websockets.sync.client import connect
out=Path(sys.argv[1])
for _ in range(40):
 try:
  with urllib.request.urlopen('http://127.0.0.1:9225/json/list',timeout=1) as r:
   targets=json.load(r)
  url=next(t['webSocketDebuggerUrl'] for t in targets if t['type']=='page');break
 except Exception:time.sleep(1)
else: raise RuntimeError('No browser CDP target')
ws=connect(url,open_timeout=5); serial=0
def call(method,params={}):
 global serial
 serial+=1;ws.send(json.dumps(dict(id=serial,method=method,params=params)))
 while True:
  r=json.loads(ws.recv(timeout=8))
  if r.get('id')==serial:
   if 'error' in r:raise RuntimeError(str(r['error']))
   return r.get('result',{})
def js(expr):
 r=call('Runtime.evaluate',{'expression':expr,'returnByValue':True,'awaitPromise':True})
 if 'exceptionDetails' in r:raise RuntimeError(str(r['exceptionDetails']))
 return r['result'].get('value')
def wait(expr,seconds=5):
 end=time.monotonic()+seconds
 while time.monotonic()<end:
  try:
   if js(expr):return True
  except Exception:pass
  time.sleep(.12)
 return False
def go(path):
 call('Page.navigate',{'url':'http://127.0.0.1:8782/'+path})
 assert wait("document.readyState==='complete' && location.pathname==="+json.dumps('/'+path.split('?')[0])),path
 time.sleep(.25)
 js("window.__trusted=[]; for(const t of ['keydown','keyup','touchstart','touchend','click'])document.addEventListener(t,e=>window.__trusted.push({type:e.type,key:e.key||'',trusted:e.isTrusted}),true)")
nativeid=0
def native(action,key='',shift=False):
 global nativeid
 nativeid+=1
 cmd=Path('/tmp/v162-native-command.json');tmp=cmd.with_suffix('.tmp')
 tmp.write_text(json.dumps({'id':nativeid,'action':action,'key':key,'shift':shift}));tmp.replace(cmd)
 end=time.monotonic()+3
 while time.monotonic()<end:
  try:
   if json.loads(Path('/tmp/v162-native-ack.json').read_text())['id']==nativeid:return
  except Exception:pass
  time.sleep(.05)
 raise RuntimeError('Qt native event not acknowledged')
def key(key,code,vk,shift=False):
 native('key',{'Enter':'Return','Escape':'Escape','Tab':'Tab','ArrowRight':'Right','ArrowLeft':'Left',' ':'Space'}.get(key,key),shift)
 time.sleep(.15)
def tab():key('Tab','Tab',9)
def tap(sel):
 s=json.dumps(sel)
 p=js("(()=>{const e=document.querySelector("+s+");e.scrollIntoView({block:'center'});const r=e.getBoundingClientRect();return {x:r.x+r.width/2,y:r.y+r.height/2}})()")
 time.sleep(.15)
 call('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[p]})
 call('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
 time.sleep(.35)
def result(lang,kind,fn):
 try: d=fn();r=dict(lang=lang,kind=kind,passed=True,detail=d)
 except Exception as e:r=dict(lang=lang,kind=kind,passed=False,error=str(e))
 print(json.dumps(r,ensure_ascii=False),flush=True)
def active():return js("({tag:document.activeElement.tagName,cls:document.activeElement.className,id:document.activeElement.id})")
def goto_focus(sel,limit=35):
 for i in range(limit):
  if js('document.activeElement.matches('+json.dumps(sel)+')'):return i
  tab()
 raise RuntimeError('Tab target not reached: '+sel+' last='+str(active()))
def keyboard(prefix):
 go(prefix+'index.html')
 js("window.scrollTo(0,0)");native('focus')
 n=goto_focus('.skip-link'); key('Enter','Enter',13)
 assert js("document.activeElement.id==='contenu'"),active()
 # reload to explicitly start from initial focus; browser navigation via keyboard
 go(prefix+'index.html');native('focus'); n2=goto_focus('.menu-toggle')
 key('Enter','Enter',13);assert js("document.querySelector('.menu-toggle').getAttribute('aria-expanded')==='true'")
 n3=goto_focus('[data-language-switch]')
 key('Escape','Escape',27)
 assert js("document.activeElement.matches('.menu-toggle') && document.querySelector('.menu-toggle').getAttribute('aria-expanded')==='false'")
 key('Enter','Enter',13);goto_focus('[data-language-switch]')
 events=js('window.__trusted');assert any(x['trusted'] and x['type']=='keydown' and x['key']=='Tab' for x in events)
 key('Enter','Enter',13)
 dest='/index.html' if prefix else '/en/index.html'
 assert wait('location.pathname==='+json.dumps(dest))
 return {'tab_skip':n,'tab_menu':n2,'tab_language':n3,'destination':dest,'trusted_keydown':sum(x['trusted'] and x['type']=='keydown' for x in events)}
def touch_menu(prefix):
 go(prefix+'index.html');tap('.menu-toggle')
 assert js("document.querySelector('.menu-toggle').getAttribute('aria-expanded')==='true'")
 ev=js('window.__trusted');assert any(x['type']=='touchstart' and x['trusted'] for x in ev),ev
 tap('[data-language-switch]');dest='/index.html' if prefix else '/en/index.html';assert wait('location.pathname==='+json.dumps(dest))
 return {'destination':dest,'trusted_touchstart':True}
def touch_tetris(prefix):
 go(prefix+'demos/tetris/index.html');assert wait("!document.querySelector('#tt-pause').disabled")
 a=js("document.querySelector('#tt-pause').textContent")
 tap('#tt-pause');b=js("document.querySelector('#tt-pause').textContent")
 assert a!=b,(a,b);ev=js('window.__trusted');assert any(x['type']=='touchstart' and x['trusted'] for x in ev),ev
 return {'pause_changed':True,'trusted_touchstart':True}
def touch_neural(prefix):
 go(prefix+'demos/neural/index.html');assert wait("!document.querySelector('#nn-step').disabled")
 a=js("document.querySelector('#nn-epoch').textContent");tap('#nn-step');b=js("document.querySelector('#nn-epoch').textContent")
 assert a!=b,(a,b)
 return {'epoch_before':a,'epoch_after':b,'trusted_touchstart':any(x['type']=='touchstart' and x['trusted'] for x in js('window.__trusted'))}
def ax(prefix):
 go(prefix+'index.html')
 tree=call('Accessibility.getFullAXTree')['nodes']
 roles={}
 for node in tree:
  if node.get('ignored'):continue
  role=node.get('role',{}).get('value','unknown')
  roles[role]=roles.get(role,0)+1
 assert roles.get('main',0)==1,roles
 return {k:v for k,v in roles.items() if k in ('main','navigation','heading','link','button','image','banner','contentinfo')}
def lab_tabs(prefix):
 go(prefix+'demos/index.html');native('focus')
 n=goto_focus('#tab-telemetry',40)
 key('ArrowRight','ArrowRight',39)
 assert js("document.activeElement.id==='tab-mission' && document.querySelector('#tab-mission').getAttribute('aria-selected')==='true' && !document.querySelector('#panel-mission').hidden")
 key('ArrowLeft','ArrowLeft',37)
 assert js("document.activeElement.id==='tab-telemetry' && !document.querySelector('#panel-telemetry').hidden")
 ev=js('window.__trusted')
 assert any(e['key']=='ArrowRight' and e['trusted'] for e in ev)
 return {'tabs_to_lab':n,'trusted_arrows':True,'selected_panel_restored':True}
def keyboard_tetris(prefix):
 go(prefix+'demos/tetris/index.html');native('focus');assert wait("!document.querySelector('#tt-pause').disabled")
 n=goto_focus('#tt-board',45);a=js("document.querySelector('#tt-pieces').textContent")
 key(' ','Space',32);b=js("document.querySelector('#tt-pieces').textContent")
 assert a!=b,(a,b)
 ev=js('window.__trusted');assert any(e['key']==' ' and e['trusted'] for e in ev)
 return {'tabs_to_board':n,'pieces_before':a,'pieces_after':b,'trusted_space':True}
def keyboard_neural(prefix):
 go(prefix+'demos/neural/index.html');native('focus');assert wait("!document.querySelector('#nn-step').disabled")
 n=goto_focus('#nn-step',50);a=js("document.querySelector('#nn-epoch').textContent");key('Enter','Enter',13);b=js("document.querySelector('#nn-epoch').textContent")
 assert a!=b,(a,b);ev=js('window.__trusted');assert any(e['key']=='Enter' and e['trusted'] for e in ev)
 return {'tabs_to_step':n,'epoch_before':a,'epoch_after':b,'trusted_enter':True}
call('Page.enable');call('Runtime.enable')
print(json.dumps({'ua':js('navigator.userAgent'),'width':js('innerWidth')}),flush=True)
for lang,prefix in [('fr',''),('en','en/')]:
 result(lang,'lab-tabs',lambda:lab_tabs(prefix))
 result(lang,'tetris-keyboard',lambda:keyboard_tetris(prefix))
 result(lang,'neural-keyboard',lambda:keyboard_neural(prefix))
ws.close()
