/*
 * Interface smoke tests in a lightweight DOM harness, NOT a browser.
 * Real WebAssembly modules and actual shared UI scripts run in Node.
 * Python/lxml reads the IDs, controls and default values from the actual HTML.
 */
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { execFileSync } from 'node:child_process';
import { resolve, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';
import vm from 'node:vm';

const root=resolve(dirname(fileURLToPath(import.meta.url)),'../..');
const origin='https://portfolio.test/';
const descriptors=page=>JSON.parse(execFileSync('python3',['-c',`
from lxml import html
import json, sys
d=html.parse(sys.argv[1])
a=[]
for e in d.xpath('//*[@id or @data-wasm-action or @data-demo or @data-scan-mode or @data-command or @data-tetris-action or @data-language-switch]'):
 v=e.get('value','')
 if e.tag=='select':
  o=e.xpath('./option[@selected]') or e.xpath('./option')
  if o: v=o[0].get('value',o[0].text_content())
 a.append(dict(tag=e.tag,attrs=dict(e.attrib),value=v,text=e.text_content()))
print(json.dumps(a))
`,resolve(root,page)],{encoding:'utf8'}));

class Element {
 constructor({tag='div',attrs={},value='',text=''}={}){
  this.tagName=tag.toUpperCase();this.attrs={...attrs};this.dataset={};
  for(const [k,v] of Object.entries(attrs))if(k.startsWith('data-')){
   this.dataset[k.slice(5).replace(/-([a-z])/g,(_,x)=>x.toUpperCase())]=v;
  }
  this.value=value;this.textContent=text;this.children=[];this.handlers={};
  this.hidden='hidden' in attrs;this.disabled='disabled' in attrs;
  this.style={};this.width=Number(attrs.width||520);this.height=Number(attrs.height||520);
  const classes=new Set((attrs.class||'').split(' '));
  this.classList={add:(...ns)=>ns.forEach(n=>classes.add(n)),remove:n=>classes.delete(n),
   toggle:(n,on)=>{if(on??!classes.has(n))classes.add(n);else classes.delete(n);},contains:n=>classes.has(n)};
  this.href=attrs.href;
 }
 addEventListener(name,fn){(this.handlers[name]??=[]).push(fn);}
 fire(name,props={}){for(const f of this.handlers[name]||[]) f({target:this,preventDefault(){},...props});}
 click(){if(!this.disabled)this.fire('click');}
 setAttribute(k,v){this.attrs[k]=String(v);}
 getAttribute(k){return this.attrs[k]??null;}
 append(...nodes){this.children.push(...nodes);}
 appendChild(n){this.append(n);return n;}
 replaceChildren(...nodes){this.children=nodes;}
 focus(){}
 reportValidity(){return true;}
 closest(){return null;}
 getContext(){return new Proxy({createImageData:(w,h)=>({data:new Uint8ClampedArray(w*h*4)})},{get:(obj,k)=>obj[k]??(()=>{})});}
}
function browser(page,script,{fail=false,query='',hash=''}={}){
 const nodes=descriptors(page).map(x=>new Element(x));
 const get=id=>{const e=nodes.find(x=>x.attrs.id===id);assert.ok(e,'Missing DOM ID '+id+' in '+page);return e;};
 const listeners={};
 const document = {
  documentElement:{lang:page.startsWith('en/')?'en':'fr',classList:{add(){}}},
  currentScript:{src:origin+script},
  getElementById:get, hidden:false, title:'',
  createElement:tag=>new Element({tag}),
  querySelectorAll:selector=>{
   const m=selector.match(/^\[([^\]]+)\]$/);
   return m?nodes.filter(n=>m[1] in n.attrs):[];
  },
  querySelector:()=>null,
  addEventListener:(name,fn)=>(listeners[name]??=[]).push(fn),
 };
 const location=new URL(origin+page+query+hash);
 const window={location,addEventListener:(name,fn)=>(listeners[name]??=[]).push(fn),
  dispatchEvent:event=>(listeners[event.type]||[]).forEach(fn=>fn(event)),
  matchMedia:()=>({matches:false,addEventListener(){}})};
 const history={pushState:(_s,_t,url)=>location.href=String(url),replaceState:(_s,_t,url)=>location.href=String(url)};
 window.history=history;
 const requests=[],frames=[];
 const fetch=async url=>{
  requests.push(String(url));
  if(fail)return {ok:false,status:404};
  const u=new URL(String(url),location.href);assert.equal(u.origin,new URL(origin).origin);
  const contents=await readFile(resolve(root,u.pathname.slice(1)));
  return {ok:true,arrayBuffer:async()=>contents.buffer.slice(contents.byteOffset,contents.byteOffset+contents.byteLength)};
 };
 const unexpected=[];
 const context=vm.createContext({document,window,location,history,fetch,URL,URLSearchParams,WebAssembly,
  TextEncoder,Uint8Array,Uint8ClampedArray,Float64Array,DataView,Intl,Math,Date,
  Event:class {constructor(type){this.type=type;}}, requestAnimationFrame:fn=>{frames.push(fn);return frames.length;},
  console:{error:e=>unexpected.push(String(e)),log:console.log}});
 return {get,document,window,location,unexpected,nodes,context,requests,frames,
  frame(time){const cb=frames.shift();if(cb)cb(time);},
  visible(value){document.hidden=!value;for(const f of listeners.visibilitychange||[])f();},
  async start(){vm.runInContext(await readFile(resolve(root,script),'utf8'),context,{filename:script});},
  key(code){for(const f of listeners.keydown||[])f({code,target:new Element(),preventDefault(){}});},
  text:id=>get(id).textContent,click:id=>get(id).click(),set:(id,v)=>{get(id).value=String(v);},
  tab:name=>get('tab-'+name).click(),
  submit:id=>get(id).fire('submit'),
 };
}
async function ready(b,predicate){
 for(let i=0;i<120;i++){if(predicate())return;await new Promise(r=>setTimeout(r,10));}
 assert.fail('Initialisation timeout: '+b.unexpected.join('; '));
}
for(const lang of ['fr','en']){
 const prefix=lang==='en'?'en/':'', en=lang==='en';
 const b=browser(prefix+'demos/index.html','demos/assets/labs.js',{query:'?demo=telemetry'});
 await b.start();await ready(b,()=>b.get('engine-led').classList.contains('is-ready'));
 assert.equal(b.text('stgs-result'),en?'VALID':'VALIDE');
 b.click('stgs-corrupt');assert.equal(b.text('stgs-result'),en?'REJECTED':'REJETEE');
 b.click('stgs-restore');assert.equal(b.text('stgs-result'),en?'VALID':'VALIDE');
 b.tab('mission');b.click('mcps-reset');
 for(const cmd of ['GET_STATUS','CONNECT','AUTH demo','SET_MODE ACTIVE','START_STREAM']){
  b.set('mcps-input',cmd);b.submit('form-mcps');
 }
 assert.equal(b.text('mcps-errors'),'1');
 assert.equal(b.text('mcps-mode'),'ACTIVE');assert.match(b.text('mcps-stream'),en?/active/:/actif/);
 b.tab('binary');b.set('queue-size',8);b.click('queue-reset');b.set('queue-burst',12);b.click('queue-produce');
 assert.equal(b.text('queue-fill'),'8 / 8');assert.equal(b.text('queue-dropped'),'4');
 b.set('queue-drain-count',5);b.click('queue-consume');assert.equal(b.text('queue-fill'),'3 / 8');assert.equal(b.text('queue-written'),'5');
 b.tab('bus');assert.equal(b.text('bus-result'),en?'VALID':'VALIDE');b.click('bus-corrupt');assert.equal(b.text('bus-result'),en?'REJECTED':'REJETEE');
 b.tab('embedded');assert.equal(b.text('edds-result'),en?'VALID':'VALIDE');b.click('edds-corrupt');assert.equal(b.text('edds-result'),en?'REJECTED':'REJETEE');
 b.tab('scangui');b.set('scan-query',en?'orbital':'orbital');b.get('scan-query').fire('input');assert.match(b.text('scan-counter'),/^1 /);
 b.nodes.find(e=>e.dataset.scanMode==='api').click();assert.match(b.text('scan-status'),en?/Simulated API/:/API simulee/);
 assert.equal(b.location.searchParams.get('demo'),'scangui');assert.deepEqual(b.unexpected,[]);
 const lazy=browser(prefix+'demos/index.html','demos/assets/labs.js',{query:'?demo=scangui'});
 await lazy.start();assert.equal(lazy.requests.length,0);
 lazy.tab('bus');await ready(lazy,()=>lazy.get('engine-led').classList.contains('is-ready'));
 assert.equal(lazy.requests.length,1);
 lazy.tab('mission');assert.equal(lazy.requests.length,1);
 console.log('PASS',lang,'6 lab panels (5 WASM + ScanGUI), lazy engine');
 const t=browser(prefix+'demos/tetris/index.html','demos/tetris/tetris.js');
 await t.start();await ready(t,()=>t.get('tt-led').classList.contains('ready'));
 assert.equal(t.frames.length,1);t.click('tt-reset');t.click('tt-pause');t.frame(10);assert.equal(t.frames.length,0);assert.equal(t.text('tt-pause'),en?'Resume':'Reprendre');
 t.click('tt-step');assert.match(t.text('tt-status'),en?/AI placement/:/Placement IA/);
 t.click('tt-pause');assert.equal(t.frames.length,1);t.visible(false);t.frame(20);assert.equal(t.frames.length,0);t.visible(true);assert.equal(t.frames.length,1);
 const before=Number(t.text('tt-pieces'));t.key('Space');assert.equal(Number(t.text('tt-pieces')),before);
 t.get('tt-board').fire('keydown',{code:'Space'});assert.ok(Number(t.text('tt-pieces'))>before);
 t.click('tt-auto');assert.match(t.text('tt-status'),en?/2-ply heuristic AI/:/IA heuristique/);
 assert.deepEqual(t.unexpected,[]);
 console.log('PASS',lang,'Tetris interface controls');
 const n=browser(prefix+'demos/neural/index.html','demos/neural/neural.js');
 await n.start();await ready(n,()=>n.get('nn-led').classList.contains('ready'));
 assert.equal(n.frames.length,0);assert.equal(n.text('nn-epoch'),'0');n.click('nn-step');assert.equal(n.text('nn-epoch'),'10');
 assert.match(n.text('nn-status'),en?/10 epochs/:/10 époques/);
 n.click('nn-reset');assert.equal(n.text('nn-epoch'),'0');n.set('nn-x',0);n.set('nn-y',0);n.click('nn-add');
 assert.match(n.text('nn-status'),en?/point added/:/ajouté/);
 n.click('nn-inspect');assert.match(n.text('nn-inspect-status'),/P\(B\)=.*%/);
 n.click('nn-play');assert.match(n.text('nn-status'),en?/training in progress/:/en cours/);assert.equal(n.frames.length,1);n.frame(200);assert.ok(Number(n.text('nn-epoch'))>0);n.click('nn-play');n.frame(400);assert.equal(n.frames.length,0);
 assert.deepEqual(n.unexpected,[]);
 console.log('PASS',lang,'Neural interface controls');
 for(const [rel,script,id,expected] of [
  ['demos/index.html','demos/assets/labs.js','engine-state',en?'Engine unavailable':'Moteur non disponible'],
  ['demos/tetris/index.html','demos/tetris/tetris.js','tt-engine',en?'WASM unavailable':'WASM indisponible'],
  ['demos/neural/index.html','demos/neural/neural.js','nn-engine',en?'WASM unavailable':'WASM indisponible']
 ]){
  const failed=browser(prefix+rel,script,{fail:true});
  await failed.start();await ready(failed,()=>failed.text(id)===expected);
 }
 console.log('PASS',lang,'3 engine loading failure paths');
 const sw=browser(prefix+'demos/index.html','src/js/script.js',{query:'?demo=bus',hash:'#lab-content'});
 await sw.start();
 const a=sw.nodes.find(el=>'data-language-switch' in el.attrs);
 const target=new URL(a.href);assert.equal(target.search,'?demo=bus');assert.equal(target.hash,'#lab-content');
 assert.equal(target.pathname,en?'/demos/index.html':'/en/demos/index.html');
 sw.location.search='?demo=embedded';sw.window.dispatchEvent({type:'portfolio:routechange'});
 assert.equal(new URL(a.href).search,'?demo=embedded');
 console.log('PASS',lang,'language switch query and fragment');
}
