const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const T of [200,300,1000,5800,10000])for(const n of [64,128,256,1024]){let a=solve({T,n});near(a.rows[0][1],2.821439372,1e-8);near(a.rows[1][1],4.965114232,1e-8);assert(a.values[2]>a.values[1]);near(a.values[3],4.965114232/2.821439372,1e-8);assert(Math.abs(a.rows[2][1]-1)<.002);assert(Math.abs(a.rows[3][1]-1)<.002);}
console.log('PASS '+n+' assertions');
