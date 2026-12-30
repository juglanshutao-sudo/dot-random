const Fiber=(()=>{
const rad=Math.PI/180;
function solve(n1,n2,n0,alpha){if(![n1,n2,n0,alpha].every(Number.isFinite)||![n1,n2,n0].every(v=>v>=1&&v<=3)||n1<=n2||alpha<0||alpha>89.9)throw Error('折射率1–3，必须n₁>n₂；入射角0–89.9°');
 let NA=Math.sqrt((n1-n2)*(n1+n2)),theta=Math.asin(n2/n1)/rad,phimax=Math.acos(n2/n1)/rad,accept=Math.asin(Math.min(1,NA/n0))/rad,p=n0*Math.sin(alpha*rad),margin=NA-p;
 // Input-angle comparisons at threshold use absolute 1e-12 tolerance.
 let entranceCritical=Math.abs(p-n1)<=1e-12,phi=p>n1+1e-12?null:entranceCritical?90:Math.asin(Math.min(1,p/n1))/rad,wall=phi===null?null:90-phi;
 let kind=phi===null?'端面全反射':entranceCritical?'端面临界（掠射）':Math.abs(margin)<=1e-12?'侧壁临界':margin>0?'几何可导引':'侧壁不满足全反射';
 return {n1,n2,n0,alpha,NA,theta,phimax,accept,p,margin,phi,wall,kind,full:NA>=n0}}
return {solve}
})();if(typeof module!=='undefined')module.exports=Fiber;
