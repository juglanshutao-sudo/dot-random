'use strict';
const ScreenLab=(()=>{
 const val=(x,k,min,max,int=false)=>{if(typeof x==='string'&&!x.trim())throw Error(k+' 不能为空');let v=Number(x);if(!Number.isFinite(v)||v<min||v>max||(int&&!Number.isInteger(v)))throw Error(k+' 需在 '+min+'–'+max+(int?' 的整数':'')+' 内');return v;};
 function gcd(a,b){while(b)[a,b]=[b,a%b];return a}
 function calc(o){
  const scale=val(o.scale,'缩放百分比',25,800)/100,mode=o.mode;
  if(!['diag','ppi','size','ratio'].includes(mode))throw Error('未知计算模式');
  let w,h,diagonal,wi,hi,targetPPI=null,estimate=false;
  if(mode==='ratio'){
    diagonal=val(o.diag,'对角英寸',.1,500);const a=val(o.ra,'比例宽',.01,1000),b=val(o.rb,'比例高',.01,1000),p=val(o.ppi,'目标 PPI',1,10000);const d=Math.hypot(a,b);wi=diagonal*a/d;hi=diagonal*b/d;w=val(Math.round(wi*p),'估算宽像素',1,65536,true);h=val(Math.round(hi*p),'估算高像素',1,65536,true);estimate=true;targetPPI=p;
  }else{
    w=val(o.w,'原生宽像素',1,65536,true);h=val(o.h,'原生高像素',1,65536,true);
    if(mode==='size'){wi=val(o.cmW,'可见宽厘米',.01,1270)/2.54;hi=val(o.cmH,'可见高厘米',.01,1270)/2.54;diagonal=Math.hypot(wi,hi)}
    else{const pd=Math.hypot(w,h);diagonal=mode==='ppi'?pd/val(o.ppi,'PPI',1,10000):val(o.diag,'对角英寸',.1,500);wi=diagonal*w/pd;hi=diagonal*h/pd}
  }
  const ppiX=w/wi,ppiY=h/hi,diagPPI=Math.hypot(w,h)/diagonal;
  if(![wi,hi,diagonal,ppiX,ppiY,diagPPI].every(Number.isFinite)||wi<=0||hi<=0)throw Error('尺寸无法推算');
  const d=gcd(w,h),nonSquare=Math.abs(ppiX-ppiY)/Math.max(ppiX,ppiY)>.005;
  return {mode,w,h,wi,hi,cmW:wi*2.54,cmH:hi*2.54,diagonal,ppiX,ppiY,diagPPI,targetPPI,estimate,nonSquare,ratioW:w/d,ratioH:h/d,scale,logicalW:w/scale,logicalH:h/scale,pitchX:25.4/ppiX,pitchY:25.4/ppiY,width100:100*scale/ppiX*25.4,height100:100*scale/ppiY*25.4};
 }
 return {calc,gcd};
})();
if(typeof module!=='undefined')module.exports=ScreenLab;
