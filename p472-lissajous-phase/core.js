(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
function gcd(a,b){while(b){[a,b]=[b,a%b]}return a}
function make(fx,fy,phase,B){if(!Number.isInteger(fx)||fx<1||fx>12||!Number.isInteger(fy)||fy<1||fy>12||!Number.isFinite(phase)||Math.abs(phase)>180||!Number.isFinite(B)||B<.2||B>2)throw Error('频率为1–12整数 Hz，相位 −180°至180°，Y振幅0.2–2。');let g=gcd(fx,fy),T=1/g,phi=phase*Math.PI/180;
 const at=t=>({x:Math.sin(2*Math.PI*fx*t),y:B*Math.sin(2*Math.PI*fy*t+phi)});
 return {fx,fy,phase,B,g,T,a:fx/g,b:fy/g,at,closure:Math.hypot(at(0).x-at(T).x,at(0).y-at(T).y)}
}
return {gcd,make}
})
