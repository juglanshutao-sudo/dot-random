'use strict';
const el=id=>document.getElementById(id),ids=['freq','ratio','imbalance','count'];
const val=id=>Number(el(id).value),fmt=(n,k=3)=>n.toFixed(k);
function points(ary,fn){return ary.map((a,i)=> (i?'L':'M')+fn(a).map(v=>v.toFixed(2)).join(' ')).join(' ')}
function render(){
 const f=val('freq'),z=val('ratio'),s=val('imbalance'),N=val('count');
 for(let id of ids)el(id+'_out').textContent=id==='count'?String(N):fmt(val(id),2);
 const r=Model.evalStack(f,z,s,N);el('chi').textContent=fmt(r.chi);
 el('trans').textContent=(r.T<.0001?r.T.toExponential(2):fmt(r.T*100,2)+'%');
 // If showing ratio in scientific notation, explicitly suffix it as a fraction.
 if(r.T<.0001)el('trans').textContent=r.T.toExponential(2)+' 比值';
 el('kind').textContent=r.stop?'带隙':'通带 / 边缘';
 el('detail').textContent='衰减 κa = '+fmt(r.kIm)+'；实相位 ka = '+fmt(r.kRe)+' rad；R = '+fmt(r.R*100,2)+'%；T+R = '+fmt(r.T+r.R,9)+'。';
 el('stack').innerHTML=Array.from({length:N},()=>'<span class="cell a">A</span><span class="cell b">B</span>').join('');
 const samples=Array.from({length:601},(_,i)=>{const x=3*i/600;return {x,...Model.evalStack(x,z,s,N),one:Model.evalStack(x,z,s,1).T}});
 const [left,right]=[58,700],X=x=>left+(right-left)*x/3;
 const chiMax=Math.max(1.1,...samples.map(v=>Math.abs(v.chi)))*1.04,cy=chi=>108-85*chi/chiMax,ty=T=>360-141*Math.sqrt(Math.max(0,Math.min(1,T)));
 const xgrid=[0,.5,1,1.5,2,2.5,3].map(x=>'<path d="M'+X(x)+' 17V361" stroke="#36515b"/><text x="'+X(x)+'" y="380" text-anchor="middle">'+x+'</text>').join('');
 let shades='';let a=null;for(let i=0;i<samples.length;i++){if(samples[i].stop&&a===null)a=samples[i].x;if(a!==null&&(!samples[i].stop||i===samples.length-1)){shades+='<rect x="'+X(a)+'" y="17" width="'+(X(samples[i].x)-X(a))+'" height="344" fill="#b38651" opacity=".16"/>';a=null}}
 const lines=[-1,0,1].map(y=>'<path d="M58 '+cy(y)+'H700" stroke="#8aa19d" stroke-dasharray="'+(y===0?'2 6':'7 4')+'"/><text x="49" y="'+(cy(y)+4)+'" text-anchor="end">'+y+'</text>').join('');
 const tgrid=[0,.25,1].map(y=>'<path d="M58 '+ty(y)+'H700" stroke="#36515b"/><text x="49" y="'+(ty(y)+4)+'" text-anchor="end">'+y+'</text>').join('');
 el('mainplot').innerHTML='<g font-size="12" fill="#adc0bc">'+shades+xgrid+lines+tgrid+'<text x="12" y="17">χ</text><text x="12" y="220">T</text><text x="700" y="395" text-anchor="end">f/f₀</text><path d="'+points(samples,v=>[X(v.x),cy(v.chi)])+'" stroke="#a7e5d6" stroke-width="2.3" fill="none"/><path d="'+points(samples,v=>[X(v.x),ty(v.one)])+'" stroke="#adc0bc" stroke-dasharray="5 6" stroke-width="1.5" fill="none"/><path d="'+points(samples,v=>[X(v.x),ty(v.T)])+'" stroke="#f9bc65" stroke-width="2.3" fill="none"/><path d="M'+X(f)+' 17V361" stroke="#edf3f2" stroke-width="2"/><circle cx="'+X(f)+'" cy="'+cy(r.chi)+'" r="5" fill="#a7e5d6" stroke="#101e25" stroke-width="2"/><circle cx="'+X(f)+'" cy="'+ty(r.T)+'" r="5" fill="#f9bc65" stroke="#101e25" stroke-width="2"/></g>';
}
for(let id of ids)el(id).addEventListener('input',render);
function preset(f,z,s,N){[f,z,s,N].forEach((v,i)=>el(ids[i]).value=v);render()}
el('quarter').onclick=()=>preset(1,3,0,6);el('match').onclick=()=>preset(1,1,0,6);el('pass').onclick=()=>preset(.25,3,0,6);render();
