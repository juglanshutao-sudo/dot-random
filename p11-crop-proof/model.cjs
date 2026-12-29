'use strict';
const clamp=(x,a,b)=>Math.min(Math.max(x,a),b);
function crop(W,H,ratio,fx=.5,fy=.5,safe=null){
 if(![W,H,ratio,fx,fy].every(Number.isFinite)||W<=0||H<=0||ratio<=0||fx<0||fx>1||fy<0||fy>1) throw Error('无效尺寸、比例或焦点');
 let w=Math.min(W,H*ratio),h=w/ratio;
 function place(length,extent,focus,q0,qLen){
   const max=length-extent,ideal=clamp(length*focus-extent/2,0,max);
   if(qLen===undefined)return ideal;
   let lo=Math.min(q0,q0+qLen-extent),hi=Math.max(q0,q0+qLen-extent);
   lo=clamp(lo,0,max);hi=clamp(hi,0,max);return clamp(ideal,lo,hi);
 }
 if(safe&&(![safe.x,safe.y,safe.w,safe.h].every(Number.isFinite)||safe.x<0||safe.y<0||safe.w<=0||safe.h<=0||safe.x+safe.w>W+1e-7||safe.y+safe.h>H+1e-7))throw Error('保护框超出原图');
 return{x:place(W,w,fx,safe?.x,safe?.w),y:place(H,h,fy,safe?.y,safe?.h),w,h}
}
function coverage(r,s){if(!s)return null;let x=Math.max(0,Math.min(r.x+r.w,s.x+s.w)-Math.max(r.x,s.x)),y=Math.max(0,Math.min(r.y+r.h,s.y+s.h)-Math.max(r.y,s.y));return clamp(x*y/(s.w*s.h),0,1)}
if(typeof module!=='undefined')module.exports={crop,coverage};
