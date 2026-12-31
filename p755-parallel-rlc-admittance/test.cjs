const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const r of [10,100,1000])for(const l of [1,10,100])for(const c of [1,10,100])for(const x of [.1,.5,1,2,10]){let p={r,l,c,x},a=solve(p),b=solve({...p,x:1/x});near(a.values[1],b.values[1],1e-10);near(a.values[2],-b.values[2],1e-10);near(a.rows[3][1],0,1e-9);near(a.rows[2][1],a.values[0]/a.values[3],1e-9);if(x===1){near(a.values[1],r);near(a.values[2],0);}}
console.log('PASS '+n+' assertions');
