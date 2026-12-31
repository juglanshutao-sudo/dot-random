const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const ratio of [1.1,1.5,3,10])for(const er of [1,4,10])for(const frac of [0,.1,.5,.9,.95]){let a=solve({ratio,er,frac});assert(a.values[2]>=1-1e-14);near(a.rows[2][1],0,1e-8);near(a.rows[3][1],0,1e-8);assert(a.values[3]>0);if(frac>0)assert(a.values[0]>solve({ratio,er,frac:0}).values[0]);else near(a.values[0],a.values[1],1e-9);}
console.log('PASS '+n+' assertions');
