(function(g){const SIGMA=5.670374419e-8;
function solve(env,eps,q){if(!Number.isFinite(env)||env<50||env>2000||!Number.isFinite(eps)||eps<.01||eps>1||!Number.isFinite(q)||Math.abs(q)>1e7)throw Error('环境温度50–2000 K、ε=0.01–1、热通量±10⁷ W/m²');let scale=SIGMA*eps*env**4,u=q/scale,h=4*scale/env,linearDelta=q/h,linear=env+linearDelta;
if(q< -scale)return {env,eps,q,scale,u,h,linearDelta,linear,status:'impossible',T:null,delta:null,error:null,relativeDeltaError:null};
let ratio=(scale+q)/scale,d=q===-scale?-1:u<-.5?Math.pow(ratio,.25)-1:Math.expm1(.25*Math.log1p(u)),delta=env*d,T=q===-scale?0:u<-.5?env*Math.pow(ratio,.25):env+delta,error=env*d*d*(1.5+d+.25*d*d),relativeDeltaError=delta===0?null:Math.abs(d)*(1.5+d+.25*d*d);return {env,eps,q,scale,u,h,linearDelta,linear,status:q===-scale?'zeroK':'valid',T,delta,error,relativeDeltaError}}
let api={solve,SIGMA};if(typeof module!=='undefined')module.exports=api;else g.Model=api})(globalThis)
