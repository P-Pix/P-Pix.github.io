// Isolated regression for encoding and literal search. No network or browser.
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
for(const f of ['budget-cuclm-updated','carte-twisto','marches-caen']){
  const ctx=vm.createContext({document:{addEventListener(){},getElementById(){return {value:'[<img>'}}},window:{addEventListener(){}}});
  vm.runInContext(readFileSync(new URL('../src/js/'+f+'.js',import.meta.url),'utf8'),ctx);
  assert.equal(ctx.escapeHtml('<img> & "a"'),'&lt;img&gt; &amp; &quot;a&quot;');
  if(f==='carte-twisto')assert.equal(vm.runInContext("CarteInteractiveTWISTO.prototype.highlightSearchTerm('test [<img> [<img>')",ctx),'test <mark>[&lt;img&gt;</mark> <mark>[&lt;img&gt;</mark>');
  console.log('PASS',f,'encoding and literal search where applicable');
}
