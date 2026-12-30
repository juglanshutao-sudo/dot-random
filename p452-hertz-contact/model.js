const Hertz=(()=>{
function solve(rmm,F,E1,v1,E2,v2){if(![rmm,F,E1,v1,E2,v2].every(Number.isFinite)||rmm<1||rmm>100||F<0||F>1000||E1<1||E1>400||E2<1||E2>400||v1<0||v1>.49||v2<0||v2>.49)throw Error('输入非法或超出规定范围');let R=rmm/1000,E=1/((1-v1*v1)/(E1*1e9)+(1-v2*v2)/(E2*1e9));if(F===0)return {R,F,E,a:0,delta:0,p0:0,mean:0,k:0,ratio:0,forceIntegral:0,back:0,small:true,contact:false};let a=Math.cbrt(3*F*R/(4*E)),delta=a*a/R,p0=3*F/(2*Math.PI*a*a),mean=F/(Math.PI*a*a),k=2*E*a,ratio=a/R,back=4/3*E*Math.sqrt(R)*delta**1.5;
 // r/a=sin u, integrates normalized radial pressure with smooth Simpson integrand.
 let n=128,du=Math.PI/2/n,sum=0;for(let j=0;j<=n;j++){let u=j*du,term=Math.sin(u)*Math.cos(u)**2;sum+=term*(j===0||j===n?1:j%2?4:2)}let forceIntegral=2*Math.PI*p0*a*a*sum*du/3;
 return {R,F,E,a,delta,p0,mean,k,ratio,forceIntegral,back,small:ratio<=.05,contact:true}}
function p(z,u){if(!Number.isFinite(u)||u<0||u>1)throw Error('归一化半径0–1');return z.p0*Math.sqrt((1-u)*(1+u))}
return {solve,p}
})();if(typeof module!=='undefined')module.exports=Hertz;
