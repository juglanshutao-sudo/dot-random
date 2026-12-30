(function(g){const n=(x,l,h)=>typeof x==='number'&&Number.isFinite(x)&&x>=l&&x<=h;
function solve(p){const {R,L,J,b,K,V,T,duration}=p;if(!n(R,.01,100)||!n(L,.001,10)||!n(J,.001,10)||!n(b,0,10)||!n(K,0,10)||!n(V,-100,100)||!n(T,-10,10)||!n(duration,.01,60)||R*b+K*K<1e-8)throw Error('参数越界、无效或缺少稳态恢复力（Rb+K²过小）');
const D=R*b+K*K,iInf=(b*V+K*T)/D,wInf=(K*V-R*T)/D;
const A=-R/L,B=-K/L,C=K/J,E=-b/J,mu=(A+E)/2,delta=(A-E)**2/4+B*C,det=D/(L*J);
let kind=delta>0?'实根':delta<0?'复根':'重根';
function at(t){if(!Number.isFinite(t)||t<0||t>duration)throw Error('时间超界');let c,s;
if(delta>0){const r=Math.sqrt(delta),lo=mu-r,hi=det/lo,z1=Math.exp(hi*t),z2=Math.exp(lo*t);c=(z1+z2)/2;s=z1*(-Math.expm1(-2*r*t))/(2*r)}
else if(delta<0){const r=Math.sqrt(-delta);c=Math.exp(mu*t)*Math.cos(r*t);s=Math.exp(mu*t)*Math.sin(r*t)/r}
else {c=Math.exp(mu*t);s=t*c}
const i=t===0?0:iInf-c*iInf-s*((A-mu)*iInf+B*wInf),w=t===0?0:wInf-c*wInf-s*(C*iInf+(E-mu)*wInf);
const di=(V-R*i-K*w)/L,dw=(K*i-b*w-T)/J,Pin=V*i,loss=R*i*i+b*w*w,Pload=T*w,store=L*i*di+J*w*dw;return {t,i,w,rpm:w*60/(2*Math.PI),di,dw,Pin,loss,Pload,store,balance:Pin-loss-Pload-store,torque:K*i,emf:K*w}}
return {p,iInf,wInf,kind,at,samples:Array.from({length:801},(_,i)=>at(duration*(i/800)))};}
const api={solve};if(typeof module!=='undefined')module.exports=api;else g.M=api})(globalThis)
