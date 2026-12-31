const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const r1 of [1,10,100])for(const r2 of [1,10,100])for(const rp of [1,100,1000])for(const cp of [1,1000])for(const freq of [10,1e5,1e7]){let a=solve({r1,r2,rp,cp,freq});near(a.rows[2][1],0,1e-12);assert(a.values[1]<a.values[0]&&a.values[2]<0);assert(a.values[3]>0&&a.values[3]<1);}
console.log('PASS '+n+' assertions');
