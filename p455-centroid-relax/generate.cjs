const fs=require('fs'),m=require('./core.js');let raw=[],csv=['points,seed,iteration,mse_normalized,rms_normalized,cell_area_cv,min_cells,max_cells'];
for(let k of [8,16,24])for(let seed of [0,1,7,31,101,409,2048,4294967295]){
let a=m.run(k,seed,8).map(({labels,...s},i)=>({...s,iteration:i}));raw.push({k,seed,steps:a});
for(let s of a)csv.push([k,seed,s.iteration,s.mse,Math.sqrt(s.mse),s.cv,Math.min(...s.counts),Math.max(...s.counts)].join(','))}
fs.writeFileSync('evidence/raw.json',JSON.stringify(raw));fs.writeFileSync('evidence/metrics.csv',csv.join('\n')+'\n');
