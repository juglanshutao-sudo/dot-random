const Model=(()=>{
function num(s,min,max){if(typeof s!=='string'||!/^(0|[1-9]\d*)$/.test(s)||+s<min||+s>max)throw Error('请输入'+min+'–'+max+'的整数');return+s}
function config(mode,width,pad){if(!['none','mandatory','proximity'].includes(mode))throw Error('无效吸附模式');return{mode,width:num(width,180,420),pad:num(pad,0,24)}}
function request(s){return num(s,0,1200)}
function snapPositions(starts,pad,max){if(!Array.isArray(starts)||!starts.length||starts.some(x=>!Number.isFinite(x))||!Number.isFinite(pad)||!Number.isFinite(max)||max<0)throw Error('无效几何');return starts.map(x=>Math.max(0,Math.min(max,x-pad)))}
function nearest(positions,x){let index=0;positions.forEach((p,i)=>{if(Math.abs(p-x)<Math.abs(positions[index]-x))index=i});return{value:positions[index],distance:Math.abs(positions[index]-x),index}}
return{config,request,snapPositions,nearest}})();if(typeof module!=='undefined')module.exports=Model
