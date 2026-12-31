const {solve}=require('./model.js');let n=0;function assert(x){n++;if(!x)throw Error('assertion '+n)}function near(a,b,t=1e-10){assert(Number.isFinite(a)&&Math.abs(a-b)<=t)}
for(const r of [.1,.5,1,2,10])for(let code=0;code<16;code++){let a=solve({code,r});near(a.rows[1][1],0);near(a.rows[2][1],0);near(a.values[1],code/16*r/(r+1));if(code)assert(a.values[1]<a.values[0]);let sum=0;for(let i=0;i<4;i++)if((code>>(3-i))&1)sum+=a.rows[7+i][1];near(sum,a.values[1]);}
console.log('PASS '+n+' assertions');
