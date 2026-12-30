(function(g){const n=(x,l,h)=>typeof x==='number'&&Number.isFinite(x)&&x>=l&&x<=h;
function solve(p){const {A1,A2,F1,s1}=p;if(!n(A1,1,100)||!n(A2,1,100)||!n(F1,0,1000)||!n(s1,0,50))throw Error('参数无效或超出范围');let ratio=A2/A1,pressure=F1/(A1*1e-4),F2=F1*ratio,s2=s1/ratio,volume=A1*s1,volume2=A2*s2,work1=F1*s1/100,work2=F2*s2/100;return {p,ratio,pressure,F2,s2,volume,volume2,work1,work2,volumeResidual:volume-volume2,workResidual:work1-work2,pressureResidual:pressure-F2/(A2*1e-4)}}
const api={solve};if(typeof module!=='undefined')module.exports=api;else g.M=api})(globalThis)
