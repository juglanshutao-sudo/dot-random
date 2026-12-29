"use strict";
function validate(tasks,horizon) {
 if(!Number.isInteger(horizon)||horizon<1||horizon>10000) throw Error("实验时长必须是 1–10000 的整数");
 if(!Array.isArray(tasks)||tasks.length<1||tasks.length>12) throw Error("需要 1–12 个任务");
 if(new Set(tasks.map(x=>x.name)).size!==tasks.length) throw Error("任务名称重复");
 for(const x of tasks) {
  if(typeof x.name!=="string"||!x.name.trim()||x.name.length>24||!Number.isInteger(x.period)||!Number.isInteger(x.cost)||x.cost<1||x.period<1||x.period>10000||x.cost>x.period) throw Error("每项需要名称，且 1≤C≤T≤10000，均为整数");
 }
}
function simulate(tasks,horizon,mode) {
 validate(tasks,horizon);
 if(!["EDF","RM"].includes(mode)) throw Error("未知调度策略");
 const jobs=[],active=[],trace=[],missed=[];
 let done=0,idle=0,releases=0;
 for(let t=0;t<=horizon;t++){
  for(let j=active.length-1;j>=0;j--)if(active[j].deadline<=t){missed.push({...active[j]});active.splice(j,1);}
  if(t===horizon)break;
  for(let i=0;i<tasks.length;i++)if(t%tasks[i].period===0){let task=tasks[i],job={id:i,release:t,deadline:t+task.period,remain:task.cost};jobs.push(job);active.push(job);releases++;}
  active.sort((a,b)=> (mode==="EDF"?a.deadline-b.deadline:tasks[a.id].period-tasks[b.id].period) || a.deadline-b.deadline || a.id-b.id || a.release-b.release);
  const job=active[0];
  if(job){trace.push(job.id);job.remain--;if(job.remain===0){done++;active.shift();}}
  else {trace.push(-1);idle++;}
 }
 const evaluated=jobs.filter(j=>j.deadline<=horizon).length;
 const evaluatedDone=jobs.filter(j=>j.deadline<=horizon&&j.remain===0).length;
 return {trace,missed,evaluated,evaluatedDone,done,releases,idle,pending:active.length,util:tasks.reduce((s,t)=>s+t.cost/t.period,0)};
}
function rng(seed){let s=(seed>>>0)||1;return()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s/4294967296;};}
function benchmark(seed,n=80) {
 if(!Number.isInteger(seed)||seed<0||seed>4294967295||!Number.isInteger(n)||n<1||n>500)throw Error("seed 范围 0–2³²−1，试验数 1–500");
 const random=rng(seed),rows=[],bins=[{name:"U≤0.77976",edf:0,rm:0,n:0},{name:"0.77976<U≤1",edf:0,rm:0,n:0},{name:"U>1",edf:0,rm:0,n:0}];
 for(let i=0;i<n;i++){
  const tasks=Array.from({length:3},(_,j)=>{let period=5+Math.floor(random()*16);return{name:"T"+(j+1),period,cost:1+Math.floor(random()*Math.min(period,5))};});
  const edf=simulate(tasks,400,"EDF"),rm=simulate(tasks,400,"RM"),u=edf.util;
  const row={i,tasks,u,edf:edf.missed.length,rm:rm.missed.length};rows.push(row);
  const b=bins[u<=3*(Math.pow(2,1/3)-1)+1e-12?0:u<=1+1e-12?1:2];
  b.n++;b.edf+=Number(row.edf>0);b.rm+=Number(row.rm>0);
 }
 return {seed,n,bins,rows,witness:rows.find(r=>r.edf===0&&r.rm>0)||null};
}
if(typeof module!=="undefined")module.exports={simulate,benchmark,validate};
