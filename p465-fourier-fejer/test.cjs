const assert=require('node:assert/strict'),M=require('./model');let count=0;function c(a,b,e=1e-11){assert.ok(Math.abs(a-b)<e);count++}function ok(v){assert.ok(v);count++}
c(M.exact(.5,0),1);c(M.exact(.5,.25),.5);c(M.exact(.5,.4),0);c(M.exact(.5,1),1);
for(let d of [.1,.25,.5,.75,.9])for(let n of [1,4,8,16,64,128]){let z=M.stats(d,n);ok(z.nearCount+z.farCount===2048);ok(z.rows[1].min>=-1e-12&&z.rows[1].max<=1+1e-12);for(let x of [-.5,-.37,0,.1,.25,.49]){const [s,f]=M.values(d,n,x);c(s,M.values(d,n,-x)[0]);c(f,M.values(d,n,-x)[1]);let mean=d;for(let i=1;i<=n;i++)mean+=M.values(d,i,x)[0];c(f,mean/(n+1));c(s,M.values(d,n,x+1)[0])}}
for(let v of [[0,1],[1,1],[.5,0],[.5,129],[.5,4.5]]){assert.throws(()=>M.stats(...v));count++}
console.log('PASS',count,'assertions: 30 parameter sets, evenness, periodicity, Fejér average identity, bounded Fejér, exact waveform and validation')
