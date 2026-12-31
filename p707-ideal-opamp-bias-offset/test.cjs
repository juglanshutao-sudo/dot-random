const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
let a=solve({r1:10,rf:100,rb:0,ip:.1,im:.12,vin:50});near(a.values[0],-488);near(a.values[3],2);for(const r1 of [1,10,100])for(const rf of [1,100,1000])for(const ip of [-1,0,.3,1])for(const im of [-1,0,.3,1]){let rb=r1*rf/(r1+rf),a=solve({r1,rf,rb,ip,im,vin:10});near(a.values[2],a.values[3]);near(a.rows[3][1],0,1e-10);}
console.log('PASS '+n+' assertions');
