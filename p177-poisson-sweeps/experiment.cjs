const fs=require('fs'),{run}=require('./model.js');const rows=[];
for(let N of [8,16,32])for(let initial of ['zero','checker','warm'])for(let tol of [1e-4,1e-7])for(let method of ['jacobi','gs']){let {grid,trace,...r}=run(N,method,initial,tol);rows.push(r)}
const keys=Object.keys(rows[0]);fs.writeFileSync('evidence/experiment.csv',[keys.join(','),...rows.map(r=>keys.map(k=>r[k]).join(','))].join('\n')+'\n'); console.log(rows.length, 'runs',rows.filter(x=>x.converged).length,'converged');
