const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const k of [0,.2,.4,.7,1,1.5])for(const b of [0,.2,1,2,3,4]){let a=solve({k,b});near(a.rows[0][1],0);near(a.rows[1][1],0);near(solve({k,b:a.values[0]}).values[1],0);assert(a.values[0]>=1);}near(solve({k:0,b:1}).values[1],0);
console.log('PASS '+n+' assertions');
