
const $=id=>document.getElementById(id), fmt=x=>Number(x).toPrecision(10), exp=x=>x.toExponential(3);
const cols=['#a24414','#176e61','#4654b5','#947211'];
function clear(){ $('ref').textContent='—';$('info').textContent='';$('rows').innerHTML='';$('hist').textContent='';$('diagram').innerHTML='';$('status').textContent='参数已更改，等待重新计算。'}
function draw(z){let pts=[];const N=Math.min(z.n*4,128);for(let i=0;i<N;i++){let t=2*Math.PI*i/N;pts.push([210+170*Math.cos(t),116-90*z.q*Math.sin(t)].join(','))}let sy=170*z.q; // Diagram uses identical x/y scale on ellipse.
 const scale=90,rx=scale,ry=scale*z.q;pts=[];for(let i=0;i<N;i++){let t=2*Math.PI*i/N;pts.push([210+rx*Math.cos(t),116-ry*Math.sin(t)].join(','))}
 $('diagram').innerHTML='<rect x="8" y="8" width="404" height="219" rx="12" fill="#eff5f0"/><line x1="92" y1="116" x2="328" y2="116" stroke="#afc9bd"/><line x1="210" y1="13" x2="210" y2="217" stroke="#afc9bd"/><ellipse cx="210" cy="116" rx="'+rx+'" ry="'+ry+'" fill="#bde3d5" stroke="#0c705f" stroke-width="2"/><polygon points="'+pts.join(' ')+'" fill="none" stroke="#a24414" stroke-dasharray="4 3"/><text x="312" y="111">a</text><text x="217" y="'+(Math.max(19,111-ry))+'">b</text><text x="18" y="30">q = '+z.q.toPrecision(4)+'</text>';
}
function run(){clear();try{const vals=['a','q','n'].map(id=>$(id).valueAsNumber);const z=Ellipse.calc(...vals);$('status').textContent='参考加密检查通过。';$('ref').textContent=fmt(z.reference);$('info').textContent='b = '+fmt(z.a*z.q)+' · 偏心率 e = '+fmt(z.e);$('rows').innerHTML=z.rows.map((r,i)=>'<tr><td style="color:'+cols[i]+'">'+r.name+'</td><td>'+fmt(r.p)+'</td><td>'+exp(r.rel*100)+'%</td></tr>').join('');$('hist').textContent='最后三次加密差（按 a 归一化）：'+z.history.slice(-3).map(h=>h.n+': '+exp(h.delta)).join('；');draw(z)}catch(error){$('status').textContent=error.message}}
for(const id of ['a','q','n'])$(id).addEventListener('input',clear);$('solve').onclick=run;$('reset').onclick=()=>{$('a').value=4;$('q').value=.25;$('n').value=16;run()};
function chart(){const data=Ellipse.sweep();const x=q=>65+(Math.log10(q)+3)*185,y=v=>240-(Math.max(-15,Math.min(0,Math.log10(Math.max(1e-15,Math.abs(v)))))+15)*13.5;
 let s='<rect x="65" y="37.5" width="555" height="202.5" fill="#f4f8f5"/>';
 for(let k=-15;k<=0;k+=3){let yy=240-(k+15)*13.5;s+='<line x1="65" x2="620" y1="'+yy+'" y2="'+yy+'" stroke="#c5d4cb"/><text x="56" y="'+(yy+5)+'" text-anchor="end">10^'+k+'</text>'}
 for(let k=-3;k<=0;k++){let xx=65+(k+3)*185;s+='<line x1="'+xx+'" x2="'+xx+'" y1="37" y2="240" stroke="#dce8de"/><text x="'+xx+'" y="260" text-anchor="middle">10^'+k+'</text>'}s+='<text x="345" y="285" text-anchor="middle">轴比 q（对数）</text>';
 for(let i=0;i<4;i++){s+='<polyline points="'+data.map(d=>x(d.q)+','+y(d.rel[i])).join(' ')+'" stroke="'+cols[i]+'" fill="none" stroke-width="2"/>';const xx=20+i*159;s+='<line x1="'+xx+'" x2="'+(xx+18)+'" y1="17" y2="17" stroke="'+cols[i]+'" stroke-width="3"/><text x="'+(xx+23)+'" y="22">'+['RⅠ','RⅡ','Simpson','折线'][i]+'</text>'}
 $('chart').innerHTML=s;let max=[0,1,2,3].map(i=>Math.max(...data.map(d=>Math.abs(d.rel[i]))));$('summary').textContent='本次样本最大绝对相对误差：'+['RⅠ','RⅡ','Simpson','折线'].map((name,i)=>name+' '+exp(max[i]*100)+'%').join('；');
}
run();chart();
