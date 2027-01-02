(function(global){
'use strict';
const c=(re,im=0)=>({re,im}),plus=(a,b)=>c(a.re+b.re,a.im+b.im),sub=(a,b)=>c(a.re-b.re,a.im-b.im);
function ratio(a,b){const d=b.re*b.re+b.im*b.im;return c((a.re*b.re+a.im*b.im)/d,(a.im*b.re-a.re*b.im)/d)}
const ispositive=x=>Number.isFinite(x)&&x>0;
function balance(Rx,L,R2,R3){if(![Rx,L,R2,R3].every(ispositive))throw new RangeError('positive unknown and ratio arms required');return {R4:R2*R3/Rx,C4:L/(R2*R3)}}
function solve({Rx,L,f,R2,R3,R4,C4}){
 if(![Rx,L,f,R2,R3,R4,C4].every(ispositive))throw new RangeError('positive parameters required');
 const w=2*Math.PI*f,Zx=c(Rx,w*L),Zp=ratio(c(R4),c(1,w*C4*R4));
 const Va=ratio(c(R2),plus(Zx,c(R2))),Vb=ratio(Zp,plus(c(R3),Zp)),Vd=sub(Va,Vb),mag=Math.hypot(Vd.re,Vd.im);
 return {Zx,Zp,Va,Vb,Vd,mag,phase:mag<1e-10?null:Math.atan2(Vd.im,Vd.re),inferredR:R2*R3/R4,inferredL:R2*R3*C4,Q:w*L/Rx};
}
const api={balance,solve};if(typeof module==='object')module.exports=api;else global.Model=api;
})(globalThis);
