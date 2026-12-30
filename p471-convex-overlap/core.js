(function(root,f){if(typeof module==='object')module.exports=f();else root.M=f()})(globalThis,()=>{
const EPS=1e-12,cross=(a,b,c)=>(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0]),signed=p=>p.reduce((s,q,i)=>{let r=p[(i+1)%p.length];return s+q[0]*r[1]-q[1]*r[0]},0)/2;
const area=p=>{let v=Math.abs(signed(p));return v<1e-14?0:v},ccw=p=>signed(p)>=0?p.slice():p.slice().reverse(),rect=(a,b,c,d)=>[[a,b],[c,b],[c,d],[a,d]],d2=(a,b)=>(a[0]-b[0])**2+(a[1]-b[1])**2;
function clean(p){let q=[];for(let v of p)if(!q.length||d2(v,q.at(-1))>EPS**2)q.push(v);if(q.length>1&&d2(q[0],q.at(-1))<=EPS**2)q.pop();return q}
function clip(A,B){let out=ccw(A),b=ccw(B);for(let i=0;i<b.length;i++){if(!out.length)break;let p=b[i],q=b[(i+1)%b.length],f=v=>{let x=cross(p,q,v);return Math.abs(x)<=EPS?0:x},next=[],u=out.at(-1),du=f(u);for(let v of out){let dv=f(v);if((du>=0)!==(dv>=0)){let t=du/(du-dv);next.push([u[0]+t*(v[0]-u[0]),u[1]+t*(v[1]-u[1])])}if(dv>=0)next.push(v);u=v;du=dv}out=clean(next)}return out}
function inside(p,x){for(let i=0;i<p.length;i++)if(cross(p[i],p[(i+1)%p.length],x)<-EPS)return false;return true}
function raster(A,B,n){if(![16,32,64,128].includes(n))throw Error('invalid raster size');A=ccw(A);B=ccw(B);let cells=[],count=0;for(let y=0;y<n;y++)for(let x=0;x<n;x++){let p=[(x+.5)/n,(y+.5)/n],v=inside(A,p)&&inside(B,p);cells.push(+v);count+=v}return {cells,count,area:count/(n*n)}}
function poly(cx,cy,rx,ry,n,phase){return Array.from({length:n},(_,k)=>{let t=phase+k*2*Math.PI/n;return [cx+rx*Math.cos(t),cy+ry*Math.sin(t)]})}
const cases=[
{id:'rects',name:'轴对齐矩形',A:rect(.08,.2,.61,.85),B:rect(.38,.07,.9,.72)},
{id:'disjoint',name:'完全分离',A:rect(.05,.1,.36,.43),B:rect(.63,.6,.94,.91)},
{id:'edge-center',name:'共享边恰过16格中心',A:rect(.1,.11,.53125,.85),B:rect(.53125,.28,.89,.94)},
{id:'point-touch',name:'一点接触',A:rect(.1,.12,.52,.51),B:rect(.52,.51,.91,.9)},
{id:'contained',name:'完全包含',A:rect(.12,.12,.88,.88),B:poly(.5,.5,.19,.24,5,.31)},
{id:'coincident',name:'同一五边形反序',A:poly(.5,.5,.37,.3,5,.7),B:poly(.5,.5,.37,.3,5,.7).reverse()},
{id:'thin',name:'细带近接触',A:rect(.05,.2,.6,.9),B:rect(.598,.15,.9,.84)},
{id:'angled',name:'三角与倾斜矩形',A:poly(.45,.55,.38,.34,3,.1),B:poly(.59,.48,.33,.32,4,.5)}
];
let state=471;const r=()=>((state=(Math.imul(state,1664525)+1013904223)>>>0)/4294967296);
for(let i=0;i<12;i++){let make=()=>poly(.29+r()*.42,.29+r()*.42,.13+r()*.15,.13+r()*.15,3+Math.floor(r()*5),r()*2*Math.PI);cases.push({id:'seed-'+i,name:'种子471 · 样本 '+(i+1),A:make(),B:make()})}
return {clip,area,raster,inside,ccw,rect,cases};
})
