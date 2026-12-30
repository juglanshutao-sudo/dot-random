const $=s=>document.querySelector(s),csv=/*CSV*/,summ=/*SUMMARY*/;
$('#summary').innerHTML=summ.map(x=>`<p><b>${x[0]}</b> · 8 次后较初始下降/持平/上升：${x.slice(1).join('/')}</p>`).join('');
function plot(c,s){let ctx=c.getContext('2d'),n=M.N,h=10;for(let i=0;i<s.labels.length;i++){let id=s.labels[i],hue=(id*137.508)%360;ctx.fillStyle=`hsl(${hue},48%,77%)`;let x=i%n,y=i/n|0;ctx.fillRect(x*h,y*h,h,h);ctx.fillStyle='#617062';if(x&&s.labels[i-1]!==id)ctx.fillRect(x*h,y*h,1,h);if(y&&s.labels[i-n]!==id)ctx.fillRect(x*h,y*h,h,1)}
 for(let[x,y]of s.centers){ctx.beginPath();ctx.arc(x*h,y*h,4,0,2*Math.PI);ctx.fillStyle='#283c32';ctx.fill();ctx.strokeStyle='#fff';ctx.stroke()}}
function clear(t){$('#grid').replaceChildren();$('#rows').replaceChildren();$('#trajectory').hidden=true;$('#status').textContent=t}
function run(){try{let k=$('#count').valueAsNumber,seed=$('#seed').valueAsNumber,steps=$('#steps').valueAsNumber,a=M.run(k,seed,steps);clear(`${k} 点 · seed ${seed} · ${steps} 次重心移动`);$('#status').className='';
 for(let i of [0,steps]){let s=a[i],el=document.createElement('article');el.className='panel';el.innerHTML=`<h2>${i===0?'初始/0 次':'重心移动 '+i+' 次'}</h2><div class="metric"><span>RMS ${Math.sqrt(s.mse).toFixed(5)}</span><span>面积 CV ${s.cv.toFixed(4)}</span><span>面积 ${Math.min(...s.counts)}–${Math.max(...s.counts)} 格</span></div><canvas width="480" height="480" aria-label="栅格 Voronoi 区域"></canvas>`;$('#grid').append(el);plot(el.querySelector('canvas'),s)}
 $('#rows').innerHTML=a.map((s,i)=>`<tr><td>${i}</td><td>${Math.sqrt(s.mse).toFixed(6)}</td><td>${s.cv.toFixed(6)}</td><td>${Math.min(...s.counts)}/${Math.max(...s.counts)}</td></tr>`).join('');$('#trajectory').hidden=false;
 }catch(e){clear(e.message);$('#status').className='error'}}
for(let el of ['#count','#seed','#steps'])$(el).oninput=()=>clear('参数已修改，点击运行比较。');$('#run').onclick=run;
$('#csv').onclick=()=>{let a=document.createElement('a');a.href=URL.createObjectURL(new Blob([csv],{type:'text/csv'}));a.download='lloyd-raster-metrics.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)};run()
