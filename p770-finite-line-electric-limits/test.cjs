const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const rho of [.1,.2,.5,1,2,5,10,20,100]){let a=solve({rho});near(a.values[0],2*Math.asinh(1/rho));assert(a.values[1]<a.values[2]&&a.values[1]<a.values[3]);assert(a.rows[1][1]<1e-5);assert(a.rows[2][1]<1e-5);}assert(solve({rho:.1}).rows[4][1]<.01);assert(solve({rho:100}).rows[3][1]<.001);
console.log('PASS '+n+' assertions');
