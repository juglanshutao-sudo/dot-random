(function(root,factory){if(typeof module==='object')module.exports=factory();else root.Model=factory()})(globalThis,()=>{
function check(n,min,max,k){if(typeof n!=='number'||!Number.isFinite(n)||n<min||n>max)throw Error(k+' 参数无效，范围 '+min+'–'+max)}
function constants(p){check(p.R,.01,1e5,'R Ω');check(p.Lm,.001,1e4,'L mH');check(p.Cu,.001,1e6,'C μF');check(p.V,0,1000,'源电压 RMS');let R=p.R,L=p.Lm*.001,C=p.Cu*1e-6,w0=1/Math.sqrt(L*C),f0=w0/(2*Math.PI),disc=Math.hypot(R,2*Math.sqrt(L/C)),w1=2/(C*(disc+R)),w2=(disc+R)/(2*L),zeta=R/2*Math.sqrt(C/L),classification=Math.abs(zeta-1)<1e-12?'critical':zeta<1?'under':'over',fd=classification==='under'?f0*Math.sqrt(1-zeta*zeta):classification==='critical'?0:null;
return{R,L,C,f0,f1:w1/(2*Math.PI),f2:w2/(2*Math.PI),band:R/(L*2*Math.PI),Q:Math.sqrt(L/C)/R,zeta,classification,fd}}
function at(p,f){let c=constants(p);check(f,1e-15,1e20,'频率 Hz');let w=2*Math.PI*f,XL=w*c.L,XC=1/(w*c.C),X=XL-XC,Z=Math.hypot(c.R,X),phaseI=-Math.atan2(X,c.R)*180/Math.PI,gR=c.R/Z,gL=XL/Z,gC=XC/Z,I=p.V/Z,VR=I*c.R,VL=I*XL,VC=I*XC,P=I*I*c.R,Qvar=I*I*X,S=p.V*I;
return{f,XL,XC,X,Z,phaseI,gR,gL,gC,phaseR:phaseI,phaseL:phaseI+90,phaseC:phaseI-90,I,VR,VL,VC,P,Qvar,S,pf:gR,voltageResidual:Math.hypot(VR,VL-VC)-p.V}}
function sweep(p,selected){let c=constants(p),lo=Math.min(c.f0*.05,c.f1*.8,selected),hi=Math.max(c.f0*20,c.f2*1.2,selected),set=new Set([lo,hi,c.f0,c.f1,c.f2,selected]);for(let i=0;i<=220;i++)set.add(lo*(hi/lo)**(i/220));for(let i=0;i<=100;i++)set.add(c.f1+(c.f2-c.f1)*i/100);return [...set].sort((a,b)=>a-b).map(f=>at(p,f))}
return{constants,at,sweep}
});
