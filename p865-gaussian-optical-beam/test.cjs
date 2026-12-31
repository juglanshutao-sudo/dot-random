const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const z of [-5,-2,-1,0,1,2,5])for(const r of [0,1,3,4]){let a=solve({z,r});near(a.values[0]**2*a.values[1],1);near(a.rows[2][1],1);near(a.values[2],-solve({z:-z,r}).values[2]);near(a.values[3],-solve({z:-z,r}).values[3]);if(z===0)near(a.series[0][50],1)}near(solve({z:1,r:0}).values[0],Math.SQRT2);
console.log('PASS '+n+' assertions');
