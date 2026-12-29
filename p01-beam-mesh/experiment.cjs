const M=require('./model.js'),fs=require('node:fs');
const rows=[];
for(let a of [.19,.37,.63,.81,.5])for(let n of [2,3,4,8,12,16,24,32]){let r=M.compare(n,a);rows.push({a,n,consistentMaxPercent:r.cError,snapMaxPercent:r.sError,reactionConsistentLeft:r.cR[0],reactionSnapLeft:r.sR[0],snapLocation:r.load})}
const csv=[Object.keys(rows[0]).join(','),...rows.map(r=>Object.values(r).join(','))].join('\n')+'\n';fs.writeFileSync('evidence/grid.csv',csv);
let off=rows.filter(r=>Math.abs(r.a-r.snapLocation)>1e-9);console.log(JSON.stringify({cases:rows.length,offGrid:off.length,consistentBetter:off.filter(r=>r.consistentMaxPercent<r.snapMaxPercent).length,matchesOnGrid:rows.filter(r=>Math.abs(r.a-r.snapLocation)<1e-9&&Math.abs(r.consistentMaxPercent-r.snapMaxPercent)<1e-7).length,example:rows.filter(r=>r.a===.37)},null,2))
