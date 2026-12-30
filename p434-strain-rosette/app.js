const $=id=>document.getElementById(id),num=id=>$(id).valueAsNumber, f=v=>Math.abs(v)<1e-9?'0.000':v.toFixed(3);
const colors=['#51449b','#bc5a27','#087a78'];
function clear(){for(const id of ['metrics','components','rows','diagram','curve'])$(id).innerHTML='';$('status').textContent='读数或材料参数已改，待重新计算。'}
function draw(z){let s='<circle cx="210" cy="120" r="89" fill="white" stroke="#d5cee9"/><line x1="105" y1="120" x2="315" y2="120" stroke="#b5adc9"/><line x1="210" y1="15" x2="210" y2="225" stroke="#b5adc9"/><text x="323" y="125">x</text><text x="215" y="20">y</text>';
 for(let i=0;i<3;i++){const t=z.back[i].t;s+='<g transform="rotate('+(-t)+' 210 120)"><rect x="215" y="114" width="83" height="12" rx="3" fill="'+colors[i]+'"/><path d="M225 117h60m-60 6h60" stroke="white" stroke-width="1.5"/></g>'}
 if(z.t!==null){const t=z.t*Math.PI/180,dx=100*Math.cos(t),dy=-100*Math.sin(t);s+='<line x1="'+(210-dx)+'" y1="'+(120-dy)+'" x2="'+(210+dx)+'" y2="'+(120+dy)+'" stroke="#12121a" stroke-width="2" stroke-dasharray="5 3"/>'}
 for(let i=0;i<3;i++)s+='<rect x="12" y="'+(170+i*22)+'" width="12" height="12" fill="'+colors[i]+'"/><text x="30" y="'+(181+i*22)+'">'+['A','B','C'][i]+' '+z.back[i].t+'°</text>';
 $('diagram').innerHTML=s;
 let lo=z.e2,hi=z.e1;if(hi-lo<1e-9){lo-=1;hi+=1};const X=t=>70+t*490/180,Y=v=>217-(v-lo)*175/(hi-lo);
 s='<rect x="70" y="42" width="490" height="175" fill="white"/>';
 for(let i=0;i<=4;i++){let v=lo+(hi-lo)*i/4,y=Y(v);s+='<line x1="70" x2="560" y1="'+y+'" y2="'+y+'" stroke="#d5cee9"/><text x="66" y="'+(y+4)+'" text-anchor="end" style="font-size:11px">'+V(v)+'</text>'}
 for(let t of [0,45,90,135,180])s+='<text x="'+X(t)+'" y="239" text-anchor="middle">'+t+'°</text>';
 s+='<polyline points="'+Array.from({length:181},(_,t)=>X(t)+','+Y(Rosette.forward(z.x,z.y,z.g,t))).join(' ')+'" fill="none" stroke="#51449b" stroke-width="2.5"/>';
 for(let i=0;i<3;i++){let b=z.back[i];s+='<circle cx="'+X(b.t)+'" cy="'+Y(b.read)+'" r="4" fill="'+colors[i]+'" stroke="#fff" stroke-width="1"/>'}
 s+='<text x="315" y="22" text-anchor="middle">正应变（με）</text>'; $('curve').innerHTML=s;
}
function V(v){return Number(v).toPrecision(3)}
function run(){clear();try{const z=Rosette.solve($('mode').value,...['a','b','c','E','nu'].map(num));$('metrics').innerHTML=[['最大主应变（με）',f(z.e1)],['最小主应变（με）',f(z.e2)],['主轴 θ₁',z.t===null?'不唯一':f(z.t)+'°'],['最大工程剪应变（με）',f(2*z.R)]].map(x=>'<div class="metric">'+x[0]+'<b>'+x[1]+'</b></div>').join('');
 $('components').textContent='εx='+f(z.x)+'，εy='+f(z.y)+'，γxy='+f(z.g)+' με。理想平面应力：σx='+f(z.sx)+'、σy='+f(z.sy)+'、τxy='+f(z.tau)+' MPa；σ₁='+f(z.s1)+'、σ₂='+f(z.s2)+' MPa。';
 $('rows').innerHTML=z.back.map(b=>'<tr><td>'+b.t+'°</td><td>'+f(b.calc)+'</td><td>'+b.res.toExponential(2)+'</td></tr>').join('');$('status').textContent='回算完成'+(z.t===null?'；无唯一主轴。':'；虚线为最大主应变轴。');draw(z)}catch(e){$('status').textContent=e.message}}
for(let id of ['mode','a','b','c','E','nu'])$(id).addEventListener(id==='mode'?'change':'input',clear);
$('solve').onclick=run;$('reset').onclick=()=>{$('mode').value='rect';for(let [id,v] of Object.entries({a:400,b:250,c:-100,E:200,nu:.3}))$(id).value=v;run()};run();
