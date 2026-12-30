'use strict';
const SRT=(()=>{
 const MAX=99*3600000+59*60000+59999;
 const parseTime=s=>{let m=/^(\d{2}):([0-5]\d):([0-5]\d),(\d{3})$/.exec(s);return m?((+m[1]*60+ +m[2])*60+ +m[3])*1000+ +m[4]:null};
 const time=n=>{if(!Number.isSafeInteger(n)||n<0||n>MAX)throw Error('时间超出 00:00:00,000–99:59:59,999');return [Math.floor(n/3600000),Math.floor(n/60000)%60,Math.floor(n/1000)%60].map(v=>String(v).padStart(2,'0')).join(':')+','+String(n%1000).padStart(3,'0')};
 function parse(input){
  const raw=input.replace(/^\uFEFF/,'');
  const lines=raw.split(/\r?\n/);let blocks=[],start=0,off=0,positions=[];
  for(const l of lines){positions.push(off);off+=l.length+(raw.slice(off+l.length,off+l.length+2)==='\r\n'?2:1)}
  for(let i=0;i<=lines.length;i++){if(i===lines.length||lines[i].trim()===''){if(i>start){const chunk=lines.slice(start,i);let number=chunk[0],m=/^([0-9]{2}:[0-9]{2}:[0-9]{2},[0-9]{3})([ \t]+-->[ \t]+)([0-9]{2}:[0-9]{2}:[0-9]{2},[0-9]{3})[ \t]*$/.exec(chunk[1]||'');
    let a=m?parseTime(m[1]):null,b=m?parseTime(m[3]):null;let errors=[];
    if(!/^\d+$/.test(number)||Number(number)<1||!Number.isSafeInteger(Number(number)))errors.push('序号无效');
    if(a===null||b===null)errors.push('时间戳格式无效');
    else if(b<=a)errors.push('结束必须晚于开始');
    if(chunk.length<3)errors.push('缺少字幕正文');
    blocks.push({number,line:start+1,a,b,text:chunk.slice(2).join('\n'),errors,at:positions[start+1],timeLine:chunk[1],m});
 }start=i+1}}
 if(!raw.trim())return {blocks:[],issues:[{line:1,type:'error',message:'没有字幕条目'}]};
 const issues=[];let prev=null,maxEnd=-1;const seen=new Set();for(const x of blocks){
  x.errors.forEach(message=>issues.push({line:x.line,type:'error',message}));
  if(/^\d+$/.test(x.number)&&Number.isSafeInteger(Number(x.number))&&Number(x.number)>0){ const id=Number(x.number);if(seen.has(id))issues.push({line:x.line,type:'warn',message:'序号重复（按整数值）'});seen.add(id);}
  if(x.a!==null&&x.b!==null&&x.b>x.a){
   if(prev&&x.a<prev.a)issues.push({line:x.line,type:'warn',message:'开始时间倒序，请复核原字幕'});
   if(x.a<maxEnd)issues.push({line:x.line,type:'warn',message:'与此前字幕的结束时间重叠，请人工核对（不自动修改）'});
   maxEnd=Math.max(maxEnd,x.b);prev=x;
  }
 }
 return {blocks,issues};
 }
 function shift(input,delta){if(!Number.isSafeInteger(delta))throw Error('偏移必须是整数毫秒');let result=parse(input);if(result.issues.some(x=>x.type==='error'))throw Error('先修复格式/时间错误才可导出');let bom=input.startsWith('\uFEFF')?1:0;let out=input;for(const x of result.blocks.slice().reverse()){
  if(x.a+delta<0||x.b+delta>MAX)throw Error('偏移后超出范围：第 '+x.line+' 行；未改动任何条目');
  let at=x.at+bom;
  const newLine=time(x.a+delta)+x.m[2]+time(x.b+delta)+x.timeLine.slice(x.m[0].trimEnd().length);
  out=out.slice(0,at)+newLine+out.slice(at+x.timeLine.length);
 }return out}
 return {parseTime,time,parse,shift};
})();
if(typeof module!=='undefined')module.exports=SRT;
