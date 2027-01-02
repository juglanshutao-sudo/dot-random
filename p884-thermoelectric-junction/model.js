(function(global){
'use strict';
// Heat Qa is positive OUT of thermal reservoir A (absorbed by module); Qb positive INTO B.
function solve({A,B,alpha,R,K,I}){
 if(![A,B,alpha,R,K,I].every(Number.isFinite)||A<=0||B<=0||alpha<0||R<=0||K<0)throw new RangeError('positive absolute temperatures and passive coefficients required');
 const delta=B-A,peltierA=alpha*A*I,peltierB=alpha*B*I,joule=I*I*R,conduction=K*delta;
 const Qa=peltierA-joule/2-conduction,Qb=peltierB+joule/2-conduction,V=alpha*delta+R*I,P=V*I;
 return {Qa,Qb,V,P,peltierA,peltierB,joule,conduction,entropy:Qb/B-Qa/A,cop:P>0&&Qa>0?Qa/P:null,Iopt:alpha*A/R};
}
const api={solve};if(typeof module==='object')module.exports=api;else global.Model=api;
})(globalThis);
