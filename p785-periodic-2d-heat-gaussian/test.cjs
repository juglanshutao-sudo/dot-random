const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const sx of [.5,1.5])for(const sy of [.7,2])for(const t of [0,1,5])for(const L of [4,12])for(const n of [32,64]){let a=solve({sx,sy,a:1,t,L,n});near(a.values[2],1,1e-10);assert(a.values[3]>=0);assert(a.rows[2][1]<1e-10);assert(a.values[0]>=sx&&a.values[1]>=sy);}let a=solve({sx:1,sy:1,a:1,t:1,L:12,n:64});near(a.values[0],Math.sqrt(3));assert(a.values[3]<1e-6);
console.log('PASS '+n+' assertions');
