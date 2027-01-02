(function(global){
'use strict';
// normalized state [p, Z_A u], convention exp(+jωt); layer propagates from right to left.
// [a,b,c,d] stands for [[a,jb],[jc,d]], all four real.
const mul=(x,y)=>[x[0]*y[0]-x[1]*y[2],x[0]*y[1]+x[1]*y[3],x[2]*y[0]+x[3]*y[2],x[3]*y[3]-x[2]*y[1]];
const layer=(z,d)=>[Math.cos(d),z*Math.sin(d),Math.sin(d)/z,Math.cos(d)];
function evalStack(f,z,s,N){
 if(![f,z,s,N].every(Number.isFinite)||f<0||z<=0||Math.abs(s)>=1||!Number.isInteger(N)||N<1||N>50) throw new RangeError('invalid normalized frequency, ratio, phase imbalance, or cell count');
 const da=Math.PI*f*(1+s)/2,db=Math.PI*f*(1-s)/2,cell=mul(layer(1,da),layer(z,db));
 const chi=(cell[0]+cell[3])/2,det=cell[0]*cell[3]+cell[1]*cell[2];
 let m=[1,0,0,1];
 for(let k=0;k<N;k++) m=mul(m,cell);
 const [a,b,c,d]=m,d2=(a+d)**2+(b+c)**2;
 const T=4/d2,R=((a-d)**2+(b-c)**2)/d2;
 const stop=Math.abs(chi)>1+1e-12,kRe=Math.abs(chi)<=1?Math.acos(chi):chi>0?0:Math.PI,kIm=Math.abs(chi)>1?Math.acosh(Math.abs(chi)):0;
 return {chi,det,T,R,kRe,kIm,stop,da,db};
}
const api={evalStack};if(typeof module==='object')module.exports=api;else global.Model=api;
})(globalThis);
