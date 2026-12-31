const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const q of [-.95,-.8,-.25,0,.25,1,3])for(const n of [16,64,256])for(const dt of [.005,.025,.1]){let a=solve({q,n,dt});assert(a.values[0]>0&&a.values[1]>0);assert(a.rows[1][1]<.04);assert(a.rows[2][1]<.02);if(q<0)assert(a.values[0]>2*Math.PI);if(q>0)assert(a.values[0]<2*Math.PI);}near(solve({q:0,n:64,dt:.01}).values[0],2*Math.PI);assert(solve({q:3,n:256,dt:.005}).values[3]<0);
console.log('PASS '+n+' assertions');
