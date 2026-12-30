const q=s=>document.querySelector(s),f=x=>Number(x.toPrecision(6)),normal={R:2,L:.1,J:.02,b:.01,K:.1,V:12,T:.05,duration:2};let d=null;
function invalidate(msg){d=null;q('#status').textContent=msg;q('#cursor').disabled=true;for(const k of ['stats','point','power','current','speed'])q('#'+k).innerHTML=''}
function graph(id,arr,steady,t){
let lo=Math.min(...arr,steady,0),hi=Math.max(...arr,steady,0);if(hi===lo){lo=-1;hi=1}
const span=hi-lo,Y=v=>18+(hi-v)*165/span,left=90,right=674,width=right-left,axis=v=>Math.abs(v)<span*1e-12?'0':Math.abs(v)>=10000||Math.abs(v)<.001?v.toExponential(2):Number(v.toPrecision(4)).toString();
let s='', y=Y(steady);
s+=`<path d="M${left} ${y}H${right}" stroke="#ad713f" stroke-dasharray="6 4"/>`;
for(let i=0;i<=3;i++){let y=18+i*55,v=i===3?lo:hi-span*(i/3);s+=`<path d="M${left} ${y}H${right}" stroke="#c6d9d9" stroke-dasharray="3 5"/><text x="${left-6}" y="${y+4}" font-size="11" text-anchor="end">${axis(v)}</text><text x="${left+width*i/3}" y="207" font-size="11" text-anchor="middle">${i===0?0:Number((t*i/3).toPrecision(4))}s</text>`}
const x=left+width*Number(q('#cursor').value)/800;s+=`<polyline stroke="#386d78" stroke-width="2" fill="none" points="${arr.map((v,i)=>[left+i*width/(arr.length-1),Y(v)].join(',')).join(' ')}"/><path d="M${x} 18V183" stroke="#8b5540" stroke-width="1.5"/>`;q(id).innerHTML=s}
function show(){if(!d)return;const x=d.samples[Number(q('#cursor').value)];graph('#current',d.samples.map(x=>x.i),d.iInf,d.p.duration);graph('#speed',d.samples.map(x=>x.rpm),d.wInf*60/(2*Math.PI),d.p.duration);
q('#point').innerHTML=[['t / s',x.t],['i / A',x.i],['ω / rad/s',x.w],['电磁转矩 / N·m',x.torque],['反电势 / V',x.emf],['rpm',x.rpm]].map(([k,v])=>`<div class="stat"><small>${k}</small><b>${f(v)}</b></div>`).join('');
q('#power').innerHTML=[['电源输入','Vi',x.Pin],['铜耗+黏性耗','Ri²+bω²',x.loss],['外负载功率','Tω',x.Pload],['储能变化率','Li·di/dt+Jω·dω/dt',x.store],['平衡残差','输入−其余三项',x.balance]].map(r=>`<tr><td>${r[0]}</td><td>${r[1]}</td><td>${f(r[2])}</td></tr>`).join('')}
function solve(){try{let p={};for(const k in normal){let v=q('#'+k).value;p[k]=v.trim()?Number(v):NaN}d=M.solve(p);q('#status').textContent='解析阶跃已完成 · '+d.kind;q('#stats').innerHTML=[['稳态电流 / A',d.iInf],['稳态角速度 / rad/s',d.wInf],['稳态转速 / rpm',d.wInf*60/(2*Math.PI)]].map(([k,v])=>`<div class="stat"><small>${k}</small><b>${f(v)}</b></div>`).join('');q('#cursor').disabled=false;show()}catch(e){invalidate(e.message)}}
q('#cursor').oninput=show;q('#solve').onclick=solve;Object.keys(normal).forEach(k=>q('#'+k).oninput=()=>invalidate('参数修改，请重新模拟'));document.querySelectorAll('[data-preset]').forEach(b=>b.onclick=()=>{let p={...normal,...({reverse:{V:-12,T:0},zero:{V:0,T:0},uncoupled:{K:0,T:0},normal:{}}[b.dataset.preset])};for(const k in p)q('#'+k).value=p[k];solve()});solve();
