const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const b of [-.8,-.5,0,.8,2,3])for(const n of [4,8,16,32,64])for(const x of [0,.3,1]){let a=solve({b,n,x});assert(a.values[0]>=0&&a.values[0]<=1+1e-12);assert(a.values[1]>=0&&a.values[1]<=1+1e-12);assert(a.rows[1][1]<1e-9);if(x===0||x===1)near(a.values[0],a.values[1]);if(b===0){near(a.values[2],a.values[3]);near(a.values[0],a.values[1]);}}
console.log('PASS '+n+' assertions');
