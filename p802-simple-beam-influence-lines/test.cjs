const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const c of [.1,.2,.45,.5,.9])for(const x of [0,.1,.2,.45,.5,.9,1]){let a=solve({c,x});near(a.values[0]+a.values[1],1);near(a.values[2],x<=c?x*(1-c):c*(1-x));assert(a.values[2]>=-1e-12&&a.values[2]<=a.rows[2][1]+1e-12);if(x===c)assert(a.values[3]===null);else near(a.values[3],x<c?-x:1-x);}
console.log('PASS '+n+' assertions');
