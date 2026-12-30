(function(g){const n=(x,l,h)=>typeof x==='number'&&Number.isFinite(x)&&x>=l&&x<=h;
function solve(p){const {Vs,R1,R2,R3,R4,pct}=p;if(!n(Vs,0,30)||![R1,R2,R3,R4].every(x=>n(x,.1,1000000))||!n(pct,-50,100))throw Error('参数无效或超范围');let vl=Vs*R2/(R1+R2),base=Vs*(R2*R3-R1*R4)/((R1+R2)*(R3+R4)),balance=R2*R3/R1,balanced=Math.abs(R2*R3-R1*R4)<=4*Number.EPSILON*Math.max(Math.abs(R2*R3),Math.abs(R1*R4)),sensitivity=-Vs*R3/(R3+R4)**2;
function at(pct){if(!n(pct,-50,100))throw Error('变化比例超范围');let deltaR=R4*pct/100,r4=R4+deltaR,vr=Vs*r4/(R3+r4),delta=-Vs*R3*deltaR/((R3+R4)*(R3+r4)),out=Vs*(R2*R3-R1*r4)/((R1+R2)*(R3+r4)),linear=sensitivity*deltaR;return {pct,r4,vl,vr,delta,out,linear,error:delta-linear}}
return {p,base,balance,balanced,sensitivity,at,current:at(pct),samples:Array.from({length:301},(_,i)=>at(-50+i/2))}}
const api={solve};if(typeof module!=='undefined')module.exports=api;else g.M=api})(globalThis)
