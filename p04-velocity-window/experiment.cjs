const M=require('./model.js'),fs=require('node:fs');
const rows=[];
for(let freq of [1,3,8])for(let noise of [0,.05,.15])for(let w of [5,11,31])for(let seed=1;seed<=10;seed++){let q=M.demo(freq,noise,seed),m=M.metrics(M.estimate(q.data,w,2),q.truth,w);rows.push({freq,noise,w,seed,...m})}
fs.writeFileSync('evidence/grid.csv',[Object.keys(rows[0]),...rows.map(r=>Object.values(r))].map(r=>r.join(',')).join('\n')+'\n');
let agg=[];for(let freq of [1,3,8])for(let noise of [0,.05,.15])for(let w of [5,11,31]){let k=rows.filter(r=>r.freq===freq&&r.noise===noise&&r.w===w),mean=key=>k.reduce((s,r)=>s+r[key],0)/k.length;agg.push({freq,noise,w,central:mean('central'),fit:mean('fit'),wins:k.filter(r=>r.fit<r.central).length})}
fs.writeFileSync('evidence/aggregate.csv',[Object.keys(agg[0]),...agg.map(r=>Object.values(r))].map(r=>r.join(',')).join('\n')+'\n');
console.log(JSON.stringify({cases:rows.length,fitBetter:rows.filter(r=>r.fit<r.central).length,fitWorse:rows.filter(r=>r.fit>r.central).length,slowNoisy:agg.find(r=>r.freq===1&&r.noise===.15&&r.w===11),fastNoiseless:agg.find(r=>r.freq===8&&r.noise===0&&r.w===31)},null,2))
