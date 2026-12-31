const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const a of [1,3,10])for(const ratio of [1.1,2,10])for(const er of [1,10])for(const q of [-10,0,10])for(const rfrac of [0,.5,1]){let a0=solve({a,ratio,er,q,rfrac});assert(a0.values[0]>0&&a0.values[3]>=0);assert(a0.rows[2][1]<Math.max(1e-10,a0.values[3]*.001));if(rfrac===0)near(a0.rows[0][1],a0.values[1],1e-8);if(rfrac===1)near(a0.rows[0][1],0,1e-8);if(q===0)near(a0.values[3],0);}
console.log('PASS '+n+' assertions');
