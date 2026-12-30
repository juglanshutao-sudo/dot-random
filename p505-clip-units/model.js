const Model=(()=>{
const boxes=[{x:40,y:30,w:140,h:100},{x:80,y:50,w:220,h:130}],modes=['objectBoundingBox','userSpaceOnUse'];
function num(v,lo,hi){if(typeof v!=='string'||!/^(0|[1-9]\d*)$/.test(v)||+v<lo||+v>hi)throw Error('请输入'+lo+'–'+hi+'整数百分比');return+v}
function config(x,y,w,h){return{x:num(x,0,90)/100,y:num(y,0,90)/100,w:num(w,10,100)/100,h:num(h,10,100)/100}}
function transform(v,b){return{x:b.x+b.w*v.x,y:b.y+b.h*v.y,w:b.w*v.w,h:b.h*v.h}}
function intersect(a,b){let x=Math.max(a.x,b.x),y=Math.max(a.y,b.y),r=Math.min(a.x+a.w,b.x+b.w),s=Math.min(a.y+a.h,b.y+b.h);return r>x+1e-9&&s>y+1e-9?{x,y,w:r-x,h:s-y}:null}
function geometry(v){return modes.flatMap(mode=>boxes.map((b,i)=>({mode,i,box:b,clip:transform(v,mode==='objectBoundingBox'?b:boxes[0]),visible:intersect(b,transform(v,mode==='objectBoundingBox'?b:boxes[0]))})))}
return{boxes,modes,config,transform,intersect,geometry}})();if(typeof module!=='undefined')module.exports=Model
