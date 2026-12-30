const $=s=>document.querySelector(s),csv=/*CSV*/,sum=/*SUMMARY*/;
$('#field').innerHTML=Object.entries(M.names).map(([k,v])=>`<option value="${k}">${v}</option>`).join('');$('#field').value='sharp';
$('#stats').innerHTML=`<p>双三次 MAE 较双线性：较小 ${sum[0]} 组，持平 ${sum[1]} 组，较大 ${sum[2]} 组；双三次超单位灰度 ${sum[3]} 组，超局部四角范围 ${sum[4]} 组。</p>`;
function draw(c,data,n){c.width=c.height=n;let ctx=c.getContext('2d'),im=ctx.createImageData(n,n);for(let i=0;i<data.length;i++){let v=Math.round(Math.max(0,Math.min(1,data[i]))*255);im.data.set([v,v,v,255],i*4)}ctx.putImageData(im,0,0)}
function render(){let id=$('#field').value,n=+$('#n').value,r=M.evaluate(id,n);$('#grid').innerHTML=['原始节点 '+n+'×'+n,'解析真值 96×96','双线性重建','双三次重建'].map((name,i)=>`<article class="panel"><h2>${name}</h2><canvas aria-label="${name}"></canvas><p class="metric">${i<2?'实际灰度：0黑1白':'MAE '+(i===2?r.linear.mae:r.cubic.mae).toFixed(6)}</p></article>`).join('');
 [...$('#grid').querySelectorAll('canvas')].forEach((c,i)=>draw(c,[r.g,r.truth,r.values.linear,r.values.cubic][i],i===0?n:M.N));
 $('#rows').innerHTML=['linear','cubic'].map(k=>{let s=r[k];return `<tr><td>${k==='linear'?'双线性':'双三次'}</td><td>${s.mae.toFixed(6)}</td><td>${s.over}</td><td>${s.localOver}</td><td>${s.exc.toFixed(6)}</td></tr>`}).join('')
}
$('#field').onchange=render;$('#n').onchange=render;$('#csv').onclick=()=>{let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([csv],{type:'text/csv'}));a.download='gray-interpolation-metrics.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)};render()
