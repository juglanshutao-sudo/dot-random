(function(g){const n=(x,a,b)=>typeof x==='number'&&Number.isFinite(x)&&x>=a&&x<=b,mu0=4*Math.PI*1e-7;
function solve(p){let {mode,R1,I1,N1,R2,I2,N2,d,span}=p;if(!['single','double'].includes(mode)||!n(R1,1,50)||!n(R2,1,50)||!n(I1,-10,10)||!n(I2,-10,10)||!n(N1,1,100)||!n(N2,1,100)||!Number.isInteger(N1)||!Number.isInteger(N2)||!n(d,0,100)||!n(span,1,200))throw Error('参数无效或超出范围');let z1=mode==='single'?0:-d/2,z2=d/2;
const field=(R,I,N,z)=>1e6*mu0*I*N*(R/100)**2/(2*Math.hypot(R/100,z/100)**3);
function at(z){if(!n(z,-span,span))throw Error('观测点超出轴范围');let B1=field(R1,I1,N1,z-z1),B2=mode==='double'?field(R2,I2,N2,z-z2):0;return {z,B1,B2,B:B1+B2}}
return {p,z1,z2,at,center:at(0),samples:Array.from({length:401},(_,i)=>at((2*(i/400)-1)*span))}}
const api={solve};if(typeof module!=='undefined')module.exports=api;else g.M=api})(globalThis)
