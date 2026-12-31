const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const alpha of [0,10,20,40])for(const mu of [0,.2,.5,.8]){let a=solve({alpha,mu,force:0});let lo=solve({alpha,mu,force:a.values[0]}),hi=solve({alpha,mu,force:a.values[1]});near(lo.values[2],mu,1e-11);near(hi.values[2],-mu,1e-11);assert(lo.rows[0][1]&&hi.rows[0][1]);assert(a.rows[1][1]===(mu>=Math.tan(alpha*Math.PI/180)-1e-12?1:0));assert(a.values[0]<=a.values[1]);}
console.log('PASS '+n+' assertions');
