const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const q of [.2,.5,1,Math.PI/2,1.58,3.6,5,8]){let a=solve({q});assert(a.states.length>=1);assert(a.values[1]<0);assert(a.rows.at(-1)[1]<1e-9);for(let i=0;i<a.states.length;i++){assert(a.states[i].E<0);if(i)assert(a.states[i].E>a.states[i-1].E)}}near(solve({q:Math.PI/2}).values[0],1);near(solve({q:1.58}).values[0],2);
for(const n of [1,2,3,4])for(const eps of [1e-8,1e-10,1e-12]){let q=n*Math.PI/2+eps,a=solve({q});assert(a.states.length===n+1);let e=a.states.at(-1);assert(e.k>0&&e.E<0);assert(Math.abs(e.k/(q*eps)-1)<.001);}
console.log('PASS '+n+' assertions');
