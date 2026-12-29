'use strict';
function ranges(input,total){
 if(!Number.isInteger(total)||total<1||total>10000)throw Error('总页数须1–10000');
 if(input.trim()==='*')return Array.from({length:total},(_,i)=>i+1);
 const out=[],seen=new Set();
 for(const term of input.split(',')){
   const m=term.trim().match(/^(\d+)(?:\s*-\s*(\d+))?$/);if(!m)throw Error('页段格式无效：'+term);
   const a=Number(m[1]),b=m[2]===undefined?a:Number(m[2]);if(!Number.isSafeInteger(a)||!Number.isSafeInteger(b)||a<1||b<1||a>total||b>total)throw Error('页段越界：'+term);
   let step=a<=b?1:-1;for(let n=a;;n+=step){if(seen.has(n))throw Error('重复页 '+n+'（若有意复印请另起一行）');seen.add(n);out.push(n);if(n===b)break}
 }return out
}
function impose(text){
 if(text.length>200000)throw Error('工单过长');
 let sides=[],seen=new Set(),repeated=[],docs=new Map(),sources=0,groups=[];
 const blank=why=>sides.push({blank:true,why});
 const recto=why=>{if(sides.length%2)blank(why)};
 for(const [i,line] of text.split(/\r?\n/).entries()){
   if(!line.trim()||line.trim().startsWith('#'))continue;
   let fields=line.split('|').map(s=>s.trim());if(fields.length!==4||!fields[0])throw Error('第'+(i+1)+'行须4列');
   const [doc,ts,rs,mode]=fields;let total=Number(ts);
   if(!['recto','flow','single'].includes(mode))throw Error('第'+(i+1)+'行模式未知');
   if(docs.has(doc)&&docs.get(doc)!==total)throw Error('同一文档总页数不一致：'+doc);docs.set(doc,total);
   const pages=ranges(rs,total);if(sources+pages.length>10000)throw Error('输出源页上限10000');
   if(mode!=='flow')recto('新分册从正面开始');
   const start=sides.length+1;
   for(const p of pages){let k=JSON.stringify([doc,p]);if(seen.has(k))repeated.push({doc,page:p,line:i+1});seen.add(k);sides.push({blank:false,doc,page:p,line:i+1,mode});sources++;if(mode==='single')blank('单面打印留背')}
   groups.push({doc,start,end:sides.length,pages:pages.length,mode});
 }
 if(!sources)throw Error('至少一条有效工单');
 recto('末页背面留白');let sheets=[];
 for(let i=0;i<sides.length;i+=2)sheets.push({sheet:i/2+1,front:sides[i],back:sides[i+1]});
 return{sheets,groups,sources,blanks:sides.length-sources,repeated};
}
if(typeof module!=='undefined')module.exports={ranges,impose};
