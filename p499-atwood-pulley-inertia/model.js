const Atwood=(()=>{
function solve(m1,m2,R,I){if(![m1,m2,R,I].every(Number.isFinite)||m1<.1||m1>10||m2<.1||m2>10||R<.01||R>1||I<0||I>1)throw Error('m₁/m₂0.1–10kg，R0.01–1m，I0–1kg·m²');let g=9.81,M=m1+m2,Me=I/(R*R),ratio=Me/M,factor=1/(1+ratio),a0=(m2-m1)*g/M,a=a0*factor,T1=m1*(g+a),T2=m2*(g-a),alpha=a/R,s=.1,v2=2*Math.abs(a)*s,drop=Math.abs(m2-m1)*g*s,ke=.5*(M+Me)*v2,torque=(T2-T1)*R-I*alpha;
return {m1,m2,R,I,g,M,Me,ratio,factor,a0,a,T1,T2,alpha,s,v2,drop,ke,torque,force1:T1-m1*g-m1*a,force2:m2*g-T2-m2*a,energy:drop-ke}}
return {solve}
})();if(typeof module!=='undefined')module.exports=Atwood;
