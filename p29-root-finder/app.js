"use strict";const $=id=>document.getElementById(id),names={bisect:"二分",secant:"割线",hybrid:"保护割线"},colors={bisect:"#6bd7e8",secant:"#edaa65",hybrid:"#bd9de5"};let last=null,bench=null;
function node(t,s){let x=document.createElement(t);if(s!==undefined)x.textContent=s;return x;}
function table(labels,rows){let t=node("table"),h=node("tr");for(let a of labels)h.append(node("th",a));t.append(h);for(let r of rows){let tr=node("tr");for(let x of r)tr.append(node("td",String(x??"—")));t.append(tr);}return t;}
function fmt(x){return Number.isFinite(x)?x.toPrecision(5):"—";}
function invalid(){last=null;$("metrics").replaceChildren();$("plot").textContent="";$("trace").textContent="";$("export").disabled=true;$("status").textContent="输入已修改，请重新求解。";}
for(let id of ["kind","r","a","b","xtol","ftol","iters"])$(id).oninput=invalid;
function run(){
 try{let cfg={kind:$("kind").value,r:Number($("r").value),a:Number($("a").value),b:Number($("b").value),xtol:Number($("xtol").value),ftol:Number($("ftol").value),max:Number($("iters").value)};if(["r","a","b","xtol","ftol","iters"].some(id=>!$(id).value.trim()))throw Error("数值输入不能为空");
 let results=methods.map(m=>solve(cfg.kind,cfg.r,cfg.a,cfg.b,m,cfg.xtol,cfg.ftol,cfg.max));last={cfg,results};$("status").textContent=cfg.kind==="jump"?"此函数没有真根。":"解析根 r="+cfg.r;
 $("metrics").replaceChildren();for(let r of results){let card=node("div");card.append(node("small",names[r.method]+" · "+(r.status==="success"?"报告收敛":"失败")),node("strong",fmt(r.x)),node("p","调用 "+r.evaluations+" · 真值误差 "+fmt(r.error)),node("small",r.reason));$("metrics").append(card);}chart(results);$("trace").replaceChildren(table(["方法","调用","步骤","x","f(x)"],results.flatMap(r=>r.trace.map((t,i)=>[names[r.method],i+1,t.step,fmt(t.x),fmt(t.fx)]))));$("export").disabled=false;
 }catch(e){invalid();$("status").textContent=e.message;}
}
function chart(results){const ns="http://www.w3.org/2000/svg",s=document.createElementNS(ns,"svg");s.setAttribute("viewBox","0 0 740 290");s.setAttribute("role","img");s.setAttribute("aria-label","函数残差收敛曲线");let n=Math.max(2,...results.map(r=>r.trace.length)),vals=results.flatMap(r=>r.trace.map(t=>Math.max(-16,Math.log10(Math.abs(t.fx)||1e-16)))),max=Math.max(0,...vals),min=-16;
 let X=i=>55+658*i/(n-1),Y=v=>230-205*(v-min)/(max-min||1);
 function e(t,a,txt){let x=document.createElementNS(ns,t);for(let [k,v]of Object.entries(a))x.setAttribute(k,v);if(txt!==undefined)x.textContent=txt;return x;}
 for(let v of [min,-12,-8,-4,0,max].filter((v,i,a)=>a.indexOf(v)===i)){s.append(e("line",{x1:55,x2:713,y1:Y(v),y2:Y(v),stroke:"#344960"}),e("text",{x:5,y:Y(v)+4,fill:"#adbdcc","font-size":13},v.toFixed(0)));}
 for(let i=0;i<n;i+=Math.max(1,Math.ceil(n/8)))s.append(e("text",{x:X(i),y:253,fill:"#adbdcc","font-size":13},i+1));
 for(let r of results){let d=r.trace.map((t,i)=>(i?"L":"M")+X(i).toFixed(2)+" "+Y(Math.max(-16,Math.log10(Math.abs(t.fx)||1e-16))).toFixed(2)).join(" ");s.append(e("path",{d,fill:"none",stroke:colors[r.method],"stroke-width":2.5}));}
 $("plot").replaceChildren(s);
}
function dl(name,obj){let a=node("a"),u=URL.createObjectURL(new Blob([JSON.stringify(obj,null,2)],{type:"application/json"}));a.href=u;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(u),1000);}
$("run").onclick=run;$("fail").onclick=()=>{$("kind").value="jump";$("r").value=".13";$("a").value="-1";$("b").value="1";run();};$("export").onclick=()=>last&&dl("root-finder.json",last);$("experiment").onclick=()=>{bench=experiment();$("bench").replaceChildren(table(["函数","方法","真值通过/总","报告成功","通过样本均调用"],bench.summary.flatMap(q=>q.methods.map(r=>[q.kind,names[r.method],r.verified+" / "+r.n,r.reported,fmt(r.meanEvaluations)]))));$("benchExport").disabled=false;};$("benchExport").onclick=()=>bench&&dl("root-finder-experiment.json",bench);run();$("experiment").click();
