import slicer,qt,json,os
from pathlib import Path
w=slicer.qSlicerWebWidget();w.resize(390,844);w.show();w.setUrl('http://127.0.0.1:8782/index.html')
cmd=Path('/tmp/v162-native-command.json'); ack=Path('/tmp/v162-native-ack.json');last=-1
def poll():
 global last
 try:
  r=json.loads(cmd.read_text())
  if r['id']==last:return
  last=r['id']
  v=w.webView();p=v.focusProxy() or v
  if r.get('action')=='focus':p.setFocus()
  else:
   k=getattr(qt.Qt,'Key_'+r['key']);mods=qt.Qt.ShiftModifier if r.get('shift') else qt.Qt.NoModifier
   for typ in (qt.QEvent.KeyPress,qt.QEvent.KeyRelease):
    e=qt.QKeyEvent(typ,k,mods);qt.QCoreApplication.sendEvent(p,e)
  ack.write_text(json.dumps({'id':last,'target':p.className() if hasattr(p,'className') else str(p),'focus':bool(p.hasFocus)}))
 except Exception as e:
  if cmd.exists():print('native-error',repr(e),flush=True)
timer=qt.QTimer();timer.connect('timeout()',poll);timer.start(50)
qt.QTimer.singleShot(90000,lambda:slicer.util.exit())
