const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const t of [.7,.9,1,1.3,1.5])for(const a of [4,12,20])for(const b of [-5,0,2]){let s=solve({t,a,b});assert(s.values[3]>0);near(s.rows[3][1],0,1e-7);if(b===0||t===1)near(s.values[2],1);if(b<0)assert(s.values[2]<=1+1e-12);if(t>1)assert(s.values[1]>0);if(t<1)assert(s.values[1]<0);}
console.log('PASS '+n+' assertions');
