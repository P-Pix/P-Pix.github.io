import slicer,qt,json,os
from pathlib import Path
root=Path(os.environ['PORTFOLIO_ROOT']);out=Path(os.environ['PORTFOLIO_EVIDENCE'])
pairs=sorted(str(p.relative_to(root)) for p in (root/'en').rglob('*.html'));paths=sorted(pairs+[p[3:] for p in pairs]); widths=[320,375,390,768,1024,1280,1440,1920]
w=slicer.qSlicerWebWidget();w.show()
i=-1;j=0
def nxt():
 global i,j
 i+=1;j=0
 if i==len(paths): slicer.util.exit();return
 w.resize(widths[j],844);w.setUrl('http://127.0.0.1:8770/'+paths[i])
def loaded(ok):
 qt.QTimer.singleShot(250,lambda: inspect(ok))
def inspect(ok):
 width=widths[j];p=paths[i]
 js="""(function(){var d=document.documentElement,b=document.body,s=document.querySelector('.shell'),r=s?s.getBoundingClientRect():null;var data={id:%d,path:%s,requested:%d,viewport:d.clientWidth,inner:innerWidth,document:Math.max(d.scrollWidth,b.scrollWidth),shell:r?{left:r.left,right:r.right,width:r.width}:null,logicalMargin:CSS.supports('margin-inline','auto'),lang:d.lang,loaded:%s};new Image().src='/__result?data='+encodeURIComponent(JSON.stringify(data));})()"""%(i*8+j,json.dumps(p),width,str(bool(ok)).lower())
 w.evalJS(js)
 if width in (390,1440):w.grab().save(str(out/('final-%03d-%d-%s.png'%(i*8+j,width,p.replace('/','_')))))
 qt.QTimer.singleShot(90,lambda: advance(ok))
def advance(ok):
 global j
 j+=1
 if j==len(widths):print('PAGE',i,ok,paths[i],flush=True);nxt();return
 w.resize(widths[j],844 if widths[j]<768 else 900)
 qt.QTimer.singleShot(100,lambda:inspect(ok))
w.connect('loadFinished(bool)',loaded);qt.QTimer.singleShot(100,nxt)
qt.QTimer.singleShot(120000,lambda:slicer.util.exit())
