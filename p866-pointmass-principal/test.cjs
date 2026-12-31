const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const m of [.1,1,2,5])for(const x of [-1,0,1])for(const y of [.2,1,2]){let a=solve({m,x,y});assert(a.values[2]>0&&a.values[3]>=a.values[2]);near(a.rows[6][1],0);near(a.values[2]+a.values[3],a.rows[4][1]);near(a.values[0],-solve({m,x:-x,y}).values[0]);}near(solve({m:1,x:0,y:Math.sqrt(3)}).values[2],2);assert(solve({m:1,x:0,y:Math.sqrt(3)}).ang===null);
console.log('PASS '+n+' assertions');
