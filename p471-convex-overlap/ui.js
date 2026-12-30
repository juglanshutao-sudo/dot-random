const $=s=>document.querySelector(s),csv=/*CSV*/,stats=/*STATS*/;
$('#case').innerHTML=M.cases.map((x,i)=>`<option value="${i}">${x.name}</option>`).join('');
$('#stats').innerHTML=stats.map(([n,mae,mx])=>`<p><b>${n}×${n}</b> · 平均绝对误差 ${mae.toFixed(6)} · 最大 ${mx.toFixed(6)}</p>`).join('');
const f=x=>x.toFixed(6);
function svg(x,p){const path=q=>q.map(a=>a.map(v=>v*400).join(',')).join(' ');return `<svg viewBox="0 0 400 400" aria-label="矢量交集"><polygon points="${path(x.A)}" stroke="#286d8a" stroke-width="2" fill="#7ac8e0" fill-opacity=".36"/><polygon points="${path(x.B)}" stroke="#b07636" stroke-width="2" fill="#f2b766" fill-opacity=".36"/>${p.length>2?`<polygon points="${path(p)}" fill="#196c50" fill-opacity=".7"/>`:p.length===2?`<polyline points="${path(p)}" stroke="#196c50" stroke-width="3"/>`:p.length===1?`<circle cx="${p[0][0]*400}" cy="${p[0][1]*400}" r="3" fill="#196c50"/>`:''}</svg>`}
function raster(canvas,r,n){let c=canvas.getContext('2d'),s=512/n;c.fillStyle='#f6f1e6';c.fillRect(0,0,512,512);for(let i=0;i<r.cells.length;i++)if(r.cells[i]){c.fillStyle='#397d66';c.fillRect(i%n*s,(i/n|0)*s,s,s);if(n<=32){c.strokeStyle='#f0f1de';c.lineWidth=.5;c.strokeRect(i%n*s,(i/n|0)*s,s,s)}}}
function run(){let x=M.cases[+$('#case').value],n=+$('#n').value,p=M.clip(x.A,x.B),exact=M.area(p),r=M.raster(x.A,x.B,n);
 $('#grid').innerHTML=`<article class="panel"><h2>逐边裁剪交集</h2><div class="metric"><span>面积 ${f(exact)}</span><span>顶点数 ${p.length}</span></div>${svg(x,p)}</article><article class="panel"><h2>中心采样 · ${n}×${n}</h2><div class="metric"><span>面积 ${f(r.area)}</span><span>误差 ${f(r.area-exact)}</span></div><canvas width="512" height="512" aria-label="栅格近似交集"></canvas></article>`;raster($('#grid canvas'),r,n);
 $('#rows').innerHTML=[16,32,64,128].map(n=>{let r=M.raster(x.A,x.B,n);return `<tr><td>${n}</td><td>${r.count}</td><td>${f(r.area)}</td><td>${f(Math.abs(r.area-exact))}</td></tr>`}).join('')
}
$('#case').onchange=run;$('#n').onchange=run;$('#csv').onclick=()=>{let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([csv],{type:'text/csv'}));a.download='convex-area-metrics.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)};run()
