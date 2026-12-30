(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
function make(turns,r0,ratio){if(!Number.isInteger(turns)||turns<1||turns>6||!Number.isFinite(r0)||r0<1||r0>100||!Number.isFinite(ratio)||ratio<1.1||ratio>20)throw Error('圈数 1–6 整数；起始半径 1–100、末初半径比 1.1–20。');
 const T=turns*2*Math.PI,r1=r0*ratio,b=(r1-r0)/T,k=Math.log(ratio)/T;
 function at(type,t){if(!['a','l'].includes(type)||!Number.isFinite(t)||t<0||t>T+1e-12)throw Error('参数域错误');let r=type==='a'?r0+b*t:r0*Math.exp(k*t),dr=type==='a'?b:k*r,c=Math.cos(t),s=Math.sin(t);return {r,dr,x:r*c,y:r*s,dx:dr*c-r*s,dy:dr*s+r*c,angle:Math.atan2(r,dr)*180/Math.PI}}
 const F=r=>.5*(r*Math.hypot(r,b)+b*b*Math.asinh(r/b));
 return {T,r0,r1,b,k,increment:b*2*Math.PI,factor:Math.exp(k*2*Math.PI),at,length:type=>type==='a'?(F(r1)-F(r0))/b:type==='l'?(r1-r0)*Math.hypot(1,k)/k:NaN}
}return {make}
})
