const $=s=>document.querySelector(s),csv=/*CSV*/,summary=/*SUMMARY*/;
function draw(n,edges,s){
 const has=new Set(edges.map(([a,b])=>[Math.min(a,b),Math.max(a,b)].join(':'))),joined=(a,b)=>has.has([Math.min(a,b),Math.max(a,b)].join(':')),deg=Array(n*n).fill(0);
 let d='';const line=(x,y,u,v)=>d+=`M${x},${y}L${u},${v}`;for(let[a,b]of edges){deg[a]++;deg[b]++}
 for(let i=0;i<n*n;i++){let x=i%n,y=i/n|0;if(!x||!joined(i-1,i))line(x,y,x,y+1);if(!y||!joined(i-n,i))line(x,y,x+1,y);if(x===n-1)line(x+1,y,x+1,y+1);if(y===n-1)line(x,y+1,x+1,y+1)}
 const point=i=>`${i%n+.5},${(i/n|0)+.5}`;return `<svg viewBox="-0.2 -0.2 ${n+.4} ${n+.4}" role="img" aria-label="迷宫及直径路径"><path d="${d}" fill="none" stroke="#172b29" stroke-width=".075"/><polyline points="${s.path.map(point).join(' ')}" stroke="#d67b3d" stroke-width=".19" fill="none" stroke-linejoin="round"/>${deg.map((v,i)=>v===1?`<circle cx="${i%n+.5}" cy="${(i/n|0)+.5}" r=".12" fill="#198d7e"/>`:'').join('')}</svg>`
}
function render(){const n=$('#size').valueAsNumber,seed=$('#seed').valueAsNumber;try{let html='';for(let type of ['dfs','prim']){let e=M.generate(n,seed,type),s=M.stats(e,n);html+=`<article class="panel"><h2>${type==='dfs'?'深度优先回溯':'随机边界 Prim'}</h2><div class="metric"><span>死端 ${s.dead}</span><span>3/4 路口 ${s.branch3}/${s.branch4}</span><span>直径 ${s.diameter}</span><span>边 ${e.length}</span><span>连通 ${s.connected}/${n*n}</span></div>${draw(n,e,s)}</article>`}$('#grid').innerHTML=html;$('#status').textContent=`当前 ${n}×${n} · seed ${seed}`;$('#status').className=''}catch(e){$('#grid').innerHTML='';$('#status').textContent=e.message;$('#status').className='error'}}
$('#go').onclick=render;for(let el of [$('#size'),$('#seed')])el.oninput=()=>{$('#grid').innerHTML='';$('#status').textContent='参数已修改，点击生成双图。'};
$('#download').onclick=()=>{let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([csv],{type:'text/csv'}));a.download='maze-metrics.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)};
$('#result').innerHTML=summary.map(([k,g,e,l])=>`<p><strong>${k}</strong> · DFS 大于/等于/小于 Prim：${g}/${e}/${l}</p>`).join('');render();
