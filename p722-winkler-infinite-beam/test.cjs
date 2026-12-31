const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const ei of [10,100,1000])for(const k of [1,40,1000])for(const force of [1,10,100])for(const x of [0,.4,2,20]){let p={ei,k,force,x},a=solve(p),b=solve({...p,x:-x});near(a.values[0],b.values[0]);near(a.values[1],b.values[1]);near(a.rows[1][1],force,.0001);assert(Math.abs(a.values[0])<=a.values[2]+1e-10);}let a=solve({ei:100,k:40,force:10,x:0});near(a.values[1],10*a.values[3]/4);
console.log('PASS '+n+' assertions');
