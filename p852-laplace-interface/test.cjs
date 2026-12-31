const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const r of [.2,1,2,5])for(const g of [.1,1,3]){let a=solve({r,g});near(a.values[1],2*a.values[0]);near(a.values[3],2*a.values[2]);assert(a.rows[3][1]<1e-9);near(a.values[0]*Math.PI*r*r,2*Math.PI*r*g)}
console.log('PASS '+n+' assertions');
