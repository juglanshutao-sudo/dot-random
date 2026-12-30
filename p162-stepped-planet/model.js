(function(g){const n=(x,l,h)=>typeof x==='number'&&Number.isFinite(x)&&x>=l&&x<=h;
function solve(p){let {S,P,Q,R,unknown,s,r,c}=p;if(![S,P,Q,R].every(x=>n(x,8,400)&&Number.isInteger(x))||R!==S+P+Q||!['s','r','c'].includes(unknown)||!['s','r','c'].filter(x=>x!==unknown).every(k=>n(p[k],-5000,5000)))throw Error('齿数/已知转速无效；同模数阶梯轮要求R=S+P+Q');let K=S*Q/(P*R);
if(unknown==='c')c=(r+K*s)/(1+K);if(unknown==='r')r=c-K*(s-c);if(unknown==='s')s=c-(r-c)/K;let planet=c-S/P*(s-c),relS=s-c,relR=r-c,relP=planet-c,res1=S*relS+P*relP,res2=R*relR-Q*relP,tol=16*Number.EPSILON*Math.max(1,Math.abs(s),Math.abs(r),Math.abs(c),Math.abs(planet)),rigid=Math.abs(relS)<=tol&&Math.abs(relR)<=tol&&Math.abs(relP)<=tol;
return {p,K,s,r,c,planet,relS,relR,relP,res1,res2,rigid}}
const api={solve};if(typeof module!=='undefined')module.exports=api;else g.M=api})(globalThis)
