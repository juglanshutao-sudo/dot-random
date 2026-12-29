"use strict";
function parseSeries(text){
 let lines=text.trim().replace(/^\uFEFF/,"").split(/\r?\n/),header=lines.shift();
 if(!/^\s*t\s*,\s*value\s*$/i.test(header))throw Error("第一行必须为 t,value");
 if(lines.length>10000||lines.length<3)throw Error("需要 3–10000 条记录");
 let rows=lines.map((l,i)=>{let s=l.split(",");if(s.length!==2||!s[0].trim())throw Error("第"+(i+2)+"行应含两个字段");let t=Number(s[0]),v=s[1].trim()===""?null:Number(s[1]);if(!Number.isFinite(t)||(v!==null&&!Number.isFinite(v)))throw Error("非数值，第"+(i+2)+"行");return{t,v};});
 check(rows);return rows;
}
function check(rows){
 if(!Array.isArray(rows)||rows.length<3||rows.length>10000||!rows.every((r,i)=>Number.isFinite(r.t)&&(r.v===null||Number.isFinite(r.v))&&(i===0||r.t>rows[i-1].t)))throw Error("时间需严格递增，数值需有限");
 if(rows.some(r=>Math.abs(r.t)>1e12||(r.v!==null&&Math.abs(r.v)>1e12)))throw Error("时间和数值绝对值须在 10¹² 的范围内，避免极端量级溢出");
 if(rows.filter(r=>r.v!==null).length<2)throw Error("至少两个有效观测值");
}
function predict(obs,t,mode){
 let lo=0,hi=obs.length;
 while(lo<hi){let m=(lo+hi)>>1;if(obs[m].t<t)lo=m+1;else hi=m;}
 if(lo<obs.length&&obs[lo].t===t)return obs[lo].v;
 if(lo===0||lo===obs.length)return null;
 const a=obs[lo-1],b=obs[lo],x=(t-a.t)/(b.t-a.t);
 if(mode==="nearest")return x<=.5?a.v:b.v;
 if(mode==="linear")return a.v+(b.v-a.v)*x;
 if(mode!=="local")throw Error("未知恢复方法");
 const near=obs.slice(Math.max(0,lo-5),Math.min(obs.length,lo+5)).sort((q,r)=>Math.abs(q.t-t)-Math.abs(r.t-t)).slice(0,5);
 let scale=Math.max(...near.map(p=>Math.abs(p.t-t)));let sw=0,sx=0,sy=0,sxx=0,sxy=0;
 for(let p of near){let d=(p.t-t)/scale,w=1/(0.2+d*d);sw+=w;sx+=w*d;sy+=w*p.v;sxx+=w*d*d;sxy+=w*d*p.v;}
 let det=sw*sxx-sx*sx;return Math.abs(det)<1e-12?a.v+(b.v-a.v)*x:(sy*sxx-sx*sxy)/det;
}
function recover(rows){check(rows);let obs=rows.filter(r=>r.v!==null);let filled=rows.map(r=>({...r,...Object.fromEntries(["nearest","linear","local"].map(m=>[m,r.v===null?predict(obs,r.t,m):r.v]))}));if(filled.some(r=>["nearest","linear","local"].some(k=>r[k]!==null&&!Number.isFinite(r[k]))))throw Error("出现非有限恢复值，已拒绝计算与导出");return filled;}
function rng(seed){let s=seed>>>0;return()=>{s=(Math.imul(s,1664525)+1013904223)>>>0;return s/4294967296;};}
function generate(seed,noise,width,kind){
 if(!Number.isInteger(seed)||seed<0||seed>4294967295||!Number.isFinite(noise)||noise<0||noise>2||!Number.isInteger(width)||width<1||width>32||!["smooth","step"].includes(kind))throw Error("参数超出范围");
 const random=rng(seed),f=kind==="smooth"?t=>Math.sin(t*.24)+.35*Math.cos(t*.57):t=>Math.sin(t*.2)+(t>=20?1.4:0);
 const start=20+Math.floor(random()*22),n=80;
 return Array.from({length:n},(_,i)=>{let t=i*.5+(i===0||i===n-1?0:(random()-.5)*.24),truth=f(t),e=noise*(random()*2-1);return{t,truth,v:(i>=start&&i<start+width)?null:truth+e};});
}
function stats(rows){
 const filled=recover(rows),hold=filled.filter(x=>x.v===null&&Number.isFinite(x.truth)&&x.linear!==null);
 return Object.fromEntries(["nearest","linear","local"].map(m=>[m,{n:hold.length,rmse:Math.sqrt(hold.reduce((s,r)=>s+(r[m]-r.truth)**2,0)/hold.length),mae:hold.reduce((s,r)=>s+Math.abs(r[m]-r.truth),0)/hold.length}]));
}
function experiment(seed=27,count=40){
 const results=[];for(const kind of ["smooth","step"])for(const noise of [0,.2,.8])for(const gap of [2,12,24]){
 let sums={nearest:0,linear:0,local:0},wins={nearest:0,linear:0,local:0};
 for(let i=0;i<count;i++){let x=stats(generate(seed+i,noise,gap,kind));for(let k in sums)sums[k]+=x[k].rmse;let k=Object.keys(x).sort((a,b)=>x[a].rmse-x[b].rmse)[0];wins[k]++;}
 results.push({kind,noise,gap,count,...Object.fromEntries(Object.keys(sums).map(k=>[k,sums[k]/count])),wins});}
 return results;
}
if(typeof module!=="undefined")module.exports={parseSeries,predict,recover,generate,stats,experiment};
