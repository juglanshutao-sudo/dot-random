const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const b of [0,20,100])for(const a of [1,30,100])for(const f of [-10,-1,0,1,10])for(const theta of [0,45,90,180,270,360]){let p={b,a,f,theta},v=solve(p),r=solve({...p,f:-f});near(v.values[1],-r.values[1]);near(v.values[0],r.values[0]);near(v.values[1],v.values[2],.00001);assert(Math.abs(v.values[1])<=v.values[3]+1e-12);}
console.log('PASS '+n+' assertions');
