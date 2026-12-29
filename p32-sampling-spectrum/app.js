"use strict";const $=id=>document.getElementById(id);let current=null;
function el(t,s){let e=document.createElement(t);if(s!==undefined)e.textContent=s;return e;}
function table(labels,rows){let t=el("table"),head=el("tr");for(let a of labels)head.append(el("th",a));t.append(head);for(let r of rows){let row=el("tr");for(let x of r)row.append(el("td",String(x)));t.append(row);}return t;}
function fmt(x){return Number.isFinite(x)?Number(x.toPrecision(5)):"—";}
function dirty(){current=null;for(let k of ["time","freq","aliases","metrics","energy","timeNote"])$(k).replaceChildren();$("status").textContent="配置已修改，请重新计算。";$("exportSamples").disabled=$("exportBins").disabled=true;}
const ids=["fs","n","f1","a1","p1","f2","a2","p2"];for(let k of ids)$(k).oninput=dirty;
function run(){try{if(ids.some(k=>!$(k).value.trim()))throw Error("输入不能为空");let fs=Number($("fs").value),n=Number($("n").value),tones=[1,2].map(i=>({f:Number($("f"+i).value),a:Number($("a"+i).value),phase:Number($("p"+i).value)}));current=analyze(fs,n,tones);draw();$("status").textContent="频谱已计算；"+n+"个样本。";$("exportSamples").disabled=$("exportBins").disabled=false;
}catch(e){dirty();$("status").textContent=e.message;}}
function draw(){let q=current,ns="http://www.w3.org/2000/svg";
 function svg(){let s=document.createElementNS(ns,"svg");s.setAttribute("viewBox","0 0 740 265");s.setAttribute("role","img");return s;}
 function e(t,a,txt){let x=document.createElementNS(ns,t);for(let [k,v]of Object.entries(a))x.setAttribute(k,v);if(txt!==undefined)x.textContent=txt;return x;}
 function grid(s,X,Y,dx,lo,hi,xlabel){for(let i=0;i<=4;i++){let v=lo+(hi-lo)*i/4;s.append(e("line",{x1:45,x2:715,y1:Y(v),y2:Y(v),stroke:"#d7e5e6"}),e("text",{x:5,y:Y(v)+4,fill:"#486e73","font-size":12},fmt(v)));let t=dx*i/4;s.append(e("text",{x:X(t),y:245,fill:"#486e73","font-size":12,"text-anchor":"middle"},fmt(t)));}s.append(e("text",{x:715,y:260,fill:"#486e73","font-size":12,"text-anchor":"end"},xlabel));}
 let s=svg();s.setAttribute("aria-label","连续信号与采样点");let duration=Math.min(q.rows.at(-1).t,14/q.fs),high=Math.max(0,...q.tones.filter(t=>t.a!==0).map(t=>t.f)),show=high*duration<=300,magnitude=Math.max(1,...q.tones.map(t=>Math.abs(t.a)))*2,X=t=>45+670*t/duration,Y=v=>222-200*(v+magnitude)/(2*magnitude);grid(s,X,Y,duration,-magnitude,magnitude,"t (s)");
 if(show){let steps=Math.max(250,Math.ceil(high*duration*22)),d="";for(let i=0;i<=steps;i++){let t=i*duration/steps;d+=(i?"L":"M")+X(t).toFixed(2)+" "+Y(voltage(t,q.tones)).toFixed(2)+" ";}s.append(e("path",{d,fill:"none",stroke:"#857691","stroke-width":1.5}));}
 for(let r of q.rows.filter(r=>r.t<=duration+1e-12))s.append(e("line",{x1:X(r.t),x2:X(r.t),y1:Y(0),y2:Y(r.v),stroke:"#6c9ba2","stroke-width":1}),e("circle",{cx:X(r.t),cy:Y(r.v),r:3.6,fill:"#146a73"}));
 $("time").replaceChildren(s);$("timeNote").textContent=show?"仅展示前 "+fmt(duration)+" s（约14个采样间隔）。真实连续线来自合成公式。":"原信号在画图区间周期过密，省略连续线以免图形本身产生视觉混叠；离散样本仍准确。";
 let t=svg(),max=Math.max(.000001,...q.rect.bins.map(x=>x.amplitude),...q.hann.bins.map(x=>x.amplitude)),xf=f=>45+670*f/(q.fs/2),yf=z=>222-200*z/max;t.setAttribute("aria-label","单边频谱");grid(t,xf,yf,q.fs/2,0,max,"f (Hz)");
 for(let [r,color] of [[q.rect,"#246f7a"],[q.hann,"#b97740"]]){let d=r.bins.map((v,i)=>(i?"L":"M")+xf(v.f).toFixed(2)+" "+yf(v.amplitude).toFixed(2)).join(" ");t.append(e("path",{d,fill:"none",stroke:color,"stroke-width":2.1}));for(let v of r.bins){let dot=e("circle",{cx:xf(v.f),cy:yf(v.amplitude),r:q.n>160?1.1:2.2,fill:color});dot.append(e("title",{},fmt(v.f)+" Hz: "+fmt(v.amplitude)));t.append(dot);}}
 $("freq").replaceChildren(t);$("metrics").replaceChildren();let peak=q.rect.bins.reduce((a,b)=>b.amplitude>a.amplitude?b:a),peakHz=max<.00001?"无显著峰（全小于阈值）":fmt(peak.f);
 for(let [name,value]of [["Nyquist Hz",fmt(q.fs/2)],["bin 间隔 Hz",fmt(q.rect.df)],["矩形最高 bin Hz",peakHz]]){let d=el("div");d.append(el("small",name),el("strong",String(value)));$("metrics").append(d);}
 $("aliases").replaceChildren(table(["分量","原频率","幅值","折叠有符号频率","折叠绝对频率"],q.aliases.map((a,i)=>[String.fromCharCode(65+i),fmt(a.f),fmt(a.a),fmt(a.signed),fmt(a.absolute)])));$("energy").textContent="Parseval 核对：矩形时/频平均平方 "+fmt(q.rect.windowedMeanSquare)+" / "+fmt(q.rect.spectralMeanSquare)+"；Hann "+fmt(q.hann.windowedMeanSquare)+" / "+fmt(q.hann.spectralMeanSquare)+"。";
}
function set(f){$("fs").value=100;$("n").value=100;$("f1").value=f;$("a1").value=1;$("p1").value=0;$("a2").value=0;run();}
function dl(name,rows){let a=el("a"),u=URL.createObjectURL(new Blob([rows.map(r=>r.join(",")).join("\n")],{type:"text/csv"}));a.href=u;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(u),1000);}
$("run").onclick=run;$("alias").onclick=()=>set(90);$("leak").onclick=()=>set(10.4);
$("exportSamples").onclick=()=>{if(!current)return;let q=current;dl("sampling-samples.csv",[["Fs_Hz","N","index","t_s","value"],...q.rows.map(r=>[q.fs,q.n,r.i,r.t,r.v])]);};$("exportBins").onclick=()=>{if(!current)return;let q=current;dl("sampling-spectrum.csv",[["Fs_Hz","N","window","bin","frequency_Hz","real","imag","amplitude","raw_power"],...[q.rect,q.hann].flatMap(w=>w.bins.map(r=>[q.fs,q.n,w.kind,r.k,r.f,r.re,r.im,r.amplitude,r.power]))]);};run();
