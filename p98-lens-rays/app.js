const q=s=>document.querySelector(s),f=x=>x===null?'未定义':Number(x.toPrecision(6));let d=null;
function invalid(msg){d=null;q('#status').textContent=msg;for(const id of ['diagram','stats','result','viewport'])q('#'+id).innerHTML=''}
function solve(){try{let p={};for(const k of ['f','u','h']){let v=q('#'+k).value;p[k]=v.trim()?Number(v):NaN}d=M.solve(p);q('#status').textContent=d.kind+(d.m===null?' · 出射平行':d.m>0?' · 正立':' · 倒立');show()}catch(e){invalid(e.message)}}
function show(){let {p,v,m,hi,rays}=d;const B=Math.max(p.u,Math.abs(p.f),1),cap=4*B,visible=v!==null&&Math.abs(v)<=cap&&Math.abs(hi)<=20*p.h;
const xmin=-Math.max(p.u,Math.abs(p.f),visible&&v<0?-v:0)*1.18,xmax=Math.max(Math.abs(p.f),p.u*.6,visible&&v>0?v:0)*1.18,ys=Math.max(p.h,visible?Math.abs(hi):0)*1.4;
const X=x=>50+600*(x-xmin)/(xmax-xmin),Y=y=>188-143*y/ys;const a=(x1,y1,x2,y2,color,dash='')=>`<path d="M${X(x1)} ${Y(y1)}L${X(x2)} ${Y(y2)}" fill="none" stroke="${color}" stroke-width="2.5" ${dash}/>`;
let s='<defs><clipPath id="c"><rect x="50" y="32" width="600" height="313"/></clipPath><marker id="head" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto"><path d="M0 0L7 3.5L0 7Z" fill="#424d54"/></marker></defs>';
s+=`<path d="M30 188H670" stroke="#82969b"/><path d="M${X(0)} 38V337" stroke="#49798e" stroke-width="5"/><path d="M${X(0)-12} 49L${X(0)} ${p.f>0?36:59}L${X(0)+12} 49 M${X(0)-12} 326L${X(0)} ${p.f>0?339:316}L${X(0)+12} 326" fill="none" stroke="#49798e" stroke-width="2"/><text x="${X(0)+8}" y="22" font-size="12">${p.f>0?'会聚':'发散'}透镜</text>`;
for(const x of [-Math.abs(p.f),Math.abs(p.f)])s+=`<circle cx="${X(x)}" cy="188" r="4" fill="#966e41"/><text x="${X(x)}" y="207" text-anchor="middle" font-size="12">F ${f(x)}</text>`;
s+='<g clip-path="url(#c)">';for(let i=0;i<2;i++){let r=rays[i],c=['#ad583a','#2e8170'][i];s+=a(-p.u,p.h,0,r.y,c);s+=a(0,r.y,xmax,r.y+r.slope*xmax,c);if(v!==null&&v<0)s+=a(0,r.y,xmin,r.y+r.slope*xmin,c,'stroke-dasharray="6 4" opacity=".8"')}
const arrow=(x,y,dash)=>`<path d="M${X(x)} 188V${Y(y)}" stroke="#424d54" stroke-width="3" marker-end="url(#head)" ${dash}/>`;
s+=arrow(-p.u,p.h,'');if(visible)s+=arrow(v,hi,v<0?'stroke-dasharray="5 3"':'');s+='</g>';
s+=`<text x="${X(-p.u)}" y="${Y(p.h)-10}" font-size="13" text-anchor="middle">物</text>`;if(visible)s+=`<text x="${X(v)}" y="${Y(hi)+(hi<0?18:-9)}" font-size="13" text-anchor="middle">${d.kind}</text>`;q('#diagram').innerHTML=s;
q('#viewport').textContent=(v===null?'焦点退化：两出射线平行。':visible?'成像在绘图区内。':'像位于绘图区外；下方数值仍是计算结果。')+' '+(d.para>.2?'近轴警告：斜率大于0.2，理想式精度有限。':'近轴近似范围示意。');
q('#stats').innerHTML=[['像距 v/cm',v],['有符号倍率 m',m],['像高/cm',hi]].map(([k,z])=>`<div class="stat"><small>${k}</small><b>${f(z)}</b></div>`).join('');
q('#result').innerHTML=[['焦距 f',p.f],['1/u+1/v−1/f',d.residual],['平行光出射斜率',rays[0].slope],['过光心斜率',rays[1].slope],['两线交点 y（平行光）',v===null?null:rays[0].y+rays[0].slope*v],['两线交点 y（过光心）',v===null?null:rays[1].y+rays[1].slope*v]].map(([k,z])=>`<tr><td>${k}</td><td>${f(z)}</td></tr>`).join('');}
q('#solve').onclick=solve;document.querySelectorAll('input').forEach(e=>e.oninput=()=>invalid('参数修改，请重新计算'));document.querySelectorAll('[data-preset]').forEach(b=>b.onclick=()=>{let p={real:{f:10,u:30},virtual:{f:10,u:5},div:{f:-10,u:30},focus:{f:10,u:10}}[b.dataset.preset];for(let k in p)q('#'+k).value=p[k];q('#h').value=1;solve()});solve();
