const $=s=>document.querySelector(s),canvas=$('#canvas'),ctx=canvas.getContext('2d'),colors=['#ffbd77','#69cfbd','#cc9cf7','#fff'];let valid=false;
function clear(txt){valid=false;ctx.fillStyle='#151d35';ctx.fillRect(0,0,800,800);$('#stats').textContent='';$('#status').textContent=txt;$('#save').disabled=true}
function read(){return [...document.querySelectorAll('.map')].map(el=>[...el.querySelectorAll('input')].map(e=>e.valueAsNumber))}
function norms(){for(let i=0,m=read();i<m.length;i++){let rho=M.norm(m[i]);$('#norm'+i).textContent='最大奇异值 '+(Number.isFinite(rho)?rho.toFixed(4):'无效')+(rho>.92?'（超过界）':'')}}
function preset(){let maps=M.presets[$('#preset').value];$('#maps').innerHTML=maps.map((m,i)=>`<div class="map"><h3 style="color:${['#ac5c11','#178376','#8353ad'][i]}">映射 ${i+1}</h3><div class="fields">${m.map((v,k)=>`<label>${['a','b','c','d','e','f','权重'][k]}<input type="number" step="0.01" value="${v}" aria-label="映射 ${i+1} ${['a','b','c','d','e','f','权重'][k]}"></label>`).join('')}</div><div class="norm" id="norm${i}"></div></div>`).join('');for(let el of $('#maps').querySelectorAll('input'))el.oninput=()=>{norms();clear('参数已改变，点击重新迭代。')};norms();render()}
function render(){try{let m=read(),s=M.sample(m,$('#seed').valueAsNumber,$('#count').valueAsNumber),loX=Infinity,hiX=-Infinity,loY=Infinity,hiY=-Infinity;
 for(let[x,y]of s.points){loX=Math.min(loX,x);hiX=Math.max(hiX,x);loY=Math.min(loY,y);hiY=Math.max(hiY,y)}
 let scale=720/Math.max(hiX-loX,hiY-loY,1e-9),cx=(loX+hiX)/2,cy=(loY+hiY)/2;
 ctx.fillStyle='#151d35';ctx.fillRect(0,0,800,800);ctx.globalAlpha=.75;for(let[x,y,k]of s.points){ctx.fillStyle=colors[k];ctx.fillRect(400+(x-cx)*scale,400-(y-cy)*scale,1.7,1.7)}ctx.globalAlpha=1;
 let total=m.reduce((v,q)=>v+q[6],0);$('#status').textContent=s.points.length.toLocaleString('zh-CN')+' 个点 · ρ = '+s.rho.toFixed(4);$('#stats').textContent='理论半径 ≤ '+s.bound.toFixed(4)+'；'+s.counts.map((c,i)=>`映射${i+1}：${c} (${(100*c/s.points.length).toFixed(1)}%，目标 ${(100*m[i][6]/total).toFixed(1)}%)`).join('；');valid=true;$('#save').disabled=false
 }catch(e){clear(e.message)}}
$('#preset').onchange=preset;$('#draw').onclick=render;for(let k of ['#seed','#count'])$(k).oninput=()=>clear('参数已改变，点击重新迭代。');$('#save').onclick=()=>{if(!valid)return;let a=document.createElement('a');a.download='affine-seed.png';a.href=canvas.toDataURL('image/png');a.click()};preset();
