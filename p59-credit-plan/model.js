'use strict';
const Plan=(()=>{
 const dec=(v,label)=>{v=String(v);if(!/^\d{1,3}(?:\.\d{1,2})?$/.test(v))throw Error(label+'须为非负学分，最多三位整数、两位小数');let [a,b='']=v.split('.');return +a*100+ +b.padEnd(2,'0')};
 const fmt=v=>(v/100).toFixed(2).replace(/\.?0+$/,'');
 function parse(text){let lines=text.split(/\r?\n/).filter(s=>s.trim());if(!lines.length||lines.length>300)throw Error('课程数量须为 1–300');let map=new Map();
 for(let i=0;i<lines.length;i++){let r=lines[i].split('|').map(s=>s.trim());if(r.length!==5)throw Error('第 '+(i+1)+' 条需5列：编号|名称|学分|先修|学期');let [id,name,c,p,t]=r;
 if(!/^[A-Za-z0-9_-]{1,32}$/.test(id)||!name)throw Error('第 '+(i+1)+' 条编号/名称无效');if(map.has(id))throw Error('重复编号 '+id);
 let credit=dec(c,'学分');if(!credit)throw Error(id+' 学分必须大于0');if(!/^(?:-|0|[1-8])$/.test(t))throw Error(id+' 学期须为 - 或0–8');let prereq=p==='-'||p===''?[]:p.split(',').map(s=>s.trim());if(prereq.some(s=>!/^[A-Za-z0-9_-]{1,32}$/.test(s)))throw Error(id+' 先修编号格式错误');
 map.set(id,{id,name,credit,prereq:[...new Set(prereq)],term:t==='-'?null:+t});
 }return map}
 function cycles(map){let index=0,indices=new Map(),low=new Map(),stack=[],inStack=new Set(),out=new Set();
 function visit(id){indices.set(id,index);low.set(id,index++);stack.push(id);inStack.add(id);
 for(const p of map.get(id).prereq){if(!map.has(p))continue;if(!indices.has(p)){visit(p);low.set(id,Math.min(low.get(id),low.get(p)))}else if(inStack.has(p))low.set(id,Math.min(low.get(id),indices.get(p)))}
 if(low.get(id)===indices.get(id)){let s=[],x;do{x=stack.pop();inStack.delete(x);s.push(x)}while(x!==id);if(s.length>1||map.get(id).prereq.includes(id))s.forEach(x=>out.add(x))}
 }for(const k of map.keys())if(!indices.has(k))visit(k);return out;}
 function audit(text,target,cap){const courses=parse(text),goal=dec(target,'目标学分'),max=dec(cap,'学期上限');if(!goal||!max)throw Error('目标与学期上限必须大于0');let cyclic=cycles(courses),memo=new Map();
 function verify(id){if(memo.has(id))return memo.get(id);const c=courses.get(id),issues=[];if(cyclic.has(id))issues.push('位于先修循环');
 for(const pid of c.prereq){const p=courses.get(pid);if(!p){issues.push('未知先修 '+pid);continue}
 if(c.term===null)continue;
 if(p.term===null){issues.push('先修未排 '+pid);continue}
 if(c.term===0?p.term>0:p.term>=c.term){issues.push('先修必须较早完成 '+pid);continue}
 if(cyclic.has(pid)||(!cyclic.has(id)&&!verify(pid).valid))issues.push('先修自身无效 '+pid);
 }
 let valid=c.term!==null&&!issues.length;let r={...c,issues,valid};memo.set(id,r);return r;
 }
 const rows=[...courses.keys()].map(verify);let terms=Array.from({length:9},(_,term)=>({term,scheduled:rows.filter(r=>r.term===term).reduce((s,r)=>s+r.credit,0),validCredit:rows.filter(r=>r.term===term&&r.valid).reduce((s,r)=>s+r.credit,0)}));terms=terms.map(t=>({...t,over:t.term>0&&t.scheduled>max}));
 const earned=terms[0].validCredit,projected=terms.slice(1).reduce((s,t)=>s+t.validCredit,0),remaining=Math.max(0,goal-earned-projected),issueCount=rows.filter(r=>r.issues.length).length;
 return {rows,terms,goal,max,earned,projected,remaining,cycle:[...cyclic],issueCount,planValid:!issueCount&&!terms.some(t=>t.over)&&remaining===0}
 }
 return {dec,fmt,parse,cycles,audit};
})();
if(typeof module!=='undefined')module.exports=Plan;
