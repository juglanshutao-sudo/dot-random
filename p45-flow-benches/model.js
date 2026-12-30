(function(g){
'use strict';
function rng(seed){let s=seed>>>0;return ()=>{s=(Math.imul(1664525,s)+1013904223)>>>0;return s/4294967296}}
function check(n,e){if(!Number.isInteger(n)||n<2||n>24)throw Error('节点数须为 2–24');let seen=new Set;for(const [u,v,c] of e){if(!Number.isInteger(u)||!Number.isInteger(v)||u<0||v<0||u>=n||v>=n||u===v||!Number.isInteger(c)||c<0||c>999)throw Error('边须为不同且有效的整数节点和 0–999 容量');const k=u+','+v;if(seen.has(k))throw Error('同向重复边不允许，请合并容量');seen.add(k)}}
function parse(n,s){if(!s.trim())return [];let e=s.trim().split(/\n/).filter(l=>l.trim()).map((l,i)=>{let x=l.trim().split(/[ ,，]+/);if(x.length!==3||!x.every(z=>/^\d+$/.test(z)))throw Error('第 '+(i+1)+' 行须为 u v c 三个非负整数');return x.map(Number)});check(n,e);return e}
function graph(n,p,seed){const R=rng(seed),e=[];for(let u=0;u<n;u++)for(let v=0;v<n;v++)if(u!==v&&u!==n-1&&v!==0&&R()<p)e.push([u,v,1+Math.floor(R()*20)]);return e}
function solve(n,edges,a){check(n,edges);if(!['ek','dinic'].includes(a))throw Error('未知算法');let adj=Array.from({length:n},()=>[]),refs=[],scans=0,augment=0,rounds=0,history=[],value=0;
for(const [u,v,c] of edges){let x={v,cap:c,rev:adj[v].length},y={v:u,cap:0,rev:adj[u].length};adj[u].push(x);adj[v].push(y);refs.push(x)}
const t=n-1;
function bfs(){rounds++;let level=Array(n).fill(-1),q=[0];level[0]=0;for(let k=0;k<q.length;k++)for(const e of adj[q[k]]){scans++;if(e.cap>0&&level[e.v]<0){level[e.v]=level[q[k]]+1;q.push(e.v)}}return level}
function push(u,e,f){e.cap-=f;adj[e.v][e.rev].cap+=f}
function capture(path,f){value+=f;augment++;if(history.length<200)history.push({path,f,value})}
if(a==='ek'){while(true){rounds++;let prev=Array(n).fill(null),q=[0],seen=new Set([0]);for(let i=0;i<q.length&&!seen.has(t);i++){let u=q[i];for(const e of adj[u]){scans++;if(e.cap>0&&!seen.has(e.v)){seen.add(e.v);prev[e.v]=[u,e];q.push(e.v);if(e.v===t)break}}}if(!seen.has(t))break;let path=[],f=Infinity;for(let v=t;v!==0;){let [u,e]=prev[v];path.push(v);f=Math.min(f,e.cap);v=u}for(let v=t;v!==0;){let [u,e]=prev[v];push(u,e,f);v=u}capture([0,...path.reverse()],f)}}
else {while(true){let level=bfs();if(level[t]<0)break;let ptr=Array(n).fill(0);function dfs(u,f,path){if(u===t){capture(path,f);return f}for(;ptr[u]<adj[u].length;ptr[u]++){let e=adj[u][ptr[u]];scans++;if(e.cap>0&&level[e.v]===level[u]+1){let d=dfs(e.v,Math.min(f,e.cap),[...path,e.v]);if(d){push(u,e,d);return d}}}return 0}while(dfs(0,Infinity,[0])){}}}
let reach=new Set([0]),q=[0];for(let i=0;i<q.length;i++)for(const e of adj[q[i]])if(e.cap>0&&!reach.has(e.v)){reach.add(e.v);q.push(e.v)}
let flow=edges.map(([u,v,c],i)=>[u,v,c,c-refs[i].cap]);let bal=Array(n).fill(0);let cut=0;for(const [u,v,c,f] of flow){bal[u]-=f;bal[v]+=f;if(reach.has(u)&&!reach.has(v))cut+=c}
let valid=flow.every(([u,v,c,f])=>f>=0&&f<=c)&&bal.every((b,i)=>b===(i===0?-value:i===t?value:0))&&!reach.has(t)&&cut===value;
return {value,cut,valid,flow,reach:[...reach],scans,augment,rounds,history,historyTruncated:augment>history.length}}
function bruteCut(n,e){if(n>16)throw Error('穷举上限 16');let best=Infinity;for(let mask=0;mask<2**(n-2);mask++){let inS=v=>v===0||(v!==n-1&&((mask>>(v-1))&1));let c=e.reduce((s,[u,v,c])=>s+(inS(u)&&!inS(v)?c:0),0);if(c<best)best=c}return best}
function experiment(){let rows=[];for(let n of [8,12,24])for(let p of [.15,.35,.65])for(let seed=1;seed<=12;seed++){let e=graph(n,p,seed),ek=solve(n,e,'ek'),di=solve(n,e,'dinic');rows.push({n,p,seed,edges:e.length,value:ek.value,match:ek.value===di.value&&ek.valid&&di.valid,ekScans:ek.scans,dinicScans:di.scans,ekBFS:ek.rounds,dinicBFS:di.rounds,ekAugment:ek.augment,dinicAugment:di.augment})}return rows}
const M={parse,graph,solve,bruteCut,experiment};if(typeof module==='object')module.exports=M;else g.M=M;
})(globalThis)
