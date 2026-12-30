const Model=(()=>{
const cases=[
{lang:'en',label:'等长词',text:'Four calm waves cross the quiet lake'},
{lang:'en',label:'短末词',text:'A tiny workshop builds a better hinge today'},
{lang:'en',label:'长短混合',text:'Measure every small variation before assembling the frame'},
{lang:'en',label:'超长词',text:'A microstructurecharacterization label needs room'},
{lang:'en',label:'短标题',text:'Quiet machines make thoughtful designs'},
{lang:'en',label:'较长段',text:'A patient maker checks each corner and records the results before the final inspection'},
{lang:'zh',label:'短标题',text:'风从纸上吹过小城的屋顶'},
{lang:'zh',label:'标点',text:'试着暂停，再观察每一次变化。'},
{lang:'zh',label:'并列短语',text:'精确测量、稳定校准与清晰记录'},
{lang:'zh',label:'较长标题',text:'从一张绘图开始理解机械结构中的力与运动'},
{lang:'zh',label:'带数字',text:'用24次测量记录一份完备的数据表'},
{lang:'zh',label:'长句',text:'清晨的工作台上摆着纸尺和小盒子，记录员慢慢核对数据，直到最后一组结果。'}
];
const widths=[160,220,300,420],fonts=['sans','serif'],sizes=[18,24],modes=['wrap','balance','pretty'];
function integer(v,lo,hi){if(typeof v!=='string'||!/^[1-9]\d*$/.test(v)||+v<lo||+v>hi)throw Error('请输入'+lo+'–'+hi+'整数');return+v}
function config(text,lang,width,font,size){if(typeof text!=='string'||text.length<1||text.length>160||text.trim()!==text||!/[A-Za-z0-9\u4e00-\u9fff]/.test(text)||!/^[A-Za-z0-9 .,:;?!'()\-\u4e00-\u9fff\u3001\u3002\uff0c\uff1f\uff01\uff1a\uff1b\u2014\u2026]+$/.test(text))throw Error('1–160单元的单段中英文字、数字、空格及限定常用标点，不含首尾空格/换行');if(!['zh','en'].includes(lang)||!fonts.includes(font))throw Error('仅支持指定语言/字体组');let px=integer(size,18,28);return{text,lang,width:integer(width,140,480),font,size:px,leading:px*1.5}}
function metrics(rects,leading,width,count){let lines=Array.from({length:count},()=>({left:Infinity,right:-Infinity}));for(let r of rects){let i=Math.floor((r.y+r.h/2)/leading);if(i<0||i>=count||r.w<0)throw Error('行坐标超出实验范围');lines[i].left=Math.min(lines[i].left,r.x);lines[i].right=Math.max(lines[i].right,r.x+r.w)}
if(lines.some(x=>!Number.isFinite(x.left)))throw Error('空行，不在本实验范围');lines=lines.map(x=>({...x,width:x.right-x.left}));let mean=lines.reduce((s,x)=>s+x.width,0)/count,variance=lines.reduce((s,x)=>s+(x.width-mean)**2,0)/count,overflow=Math.max(0,...lines.map(x=>Math.max(-x.left,x.right-width)));return{lines,count,mean,variance,last:lines.at(-1).width,lastRatio:lines.at(-1).width/width,overflow}}
function aggregate(data,mode){let rows=data.map(x=>x.results.find(r=>r.mode===mode));const avg=k=>rows.reduce((s,r)=>s+r.metrics[k],0)/rows.length;return{n:rows.length,variance:avg('variance'),lastRatio:avg('lastRatio'),count:avg('count'),overflow:rows.filter(x=>x.metrics.overflow>.5).length}}
return{cases,widths,fonts,sizes,modes,config,metrics,aggregate}})();if(typeof module!=='undefined')module.exports=Model
