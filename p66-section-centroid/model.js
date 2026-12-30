(function(g){const n=(x,l,h)=>typeof x==='number'&&Number.isFinite(x)&&x>=l&&x<=h;
function solve(parts){if(!Array.isArray(parts)||parts.length<1||parts.length>12)throw Error('组件限1–12个');const a=parts.map((p,i)=>{let {type,x,y,w,h,sign}=p;if(!['rect','circle','tri'].includes(type)||![1,-1].includes(sign)||!n(x,-10000,10000)||!n(y,-10000,10000)||!n(w,.1,10000)||!n(h,.1,10000)||type==='circle'&&w!==h)throw Error('第'+(i+1)+'行参数无效；圆的宽高必须相等');let A,cx,cy,Ix,Iy,Ixy;
if(type==='rect'){A=w*h;cx=x+w/2;cy=y+h/2;Ix=w*h**3/12;Iy=h*w**3/12;Ixy=0}
else if(type==='circle'){const r=w/2;A=Math.PI*r*r;cx=x+r;cy=y+r;Ix=Iy=Math.PI*r**4/4;Ixy=0}
else {A=w*h/2;cx=x+w/3;cy=y+h/3;Ix=w*h**3/36;Iy=h*w**3/36;Ixy=-w*w*h*h/72}
return {...p,A:A*sign,cx,cy,Ix:Ix*sign,Iy:Iy*sign,Ixy:Ixy*sign}});
const overlap=(p,q)=>Math.max(p.x,q.x)<Math.min(p.x+p.w,q.x+q.w)&&Math.max(p.y,q.y)<Math.min(p.y+p.h,q.y+q.h);
const pos=a.filter(p=>p.sign===1),neg=a.filter(p=>p.sign===-1);
for(const list of [pos,neg])for(let i=0;i<list.length;i++)for(let j=0;j<i;j++)if(overlap(list[i],list[j]))throw Error('同符号组件包围盒重叠；仅接受不重叠组件');
for(const p of neg)if(!pos.some(q=>q.type==='rect'&&p.x>q.x&&p.y>q.y&&p.x+p.w<q.x+q.w&&p.y+p.h<q.y+q.h))throw Error('孔洞须严格位于某一个实体矩形内部');
const sum=(fn)=>a.reduce((s,p)=>s+fn(p),0),A=sum(p=>p.A);if(!(A>0))throw Error('面积须为正');const x=sum(p=>p.A*p.cx)/A,y=sum(p=>p.A*p.cy)/A;
const rows=a.map(p=>({...p,dx:p.cx-x,dy:p.cy-y,IX:p.Ix+p.A*(p.cy-y)**2,IY:p.Iy+p.A*(p.cx-x)**2,IXY:p.Ixy+p.A*(p.cx-x)*(p.cy-y)}));
const totals=k=>rows.reduce((s,p)=>s+p[k],0);
return {A,x,y,Ix:totals('IX'),Iy:totals('IY'),Ixy:totals('IXY'),rows};}
const api={solve};if(typeof module!=='undefined')module.exports=api;else g.M=api})(globalThis)
