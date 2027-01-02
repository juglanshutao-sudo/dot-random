(function(global){
'use strict';
// x is horizontal length from left support. y upward from low point; tangent points right.
function solve(L,h,w){
 if(![L,h,w].every(Number.isFinite)||L<=0||h<=0||w<=0)throw new RangeError('positive L,h,w required');
 const H=w*L*L/(8*h),RA=w*L/2,RB=RA,smax=4*h/L, length=L/2*(Math.hypot(1,smax)+Math.asinh(smax)/smax);
 function at(x){if(!Number.isFinite(x)||x<0||x>L)throw new RangeError('cut outside span');const V=w*(x-L/2),slope=V/H;return {x,y:4*h*(x/L-.5)**2,V,slope,T:Math.hypot(H,V),angle:Math.atan(slope)}}
 return {H,RA,RB,length,Tmax:Math.hypot(H,RA),at};
}
const api={solve};if(typeof module==='object')module.exports=api;else global.Model=api;
})(globalThis);
