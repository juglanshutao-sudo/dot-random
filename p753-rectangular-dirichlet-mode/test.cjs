const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const h of [.5,1,2])for(const m of [1,2,3])for(const n of [8,16,32,64]){let a=solve({h,m,n,x:.3,y:.4});assert(a.rows[0][1]<1e-8);assert(a.values[3]<.1);near(solve({h,m,n,x:0,y:.5}).values[1],0);near(solve({h,m,n,x:.4,y:0}).values[1],0);if(n>8)assert(a.values[3]<solve({h,m,n:n/2,x:.3,y:.4}).values[3]);}
console.log('PASS '+n+' assertions');
