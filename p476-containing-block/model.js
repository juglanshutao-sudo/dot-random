const Model=(()=>{
function offset(v){if(typeof v!=='string'||!/^(0|[1-9]\d*)$/.test(v)||+v>80)throw Error('偏移为0–80整数（px 或 %）');return+v}
function config(po,pi,to,ti,unit,left,top){if(typeof po!=='boolean'||typeof pi!=='boolean'||!['none','identity','move'].includes(to)||!['none','identity','move'].includes(ti)||!['px','pct'].includes(unit))throw Error('输入选项无效');return{po,pi,to,ti,unit,left:offset(left),top:offset(top),cb:pi||ti!=='none'?'inner':po||to!=='none'?'outer':'stage'}}
function expected(v,r){let dx=v.unit==='px'?v.left:(r.w-2*r.border)*v.left/100,dy=v.unit==='px'?v.top:(r.h-2*r.border)*v.top/100;return{x:r.x+r.border+dx,y:r.y+r.border+dy}}
return{config,expected}})();if(typeof module!=='undefined')module.exports=Model
