const Fourier=(()=>{
function validate(d,n){if(!Number.isFinite(d)||d<.1||d>.9||!Number.isInteger(n)||n<1||n>128)throw Error('占空比0.1–0.9；N为1–128的整数')}
const wrap=x=>x>=-.5&&x<=.5?x:x-Math.floor(x+.5);
function exact(d,x){let z=Math.abs(wrap(x))-d/2;return Math.abs(z)<1e-12?.5:z<0?1:0}
function values(d,n,x){validate(d,n);x=wrap(x);let s=d,f=d;for(let k=1;k<=n;k++){let a=2*Math.sin(Math.PI*k*d)/(Math.PI*k)*Math.cos(2*Math.PI*k*x);s+=a;f+=(1-k/(n+1))*a}return [s,f]}
function stats(d,n){validate(d,n);const rows=[{min:Infinity,max:-Infinity,near:0,far:0},{min:Infinity,max:-Infinity,near:0,far:0}];let near=0,far=0,probes=[];
 for(let i=0;i<2048;i++){let x=(i+.5)/2048-.5,y=exact(d,x),a=values(d,n,x),zone=Math.abs(Math.abs(x)-d/2)<=.05?'near':'far';if(zone==='near')near++;else far++;
 for(let j=0;j<2;j++){let r=rows[j];r.min=Math.min(r.min,a[j]);r.max=Math.max(r.max,a[j]);r[zone]+=Math.abs(a[j]-y)}if(i%257===0)probes.push({x,y,s:a[0],f:a[1]})
 }
 for(let r of rows){r.near/=near;r.far/=far;r.overshoot=Math.max(0,r.max-1,-r.min)}return {d,n,nearCount:near,farCount:far,rows,probes}
}
function sweep(){let out=[];for(let d of [.1,.25,.5,.75,.9])for(let n of [1,4,8,16,64,128])out.push(stats(d,n));return out}
function summary(data){let count=key=>{let a=0,b=0,ties=0;for(let r of data){let delta=r.rows[0][key]-r.rows[1][key];if(Math.abs(delta)<=1e-12)ties++;else if(delta<0)a++;else b++}return {partialBetter:a,fejerBetter:b,ties}};return {samples:data.length,near:count('near'),far:count('far'),overshoot:count('overshoot'),maxPartial:Math.max(...data.map(d=>d.rows[0].overshoot)),maxFejer:Math.max(...data.map(d=>d.rows[1].overshoot))}}
return {validate,exact,values,stats,sweep,summary}
})();if(typeof module!=='undefined')module.exports=Fourier;
