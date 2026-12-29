"use strict";
const methods=["bisect","secant","hybrid"];
const kinds=["cubic","exp","tangent","jump"];
function fOf(kind,r){
 if(!kinds.includes(kind)||!Number.isFinite(r)||Math.abs(r)>10)throw Error("函数或参数越界");
 return x=>{if(!Number.isFinite(x)||Math.abs(x)>40)throw Error("迭代点越出可信计算域 [-40,40]");let z=x-r;
 return kind==="cubic"?z*z*z:kind==="exp"?Math.exp(x)-Math.exp(r):kind==="tangent"?z*z:(x<r?-1:1);};
}
function solve(kind,r,a,b,method,xtol=1e-6,ftol=1e-6,maxIter=80){
 if(!methods.includes(method)||![a,b].every(Number.isFinite)||a>=b||a< -40||b>40||!Number.isFinite(xtol)||xtol<1e-12||xtol>1||!Number.isFinite(ftol)||ftol<1e-12||ftol>1||!Number.isInteger(maxIter)||maxIter<1||maxIter>200)throw Error("区间、容差或迭代数不合法");
 let f=fOf(kind,r),trace=[],evaluations=0,x=null,fx=null;
 const calc=(t,step)=>{let v=f(t);if(!Number.isFinite(v))throw Error("函数值非有限");evaluations++;x=t;fx=v;trace.push({x:t,fx:v,step});return v;};
 const done=(status,reason)=>({method,status,reason,x,fx,evaluations,trace,truth:kind==="jump"?null:r,error:kind==="jump"||x===null?null:Math.abs(x-r)});
 try{
 let fa=calc(a,"起点"),fb=calc(b,"起点");
 if(fa===0){x=a;fx=fa;return done("success","左端点恰为根");}
 if(fb===0)return done("success","右端点恰为根");
 if(method!=="secant"&&Math.sign(fa)===Math.sign(fb))return done("failed","端点无变号；方法不适用");
 for(let i=0;i<maxIter;i++){
  if(method==="secant"){
   let d=fb-fa;if(d===0)return done("failed","割线斜率为零");
   let c=b-fb*(b-a)/d,fc=calc(c,"割线");
   if(fc===0||(Math.abs(c-b)<=xtol&&Math.abs(fc)<=ftol))return done("success","函数残差及步长满足，或恰为零");
   a=b;fa=fb;b=c;fb=fc;continue;
  }
  let width=b-a,c=a+width/2,step="二分";
  if(method==="hybrid"){
   let s=b-fb*(b-a)/(fb-fa);
   if(s>a+.25*width&&s<b-.25*width){c=s;step="保护割线";}
  }
  let fc=calc(c,step);
  if(fc===0)return done("success","函数值恰为零");
  if(Math.max(c-a,b-c)<=xtol&&Math.abs(fc)<=ftol)return done("success","候选点距两端最大距离与残差满足");
  if(c===a||c===b)return done("failed","浮点停滞，无法缩小区间");
  if(Math.sign(fc)===Math.sign(fa)){a=c;fa=fc;}else{b=c;fb=fc;}
 }
 return done("failed","达到迭代上限");
 }catch(e){return done("failed",e.message);}
}
function experiment(maxIter=80){
 let rows=[];
 for(let kind of kinds)for(let r of [-2.3,-.7,.13,1.8,3.7])for(let [l,h] of [[.1,2],[2,.1],[.7,1.4],[3,3]]){
  for(let method of methods){let z=solve(kind,r,r-l,r+h,method,1e-6,1e-6,maxIter);rows.push({kind,r,a:r-l,b:r+h,method,status:z.status,reason:z.reason,evaluations:z.evaluations,error:z.error,verified:z.status==="success"&&z.error!==null&&z.error<=1e-5});}
 }
 let summary=kinds.map(kind=>({kind,methods:methods.map(method=>{let s=rows.filter(x=>x.kind===kind&&x.method===method),success=s.filter(x=>x.verified);return{method,n:s.length,verified:success.length,reported:s.filter(x=>x.status==="success").length,meanEvaluations:success.length?success.reduce((a,x)=>a+x.evaluations,0)/success.length:null};})}));
 return{rows,summary};
}
if(typeof module!=="undefined")module.exports={fOf,solve,experiment,methods,kinds};
