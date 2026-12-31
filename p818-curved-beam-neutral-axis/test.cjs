const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const ri of [.2,.5,1,4,10,20])for(const z of [0,.1,.5,.9,1]){let a=solve({ri,z});assert(a.values[2]>0&&a.values[2]<.5);near(a.rows[2][1],0,1e-5);near(a.rows[3][1],1,1e-5);near(solve({ri,z:a.values[2]}).values[0],0,1e-9);assert(a.rows[0][1]>6&&a.rows[1][1]>-6);}
console.log('PASS '+n+' assertions');
