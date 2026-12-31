const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const lam of [.1,1,10])for(const g of [.1,1,10])for(const x of [.01,.1,1,10,100]){let a=solve({lam,g,x});near(a.rows[2][1],0,1e-10);assert(a.values[0] <a.values[1]);assert(a.values[2]<-90&&a.values[2]>-270);assert(a.values[0]<=a.rows[1][1]+1e-10);}near(solve({lam:1,g:1,x:1}).values[0],.5);
console.log('PASS '+n+' assertions');
