const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const h of [.5,1,2])for(const th of [.005,.01,.025])for(const tv of [.005,.02,.025])for(const t of [-2,0,1,2]){let a=solve({h,th,tv,t}),b=solve({h,th,tv,t:-t});assert(a.values[0]>0);near(a.values[1]*th,a.values[2]*tv);near(a.values[1],-b.values[1]);near(a.rows[2][1],a.rows[3][1],1e-8);if(th===tv)near(a.values[0],4*h*h*th/(2*(1+h)));}
console.log('PASS '+n+' assertions');
