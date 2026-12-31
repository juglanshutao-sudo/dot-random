const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
const a=solve({r:2,theta:0});near(a.values[0],2/3);near(a.values[1],.5);near(solve({r:3,theta:90}).values[0],0);
for(const r of [1.1,1.5,2,3,4,8,32,100,1e6])for(const t of [0,15,45,75,89.999999,90,90.000001,105,135,180]){let a=solve({r,theta:t}),b=solve({r,theta:180-t});near(a.values[0],-b.values[0],1e-8);near(a.values[1],-b.values[1],1e-8);if(t===90)assert(a.values[2]===null);else assert(Number.isFinite(a.values[2]));}
console.log('PASS '+n+' assertions');
