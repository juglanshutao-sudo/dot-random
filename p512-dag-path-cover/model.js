function vn(n){if(!Number.isInteger(n)||n<1||n>12)throw Error('节点数须为1–12')}
function clean(n,e){vn(n);if(!Array.isArray(e)||e.length>144||e.some(p=>!Array.isArray(p)||p.length!==2||p.some(v=>!Number.isInteger(v)||v<1||v>n)||p[0]===p[1]))throw Error('边必须连接两个不同的1至n节点');return [...new Map(e.map(x=>[x.join('>'),x])).values()]}
function parse(s,n){s=s.trim();vn(n);if(!s)return [];if(!/^\d+\s*>\s*\d+(?:(?:\s*[,;]\s*|\s+)\d+\s*>\s*\d+)*$/.test(s))throw Error('有向边用 u>v，逗号或换行分隔');return clean(n,[...s.matchAll(/(\d+)\s*>\s*(\d+)/g)].map(x=>[Number(x[1]),Number(x[2])]))}
function solve(n,e){e=clean(n,e);const adj=Array.from({length:n+1},()=>[]),ind=Array(n+1).fill(0);for(const [u,v] of e){adj[u].push(v);ind[v]++}adj.forEach(a=>a.sort((x,y)=>x-y));const order=Array.from({length:n},(_,i)=>i+1).filter(v=>!ind[v]);for(let i=0;i<order.length;i++)for(const v of adj[order[i]])if(--ind[v]===0)order.push(v);if(order.length!==n)throw Error('存在有向环，不属于DAG');
 const mr=Array(n+1).fill(0),trace=[];for(let u=1;u<=n;u++){let seen=new Set(),changes=[];function augment(x){for(const v of adj[x])if(!seen.has(v)){seen.add(v);const old=mr[v];if(!old||augment(old)){mr[v]=x;changes.push({right:v,old,newLeft:x});return true}}return false}const ok=augment(u);trace.push({left:u,ok,changes,matched:mr.slice(1).filter(Boolean).length})}
 const next=Array(n+1).fill(0);for(let v=1;v<=n;v++)if(mr[v])next[mr[v]]=v;const matching=[];for(let u=1;u<=n;u++)if(next[u])matching.push([u,next[u]]);
 const paths=[];for(let u=1;u<=n;u++)if(!mr[u]){const p=[];for(let v=u;v;v=next[v])p.push(v);paths.push(p)}
 if(paths.flat().length!==n||new Set(paths.flat()).size!==n||paths.some(p=>p.slice(1).some((v,i)=>!adj[p[i]].includes(v))))throw Error('路径见证核验失败');
 // Independent oracle: enumerate all directed-path masks, then disjoint set partition DP.
 const L=1<<n,validPath=new Uint8Array(L);function visit(v,mask){validPath[mask]=1;for(const w of adj[v])visit(w,mask|(1<<(w-1)))}for(let u=1;u<=n;u++)visit(u,1<<(u-1));
 const dp=new Uint8Array(L);for(let mask=1;mask<L;mask++){let best=n,first=mask&-mask;for(let sub=mask;sub;sub=(sub-1)&mask)if((sub&first)&&validPath[sub])best=Math.min(best,1+dp[mask^sub]);dp[mask]=best}
 const oracle=dp[L-1],count=paths.length;if(count!==n-matching.length||count!==oracle)throw Error('独立路径分拆核验失败');return {n,edges:e,order,matching,paths,count,trace,oracle,pathMasks:validPath.reduce((a,b)=>a+b,0)}
}
if(typeof module!=='undefined')module.exports={solve,parse};
