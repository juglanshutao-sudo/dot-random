const M=require('./model.js'),fs=require('fs'),rows=[];
for(const N of [8,16,32,64])for(const r of [.25,.49,.5,.51,.65]){const d=M.run({N,r,T:.1,eps:1e-6}),v=d.frames.at(-1);rows.push([N,r,d.dt,d.limit,d.gmax,d.frames.length-1,v.t,v.rmse,v.max]);}
fs.writeFileSync('evidence/experiment.csv','N,r,dt,finite_limit,max_amplification,steps,T,rmse,max_abs\n'+rows.map(x=>x.join(',')).join('\n')+'\n'); console.table(rows);
