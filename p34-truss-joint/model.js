(function(root,factory){if(typeof module==='object')module.exports=factory();else root.Model=factory()})(globalThis,()=>{
const validId=s=>typeof s==='string'&&/^[A-Za-z][A-Za-z0-9_]{0,7}$/.test(s);
const bounded=(n,len=1e5)=>typeof n==='number'&&Number.isFinite(n)&&Math.abs(n)<=len;
function lines(s){return s.trim().split(/\r?\n/).map(x=>x.trim()).filter(Boolean).map(x=>x.split(',').map(y=>y.trim()))}
function parseNodes(s){return lines(s).map((v,i)=>{if(v.length!==6)throw Error('节点第'+(i+1)+'行需6列');if(v.some(x=>x===''))throw Error('节点第'+(i+1)+'行字段缺失');let [id,x,y,fx,fy,support]=v;x=Number(x);y=Number(y);fx=Number(fx);fy=Number(fy);if(![x,y,fx,fy].every(Number.isFinite))throw Error('节点数值非法');return{id,x,y,fx,fy,support}})}
function parseBars(s){return lines(s).map((v,i)=>{if(v.length!==2||v.some(x=>!x))throw Error('杆件第'+(i+1)+'行需2列');return v})}
function gaussian(A,b){
const n=A.length,M=A.map((r,i)=>[...r,b[i]]);let min=Infinity,max=0;
for(let k=0;k<n;k++){let p=k;for(let i=k+1;i<n;i++)if(Math.abs(M[i][k])>Math.abs(M[p][k]))p=i;
let v=Math.abs(M[p][k]);if(v<1e-10)throw Error('平衡矩阵奇异或极近奇异：几何退化/支承不足/不独立');min=Math.min(min,v);max=Math.max(max,v);[M[k],M[p]]=[M[p],M[k]];
for(let i=k+1;i<n;i++){let f=M[i][k]/M[k][k];for(let j=k;j<=n;j++)M[i][j]-=f*M[k][j]}}
let x=Array(n).fill(0);for(let i=n-1;i>=0;i--){let r=M[i][n];for(let j=i+1;j<n;j++)r-=M[i][j]*x[j];x[i]=r/M[i][i]}
if(!x.every(Number.isFinite))throw Error('矩阵计算溢出');return{x,pivotRatio:min/max}}
function solve(nodes,bars){
if(!Array.isArray(nodes)||nodes.length<2||nodes.length>12||!Array.isArray(bars)||bars.length>24)throw Error('限 2–12 节点、最多24杆');
let index=new Map(),coords=new Set(),reactions=[],tags=[],members=[];
nodes.forEach((n,i)=>{if(!validId(n.id)||index.has(n.id))throw Error('非法或重复节点名');if(![n.x,n.y,n.fx,n.fy].every(x=>bounded(x)))throw Error('数值超限');let xy=n.x+','+n.y;if(coords.has(xy))throw Error('重复节点坐标');coords.add(xy);index.set(n.id,i);if(!['none','pin','roller-y','roller-x'].includes(n.support))throw Error('非法支承');
for(let axis of n.support==='pin'?['x','y']:n.support==='roller-y'?['y']:n.support==='roller-x'?['x']:[])reactions.push({id:n.id,axis})});
let size=nodes.length*2,seen=new Set();for(let [a,b] of bars){if(!index.has(a)||!index.has(b))throw Error('杆端节点不存在');if(a===b)throw Error('杆件自环');let key=[a,b].sort().join('-');if(seen.has(key))throw Error('重复杆件');seen.add(key);let i=index.get(a),j=index.get(b),u=nodes[i],v=nodes[j],dx=v.x-u.x,dy=v.y-u.y,L=Math.hypot(dx,dy);if(L<1e-9)throw Error('杆件长度太小');members.push({a,b,i,j,c:dx/L,s:dy/L,L})}
if(members.length+reactions.length!==size)throw Error('仅支持静定候选方阵：m+r='+ (members.length+reactions.length)+'，2j='+size+'。未知数不足或过多；需进一步辨别机构/超静定。');
const A=Array.from({length:size},()=>Array(size).fill(0)),b=nodes.flatMap(n=>[-n.fx,-n.fy]);
members.forEach((m,k)=>{A[2*m.i][k]=m.c;A[2*m.i+1][k]=m.s;A[2*m.j][k]=-m.c;A[2*m.j+1][k]=-m.s;tags.push(m.a+'-'+m.b)});
reactions.forEach((r,k)=>{A[2*index.get(r.id)+(r.axis==='y'?1:0)][members.length+k]=1;tags.push('R'+r.id+r.axis)});
let {x,pivotRatio}=gaussian(A,b),residual=A.map((row,i)=>row.reduce((s,a,j)=>s+a*x[j],-b[i])),maxResidual=Math.max(...residual.map(Math.abs));members.forEach((m,i)=>m.f=x[i]);reactions.forEach((r,i)=>r.f=x[members.length+i]);
let netX=nodes.reduce((s,n)=>s+n.fx,0),netY=nodes.reduce((s,n)=>s+n.fy,0),moment=nodes.reduce((s,n)=>s+n.x*n.fy-n.y*n.fx,0);
for(let r of reactions){let n=nodes[index.get(r.id)];if(r.axis==='x'){netX+=r.f;moment-=n.y*r.f}else{netY+=r.f;moment+=n.x*r.f}}
return {members,reactions,A,b,tags,residual,maxResidual,pivotRatio,netX,netY,momentResidual:moment}
}
return{parseNodes,parseBars,solve}
});
