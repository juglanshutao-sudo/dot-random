const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const theta of [0,10,30,50])for(const mu of [0,.2,.6,1])for(const v of [0,.1,.8,2,4]){let a=solve({theta,mu,v});near(a.rows[3][1],0,1e-10);near(a.rows[4][1],0,1e-10);assert(a.values[0]>=0&&a.values[3]>0);assert(a.rows[0][1]===(Math.abs(a.values[2])<=mu+1e-12?1:0));if(a.values[1]!==null)assert(a.values[0]<=a.values[1]);}near(solve({theta:0,mu:.5,v:1}).values[1],Math.sqrt(.5));assert(solve({theta:50,mu:1,v:4}).values[1]===null);
assert(solve({theta:45,mu:1,v:2}).values[1]===null);assert(Number.isFinite(solve({theta:45,mu:.999999999999,v:2}).values[1]));
console.log('PASS '+n+' assertions');
