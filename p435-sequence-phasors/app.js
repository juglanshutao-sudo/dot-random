const $=id=>document.getElementById(id);const ids=['am','aa','bm','ba','cm','ca'];const cols=['#bb4f36','#176b93','#8c6b15'];
const fmt=n=>n.toPrecision(5);function polar(v){const p=Seq.polar(v);return p.t===null?fmt(p.m)+' ∠—':fmt(p.m)+' ∠'+p.t.toFixed(2)+'°'}
function clear(){for(const id of ['metrics','check','rows','diagram'])$(id).innerHTML='';$('status').textContent='参数变化，等待重新计算。'}
function draw(z){const all=[z.v,z.groups[1],z.groups[2],z.groups[0]],norm=Math.max(1e-12,...all.flat().map(Seq.mag));const labels=['输入','正序','负序','零序'];let s='';
 for(let i=0;i<4;i++){const x=110+(i%2)*220,y=110+Math.floor(i/2)*220;
 s+='<rect x="'+(x-105)+'" y="'+(y-105)+'" width="210" height="210" rx="8" fill="white" stroke="#c5d7e8"/><circle cx="'+x+'" cy="'+y+'" r="72" fill="none" stroke="#d9e5ef"/><path d="M'+(x-82)+' '+y+'h164 M'+x+' '+(y-80)+'v160" stroke="#d9e5ef"/><text x="'+x+'" y="'+(y-85)+'" text-anchor="middle">'+labels[i]+'</text>';
 for(let j=0;j<3;j++){const u=all[i][j],xx=x+72*u[0]/norm,yy=y-72*u[1]/norm;const len=Math.hypot(xx-x,yy-y);if(len>=0.001){const dx=(xx-x)/len,dy=(yy-y)/len,L=Math.min(8,len);s+='<path d="M'+x+' '+y+'L'+xx+' '+yy+'" stroke="'+cols[j]+'" stroke-width="'+(i===3?5-j*1.5:2.5)+'" fill="none"/><polygon points="'+xx+','+yy+' '+(xx-L*dx+L*.42*dy)+','+(yy-L*dy-L*.42*dx)+' '+(xx-L*dx-L*.42*dy)+','+(yy-L*dy+L*.42*dx)+'" fill="'+cols[j]+'"/>'}else s+='<circle cx="'+x+'" cy="'+y+'" r="'+(4-j)+'" fill="'+cols[j]+'"/>'}
 for(let j=0;j<3;j++)s+='<text x="'+(x-52+j*43)+'" y="'+(y+91)+'" style="fill:'+cols[j]+'" text-anchor="middle">'+['A','B','C'][j]+'</text>';
 }
 $('diagram').innerHTML=s;
}
function run(){clear();try{let z=Seq.solve(...ids.map(id=>$(id).valueAsNumber));$('metrics').innerHTML=[['V₀ 零序',polar(z.zero)],['V₁ 正序',polar(z.positive)],['V₂ 负序',polar(z.negative)],['重建最大残差',z.res.toExponential(2)]].map(x=>'<div class="metric">'+x[0]+'<b>'+x[1]+'</b></div>').join('');
 $('rows').innerHTML=z.v.map((v,i)=>'<tr><td>'+['A','B','C'][i]+'</td><td>'+polar(v)+'</td><td>'+polar(z.rebuilt[i])+'</td></tr>').join('');
 $('check').textContent='各图统一比例；零序三矢量重合，以不同线宽叠画。小于 10⁻⁹ 的相量视为角度不显示。';$('status').textContent='分解和重建完成。';draw(z)}catch(e){$('status').textContent=e.message}}
function load(v){ids.forEach((id,i)=>$(id).value=v[i]);run()}
ids.forEach(id=>$(id).oninput=clear);$('solve').onclick=run;$('reset').onclick=()=>load([100,0,80,-120,95,100]);$('pos').onclick=()=>load([100,0,100,-120,100,120]);$('neg').onclick=()=>load([100,0,100,120,100,-120]);$('zero').onclick=()=>load([100,30,100,30,100,30]);$('single').onclick=()=>load([100,0,0,0,0,0]);run();
