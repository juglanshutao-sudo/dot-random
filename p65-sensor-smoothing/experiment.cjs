const fs=require('fs'),m=require('./model.js');let rows=[];
for(let seed=0;seed<16;seed++)for(const N of [5,15,45])for(const freq of [.5,2,8]){let a=m.run({seed,N,sigma:.6,freq});rows.push([seed,N,freq,a.noise.sma,a.noise.ema,a.stepRMSE.sma,a.stepRMSE.ema,a.sine.noisySMA,a.sine.noisyEMA,a.step.sma.t90,a.step.ema.t90,a.sine.sma.gain,a.sine.ema.gain]);}
fs.writeFileSync('evidence/paired.csv','seed,N,freq,noise_sma,noise_ema,step_sma,step_ema,sine_sma,sine_ema,t90_sma,t90_ema,gain_sma,gain_ema\n'+rows.map(r=>r.join(',')).join('\n')+'\n');
for(let k of [3,5,7]) console.log(['noise','step','sine'][(k-3)/2],rows.filter(r=>r[k]<r[k+1]).length,'SMA wins',rows.filter(r=>r[k]>r[k+1]).length,'EMA wins', 'means',rows.reduce((a,r)=>a+r[k],0)/rows.length,rows.reduce((a,r)=>a+r[k+1],0)/rows.length);
console.log('sine counterexamples',rows.find(r=>r[7]<r[8]),rows.find(r=>r[7]>r[8]));
