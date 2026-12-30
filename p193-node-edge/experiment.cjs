const fs=require('node:fs'),{run}=require('./model.js'),rows=[],full=[];
for(let f of ['runge','exp'])for(let n of [4,8,12,16,20,24,28,32]){let r=run(f,n);full.push(r);for(let m of ['uniform','cheb'])rows.push([f,n,m,r[m].max,r[m].rms])}
fs.writeFileSync('evidence/experiment.json',JSON.stringify(full));fs.writeFileSync('evidence/experiment.csv','function,degree,nodes,max,rms\n'+rows.map(x=>x.join(',')).join('\n')+'\n');console.log(rows.length,'runs',full.length*2*2001,'samples')
