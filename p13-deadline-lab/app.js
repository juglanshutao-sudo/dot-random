"use strict";
const $=id=>document.getElementById(id),colors=["#58c5d3","#e9ac70","#c59ae4","#8ad797","#ea7ca4","#93b7ff","#e5d970","#7dcfc0","#e18d72","#b4d2a1","#9bb0ef","#d5b1a1"];
let current=null,lastBench=null;
function node(tag,text,cls){let e=document.createElement(tag);if(text!==undefined)e.textContent=text;if(cls)e.className=cls;return e;}
function table(headers,rows){let t=node("table"),hd=node("tr");for(let h of headers)hd.append(node("th",h));t.append(hd);for(let row of rows){let tr=node("tr");for(let val of row)tr.append(node("td",String(val)));t.append(tr);}return t;}
function run(){
 try{
 let tasks=$("tasks").value.trim().split(/\n/).map((s,i)=>{let line=s.split(",");if(line.length!==3)throw Error("任务行 "+(i+1)+" 字段数错误");return {name:line[0].trim(),cost:Number(line[1]),period:Number(line[2])};}),h=Number($("horizon").value);
 current={tasks,h,EDF:simulate(tasks,h,"EDF"),RM:simulate(tasks,h,"RM")};$("from").max=Math.max(0,h-1);$("from").value=0;$("err").textContent="";draw();
 }catch(e){$("err").textContent=e.message;current=null;$("metrics").textContent="";$("timeline").textContent="无结果";$("legend").textContent="";$("missed").textContent="";}
}
function draw(){
 if(!current)return;
 let {tasks,h,EDF,RM}=current,from=Math.max(0,Math.min(h-1,Math.trunc(Number($("from").value)||0)));$("from").value=from;
 $("metrics").replaceChildren();for(let [label,res] of Object.entries({EDF,RM})){let e=node("div",undefined,"card");e.append(node("small",label+" · U="+res.util.toFixed(3)),node("strong",res.evaluatedDone+" / "+res.evaluated),node("span","到期任务完成 / 总数 · 超期 "+res.missed.length+" · 空闲 "+res.idle));$("metrics").append(e);}
 $("legend").replaceChildren();tasks.forEach((t,i)=>{let chip=node("span",undefined,"chip"),dot=node("span",undefined,"dot");dot.style.background=colors[i];chip.append(dot,node("span",t.name));$("legend").append(chip);});$("timeline").replaceChildren();
 const n=Math.min(120,h-from),W=900,dx=(W-32)/n,ns="http://www.w3.org/2000/svg";
 function elem(tag,attrs,text){let x=document.createElementNS(ns,tag);for(let [k,v] of Object.entries(attrs))x.setAttribute(k,v);if(text!==undefined)x.textContent=text;return x;}
 for(let [mode,res] of Object.entries({EDF,RM})){let panel=node("div",undefined,"track"),s=elem("svg",{viewBox:"0 0 900 112",role:"img","aria-label":mode+" 轨迹 "+from+"−"+(from+n)});panel.append(node("h3",mode));
 for(let i=0;i<n;i++){let v=res.trace[from+i],r=elem("rect",{x:16+i*dx,y:22,width:Math.max(.5,dx-.6),height:38,fill:v===-1?"#354b60":colors[v]});r.append(elem("title",{},(from+i)+": "+(v===-1?"空闲":tasks[v].name)));s.append(r);if(i%Math.max(1,Math.ceil(n/15))===0)s.append(elem("text",{x:16+i*dx,y:91,fill:"#c5d4de","font-size":"14"},from+i));}
 for(let m of res.missed){let x=16+(m.deadline-from)*dx;if(x>=16&&x<=884)s.append(elem("line",{x1:x,x2:x,y1:9,y2:70,stroke:"#ff7068","stroke-width":"2"}));}
 panel.append(s);$("timeline").append(panel);}
 let misses=[];for(let mode of ["EDF","RM"])for(let m of current[mode].missed)misses.push([mode,tasks[m.id].name,m.release,m.deadline,m.remain]);$("missed").replaceChildren(misses.length?table(["策略","任务","释放","截止","未完成 tick"],misses):node("p","无超期任务（本实验范围）"));
}
function loadTasks(tasks,h){$("tasks").value=tasks.map(t=>[t.name,t.cost,t.period].join(",")).join("\n");$("horizon").value=h;run();}
$("run").onclick=run;$("sample").onclick=()=>loadTasks([{name:"A",cost:2,period:5},{name:"B",cost:4,period:7}],35);$("from").onchange=draw;
$("bench").onclick=()=>{try{lastBench=benchmark(Number($("seed").value),Number($("num").value));let t=table(["负载区间","样本","EDF 超期","RM 超期"],lastBench.bins.map(b=>[b.name,b.n,b.edf,b.rm]));$("results").replaceChildren(t,node("p","这组有限任务集的对照，不是普遍保证。","muted"));$("witness").hidden=!lastBench.witness;$("export").disabled=false;}catch(e){lastBench=null;$("results").textContent=e.message;$("witness").hidden=true;$("export").disabled=true;}};
$("witness").onclick=()=>lastBench?.witness&&loadTasks(lastBench.witness.tasks,400);
$("export").onclick=()=>{if(!lastBench)return;let a=document.createElement("a"),u=URL.createObjectURL(new Blob([JSON.stringify(lastBench,null,2)],{type:"application/json"}));a.href=u;a.download="deadline-benchmark.json";a.click();setTimeout(()=>URL.revokeObjectURL(u),1000);};run();$("bench").click();
