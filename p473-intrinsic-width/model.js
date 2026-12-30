const Model=(()=>{
function integer(s,lo,hi){if(typeof s!=='string'||!/^[1-9]\d*$/.test(s)||+s<lo||+s>hi)throw Error('必须为'+lo+'–'+hi+'整数 CSS px');return +s}
function config(parent,atoms,wrap){let w=integer(parent,80,640);if(typeof atoms!=='string'||typeof wrap!=='boolean')throw Error('内容宽度/换行选项无效');let a=atoms.split(',');if(a.length<1||a.length>6)throw Error('1–6个逗号分隔原子块');a=a.map(s=>integer(s.trim(),30,260));return{w,a,wrap}}
function expected(v){let max=v.a.reduce((a,b)=>a+b,0),min=v.wrap?Math.max(...v.a):max;return {min,max,fit:Math.min(max,Math.max(min,v.w))}}
return{config,expected}})();if(typeof module!=='undefined')module.exports=Model
