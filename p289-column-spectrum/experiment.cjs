const fs=require('fs'),{run}=require('./model.js'),rows=[],raw=[];
for(let N of [4,8,16,32,64,128,256,512])for(let initial of ['uniform','ramp']){let r=run(N,initial);raw.push(r);rows.push([N,initial,r.status,r.steps,r.lambda,r.exact,r.discrete,r.error,r.spectralError,r.residual])}
fs.writeFileSync('evidence/experiment.json',JSON.stringify(raw));fs.writeFileSync('evidence/experiment.csv','N,initial,status,steps,lambda,exact,discrete,error,spectralError,residual\n'+rows.map(r=>r.join(',')).join('\n')+'\n');console.log(raw.length,raw.filter(r=>r.status==='converged').length,'converged')
