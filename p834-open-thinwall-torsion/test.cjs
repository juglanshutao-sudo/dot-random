const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const h of [.5,1,2])for(const t of [.005,.01,.02,.025]){let a=solve({h,t});near(a.values[0],2*(1+h)*t**3/3);assert(a.values[1]>a.values[0]);assert(a.rows[0][1]<a.values[0]);assert(a.rows[1][1]<.06);if(t<=.0125){let b=solve({h,t:t*2});near(b.values[0]/a.values[0],8);near(b.values[1]/a.values[1],2);}}
console.log('PASS '+n+' assertions');
