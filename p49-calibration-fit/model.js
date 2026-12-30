(function(root,factory){if(typeof module==='object')module.exports=factory();else root.Model=factory()})(globalThis,()=>{
const median=a=>{if(!a.length)throw Error('无数据');let s=a.slice().sort((x,y)=>x-y),i=Math.floor(s.length/2);return s.length%2?s[i]:(s[i-1]+s[i])/2};
function parse(s){return s.trim().split(/\r?\n/).filter(x=>x.trim()).map((l,i)=>{let a=l.split(',').map(t=>t.trim());if(a.length!==2||a.some(x=>!x))throw Error('第'+(i+1)+'行须两列非空');return a.map(Number)})}
function fit(points){
if(!Array.isArray(points)||points.length<3||points.length>120)throw Error('须3–120组标定数据');if(points.some(p=>!Array.isArray(p)||p.length!==2||p.some(v=>typeof v!=='number'||!Number.isFinite(v)||Math.abs(v)>1e6)))throw Error('数据须有限，绝对值≤1e6');
let xs=points.map(p=>p[0]),ys=points.map(p=>p[1]),n=xs.length,min=Math.min(...xs),max=Math.max(...xs),span=max-min;if(span<1e-6)throw Error('参考 x 的跨度小于1e−6，无法稳定估计斜率');
let mx=xs.reduce((s,x)=>s+x,0)/n,my=ys.reduce((s,y)=>s+y,0)/n;
let xx=0,xy=0;for(let [x,y] of points){let u=x-mx;xx+=u*u;xy+=u*(y-my)}
let slope=xy/xx,intercept=my-slope*mx;
let slopes=[];for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){let dx=xs[j]-xs[i];if(dx!==0){let v=(ys[j]-ys[i])/dx;if(!Number.isFinite(v))throw Error('成对斜率溢出');slopes.push(v)}}
let s=median(slopes),b=median(points.map(p=>p[1]-s*p[0]));
const score=(slope,intercept)=>{let residuals=points.map(([x,y])=>y-(intercept+slope*x)),rmse=Math.hypot(...residuals)/Math.sqrt(n),mae=residuals.reduce((a,x)=>a+Math.abs(x),0)/n;if(![slope,intercept,rmse,mae].every(Number.isFinite))throw Error('拟合溢出');return{slope,intercept,residuals,rmse,mae}};
return {ols:score(slope,intercept),sen:score(s,b),pairs:slopes.length}
}
const truth=x=>2+1.5*x;
function synthetic(p){let {seed,k,amp,loc}=p;if(!Number.isInteger(seed)||seed<1||seed>4294967295||!Number.isInteger(k)||k<0||k>8||typeof amp!=='number'||!Number.isFinite(amp)||amp<0||amp>100||!['end','spread'].includes(loc))throw Error('合成参数非法：种子1–2³²−1、离群0–8、幅度0–100');
let state=seed>>>0;const rand=()=>{state=(Math.imul(1664525,state)+1013904223)>>>0;return state/4294967296};
let points=Array.from({length:21},(_,x)=>[x,truth(x)+.6*(rand()-.5)]);
let ids=loc==='end'?Array.from({length:k},(_,i)=>20-i):Array.from({length:21},(_,i)=>i);if(loc==='spread'){for(let i=20;i>0;i--){let j=Math.floor(rand()*(i+1));[ids[i],ids[j]]=[ids[j],ids[i]]}ids=ids.slice(0,k)}
for(let i of ids)points[i][1]+=amp;
return{points,outliers:ids.slice().sort((a,b)=>a-b)}
}
function truthRMSE(m){let e=[];for(let i=0;i<=40;i++){let x=i/2;e.push(m.intercept+m.slope*x-truth(x))}return Math.hypot(...e)/Math.sqrt(e.length)}
function experiment(){let rows=[];for(let seed=1;seed<=12;seed++)for(let k of [0,1,3,5])for(let amp of [3,9])for(let loc of ['end','spread']){let p={seed,k,amp,loc},d=synthetic(p),r=fit(d.points);rows.push({...p,olsTruth:truthRMSE(r.ols),senTruth:truthRMSE(r.sen),olsSlope:r.ols.slope,senSlope:r.sen.slope,olsTrain:r.ols.rmse,senTrain:r.sen.rmse,outliers:d.outliers.join(';')})}return rows}
return{parse,fit,synthetic,truth,truthRMSE,experiment}
});
