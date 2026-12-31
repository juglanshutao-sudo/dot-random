const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const p of [.1,1,5])for(const x of [0,.5,1,1.5,2])for(const w of [0,1,3]){let a=solve({p,x,w});a.rows.forEach(row=>near(row[1],0));near(a.values[2],p*x/2);near(a.values[2]+a.values[3],p)}assert(solve({p:5,x:0,w:0}).values[0]<0);
console.log('PASS '+n+' assertions');
