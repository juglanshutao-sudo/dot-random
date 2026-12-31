const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const s of [.5,1,2])for(const t of [0,1,3,6])for(const L of [5,10,16])for(const n of [64,128,256]){let a=solve({s,t,L,n});near(a.values[2],1,1e-11);assert(a.values[1]>=0&&a.values[3]>=0);assert(a.density.every(x=>x>=0&&Number.isFinite(x)));}let a=solve({s:1,t:2,L:16,n:256});near(a.values[0],Math.sqrt(2));near(a.values[1],Math.sqrt(2),1e-6);assert(a.values[3]<1e-6);
console.log('PASS '+n+' assertions');
