"use strict";
const policies=["FCFS","SJF","HRRN"];
function validate(jobs,horizon){
 if(!Array.isArray(jobs)||jobs.length<1||jobs.length>300||!Number.isInteger(horizon)||horizon<1||horizon>1000000)throw Error("需1–300个作业及合法观察窗");
 if(new Set(jobs.map(j=>j.id)).size!==jobs.length)throw Error("作业名重复");
 if(!jobs.every(j=>typeof j.id==="string"&&j.id.trim()&&j.id.length<=30&&Number.isInteger(j.arrival)&&j.arrival>=0&&j.arrival<=100000&&Number.isInteger(j.service)&&j.service>=1&&j.service<=10000))throw Error("时间为整数，arrival 0–10⁵、service 1–10⁴；作业名非空");
}
function parse(text,horizon){
 let lines=text.trim().split(/\r?\n/);if(lines.shift().trim().toLowerCase()!=="id,arrival,service")throw Error("表头必须为 id,arrival,service");
 let jobs=lines.map((s,i)=>{let p=s.split(",");if(p.length!==3||p.some(x=>!x.trim()))throw Error("第"+(i+2)+"行字段错误");return{id:p[0].trim(),arrival:Number(p[1]),service:Number(p[2])};});validate(jobs,horizon);return jobs;
}
function simulate(jobs,horizon,policy){
 validate(jobs,horizon);if(!policies.includes(policy))throw Error("策略无效");
 let pending=jobs.map((j,i)=>({...j,i})).sort((a,b)=>a.arrival-b.arrival||a.i-b.i),ready=[],trace=[],clock=0,index=0;
 while(index<pending.length||ready.length){
  if(!ready.length&&pending[index].arrival>clock)clock=pending[index].arrival;
  while(index<pending.length&&pending[index].arrival<=clock)ready.push(pending[index++]);
  ready.sort((a,b)=>{let primary=policy==="FCFS"?0:policy==="SJF"?a.service-b.service:
    (clock-b.arrival+b.service)/b.service-(clock-a.arrival+a.service)/a.service;
    return primary||a.arrival-b.arrival||a.i-b.i;});
  let job=ready.shift(),start=clock,end=start+job.service;trace.push({...job,start,end,wait:start-job.arrival,turn:end-job.arrival});clock=end;
 }
 let mean=(list,key)=>list.length?list.reduce((a,r)=>a+r[key],0)/list.length:null;
 let waits=trace.map(j=>j.wait).sort((a,b)=>a-b),mid=jobs.map(x=>x.service).sort((a,b)=>a-b)[Math.floor(jobs.length/2)],long=trace.filter(x=>x.service>=mid),short=trace.filter(x=>x.service<mid),total=jobs.reduce((s,j)=>s+j.service,0);
 let completed=trace.filter(j=>j.end<=horizon).length,arrived=jobs.filter(j=>j.arrival<=horizon).length;
 return{policy,horizon,trace,meanWait:mean(trace,"wait"),meanTurn:mean(trace,"turn"),p95Wait:waits[Math.ceil(.95*waits.length)-1],maxWait:waits.at(-1),shortMeanWait:mean(short,"wait"),longMeanWait:mean(long,"wait"),medianService:mid,completed,arrived,queueEnd:arrived-completed,makespan:clock,busy:total,idle:clock-total,wholeThroughput:jobs.length/clock,windowThroughput:completed/horizon};
}
function rng(seed){let s=seed>>>0;return()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s/4294967296;};}
function generate(seed,mode,n=60){
 if(!Number.isInteger(seed)||seed<0||seed>4294967295||!["sparse","mixed","burst"].includes(mode)||!Number.isInteger(n)||n<2||n>300)throw Error("生成参数无效");
 const r=rng(seed);let at=0;return Array.from({length:n},(_,i)=>{if(i>0)at+=mode==="burst"?Math.floor(r()*2):mode==="sparse"?4+Math.floor(r()*10):Math.floor(r()*7);
 let service=r()<.18?10+Math.floor(r()*12):1+Math.floor(r()*5);return{id:"J"+(i+1),arrival:at,service};});
}
function experiment(seed=27,count=40,horizon=100){
 if(!Number.isInteger(seed)||seed<0||seed>4294967295||!Number.isInteger(count)||count<1||count>100||!Number.isInteger(horizon)||horizon<1||horizon>1000000)throw Error("种子、试验数量或观察窗无效");
 let rows=[];
 for(let mode of ["sparse","mixed","burst"])for(let i=0;i<count;i++){
  let jobs=generate((seed+i)>>>0,mode,60);
  for(let policy of policies){let z=simulate(jobs,horizon,policy);rows.push({mode,seed:(seed+i)>>>0,policy,meanWait:z.meanWait,p95Wait:z.p95Wait,longMeanWait:z.longMeanWait,maxWait:z.maxWait,completed:z.completed,makespan:z.makespan,wholeThroughput:z.wholeThroughput});}
 }
 let summary=["sparse","mixed","burst"].flatMap(mode=>policies.map(policy=>{let a=rows.filter(r=>r.mode===mode&&r.policy===policy),avg=k=>a.reduce((sum,r)=>sum+r[k],0)/a.length;return{mode,policy,n:a.length,meanWait:avg("meanWait"),p95Wait:avg("p95Wait"),longMeanWait:avg("longMeanWait"),completed:avg("completed"),makespan:avg("makespan")};}));
 return{seed,count,horizon,rows,summary};
}
if(typeof module!=="undefined")module.exports={simulate,generate,experiment,parse,policies};
