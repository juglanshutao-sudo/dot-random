(function(root,factory){if(typeof module==='object')module.exports=factory();else root.Model=factory()})(globalThis,()=>{
function validate(p){const rules={area:[.0001,100],f:[0,1],La:[.0001,5],Lb:[.0001,5],ka:[.0001,1000],kb:[.0001,1000],hh:[.01,10000],hc:[.01,10000],Th:[-273.15,1500],Tc:[-273.15,1500]};for(let [key,[min,max]] of Object.entries(rules)){if(typeof p[key]!=='number'||!Number.isFinite(p[key])||p[key]<min||p[key]>max)throw Error(key+' 参数无效，允许 '+min+' 至 '+max)}}
function solve(p){validate(p);let Aa=p.area*p.f,Ab=p.area*(1-p.f),Ga=p.ka*Aa/p.La,Gb=p.kb*Ab/p.Lb,coreG=Ga+Gb,Rcore=1/coreG,Rh=1/(p.hh*p.area),Rc=1/(p.hc*p.area),totalR=Rh+Rcore+Rc,Q=(p.Th-p.Tc)/totalR,T1=p.Th-Q*Rh,T2=p.Tc+Q*Rc,deltaCore=Q*Rcore,Qa=Ga*deltaCore,Qb=Gb*deltaCore,residual=Qa+Qb-Q,baseR=Rh+p.La/(p.ka*p.area)+Rc,baseQ=(p.Th-p.Tc)/baseR;
return{Aa,Ab,Ga,Gb,Ra:Ga>0?1/Ga:null,Rb:Gb>0?1/Gb:null,coreG,Rcore,Rh,Rc,totalR,Q,T1,T2,Qa,Qb,residual,baseR,baseQ,ratio:baseQ!==0?Q/baseQ:null,shareB:Q!==0?Gb/coreG:null,U:1/(p.area*totalR)}}
return{solve}
});
