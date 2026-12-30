// Contract test of the historical budget view with stub Plotly, not a rendering test.
import {readFileSync} from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
const read = p => readFileSync(new URL('../'+p, import.meta.url), 'utf8');
assert.match(read('src/html/budget-cuclm.html'), /cdn\.plot\.ly\/plotly-2\.35\.3\.min\.js/);
const calls = [];
const elements = new Map();
const ctx = vm.createContext({console:{error(){}}, document:{
  addEventListener(){}, getElementById(id){if(!elements.has(id))elements.set(id,{});return elements.get(id);}
}, Plotly:{newPlot(id,data,layout,config){calls.push({id,data,layout,config});return Promise.resolve();}}});
vm.runInContext(read('src/js/budget-cuclm-updated.js'),ctx);
const budget = vm.runInContext('Object.create(BudgetInteractiveCUCLM.prototype)',ctx);
budget.budgetData = JSON.parse(read('budget-cuclm-optimized-final.json'));
for (const fonction of ['all',...budget.budgetData.fonctions.map(f=>String(f.code)),'unknown']) {
  for (const type of ['all','recettes','depenses']) {
    budget.filters={fonction,type};
    budget.carteData=budget.filteredCities();
    calls.length=0;
    await budget.initCharts();
    assert.equal(calls.length,4);
    assert.deepEqual(calls.map(c=>c.id),['chart-budget-communes','chart-budget-fonctions','chart-recettes-depenses','chart-sunburst']);
    assert(calls.every(c=>c.config.responsive));
    const key=type==='all'?'total':type;
    const expected=budget.carteData.reduce((sum,v)=>sum+v.budget[key],0);
    assert.equal(budget.selectedTotal(),expected);
    assert.equal(calls[0].data[0].y.reduce((a,b)=>a+b,0),expected);
    if(fonction==='unknown')assert.equal(calls[1].data.length,0);
  }
}
delete ctx.Plotly;
await budget.plotChart('fallback',[],{});
assert.match(elements.get('fallback').textContent,/indisponible/);
ctx.Plotly={newPlot(){return Promise.reject(new Error('test'));}};
await budget.plotChart('fallback-async',[],{});
assert.match(elements.get('fallback-async').textContent,/indisponible/);
console.log('PASS budget: filters, four plot contracts, missing/rejected Plotly (stub)');
