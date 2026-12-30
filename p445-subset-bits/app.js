const el=id=>document.getElementById(id), ctx=el('heat').getContext('2d');
function clear(msg='输入已变更，请重新计算。'){el('result').textContent=msg;el('result').className='stale';for(const id of ['metrics','trace','hex','err'])el(id).textContent='';ctx.fillStyle='#dfe6df';ctx.fillRect(0,0,900,132)}
function integer(id,min,max){const text=el(id).value;if(!/^\d+$/.test(text)||Number(text)<min||Number(text)>max)throw Error(id+' 必须是 '+min+'–'+max+' 整数');return Number(text)}
function paint(r,t){
 el('result').textContent='双算法逐位一致 · 目标 '+t+(r.reachable?' 可达':' 不可达');el('result').className='';
 const items=[['可达和数量',r.trace.at(-1).count],['标量格子更新',r.scalarUpdates],['BigInt 移位合并轮数',r.shiftRounds],['标量载荷 B',r.scalarBytes],['理论打包载荷 B',r.packedBytes],['实际有效位宽',r.actualBits]];
 el('metrics').innerHTML=items.map(([k,v])=>'<div class="metric">'+k+'<b>'+v+'</b></div>').join('');
 el('trace').innerHTML='<table><thead><tr><th>轮</th><th>权重</th><th>可达和</th><th>标量更新累计</th><th>移位轮累计</th></tr></thead><tbody>'+r.trace.map(x=>'<tr><td>'+x.i+'</td><td>'+(x.weight??'∅')+'</td><td>'+x.count+'</td><td>'+x.scalarUpdates+'</td><td>'+x.shiftRounds+'</td></tr>').join('')+'</tbody></table>';
 el('hex').textContent=r.bits.toString(16);ctx.fillStyle='#dfe6df';ctx.fillRect(0,0,900,132);
 const rows=r.trace.length,m=Math.min(t+1,900);for(let i=0;i<rows;i++){let x=BigInt('0x'+r.trace[i].hex);for(let c=0;c<m;c++){const lo=Math.floor(c*(t+1)/m),hi=Math.floor((c+1)*(t+1)/m);if((x>>BigInt(lo))&((1n<<BigInt(hi-lo))-1n)){ctx.fillStyle='#328c78';ctx.fillRect(Math.floor(c*900/m),Math.floor(i*132/rows),Math.ceil((c+1)*900/m)-Math.floor(c*900/m),Math.ceil((i+1)*132/rows)-Math.floor(i*132/rows))}}}
}
function run(){clear('');try{const t=integer('t',0,8192);paint(solve(parse(el('weights').value),t),t)}catch(e){el('err').textContent=e.message}}
for(const id of ['weights','t','n','seed','mode'])el(id).addEventListener('input',()=>clear());
el('go').onclick=run;el('generate').onclick=()=>{clear();try{el('weights').value=generate(integer('n',0,96),integer('t',0,8192),integer('seed',0,4294967295),el('mode').value).join(', ');run()}catch(e){el('err').textContent=e.message}};run();
