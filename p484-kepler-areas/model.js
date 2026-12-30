const Kepler=(()=>{
const tau=2*Math.PI;
function ecc(e,f){if(f===0)return 0;if(f===1)return tau;const M=tau*f;let lo=0,hi=tau;for(let i=0;i<64;i++){let mid=(lo+hi)/2;if(mid-e*Math.sin(mid)<M)lo=mid;else hi=mid}return (lo+hi)/2}
function solve(a,e,mu,f){if(![a,e,mu,f].every(Number.isFinite)||a<.2||a>5||e<0||e>.9||mu<.1||mu>10||f<0||f>1)throw Error('a0.2–5；e0–0.9；μ0.1–10；f0–1，输入须有限数');let E=ecc(e,f),M=tau*f,b=a*Math.sqrt((1-e)*(1+e)),x=a*(Math.cos(E)-e),y=b*Math.sin(E);if(f===0||f===1)y=0;let v=f===1?tau:(Math.atan2(y,x)+tau)%tau,r=Math.hypot(x,y),area=a*b*(E-e*Math.sin(E))/2,total=Math.PI*a*b,T=tau*Math.sqrt(a**3/mu);
 return {a,e,mu,f,E,M,v,b,x,y,r,area,total,T,t:T*f,res:E-e*Math.sin(E)-M,areafrac:area/total}}
return {ecc,solve,tau}
})();if(typeof module!=='undefined')module.exports=Kepler;
