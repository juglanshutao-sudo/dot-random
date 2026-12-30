const $=s=>document.querySelector(s);let p,d,N,rows;
const palette=['#e4e7da','#286747','#c78440','#4a7ba5','#a06f9d','#608d73','#ad5f54','#85963e','#507891','#89684d','#637860'];
function clear(txt){$('#result').replaceChildren();$('#status').textContent=txt}
function query(){let n=$('#n').valueAsNumber,k=$('#k').valueAsNumber;if(!Number.isInteger(n)||!Number.isInteger(k)||n<0||n>=N||k<0||k>n){clear('要求 0≤k≤n<'+N+' 且为整数。');return}
 let s=M.lucas(n,k,p),actual=rows[n][k];$('#status').textContent=`C(${n},${k}) mod ${p} = ${s.value} · 递推 ${actual} ${actual===s.value?'吻合':'不吻合'}`;
 $('#result').innerHTML=`<p>从最低有效位起</p><table><thead><tr><th>位</th><th>aᵢ</th><th>bᵢ</th><th>C(a,b) mod p</th></tr></thead><tbody>${s.digits.map((q,i)=>`<tr><td>${i}</td><td>${q.a}</td><td>${q.b}</td><td>${q.c}</td></tr>`).join('')}</tbody></table><p>行非零数：${M.rowCount(n,p)}（递推计数 ${rows[n].filter(v=>v).length}）</p>`
}
function draw(){d=+$('#depth').value;N=p**d;rows=M.triangle(p,N);let c=$('#canvas');c.width=2*N;c.height=N;let ctx=c.getContext('2d');ctx.fillStyle=palette[0];ctx.fillRect(0,0,2*N,N);
 let total=0;for(let n=0;n<N;n++)for(let k=0;k<=n;k++){let v=rows[n][k];if(v)total++;ctx.fillStyle=palette[v];ctx.fillRect(N-1-n+2*k,n,2,1)}
 $('#summary').innerHTML=`<span>${N}行</span><span>非零 ${total}</span><span>公式 ${(p*(p+1)/2)**d}</span>`;$('#legend').innerHTML=palette.slice(0,p).map((x,i)=>`<span><i style="background:${x}"></i>${i}</span>`).join('');$('#n').max=N-1;$('#k').max=N-1;if(!Number.isInteger($('#n').valueAsNumber)||$('#n').valueAsNumber>=N)$('#n').value=N-1;if($('#k').valueAsNumber>$('#n').valueAsNumber)$('#k').value=Math.floor($('#n').valueAsNumber/2);query()
}
function prime(){p=+$('#prime').value;let max=M.maxDepth(p);$('#depth').innerHTML=Array.from({length:max},(_,i)=>`<option value="${i+1}">${i+1} · ${p**(i+1)}行</option>`).join('');$('#depth').value=String(max);draw()}
$('#prime').onchange=prime;$('#depth').onchange=draw;for(let k of ['#n','#k'])$(k).oninput=()=>clear('参数已修改，点击查询。');$('#check').onclick=query;$('#png').onclick=()=>{let a=document.createElement('a');a.href=$('#canvas').toDataURL('image/png');a.download='pascal-mod-'+p+'.png';a.click()};prime()
