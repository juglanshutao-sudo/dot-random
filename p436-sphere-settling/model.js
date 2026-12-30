const Fall=(()=>{
function solve(rmm,rs,rf,mu,t){if(![rmm,rs,rf,mu,t].every(Number.isFinite)||rmm<.01||rmm>10||rs<500||rs>10000||rf<500||rf>2000||rs<=rf||mu<.0005||mu>10||t<0||t>10000)throw Error('参数越界；必须为有限数且球密度大于流体密度。');
 const r=rmm/1000,A=Math.PI*r*r,V=4*Math.PI*r*r*r/3,m=rs*V,F=(rs-rf)*V*9.81,b=6*Math.PI*mu*r,k=.5*rf*.44*A,s=F/b,n=Math.sqrt(F/k),ts=m/b,tn=m/Math.sqrt(F*k),sRe=2*rf*r*s/mu,nRe=2*rf*r*n/mu;
 const st={name:'Stokes',v:s,tau:ts,re:sRe,valid:sRe<=.1,vAt:s*(-Math.expm1(-t/ts)),t95:-Math.log(.05)*ts},nw={name:'Newton',v:n,tau:tn,re:nRe,valid:nRe>=1000&&nRe<=200000,vAt:n*Math.tanh(t/tn),t95:Math.atanh(.95)*tn};
 return {r,rs,rf,mu,t,A,V,m,F,b,k,gEff:F/m,rows:[st,nw]};
} function fraction(i,time,tau){return i===0?-Math.expm1(-time/tau):Math.tanh(time/tau)}
return {solve,fraction};
})();if(typeof module!=='undefined')module.exports=Fall;
