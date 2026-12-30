const fs=require('fs'),m=require('./core.js');let raw=[],csv=['size,seed,type,edges,connected,dead,degree2,degree3,degree4,diameter'];
for(let n of [8,12,16])for(let seed of [1,7,11,31,101,419,1234,4294967295])for(let type of ['dfs','prim']){
let edges=m.generate(n,seed,type),s=m.stats(edges,n);
raw.push({n,seed,type,edges,stats:s});csv.push([n,seed,type,edges.length,s.connected,s.dead,s.straight,s.branch3,s.branch4,s.diameter].join(','))}
fs.writeFileSync('evidence/raw.json',JSON.stringify(raw));fs.writeFileSync('evidence/metrics.csv',csv.join('\n')+'\n');
