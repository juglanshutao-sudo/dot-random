const Wien=(()=>{
function response(p,q,r){let b=(p+1+q)/Math.sqrt(p*q),a=1/Math.sqrt(p*q),D=1-r*r,Br=b*r,den=D*D+Br*Br,real=a*r*Br/den,imag=a*r*D/den,max=1/(p+1+q),gain=Math.hypot(real,imag),phase=Math.atan2(imag,real)*180/Math.PI;return {r,gain,phase,real,imag,relative:gain/max,b,max}}
function solve(R1,C1,R2,C2,r){if(![R1,C1,R2,C2,r].every(Number.isFinite)||R1<.1||R1>100||R2<.1||R2>100||C1<1||C1>1000||C2<1||C2>1000||r<.01||r>100)throw Error('R 0.1–100 kΩ；C 1–1000 nF；频比0.01–100');let p=R1/R2,q=C2/C1,f0=1/(2*Math.PI*Math.sqrt(R1*1e3*R2*1e3*C1*1e-9*C2*1e-9)),a=response(p,q,r),root=Math.hypot(a.b,2),lo=2/(root+a.b),hi=1/lo;return {...a,p,q,f0,freq:r*f0,lo,hi,fl:f0*lo,fh:f0*hi}}
return {solve,response}
})();if(typeof module!=='undefined')module.exports=Wien;
