"use strict";const $=id=>document.getElementById(id);let current=null,bench=null;
const example="id,arrival,service\nA,0,5\nB,1,4\nC,2,1\nD,2,2";
function node(t,s){let x=document.createElement(t);if(s!==undefined)x.textContent=s;return x;}
function table(h,rows){let t=node("table"),r=node("tr");for(let x of h)r.append(node("th",x));t.append(r);for(let row of rows){let tr=node("tr");for(let x of row)tr.append(node("td",String(x??"—")));t.append(tr);}return t;}
function fmt(x){return Number.isFinite(x)?Number(x.toFixed(3)):"—";}
function dirty(){current=null;for(let k of ["chart","metrics","trace"])$(k).replaceChildren();$("status").textContent="输入已修改，请重新运行。";$("export").disabled=true;}
$("jobs").oninput=$("horizon").oninput=dirty;
function run(){try{let h=Number($("horizon").value),jobs=parse($("jobs").value,h),results=policies.map(m=>simulate(jobs,h,m));current={jobs,horizon:h,results};$("status").textContent=jobs.length+"项任务；全程完成时间分别 "+results.map(r=>r.makespan).join(" / ")+" tick。";
 $("metrics").replaceChildren(table(["策略","平均等待","P95等待","最大等待","长组均等待","窗口完成","未完成(系统内)","全程吞吐"],results.map(r=>[r.policy,fmt(r.meanWait),r.p95Wait,r.maxWait,fmt(r.longMeanWait),r.completed,r.queueEnd,fmt(r.wholeThroughput)])));
 $("trace").replaceChildren(table(["策略","作业","到达","服务","开始","完成","等待"],results.flatMap(r=>r.trace.map(x=>[r.policy,x.id,x.arrival,x.service,x.start,x.end,x.wait]))));charts(results);$("export").disabled=false;
 }catch(e){dirty();$("status").textContent=e.message;}}
function charts(results){
 let ns="http://www.w3.org/2000/svg",end=Math.max(...results.map(r=>r.makespan),current.horizon),X=x=>35+710*x/end;
 function e(t,a,s){let x=document.createElementNS(ns,t);for(let[k,v]of Object.entries(a))x.setAttribute(k,v);if(s!==undefined)x.textContent=s;return x;}
 $("chart").replaceChildren();for(let r of results){let h=node("h3",r.policy),panel=node("div");panel.className="track";let s=e("svg",{viewBox:"0 0 780 90",role:"img","aria-label":r.policy+" 服务轨迹"});
 for(let job of r.trace){let rect=e("rect",{x:X(job.start),y:12,width:Math.max(.5,X(job.end)-X(job.start)),height:32,fill:job.service<r.medianService?"#5b8975":"#ba795a",stroke:"#fffdf7","stroke-width":.5});rect.append(e("title",{},job.id+"：到达 "+job.arrival+"、开始 "+job.start+"、完成 "+job.end));s.append(rect);}
 s.append(e("line",{x1:X(current.horizon),x2:X(current.horizon),y1:4,y2:56,stroke:"#c12a2a","stroke-width":2}));
 for(let i=0;i<=5;i++)s.append(e("text",{x:X(end*i/5),y:73,fill:"#44563b","font-size":12,"text-anchor":"middle"},fmt(end*i/5)));
 panel.append(h,s);$("chart").append(panel);}}
function dl(name,obj){let a=node("a"),u=URL.createObjectURL(new Blob([JSON.stringify(obj,null,2)],{type:"application/json"}));a.href=u;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(u),1000);}
$("run").onclick=run;$("example").onclick=()=>{$("jobs").value=example;$("horizon").value=6;run();};$("generate").onclick=()=>{try{if(!$("seed").value.trim())throw Error("种子不能为空");let jobs=generate(Number($("seed").value),$("mode").value);$("jobs").value=["id,arrival,service",...jobs.map(j=>[j.id,j.arrival,j.service].join(","))].join("\n");$("horizon").value=100;run();}catch(e){$("status").textContent=e.message;}};$("export").onclick=()=>current&&dl("queue-lab.json",current);$("experiment").onclick=()=>{bench=experiment();$("matrix").replaceChildren(table(["到达模式","策略","平均等待","平均P95","长组均等待","窗内完成","全程耗时"],bench.summary.map(r=>[r.mode,r.policy,fmt(r.meanWait),fmt(r.p95Wait),fmt(r.longMeanWait),fmt(r.completed),fmt(r.makespan)])));$("benchExport").disabled=false;};$("benchExport").onclick=()=>bench&&dl("queue-lab-experiment.json",bench);run();$("experiment").click();
