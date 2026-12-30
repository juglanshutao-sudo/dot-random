const $=id=>document.getElementById(id),ids=['lam','a','d','max'],f=x=>Number(x).toPrecision(5);
function clear(){for(let id of ['metrics','details','rows','chart'])$(id).innerHTML='';$('status').textContent='参数变化，等待计算。'}
function draw(z){let X=u=>65+(u+z.u)/(2*z.u)*495,Y=v=>222-172*v,s='<rect x="65" y="50" width="495" height="172" fill="white"/>';
 for(let y of [0,.25,.5,.75,1])s+='<line x1="65" x2="560" y1="'+Y(y)+'" y2="'+Y(y)+'" stroke="#c1d2e6"/><text x="57" y="'+(Y(y)+4)+'" text-anchor="end">'+y+'</text>';
 for(let k of [-1,-.5,0,.5,1])s+='<text x="'+X(k*z.u)+'" y="244" text-anchor="middle">'+(k*z.u).toFixed(3)+'</text>';
 let data=Array.from({length:z.segments+1},(_,j)=>{let u=(j/z.segments*2-1)*z.u;return {u,...Slit.point(z.lam,z.a,z.d,u)}});
 for(let [key,col,dash] of [['e','#b67737',' stroke-dasharray="5 3"'],['i','#28629b','']])s+='<polyline points="'+data.map(r=>X(r.u)+','+Y(r[key])).join(' ')+'" stroke="'+col+'" stroke-width="1.8"'+dash+' fill="none"/>';
 for(let r of z.orders.filter(r=>r.missing))for(let sign of [-1,1])s+='<circle cx="'+X(sign*r.u)+'" cy="222" r="2.8" fill="#b64e38"/>';
 s+='<line x1="100" x2="125" y1="24" y2="24" stroke="#b67737" stroke-dasharray="5 3"/><text x="132" y="29">包络</text><line x1="330" x2="355" y1="24" y2="24" stroke="#28629b" stroke-width="3"/><text x="362" y="29">总强度</text><text x="315" y="269" text-anchor="middle">sinθ</text>';$('chart').innerHTML=s;
}
function run(){clear();try{let z=Slit.solve(...ids.map(id=>$(id).valueAsNumber));$('metrics').innerHTML=[['间距/缝宽',f(z.d/z.a)],['区间名义级（含±）',2*z.orders.length-1],['区间缺级（含±）',2*z.missing],['首个包络零点',z.firstNull===null?'物理域外':f(z.firstNull)+'°']].map(v=>'<div class="metric">'+v[0]+'<b>'+v[1]+'</b></div>').join('');$('details').textContent='波长 '+f(z.lam)+' μm；观察角±'+z.maxdeg+'°；绘制 '+z.segments+' 等分段。';$('rows').innerHTML=z.orders.slice(0,13).map(r=>'<tr><td>'+r.m+'</td><td>'+f(r.theta)+'°</td><td>'+r.intensity.toExponential(4)+'</td><td>'+(r.missing?'缺级':'保留')+'</td></tr>').join('');$('status').textContent='计算完成。';draw(z)}catch(e){$('status').textContent=e.message}}
function load(v){ids.forEach((id,i)=>$(id).value=v[i]);run()}
ids.forEach(id=>$(id).oninput=clear);$('solve').onclick=run;$('reset').onclick=$('missing').onclick=()=>load([500,2,6,30]);$('noninteger').onclick=()=>load([500,2,6.3,30]);run();
