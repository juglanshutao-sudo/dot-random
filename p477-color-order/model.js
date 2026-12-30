function vn(n){if(!Number.isInteger(n)||n<1||n>9)throw Error('节点数必须为1–9')}
function clean(n,e){vn(n);if(!Array.isArray(e)||e.length>81||e.some(x=>!Array.isArray(x)||x.length!==2||x.some(v=>!Number.isInteger(v)||v<1||v>n)||x[0]===x[1]))throw Error('边必须连接两个不同的1至n节点（最多81条记录）');return [...new Map(e.map(([a,b])=>{let p=[Math.min(a,b),Math.max(a,b)];return [p.join('-'),p]})).values()].sort((a,b)=>a[0]-b[0]||a[1]-b[1])}
function parse(s,n){s=s.trim();vn(n);if(!s)return [];if(!/^\d+\s*-\s*\d+(?:(?:\s*[,;]\s*|\s+)\d+\s*-\s*\d+)*$/.test(s))throw Error('边用 u-v，逗号、空格或换行分隔');return clean(n,[...s.matchAll(/(\d+)\s*-\s*(\d+)/g)].map(x=>[Number(x[1]),Number(x[2])]))}
function solve(n,e){e=clean(n,e);const adj=Array.from({length:n},()=>[]);for(const [u,v] of e){adj[u-1].push(v-1);adj[v-1].push(u-1)}
 function heur(mode){const colors=Array(n).fill(0),steps=[];for(let k=0;k<n;k++){const cand=[];for(let i=0;i<n;i++)if(!colors[i]){let used=new Set(adj[i].map(v=>colors[v]).filter(Boolean));cand.push({i,used,sat:used.size,degree:adj[i].length,uncolored:adj[i].filter(v=>!colors[v]).length})}
 cand.sort((a,b)=>mode==='greedy'?(b.degree-a.degree||a.i-b.i):(b.sat-a.sat||b.uncolored-a.uncolored||a.i-b.i));const x=cand[0];let c=1;while(x.used.has(c))c++;colors[x.i]=c;steps.push({vertex:x.i+1,color:c,saturation:x.sat,degree:x.degree,uncolored:x.uncolored,used:[...x.used].sort((a,b)=>a-b)})}return {colors,count:Math.max(...colors),steps}}
 const greedy=heur('greedy'),dsatur=heur('dsatur'),colors=Array(n).fill(0);let attempts=0,exact=null;for(let k=1;k<=n;k++){
 function search(i,max){if(i===n)return true;for(let c=1;c<=Math.min(k,max+1);c++){attempts++;if(adj[i].some(v=>colors[v]===c))continue;colors[i]=c;if(search(i+1,Math.max(c,max)))return true;colors[i]=0}return false}
 if(search(0,0)){exact={colors:colors.slice(),count:k,attempts};break}}
 for(const z of [greedy,dsatur,exact])if(e.some(([a,b])=>z.colors[a-1]===z.colors[b-1]))throw Error('着色不合法');return {n,edges:e,greedy,dsatur,exact}}
function make(n,density,seed){vn(n);if(!Number.isInteger(density)||density<0||density>100||!Number.isInteger(seed)||seed<0||seed>4294967295)throw Error('密度0–100、种子为32位无符号整数');let x=seed>>>0,e=[];for(let u=1;u<=n;u++)for(let v=u+1;v<=n;v++){x=(Math.imul(x,1664525)+1013904223)>>>0;if(x/4294967296<density/100)e.push([u,v])}return e}
if(typeof module!=='undefined')module.exports={solve,make,parse};
