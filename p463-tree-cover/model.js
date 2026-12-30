function vn(n){if(!Number.isInteger(n)||n<1||n>24)throw Error('节点数为1–24整数')}
function parse(s,n){vn(n);s=s.trim();if(!s)return [];if(!/^\d+\s*-\s*\d+(?:(?:\s*[,;]\s*|\s+)\d+\s*-\s*\d+)*$/.test(s))throw Error('边用 u-v，以逗号、空格或换行分开');return [...s.matchAll(/(\d+)\s*-\s*(\d+)/g)].map(x=>[Number(x[1]),Number(x[2])])}
function solve(n,edges,root){vn(n);if(!Number.isInteger(root)||root<1||root>n)throw Error('根编号必须在1至n');if(!Array.isArray(edges)||edges.length!==n-1)throw Error('树应恰有 n−1 条边');const a=Array.from({length:n+1},()=>[]),seen=new Set();
 for(const e of edges){if(!Array.isArray(e)||e.length!==2||e.some(v=>!Number.isInteger(v)||v<1||v>n)||e[0]===e[1])throw Error('边端点不合法或含自环');const [u,v]=e,key=Math.min(u,v)+'-'+Math.max(u,v);if(seen.has(key))throw Error('不能有重复边');seen.add(key);a[u].push(v);a[v].push(u)}
 a.forEach(x=>x.sort((u,v)=>u-v));const parent=Array(n+1).fill(-1),depth=Array(n+1).fill(0),order=[root],children=Array.from({length:n+1},()=>[]);parent[root]=0;
 for(let i=0;i<order.length;i++){const u=order[i];for(const v of a[u])if(v!==parent[u]){if(parent[v]!==-1)throw Error('有向或无向环不属于树');parent[v]=u;depth[v]=depth[u]+1;children[u].push(v);order.push(v)}}if(order.length!==n)throw Error('图不连通，不是树');
 const yes=Array(n+1).fill(1),no=Array(n+1).fill(0);for(let i=order.length-1;i>=0;i--){const u=order[i];for(const v of children[u]){yes[u]+=Math.min(yes[v],no[v]);no[u]+=yes[v]}}
 const chosen=Array(n+1).fill(false);chosen[root]=yes[root]<no[root];for(const u of order)for(const v of children[u])chosen[v]=!chosen[u]||yes[v]<no[v];const cover=order.filter(u=>chosen[u]).sort((a,b)=>a-b),size=Math.min(yes[root],no[root]);
 if(cover.length!==size||!edges.every(([u,v])=>chosen[u]||chosen[v]))throw Error('见证错误');return {n,edges,root,order,parent,depth,children,yes,no,cover,size,chosen};
}
if(typeof module!=='undefined')module.exports={solve,parse};
