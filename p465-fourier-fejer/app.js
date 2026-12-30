const $=id=>document.getElementById(id),f=x=>Number(x).toPrecision(5),cols=['#95632e','#207a85'];
function clear(){for(let id of ['rows','details','chart'])$(id).innerHTML='';$('status').textContent='参数已改变，等待计算。'}
function draw(d,n){let X=x=>65+(x+.5)*495,Y=y=>240-(y+.25)*190/1.5,s='<rect x="65" y="50" width="495" height="190" fill="#fff"/>';
 for(let c of [-d/2,d/2])s+='<rect x="'+X(c-.05)+'" y="50" width="'+(X(c+.05)-X(c-.05))+'" height="190" fill="#f1e4c8"/>';
 for(let y of [-.25,0,.25,.5,.75,1,1.25])s+='<line x1="65" x2="560" y1="'+Y(y)+'" y2="'+Y(y)+'" stroke="#dbcbb4"/><text x="58" y="'+(Y(y)+4)+'" text-anchor="end">'+y+'</text>';
 for(let x of [-.5,-.25,0,.25,.5])s+='<text x="'+X(x)+'" y="263" text-anchor="middle">'+x+'</text>';
 s+='<path d="M'+X(-.5)+' '+Y(0)+'H'+X(-d/2)+'V'+Y(1)+'H'+X(d/2)+'V'+Y(0)+'H560" fill="none" stroke="#53565b" stroke-dasharray="5 3" stroke-width="2"/>';
 let data=Array.from({length:1025},(_,i)=>{let x=i/1024-.5;return [x,...Fourier.values(d,n,x)]});
 for(let i=0;i<2;i++){s+='<polyline points="'+data.map(r=>X(r[0])+','+Y(r[i+1])).join(' ')+'" fill="none" stroke="'+cols[i]+'" stroke-width="2"/><line x1="'+(132+210*i)+'" x2="'+(158+210*i)+'" y1="25" y2="25" stroke="'+cols[i]+'" stroke-width="3"/><text x="'+(165+210*i)+'" y="30">'+['Fourier','Fejér'][i]+'</text>'}s+='<text x="312" y="285" text-anchor="middle">归一化周期 x</text>';$('chart').innerHTML=s;
}
function run(){clear();try{let d=$('d').valueAsNumber,n=$('n').valueAsNumber,z=Fourier.stats(d,n);$('rows').innerHTML=z.rows.map((r,i)=>'<tr><td style="color:'+cols[i]+'">'+['Fourier','Fejér'][i]+'</td><td>'+f(r.near)+'</td><td>'+f(r.far)+'</td><td>'+f(r.overshoot)+'</td></tr>').join('');$('details').textContent='近区 '+z.nearCount+' 点，远区 '+z.farCount+' 点。Fourier 范围 ['+f(z.rows[0].min)+', '+f(z.rows[0].max)+']；Fejér ['+f(z.rows[1].min)+', '+f(z.rows[1].max)+']。';$('status').textContent='统计完成。';draw(d,n)}catch(e){$('status').textContent=e.message}}
for(let id of ['d','n'])$(id).oninput=clear;$('solve').onclick=run;$('reset').onclick=()=>{$('d').value=.5;$('n').value=24;run()};$('low').onclick=()=>{$('n').value=4;run()};$('high').onclick=()=>{$('n').value=128;run()};run();
const z=Fourier.summary(Fourier.sweep());$('summary').textContent=['近区 MAE','远区 MAE','超调'].map((label,i)=>{let r=[z.near,z.far,z.overshoot][i];return label+'：Fourier 较小 '+r.partialBetter+'、Fejér 较小 '+r.fejerBetter+'、并列 '+r.ties}).join('；')+'。网格超调峰值：Fourier '+f(z.maxPartial)+'、Fejér '+f(z.maxFejer)+'。';
