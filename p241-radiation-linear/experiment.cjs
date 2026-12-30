const fs=require('fs'),{solve,SIGMA}=require('./model.js'),rows=[];
for(let E of [150,300,800])for(let eps of [.1,.5,1])for(let u of [-1.1,-1,-.9,-.1,-.001,-1e-9,0,1e-9,.001,.1,1,10]){let q=u*(SIGMA*eps*E**4);rows.push(solve(E,eps,q))}
let keys=Object.keys(rows[0]);fs.writeFileSync('evidence/experiment.csv',[keys.join(','),...rows.map(r=>keys.map(k=>r[k]===null?'':r[k]).join(','))].join('\n')+'\n');fs.writeFileSync('evidence/experiment.json',JSON.stringify(rows,null,2));console.log(rows.length,Object.fromEntries(['valid','zeroK','impossible'].map(k=>[k,rows.filter(r=>r.status===k).length])))
