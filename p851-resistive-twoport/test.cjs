const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const a of [.1,1,10])for(const b of [.1,2,10])for(const c of [.1,1.5,10]){let s=solve({a,b,c});assert(s.values[3]>0);near(s.rows.at(-1)[1],0);for(let i=0;i<101;i++){assert(s.series[0][i]>0);near(s.series[0][i],s.series[1][i]);}}
console.log('PASS '+n+' assertions');
