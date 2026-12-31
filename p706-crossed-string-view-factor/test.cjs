const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
near(solve({w1:1,w2:1,h:1,offset:0}).values[0],Math.sqrt(2)-1);for(const w1 of [.5,1,4])for(const w2 of [.5,2,4])for(const h of [.5,2,4])for(const offset of [-3,0,3]){let a=solve({w1,w2,h,offset});assert(a.values[0]>=0&&a.values[0]<=1);near(a.values[0],a.values[1],.0002);near(w1*a.values[0],w2*a.values[2]);}
console.log('PASS '+n+' assertions');
