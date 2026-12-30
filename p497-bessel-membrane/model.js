const Bessel=(()=>{
const cache=new Map();function J(m,x,N=512){if(x===0)return m===0?1:0;const key=m+':'+N;let base=cache.get(key);if(!base){base=Array.from({length:N},(_,j)=>{let t=j*2*Math.PI/N;return [m*t,Math.sin(t)]});cache.set(key,base)}let sum=0;for(let [mt,s] of base)sum+=Math.cos(mt-x*s);return sum/N}
function validate(m,n){if(!Number.isInteger(m)||m<0||m>5||!Number.isInteger(n)||n<1||n>6)throw Error('m为0–5整数，n为1–6整数')}
function bisect(m,a,b,N){let l=J(m,a,N),r=J(m,b,N);if(l===0)return a;if(r===0)return b;if(l*r>0)return null;
 for(let i=0;i<48;i++){let mid=(a+b)/2,v=J(m,mid,N);if(v===0)return mid;if(v*l>0){a=mid;l=v}else b=mid}return (a+b)/2}
let rootsCache=new Map();
function brackets(m){if(rootsCache.has(m))return rootsCache.get(m);let roots=[],x=.05,v=J(m,x);for(let i=1;i<=349;i++){let y=.05+i*.1,w=J(m,y);if(v*w<0||w===0){let root=bisect(m,x,y,512);roots.push({a:x,b:y,root,res:Math.abs(J(m,root,512))});if(roots.length===6)break}x=y;v=w}if(roots.length!==6)throw Error('扫描未找到6个正根');rootsCache.set(m,roots);return roots}
function solve(m,n){validate(m,n);let all=brackets(m),b=all[n-1],root=b.root,beta=(n+m/2-.25)*Math.PI,corr=beta-(4*m*m-1)/(8*beta),conv=[16,32,64,128,256].map(N=>{let x=bisect(m,b.a,b.b,N);return {N,x,err:x===null?null:Math.abs(x-root)/root}});return {m,n,root,bracket:[b.a,b.b],res:b.res,beta,corr,errBeta:Math.abs(beta-root)/root,errCorr:Math.abs(corr-root)/root,conv,nodes:all.slice(0,n-1).map(x=>x.root/root)}}
function sweep(){let a=[];for(let m=0;m<=5;m++)for(let n=1;n<=6;n++)a.push(solve(m,n));return a}
function summary(data){return {count:data.length,correctionBetter:data.filter(r=>r.errCorr<r.errBeta).length,plainBetter:data.filter(r=>r.errBeta<r.errCorr).length,maxBeta:Math.max(...data.map(r=>r.errBeta)),maxCorr:Math.max(...data.map(r=>r.errCorr)),n1MaxBeta:Math.max(...data.filter(x=>x.n===1).map(r=>r.errBeta)),n6MaxBeta:Math.max(...data.filter(x=>x.n===6).map(r=>r.errBeta)),conv:[16,32,64,128,256].map((N,i)=>({N,found:data.filter(d=>d.conv[i].x!==null).length,maxErr:Math.max(...data.filter(d=>d.conv[i].x!==null).map(d=>d.conv[i].err))}))}}
return {J,solve,sweep,summary}
})();if(typeof module!=='undefined')module.exports=Bessel;
